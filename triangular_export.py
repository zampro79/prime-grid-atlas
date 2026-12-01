"""Separate triangular CSV/configuration/provenance bundle path.

Computation is explicit (prepare_result); the writer consumes an owned compact
snapshot, never computes a volume or changes an accumulation strategy.
"""
from dataclasses import dataclass
import csv
import hashlib
import io
import json
import math
import os
from pathlib import Path
import platform
import sys
import zlib
from types import MappingProxyType

import numpy as np
from app_config import get_config
from memory_policy import MemoryEstimate, require_memory
from provenance import collect_source_identity, sha256_file, utc_now, write_manifest_atomic
from triangular_geometry import TriangularGeometry
from triangular_mapping import TriangularLinearMapping, SUPPORTED_ARITHMETIC_MODES
from triangular_layers import TriangularLayers
from triangular_metrics import triangular_metrics
from triangular_export_schema import read_json, schema, validate

ROOT = Path(__file__).resolve().parent
MANIFEST_NAME = 'data.csv.manifest.json'
REQUIRED = frozenset(('configuration.json', 'data.csv', 'metrics.json'))
SOURCE_FILES = (
    'triangular_export.py', 'triangular_export_schema.py', 'triangular_geometry.py',
    'triangular_mapping.py', 'triangular_layers.py', 'triangular_metrics.py',
    'compact_metrics.py', 'atlas_engine.py', 'number_theory.py', 'mode_catalog.py', 'memory_policy.py',
    'app_config.py', 'compute_backend.py', 'provenance.py', 'qt_app.py', 'grid_model.py',
) + tuple('schemas/triangular_export/' + n + '.schema.json'
          for n in ('configuration', 'metrics', 'provenance', 'visual', 'csv_tables'))


def canonical_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False,
                       separators=(',', ':')) + '\n').encode('utf-8')


def configuration_id(config):
    return hashlib.sha256(canonical_bytes({
        'geometry': config['geometry'], 'arithmetic': config['arithmetic'],
        'selection': config['selection'], 'definitions': 'pga.compact-metrics/14GB-1',
    })).hexdigest()


def validate_configuration(config):
    validate(config, schema('configuration'))
    v = config['geometry']
    policy = get_config()
    # Refuse hostile huge metadata before the core builds its O(Y) tuples.
    if v['y'] * v['z'] > policy.max_volume:
        raise ValueError('triangular domain exceeds the existing volume limit')
    require_memory(MemoryEstimate('triangular export geometry metadata',
                                 temporary=192 * v['y'] + 4096))
    g = TriangularGeometry(v['x'], v['y'], v['z'], v['start'])
    if g.total_capacity > policy.max_volume:
        raise ValueError('triangular domain exceeds the existing volume limit')
    s, p = config['selection'], config['processing']
    kind = s['kind']
    if kind == 'xy_layer' and s['layer'] >= g.z:
        raise ValueError('layer outside domain')
    if kind == 'xy_accumulation' and not 1 <= s['layer_stop'] <= g.z:
        raise ValueError('layer interval outside domain')
    if kind == 'xz_section' and s['logical_row'] >= g.y:
        raise ValueError('logical row outside domain')
    if kind == 'xy_accumulation':
        if p['strategy'] is None or p['block_layers'] is None:
            raise ValueError('explicit accumulation strategy required')
    elif p['strategy'] is not None or p['block_layers'] is not None:
        raise ValueError('accumulation strategy is not applicable')
    begin, end = g.integer_interval
    if kind == 'xy_layer':
        begin = g.start + s['layer'] * g.layer_capacity
        end = begin + g.layer_capacity - 1
    elif kind == 'xy_accumulation':
        end = g.start + s['layer_stop'] * g.layer_capacity - 1
    mode = config['arithmetic']['mode']
    if mode == 'Twin primes' and end > (1 << 63) - 3:
        raise OverflowError('twin-prime partner exceeds int64')
    if mode == 'Sophie Germain primes' and end > ((1 << 63) - 2) // 2:
        raise OverflowError('Sophie Germain partner exceeds int64')
    if mode == 'Safe primes' and begin <= -(1 << 63):
        raise OverflowError('safe-prime partner exceeds int64')
    return g


def load_configuration(path):
    config = read_json(path)
    validate_configuration(config)
    return config


def save_configuration(path, config):
    validate_configuration(config)
    # New names only. No implicit replacement of earlier scientific results.
    with Path(path).open('xb') as handle:
        handle.write(canonical_bytes(config))


def make_configuration(grid, plane, depth, overlay, view='Classic',
                       show_numbers=False, show_grid=True):
    if grid.geometry != 'Triangular':
        raise ValueError('triangular configuration requires Triangular geometry')
    if plane == 'XY':
        selection = ({'kind': 'xy_accumulation', 'layer_start': 0, 'layer_stop': depth + 1}
                     if overlay else {'kind': 'xy_layer', 'layer': depth})
    elif plane == 'XZ' and not overlay:
        selection = {'kind': 'xz_section', 'logical_row': depth}
    else:
        raise ValueError('unsupported triangular export plane/overlay')
    accumulated = selection['kind'] == 'xy_accumulation'
    result = dict(
        schema='pga.triangular.configuration/1.0', schema_status='approved',
        geometry=dict(kind='Triangular', x=grid.x, y=grid.y, z=grid.z,
                      start=grid.start, placement=grid.placement,
                      revision='odd_half_width_nearest_half_up/2'),
        arithmetic=dict(mode=grid.mode, parameter=grid.param), selection=selection,
        processing=dict(backend_requested='CPU', strategy='streaming' if accumulated else None,
                        block_layers=1 if accumulated else None),
        visual=dict(view=view, show_numbers=bool(show_numbers), show_grid=bool(show_grid)),
    )
    validate_configuration(result)
    return result


def _owned(array, dtype):
    result = np.array(array, dtype=dtype, copy=True)
    result.setflags(write=False)
    return result


@dataclass(frozen=True)
class PreparedResult:
    config: dict
    identity: str
    geometry: TriangularGeometry
    arrays: object
    origin: str
    snapshot_sha256: str

    @property
    def expected_observations(self):
        if self.config['selection']['kind'] == 'xz_section':
            return self.geometry.z * self.geometry.widths[self.config['selection']['logical_row']]
        return self.geometry.layer_capacity


def _snapshot(config, g, arrays, origin):
    config = json.loads(canonical_bytes(config))
    return PreparedResult(config, configuration_id(config), g, MappingProxyType(arrays), origin,
                          hashlib.sha256(canonical_bytes(config)).hexdigest())


def prepare_result(config):
    """Explicit computation using an existing, explicitly requested strategy.

    Integral may use its established T workspace here. ExportBundle itself
    requires this completed snapshot and never invokes this computation.
    """
    g = validate_configuration(config)
    n = g.layer_capacity
    section_cells = g.z*g.widths[config['selection']['logical_row']] if config['selection']['kind']=='xz_section' else 0
    require_memory(MemoryEstimate('triangular export compact snapshot', temporary=192*n + 64*g.y + 16*g.z + 64*section_cells))
    layers = TriangularLayers(TriangularLinearMapping(g))
    mode, parameter = config['arithmetic']['mode'], config['arithmetic']['parameter']
    s = config['selection']
    if s['kind'] == 'xy_accumulation':
        p = config['processing']
        a = layers.accumulate_xy(mode, parameter, strategy=p['strategy'],
                                 block_layers=p['block_layers'], layer_stop=s['layer_stop'])
        arrays = {'hits': _owned(a.hits, np.int64)}
    elif s['kind'] == 'xy_layer':
        a = layers.classify_layer(s['layer'], mode, parameter)
        arrays = {'numbers': _owned(a.numbers[0], np.int64),
                  'selected': _owned(a.selected[0], bool)}
        if a.scalar_values is not None:
            arrays['scalar'] = _owned(a.scalar_values[0], np.float64)
    else:
        a = layers.xz_section(s['logical_row'], mode, parameter)
        arrays = {'numbers': _owned(a.numbers, np.int64), 'selected': _owned(a.selected, bool)}
        if a.scalar_values is not None:
            arrays['scalar'] = _owned(a.scalar_values, np.float64)
    return _snapshot(config, g, arrays, 'computed by committed CPU triangular APIs')


def prepare_display_result(config, data):
    """Reuse a displayed compact XY accumulation or valid fixed-row section."""
    g = validate_configuration(config)
    if data.get('geometry') != 'Triangular' or data.get('integer_interval') != g.integer_interval:
        raise ValueError('display result/configuration mismatch')
    s = config['selection']
    if s['kind'] == 'xy_layer':
        # One compact layer, not padded display arrays, supplies classifications.
        return prepare_result(config)
    if s['kind'] == 'xy_accumulation':
        m = data.get('scientific_metrics')
        identity = (g.identity, g.layer_capacity, config['arithmetic']['mode'],
                    config['arithmetic']['parameter'], 'Linear', 0, s['layer_stop'])
        if m is None or m['identity'] != identity:
            raise ValueError('stale compact accumulation')
        require_memory(MemoryEstimate('export displayed compact hits', persistent=8*g.layer_capacity))
        arrays = {'hits': _owned(m['hits'], np.int64)}
    else:
        row = s['logical_row']
        shape = (g.z, g.widths[row])
        if data.get('logical_row') != row or data['numbers'].shape != shape or not np.all(data['valid_mask']):
            raise ValueError('stale or padded XZ section')
        require_memory(MemoryEstimate('export displayed XZ snapshot', persistent=17*g.z*g.widths[row]))
        arrays = {'numbers': _owned(data['numbers'], np.int64), 'selected': _owned(data['selected'], bool)}
        if 'mode_values' in data:
            arrays['scalar'] = _owned(data['mode_values'], np.float64)
    return _snapshot(config, g, arrays, 'reused successful CPU triangular display result')


def metrics_document(result):
    c, g, a = result.config, result.geometry, result.arrays
    kind = c['selection']['kind']
    if kind == 'xz_section':
        total = int(np.count_nonzero(a['selected']))
        values = dict(total_selected=total, density=total/result.expected_observations)
    else:
        s = c['selection']
        hits = a['hits'] if kind == 'xy_accumulation' else a['selected'].astype(np.int64)
        m = triangular_metrics(g, hits, layer_count=s['layer_stop'] if kind == 'xy_accumulation' else 1,
                               layer_start=0 if kind == 'xy_accumulation' else s['layer'],
                               mode=c['arithmetic']['mode'], parameter=c['arithmetic']['parameter'])
        names = ('total_selected','active_positions','inactive_positions','alive_density','global_density',
                 'global_entropy','coprime_count','noncoprime_count','coprime_alive_count','noncoprime_alive_count',
                 'coprime_alive_ratio','noncoprime_alive_ratio','row_counts','row_densities','step','phi_ratio','omega','tau')
        values = {k: list(m[k]) if isinstance(m[k],tuple) else m[k] for k in names}
        values['hit_histogram'] = [dict(hits=int(k),positions=int(v)) for k,v in sorted(m['hit_histogram'].items())]
    records = {k:dict(status='calculated',value=v) for k,v in values.items()}
    for name in ('gradient','local_entropy','edges','fft','random_baseline','beauty','structural'):
        records[name] = dict(status='deferred',reason='Outside authorized triangular capability')
    for name in ('autocovariance','residuals'):
        records[name] = dict(status='undefined',reason='No triangular mathematical contract')
    records['placement_distance'] = dict(status='not_applicable',reason='Only Linear placement supported')
    if kind == 'xz_section':
        records['global_entropy'] = dict(status='unsupported',reason='Global hit metrics are approved for XY only')
    document = dict(schema='pga.triangular.metrics-export/1.0',definitions='pga.compact-metrics/14GB-1',dataset_kind=kind,metrics=records)
    validate(document, schema('metrics'))
    return document


def iter_rows(result):
    c, g, a = result.config, result.geometry, result.arrays
    kind, s = c['selection']['kind'], c['selection']
    if hashlib.sha256(canonical_bytes(c)).hexdigest() != result.snapshot_sha256:
        raise ValueError('result configuration was changed')
    if kind == 'xz_section':
        cells = ((k,s['logical_row'],col) for k in range(g.z) for col in range(g.widths[s['logical_row']]))
    else:
        k = s.get('layer',0)
        cells = ((k,r,col) for r,w in enumerate(g.widths) for col in range(w))
    for k,r,col in cells:
        i = g.logical_to_index(0,r,col)
        u2 = g.horizontal_u2(r,col)
        if kind == 'xy_accumulation':
            hits = int(a['hits'][i])
            yield [i,r,col,u2//2,u2,g.integer_at(0,r,col),g.layer_capacity,hits,hits/s['layer_stop']]
        else:
            index = (k,col) if kind == 'xz_section' else i
            selected = int(a['selected'][index])
            scalar = float(a['scalar'][index]) if 'scalar' in a else None
            yield [i,r,col,u2//2,u2,k,g.logical_to_index(k,r,col),int(a['numbers'][index]),selected,scalar,selected,float(selected)]


class ExportCancelled(Exception):
    pass


class ExportBundle:
    """Cancellable bounded writer; advance steps from a Qt timer or headlessly."""
    def __init__(self, destination, result, *, application_version, visual=None):
        if not isinstance(result, PreparedResult):
            raise TypeError('a prepared compact result is required')
        validate_configuration(result.config)
        if hashlib.sha256(canonical_bytes(result.config)).hexdigest() != result.snapshot_sha256:
            raise ValueError('stale result configuration')
        if not isinstance(application_version,str) or not application_version:
            raise ValueError('actual application version required')
        require_memory(MemoryEstimate('triangular export bounded writer and metrics',
                                     temporary=192*result.geometry.layer_capacity + 128*result.geometry.y + 17*result.expected_observations + 2*1024*1024))
        self.destination = Path(destination)
        self.result = result
        self.metrics = metrics_document(result)
        self.visual = visual
        if visual is not None:
            png, descriptor = visual
            validate(descriptor, schema('visual'))
            if descriptor['configuration_id'] != result.identity or descriptor['numeric_source'] != 'data.csv':
                raise ValueError('visual configuration mismatch')
            if not bytes(png).startswith(b'\x89PNG\r\n\x1a\n'):
                raise ValueError('visual artifact is not PNG')
        self.cancelled = False
        self.written = 0
        self.status = 'not_started'
        self._handle = None
        self._observed = {}
        self._planned = ['configuration.json','data.csv','metrics.json'] + (['preview.png','preview.visual.json'] if visual else [])
        observed = collect_source_identity(ROOT,SOURCE_FILES)
        if not observed['files'] or observed['missing_files']:
            raise ValueError('incomplete triangular source identity')
        g = result.geometry
        p = get_config()
        self.manifest = dict(
            schema='pga.triangular.provenance/1.0',schema_status='approved',
            software=dict(application_version=application_version,prototype=False),
            source=dict(commit=observed['git']['commit'],dirty=observed['git']['dirty'],files=[dict(path=f['path'],sha256=f['sha256']) for f in observed['files']],loaded_code_identity='not_verified'),
            configuration_id=result.identity,
            domain=dict(revision='odd_half_width_nearest_half_up/2',coordinate_convention='u2_centered/1',widths=list(g.widths),offsets=list(g.row_offsets),N=g.layer_capacity,T=g.total_capacity,volume_integer_interval=list(g.integer_interval),expected_observations=result.expected_observations),
            execution=dict(backend_requested='CPU',backend_effective='CPU',backend_evidence=result.origin,strategy=result.config['processing']['strategy'],block_layers=result.config['processing']['block_layers'],resource_policy=dict(memory_budget_mb=p.memory_budget_mb,memory_available_fraction=p.memory_available_fraction,max_volume=p.max_volume)),
            definitions='pga.compact-metrics/14GB-1',status='running',timestamps=dict(started=utc_now(),completed=None),
            artifacts=[],observations_written=0,limitations=['File hashes observe source files,not loaded code identity','Atomic manifest replacement is not a multi-file transaction or a crash-freedom guarantee'],
            environment=dict(python=platform.python_version(),numpy=np.__version__,qt=None,platform=platform.system()),
        )

    def cancel(self):
        self.cancelled = True

    def _check(self):
        if self.cancelled:
            raise ExportCancelled()

    def _publish(self, status):
        self.manifest.update(status=status,observations_written=self.written)
        if status != 'running':
            self.manifest['timestamps']['completed'] = utc_now()
        validate(self.manifest,schema('provenance'))
        write_manifest_atomic(self.destination/MANIFEST_NAME,self.manifest)
        if read_json(self.destination/MANIFEST_NAME) != self.manifest:
            raise ValueError('published manifest readback mismatch')
        self.status = status

    def _file_steps(self, name, chunks):
        temporary = self.destination/(name+'.part')
        digest = hashlib.sha256()
        size = 0
        self._handle = temporary.open('xb',buffering=65536)
        try:
            for chunk in chunks:
                self._check()
                if isinstance(chunk,str):
                    chunk = chunk.encode('utf-8')
                self._handle.write(chunk)
                digest.update(chunk)
                size += len(chunk)
                if size // 65536 != (size-len(chunk)) // 65536:
                    yield self.written
            self._handle.flush()
            os.fsync(self._handle.fileno())
        finally:
            self._handle.close()
            self._handle = None
            # Observe actual bytes even after a short/failed write.
            self._observed[name+'.part'] = dict(path=name+'.part',size=temporary.stat().st_size,sha256=sha256_file(temporary),status='partial',required=False)
        self._check()
        os.replace(temporary,self.destination/name)
        self._observed.pop(name+'.part')
        self._observed[name] = dict(path=name,size=(self.destination/name).stat().st_size,sha256=digest.hexdigest(),status='complete',required=True)
        self.manifest['artifacts'] = list(self._observed.values())
        self._publish('running')
        yield self.written

    def _json_chunks(self, value):
        yield from json.JSONEncoder(ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':')).iterencode(value)
        yield '\n'

    def _csv_chunks(self):
        fields = schema('csv_tables')['tables'][self.result.config['selection']['kind']]
        buffer = io.StringIO(newline='')
        writer = csv.writer(buffer,delimiter=';',lineterminator='\n')
        def line(values):
            buffer.seek(0);buffer.truncate(0);writer.writerow(values)
            return buffer.getvalue()
        yield line([f['name'] for f in fields])
        for values in iter_rows(self.result):
            self._check()
            row = []
            for value,field in zip(values,fields):
                if value is None:
                    if not field['nullable']:
                        raise ValueError('missing required CSV value')
                    row.append('')
                elif field['type']=='float64':
                    if not math.isfinite(value):
                        raise ValueError('nonfinite CSV value')
                    row.append(format(value,'.17g'))
                else:
                    row.append(str(value))
            yield line(row)
            self.written += 1

    def _finish_incomplete(self, status):
        records = list(self._observed.values())
        existing = {r['path'] for r in records}
        for name in self._planned:
            if name not in existing:
                records.append(dict(path=name,size=None,sha256=None,status='missing',required=True))
        self.manifest['artifacts'] = records
        self._publish(status)

    def steps(self):
        # Exclusive mkdir rejects existing folders/symlinks before changing any file.
        self.destination.mkdir(exist_ok=False)
        try:
            self._publish('running')
            self._check()
            yield 0
            yield from self._file_steps('configuration.json',self._json_chunks(self.result.config))
            yield from self._file_steps('data.csv',self._csv_chunks())
            yield from self._file_steps('metrics.json',self._json_chunks(self.metrics))
            if self.visual:
                png,descriptor = self.visual
                yield from self._file_steps('preview.png',(bytes(png)[i:i+65536] for i in range(0,len(png),65536)))
                yield from self._file_steps('preview.visual.json',self._json_chunks(descriptor))
            self._check()
            if self.written != self.result.expected_observations:
                raise ValueError('unexpected observation count')
            # Rehash bounded chunks from actual closed files before success.
            for record in self.manifest['artifacts']:
                path = self.destination/record['path']
                digest = hashlib.sha256()
                with path.open('rb') as handle:
                    for block in iter(lambda:handle.read(65536),b''):
                        self._check();digest.update(block);yield self.written
                if path.stat().st_size!=record['size'] or digest.hexdigest()!=record['sha256']:
                    record.update(status='invalid',size=path.stat().st_size,sha256=digest.hexdigest())
                    raise ValueError('artifact identity mismatch')
            # Validate closed contents before publishing success, including metrics.
            self._check()
            verify_contents(self.destination, self.manifest)
            self._check()
            self._publish('completed')
        except ExportCancelled:
            self._finish_incomplete('cancelled')
        except Exception as exc:
            self.manifest['limitations'].append('Export failed: '+type(exc).__name__)
            try:
                self._finish_incomplete('failed')
            except Exception:
                pass  # Unwritable/full storage must never turn failure into success.
            raise


def export_bundle(destination, result, *, application_version, visual=None):
    job = ExportBundle(destination,result,application_version=application_version,visual=visual)
    for _ in job.steps():
        pass
    return verify_bundle(destination)


def verify_bundle(destination, *, require_completed=True):
    root = Path(destination)
    if root.is_symlink() or (root/MANIFEST_NAME).is_symlink():
        raise ValueError('symlink bundle/manifest refused')
    m = read_json(root/MANIFEST_NAME)
    validate(m,schema('provenance'))
    if require_completed and m['status']!='completed':
        raise ValueError('export is not completed')
    paths = [a['path'] for a in m['artifacts']]
    if len(paths)!=len(set(paths)):
        raise ValueError('duplicate artifact paths')
    for a in m['artifacts']:
        name = a['path']
        if name in ('.','..',MANIFEST_NAME) or Path(name).name!=name:
            raise ValueError('unsafe/self-referential artifact')
        p = root/name
        if p.is_symlink():
            raise ValueError('artifact symlink refused')
        if a['status'] in ('complete','partial'):
            if not p.is_file() or p.stat().st_size!=a['size'] or sha256_file(p)!=a['sha256']:
                raise ValueError('artifact checksum or size mismatch')
        elif p.is_file() and a['sha256'] is not None:
            if p.stat().st_size!=a['size'] or sha256_file(p)!=a['sha256']:
                raise ValueError('invalid artifact observed identity mismatch')
    if m['status']!='completed':
        return m
    if not REQUIRED <= set(paths):
        raise ValueError('missing mandatory artifact records')
    if any(not a['required'] or a['status']!='complete' for a in m['artifacts'] if a['path'] in REQUIRED):
        raise ValueError('mandatory artifact classification mismatch')
    if any(a['required'] and a['status']!='complete' for a in m['artifacts']):
        raise ValueError('mandatory artifact not complete')
    if m['observations_written']!=m['domain']['expected_observations']:
        raise ValueError('incomplete observation count')
    verify_contents(root, m)
    return m


def verify_contents(root, m):
    """Check configuration, ordered observations and metric content on disk."""
    root = Path(root)
    c = load_configuration(root/'configuration.json')
    g = validate_configuration(c)
    d = m['domain']
    expected = g.z*g.widths[c['selection']['logical_row']] if c['selection']['kind']=='xz_section' else g.layer_capacity
    if (d['widths']!=list(g.widths) or d['offsets']!=list(g.row_offsets) or d['N']!=g.layer_capacity
            or d['T']!=g.total_capacity or d['volume_integer_interval']!=list(g.integer_interval)
            or d['expected_observations']!=expected or m['configuration_id']!=configuration_id(c)):
        raise ValueError('domain/configuration mismatch')
    md = read_json(root/'metrics.json');validate(md,schema('metrics'))
    if md['dataset_kind']!=c['selection']['kind']:
        raise ValueError('metric dataset kind mismatch')
    validate_csv(root/'data.csv',c,expected)
    # Reconstruct only the exported compact counts, never a T-cell volume.
    require_memory(MemoryEstimate('verify exported compact metrics', temporary=192*g.layer_capacity+64*g.y+17*expected))
    with (root/'data.csv').open(encoding='utf-8',newline='') as handle:
        counts = np.fromiter((int(row['hits']) for row in csv.DictReader(handle,delimiter=';')),
                             dtype=np.int64, count=expected)
    kind = c['selection']['kind']
    arrays = {'hits':counts} if kind=='xy_accumulation' else {'selected':counts.astype(bool)}
    reconstructed = _snapshot(c,g,arrays,'verification of exported compact counts')
    if md != metrics_document(reconstructed):
        raise ValueError('metrics disagree with exported observations or authorized states')
    if (m['execution']['strategy']!=c['processing']['strategy']
            or m['execution']['block_layers']!=c['processing']['block_layers']):
        raise ValueError('execution/configuration mismatch')
    paths = [a['path'] for a in m['artifacts'] if a['status']=='complete']
    if ('preview.png' in paths)!=('preview.visual.json' in paths):
        raise ValueError('incomplete visual association')
    if 'preview.visual.json' in paths:
        v=read_json(root/'preview.visual.json');validate(v,schema('visual'))
        if v['configuration_id']!=m['configuration_id'] or v['numeric_source']!='data.csv':
            raise ValueError('visual identity mismatch')
        with (root/'preview.png').open('rb') as handle:
            header = handle.read(24)
        if (len(header)!=24 or not header.startswith(b'\x89PNG\r\n\x1a\n')
                or header[12:16]!=b'IHDR'
                or int.from_bytes(header[16:20],'big')!=v['viewport']['pixel_width']
                or int.from_bytes(header[20:24],'big')!=v['viewport']['pixel_height']):
            raise ValueError('PNG viewport dimensions mismatch')
        validate_png(root/'preview.png')


def validate_png(path):
    """Bounded PNG framing/CRC check; Qt remains the image encoder."""
    with Path(path).open('rb') as handle:
        if handle.read(8)!=b'\x89PNG\r\n\x1a\n':
            raise ValueError('PNG signature')
        seen_image = False
        first = True
        while True:
            head = handle.read(8)
            if len(head)!=8:
                raise ValueError('truncated PNG')
            length = int.from_bytes(head[:4],'big');kind = head[4:]
            if first and (kind!=b'IHDR' or length!=13):
                raise ValueError('PNG header')
            first = False
            crc = zlib.crc32(kind)
            remaining = length
            while remaining:
                chunk = handle.read(min(65536,remaining))
                if not chunk:
                    raise ValueError('truncated PNG chunk')
                remaining-=len(chunk);crc=zlib.crc32(chunk,crc)
            observed = handle.read(4)
            if len(observed)!=4 or int.from_bytes(observed,'big')!=crc:
                raise ValueError('PNG CRC')
            seen_image |= kind==b'IDAT'
            if kind==b'IEND':
                if length or not seen_image or handle.read(1):
                    raise ValueError('invalid PNG ending')
                break


def validate_csv(path, config, expected=None):
    """Structural/domain validation without recomputing T arithmetic selections."""
    g = validate_configuration(config)
    s = config['selection'];kind=s['kind'];fields=schema('csv_tables')['tables'][kind]
    count=0
    with Path(path).open(encoding='utf-8',newline='') as handle:
        reader=csv.DictReader(handle,delimiter=';')
        if reader.fieldnames != [f['name'] for f in fields]:
            raise ValueError('CSV header mismatch')
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError('CSV missing/extra values')
            values={}
            for f in fields:
                v=row[f['name']]
                if v=='' and f['nullable']:
                    values[f['name']]=None;continue
                if f['type']=='float64':
                    v=float(v)
                    if not math.isfinite(v):raise ValueError('nonfinite CSV')
                else:
                    parsed=int(v)
                    if str(parsed)!=v:raise ValueError('noncanonical CSV integer')
                    v=parsed
                values[f['name']]=v
            r,col=values['row'],values['local_column']
            i=g.logical_to_index(0,r,col)
            if values['compact_index']!=i or values['u2']!=g.horizontal_u2(r,col) or values['x']*2!=values['u2']:
                raise ValueError('CSV coordinate mismatch')
            if kind=='xy_accumulation':
                if i!=count or values['base_integer']!=g.integer_at(0,r,col) or values['step']!=g.layer_capacity:
                    raise ValueError('CSV progression/order mismatch')
                L=s['layer_stop']
            else:
                k=values['layer']
                if values['global_index']!=g.logical_to_index(k,r,col) or values['integer']!=g.integer_at(k,r,col):
                    raise ValueError('CSV integer mismatch')
                if kind=='xy_layer':
                    if k!=s['layer'] or i!=count:raise ValueError('CSV layer/order mismatch')
                elif r!=s['logical_row'] or k!=count//g.widths[r] or col!=count%g.widths[r]:
                    raise ValueError('CSV section/order mismatch')
                if values['selected'] not in(0,1) or values['hits']!=values['selected']:
                    raise ValueError('CSV Boolean count mismatch')
                L=1
            if not 0<=values['hits']<=L or values['frequency']!=values['hits']/L:
                raise ValueError('CSV count/frequency mismatch')
            scalar_mode=config['arithmetic']['mode'] in ('Residues modulo N','GCD with N','Divisor count τ(n)','Möbius μ(n)')
            if kind!='xy_accumulation' and (values['scalar_value'] is None)==scalar_mode:
                raise ValueError('CSV scalar applicability mismatch')
            count+=1
    if expected is None:
        expected=g.z*g.widths[s['logical_row']] if kind=='xz_section' else g.layer_capacity
    if count!=expected:raise ValueError('CSV observation count mismatch')
    return count

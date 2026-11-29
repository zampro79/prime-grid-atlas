"""Approved triangular export schemas; targeted stdlib validation, not full JSON Schema."""
import json
import math
from pathlib import Path
import re

SCHEMA_ROOT = Path(__file__).with_name('schemas') / 'triangular_export'


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate JSON key: {key}')
        result[key] = value
    return result


def read_json(path):
    def nonfinite(value):
        raise ValueError(f'nonfinite JSON constant: {value}')
    def finite_float(value):
        parsed = float(value)
        if not math.isfinite(parsed):
            raise ValueError('nonfinite JSON number')
        return parsed
    with Path(path).open(encoding='utf-8') as handle:
        return json.load(handle, object_pairs_hook=_unique_object, parse_constant=nonfinite,
                         parse_float=finite_float)


def schema(name):
    if name not in ('configuration', 'metrics', 'provenance', 'visual', 'csv_tables'):
        raise ValueError('unknown triangular schema')
    return read_json(SCHEMA_ROOT / (name + '.schema.json'))


def validate(value, spec, path='$'):
    """Check the exact keyword subset used by the bundled approved schemas.

    Supported: oneOf/not, type, const/enum, bounds/multipleOf, pattern,
    item bounds/items, properties/required/additionalProperties.
    Cross-field and filesystem invariants are checked by triangular_export.
    """
    if 'oneOf' in spec:
        passed = 0
        for option in spec['oneOf']:
            try:
                validate(value, option, path)
                passed += 1
            except ValueError:
                pass
        if passed != 1:
            raise ValueError(f'{path}: oneOf')
    if 'not' in spec:
        try:
            validate(value, spec['not'], path)
        except ValueError:
            pass
        else:
            raise ValueError(f'{path}: not')
    kind = spec.get('type')
    kinds = kind if isinstance(kind, list) else [kind] if kind else []
    def matches(name):
        return {
            'object': isinstance(value, dict), 'array': isinstance(value, list),
            'integer': type(value) is int,
            'number': type(value) is int or (type(value) is float and math.isfinite(value)),
            'string': isinstance(value, str), 'boolean': type(value) is bool,
            'null': value is None,
        }.get(name, False)
    if kinds and not any(matches(name) for name in kinds):
        raise ValueError(f'{path}: type')
    def equal(a, b):
        return a == b and isinstance(a, bool) == isinstance(b, bool)
    if 'const' in spec and not equal(value, spec['const']):
        raise ValueError(f'{path}: const')
    if 'enum' in spec and not any(equal(value, item) for item in spec['enum']):
        raise ValueError(f'{path}: enum')
    if type(value) in (int, float):
        if 'minimum' in spec and value < spec['minimum']:
            raise ValueError(f'{path}: minimum')
        if 'maximum' in spec and value > spec['maximum']:
            raise ValueError(f'{path}: maximum')
        if 'exclusiveMinimum' in spec and value <= spec['exclusiveMinimum']:
            raise ValueError(f'{path}: exclusiveMinimum')
        if 'multipleOf' in spec and value % spec['multipleOf']:
            raise ValueError(f'{path}: multipleOf')
    if isinstance(value, str) and 'pattern' in spec and re.search(spec['pattern'], value) is None:
        raise ValueError(f'{path}: pattern')
    if isinstance(value, list):
        if len(value) < spec.get('minItems', 0) or len(value) > spec.get('maxItems', len(value)):
            raise ValueError(f'{path}: length')
        for index, item in enumerate(value):
            validate(item, spec.get('items', {}), f'{path}[{index}]')
    if isinstance(value, dict):
        if any(key not in value for key in spec.get('required', [])):
            raise ValueError(f'{path}: required')
        properties = spec.get('properties', {})
        extra = spec.get('additionalProperties', True)
        for key, item in value.items():
            if key in properties:
                validate(item, properties[key], path + '.' + key)
            elif extra is False:
                raise ValueError(f'{path}: unknown {key}')
            elif isinstance(extra, dict):
                validate(item, extra, path + '.' + key)

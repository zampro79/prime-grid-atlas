#!/usr/bin/python3
"""Local vector PDF renderer: Pango/Cairo text and Rsvg figures, no network."""
from pathlib import Path
import re,html,os,cairo,gi
gi.require_version('Pango','1.0'); gi.require_version('PangoCairo','1.0');gi.require_version('Rsvg','2.0')
from gi.repository import Pango,PangoCairo,Rsvg
root=Path(__file__).resolve().parents[1]; W,H=595,842; M=52; CW=W-2*M
for lang in ('it','en'):
 lines=(root/f'MODULAR_OCTETS.{lang}.md').read_text().splitlines(); surface=cairo.PDFSurface(str(root/f'MODULAR_OCTETS.{lang}.pdf'),W,H); ctx=cairo.Context(surface); y=M; page=1
 def newpage():
  global y,page
  ctx.set_source_rgb(.4,.4,.4);ctx.move_to(W-75,H-32);PangoCairo.show_layout(ctx,lay(str(page),8));surface.show_page();page+=1;y=M
 def clean(s):
  s=re.sub(r'\*\*(.*?)\*\*',r'\1',s);s=re.sub(r'\*(.*?)\*',r'\1',s);return s
 def lay(text,size=10,bold=False,serif=False):
  layout=PangoCairo.create_layout(ctx);layout.set_width(int(CW*Pango.SCALE));layout.set_wrap(Pango.WrapMode.WORD_CHAR); font=Pango.FontDescription(('DejaVu Serif' if serif else 'DejaVu Sans')+(' Bold' if bold else '')+f' {size}');layout.set_font_description(font);layout.set_text(text,-1);layout.set_spacing(int(2*Pango.SCALE));return layout
 def block(text,size=10,bold=False,serif=False,gap=8):
  global y
  l=lay(text,size,bold,serif);_,h=l.get_pixel_size()
  if y+h+gap>H-M:newpage()
  ctx.set_source_rgb(.10,.15,.21);ctx.move_to(M,y);PangoCairo.show_layout(ctx,l);y+=h+gap
 i=0
 while i<len(lines):
  s=lines[i]
  if not s.strip():i+=1;continue
  if s.startswith('#'):
   m=re.match(r'^(#+) (.*)',s);heading=m.group(2);size=17 if len(m.group(1))==1 else 12.5;_,hh=lay(heading,size,True).get_pixel_size();j=i+1
   while j<len(lines) and not lines[j].strip():j+=1
   following=lines[j] if j<len(lines) else ''; reserve=100 if following.startswith('![') else lay(clean(following),9.5).get_pixel_size()[1]
   if y+hh+reserve+30>H-M:newpage()
   block(heading,size,True,gap=10);i+=1;continue
  if s.startswith('!['):
   m=re.match(r'!\[(.*?)\]\((.*?)\)',s); figure_root=Path(os.environ.get('PGA_OUTLINED_FIGURES', str(root/'figures'))); rel=Path(m.group(2)).relative_to('figures'); handle=Rsvg.Handle.new_from_file(str(figure_root/rel));dim=handle.get_dimensions(); scale=min(CW/dim.width,250/dim.height); h=dim.height*scale
   if y+h+80>H-M:newpage()
   ctx.save();ctx.translate(M+(CW-dim.width*scale)/2,y);ctx.scale(scale,scale);handle.render_cairo(ctx);ctx.restore();y+=h+8;i+=1;continue
  if s.startswith('<div class="equation"'):
   m=re.match(r'<div class="equation" data-number="(\d+)">(.*)</div>',s); body=re.sub(r'<span>.*?</span>','',m.group(2)).replace('<br>','\n');body=html.unescape(body).strip();body=re.sub(r'_\{([^}]+)\}',r'₍\1₎',body);body=re.sub(r'\^\{([^}]+)\}',r'⁽\1⁾',body);body=body.replace('r_b','rᵦ');block(body+'    ('+m.group(1)+')',10.5,serif=True,gap=12);i+=1;continue
  if s.startswith('|'):
   rows=[]
   while i<len(lines) and lines[i].startswith('|'):
    if not re.match(r'^\|[ :|\-]+\|$',lines[i]): rows.append([x.strip() for x in lines[i].strip('|').split('|')])
    i+=1
   # Fixed column widths for the four-column benchmark table.
   widths=[.43,.17,.20,.20]; rowh=34
   if y+rowh*len(rows)+8>H-M:newpage()
   for ri,row in enumerate(rows):
    x=M
    for col,val in enumerate(row):
     layout=lay(val,8.4,ri==0);layout.set_width(int(CW*widths[col]*Pango.SCALE));ctx.move_to(x,y);PangoCairo.show_layout(ctx,layout);x+=CW*widths[col]
    y+=rowh
   y+=6;continue
  if s.startswith('- '):block('• '+clean(s[2:]),9.2,gap=2);i+=1;continue
  if re.match(r'^\[\d+\] ',s):block(clean(s),9,gap=4);i+=1;continue
  block(clean(s),9.5,gap=8);i+=1
 ctx.set_source_rgb(.4,.4,.4);ctx.move_to(W-75,H-32);PangoCairo.show_layout(ctx,lay(str(page),8));surface.finish();print(lang,page,'pages')

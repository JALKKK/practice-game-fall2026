from pathlib import Path
import re,html
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,LongTable,TableStyle,KeepTogether,CondPageBreak
from reportlab.lib.pagesizes import A4
from pypdf import PdfReader
root=Path(__file__).resolve().parents[2]
source=root/'docs/screenplay/compiled/condensed-v7.md'
out=root/'docs/pdf/screenplay-chapters-01-05-v7.pdf'
text=source.read_text()
pdfmetrics.registerFont(TTFont('CN','/System/Library/Fonts/STHeiti Light.ttc'))
pdfmetrics.registerFont(TTFont('CNBold','/System/Library/Fonts/STHeiti Medium.ttc'))
pdfmetrics.registerFontFamily('CN',normal='CN',bold='CNBold',italic='CN',boldItalic='CNBold')
font=pdfmetrics.getFont('CN');missing=sorted({c for c in text if ord(c)>32 and ord(c) not in font.face.charToGlyph})
print('Missing glyphs',missing)
W,H=A4; margin=44; width=W-2*margin
base=dict(fontName='CN',fontSize=10.2,leading=16,wordWrap='CJK',spaceAfter=6,textColor=colors.HexColor('#202832'),allowWidows=0,allowOrphans=0)
styles={'body':ParagraphStyle('body',**base)}
for name,size,lead,before,after in [('h1',21,29,0,16),('h2',17,24,0,14),('h3',13,20,13,8),('h4',11,17,10,6),('h5',10.5,17,8,5)]:
 styles[name]=ParagraphStyle(name,parent=styles['body'],fontName='CNBold',fontSize=size,leading=lead,spaceBefore=before,spaceAfter=after,keepWithNext=True)
styles['quote']=ParagraphStyle('quote',parent=styles['body'],fontSize=9.5,leading=15,leftIndent=12,textColor=colors.HexColor('#53616E'))
styles['bullet']=ParagraphStyle('bullet',parent=styles['body'],leftIndent=12,firstLineIndent=-9)
styles['table']=ParagraphStyle('table',parent=styles['body'],fontSize=8.4,leading=12.3,spaceAfter=0,allowWidows=1,allowOrphans=1)
styles['thead']=ParagraphStyle('thead',parent=styles['table'],fontName='CNBold')
styles['code']=ParagraphStyle('code',parent=styles['quote'],fontSize=8.7,leading=13)
plain=[]
def inline(s):
 s=html.escape(s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m: '<link href="'+m[2]+'" color="#345A73">'+m[1]+'</link>' if m[2].startswith('#') else m[1],s)
 s=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',s)
 s=re.sub(r'`([^`]+)`',r'\1',s)
 return s

def para(s,style='body'):
 plain.append(re.sub(r'<[^>]*>','',html.unescape(inline(s))))
 return Paragraph(inline(s),styles[style])
class Doc(SimpleDocTemplate):
 def afterFlowable(self,flow):
  if isinstance(flow,Paragraph) and flow.style.name in ['h2','h3']:
   title=flow.getPlainText();self._seq+=1
   anchor=getattr(flow,'anchor',None) or f'node{self._seq}'
   self.canv.bookmarkPage(anchor)
   self.canv.addOutlineEntry(title,anchor,0 if flow.style.name=='h2' else 1,False)

def footer(canvas,doc):
 canvas.saveState();canvas.setFont('CN',8);canvas.setFillColor(colors.HexColor('#78838D'))
 canvas.drawString(margin,H-26,'大实践 · 视觉小说剧本 V7')
 canvas.drawRightString(W-margin,25,str(doc.page))
 canvas.restoreState()
lines=text.splitlines();story=[];i=0;anchor=None
while i<len(lines):
 line=lines[i].strip()
 if not line:i+=1;continue
 if line.startswith('<a '):
  anchor=re.search(r'id="([^"]+)"',line)[1];i+=1;continue
 if line=='---':story.append(Spacer(1,7));i+=1;continue
 if line.startswith('```'):
  i+=1
  while i<len(lines) and not lines[i].startswith('```'):
   if lines[i].strip():story.append(para(lines[i].replace(' ','\u00a0'),'code'))
   i+=1
  i+=1;continue
 if line.startswith('|'):
  rows=[]
  while i<len(lines) and lines[i].strip().startswith('|'):
   cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
   if not all(re.fullmatch(r':?-+:?',c) for c in cells):rows.append(cells)
   i+=1
  n=len(rows[0]);assert all(len(r)==n for r in rows)
  if n==7:ratios=[.055,.29,.065,.065,.065,.065,.395]
  elif n==5:ratios=[.20,.21,.20,.23,.16]
  elif n==4:ratios=[.15,.31,.27,.27]
  elif n==3:ratios=[.19,.27,.54]
  else:ratios=[.34,.66] if n==2 else [1/n]*n
  col=[width*r/sum(ratios) for r in ratios]
  data=[[para(c,'thead' if j==0 else 'table') for c in row] for j,row in enumerate(rows)]
  table=LongTable(data,colWidths=col,repeatRows=1,hAlign='LEFT',spaceBefore=5,spaceAfter=10)
  table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E8EDF0')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F7F9FA')]),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#CBD2D7')),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
  story.append(table);continue
 m=re.match(r'^(#{1,5}) (.*)',line)
 if m:
  level=len(m[1]);content=m[2]
  if level==2:story.append(PageBreak())
  elif level>=3:story.append(CondPageBreak(120 if level==3 else 95))
  p=para(content,'h'+str(level))
  if anchor:p.anchor=anchor;anchor=None
  story.append(p);i+=1;continue
 if line.startswith('>'):
  content=line[1:].strip()
  if content:story.append(para(content,'quote'))
  i+=1;continue
 if line.startswith('- '):story.append(para('– '+line[2:],'bullet'));i+=1;continue
 if re.match(r'^\d+\. ',line):story.append(para(line,'bullet'));i+=1;continue
 # Join adjacent plain lines (metadata lines intentionally remain separate).
 gathered=[line];i+=1
 while i<len(lines) and lines[i].strip() and not re.match(r'^(#|\||>|-|<a|```|\*\*|【)',lines[i].strip()):
  gathered.append(lines[i].strip());i+=1
 story.append(para(' '.join(gathered)))
packed=[];j=0
while j<len(story):
 f=story[j]
 if isinstance(f,Paragraph) and f.style.name=='h4' and f.getPlainText().startswith('题卡'):
  group=[f];j+=1
  while j<len(story):
   g=story[j]
   if isinstance(g,Paragraph) and g.style.name.startswith('h'):break
   group.append(g);j+=1
  packed.append(KeepTogether(group))
 else:packed.append(f);j+=1
story=packed
doc=Doc(str(out),pagesize=A4,rightMargin=margin,leftMargin=margin,topMargin=47,bottomMargin=43,title='大实践｜视觉小说剧本（第1—5章）V7',author='',pageCompression=1)
doc._seq=0
doc.build(story,onFirstPage=footer,onLaterPages=footer)
r=PdfReader(out);extracted='\n'.join(p.extract_text() or '' for p in r.pages)
Path(root/'archive/pdf-generation/working/extracted.txt').write_text(extracted)
normalize=lambda s:re.sub(r'\s+','',s)
flat=normalize(extracted)
missingblocks=[x for x in plain if normalize(x) not in flat]
print('Pages',len(r.pages),'Unmatched blocks',len(missingblocks))
print(missingblocks[:5])
print(out)

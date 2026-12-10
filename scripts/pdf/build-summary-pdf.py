from pathlib import Path
import re, math, html
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfgen import canvas
from pypdf import PdfReader, PdfWriter

ROOT=Path(__file__).resolve().parents[2]
TMP=ROOT/'archive/pdf-generation/working'; OUT=ROOT/'docs/pdf'; MD=ROOT/'docs/design/chapter-summary-and-flowcharts.md'
TMP.mkdir(parents=True,exist_ok=True); OUT.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('CJK','/System/Library/Fonts/STHeiti Light.ttc',subfontIndex=0))
INK='#243447'; BLUE='#245B75'; GREEN='#237467'; GOLD='#946A1A'
chapters=[
 dict(title='第1章：抵达图森', subtitle='先建立项目背景，再在拟建空地发现供水问题。',
 main=[('S00-01｜飞机上','阅读总部邮件，明确身份与选址任务'),('S00-02｜汽车内','与当地司机交谈，认识城市'),('S00-03｜县经济发展部门','必经：介绍项目、保密协议、推荐土地'),('S00-03｜自由提问','可选一个或多个话题，也可结束提问'),('S00-04｜拟建场地','与项目联络员交谈，进入勘探'),('I00-01｜拟建空地 · 3D交互','完成调查后，返回项目联络员身边'),('章节出口','确认供水未落实，安排水务部门会面')],
 branch=3, branches=[('D00-A 商业条件','土地价格、税收优惠\n投资、就业与经济发展'),('D00-B 基础设施','水、电、交通、网络\n基础设施与建设条件'),('D00-C 地方社会','政府关系、审批程序\n社区态度与公众知情权')],
 loc='县经济发展部门 · 闭门会议', returnto='返回提问菜单；结束后前往拟建场地',
 interact=5, iloc='I00-01｜拟建空地，第一人称3D场景', steps=['自由移动，调查顺序由玩家决定','道路与交通 / 土地与地形','附近输电设施 / 规划供水接入点','完成勘探 → 返回联络员 → 确认供水问题'], note='4类调查点暂定；可选谈话不改变主线出口。'),
 dict(title='第2章：水从哪里来', subtitle='先认识水系统，再在地图上形成初步接入方案。',
 main=[('S01-01｜水务部门','提交项目资料，明确用水需求'),('S01-02｜水资源规划办公室','工程师介绍图森供水系统'),('S01-02｜自由调查话题','可重复选择水资源话题'),('S01-02｜必经对话','明确候选水源与限制，取得设施地图'),('S01-03 / I01-01｜供水地图','调查供水设施，规划接入方式'),('S01-04｜水务部门会议','确认技术可行性、成本责任，仍待审批'),('S01-05｜酒店','汇报初步进展；次日秘密合作曝光')],
 branch=2, branches=[('D01-A 地表水','科罗拉多河、CAP水渠\n与市政供水的关系'),('D01-B 地下水','地下含水层、历史超采\n抽取与人工回灌'),('D01-C 再生水','污水处理、再生水管网\n既有用途与河流生态')],
 loc='水资源规划办公室 · 工程师对话',returnto='返回话题菜单；结束后确认限制并领取地图',
 interact=4,iloc='I01-01｜城市供水地图界面（S01-03）',steps=['自由调查：CAP / 地下水与回灌 / 再生水 / 市政接入','确认拟建场地与现有供水系统的关系','规划管线与接入：短期市政供水，长期专用再生水管网','退出地图 → 向水务部门负责人汇报'], note='地图布局与规划规则待定；初步认可不等于承诺供水。'),
 dict(title='第3章：重新设计', subtitle='社区分支用于了解不同立场，随后统一进入供水受阻。',
 main=[('S02-01｜酒店','新闻曝光秘密合作，阅读公众评论'),('S02-02｜县经济发展部门','公司与县政府紧急讨论应对'),('S02-03｜社区说明会','抵达现场，了解抗议情况'),('S02-03｜自由选择交谈对象','可与多个群体交谈，完成后结束调查'),('S02-04｜坏消息','市政府停止推进原有供水安排'),('S02-05｜公司工程团队讨论','寻找替代方案，保留冷却系统重设方向'),('章节出口 · 待定','具体改造、完成条件与下一章衔接未锁定')],
 branch=3,branches=[('D02-A 当地居民','水费与居民节水要求\n资源分配是否公平'),('D02-B 环保人士','再生水的既有用途\n河流生态与保护'),('D02-C 地方记者','秘密合作与保密协议\n公众知情权'),('D02-D 项目支持者','投资与就业机会\n地方经济发展')],
 loc='社区说明会 · 自由交谈',returnto='返回人物选择；结束调查后进入原供水受阻',
 interact=5,iloc='重新设计环节｜尚无已确定的小游戏',steps=['已确定：与公司工程师讨论继续推进的可能性','保留方向：重新设计冷却系统','未确定：技术方案、交互形式、完成条件','未确定：该环节的具体场地与通往下一章的衔接'],note='社区对话是已确定的参与形式；冷却改造不能标为已完成。',pending=True),
 dict(title='第4章：日落之后',subtitle='在电力系统调查后，发现太阳能发电与负荷的时间错位。',
 main=[('S03-01｜来自总部的指令','公司决定继续推进图森项目'),('S03-02｜电力公司','现有容量不足，电网扩建周期过长'),('S03-03｜电力调度中心','调查当地能源体系，自由选择话题'),('S03-04｜太阳能发电场','联系并会见可再生能源工程师'),('S03-05｜日落之后','发现太阳能发电与用电需求时间错位'),('I03-01｜能源交互 · 待定','位于发现时间错位之后、形成方案之前'),('S03-06｜新的供电方案 · 待定','暂定形成替代方案，进入公众协商')],
 branch=2,branches=[('A 传统能源','天然气、煤炭\n稳定供电'),('B 电力网络','变电站\n输电容量'),('C 太阳能','当地自然条件\n太阳能发电潜力'),('D 城市用电','夏季高温\n城市高峰负荷')],
 loc='电力调度中心 · 能源体系调查',returnto='结束调查后联系太阳能工程师并参观发电场',
 interact=5,iloc='I03-01｜流程位置明确，界面与地点待定',steps=['触发前提：玩家已发现发电与用电的时间错位','知识范围：电网容量、太阳能、储能、用电高峰','待设计：具体操作、方案组成与完成条件','完成后的暂定出口：S03-06 新的供电方案'],note='电网不足是原稿设置的虚构冲突；替代方案建设周期仍需解释。',pending=True),
 dict(title='第5章：公共利益',subtitle='查看提示不计分；听证会中的决策更新四项积分并决定结局。',
 main=[('S04-01｜总部最后任务','完成项目公开审议'),('S04-05 / I04-01｜公众听证会','居民、记者、政府官员等提出问题'),('作答前｜可选查看相关资料','提示可反复打开，不扣分、不推荐答案'),('作出决策｜每题2至3个选项','选项回应公共责任与利益分配问题'),('更新积分｜呈现决策影响','社区 / 环境 / 政府 / 企业'),('检查是否结束听证会','未结束：返回下一题；结束：进入结算'),('S04-06｜积分结算与结局判定','按最终积分组合确定终章分支')],
 branch=2,branches=[('前序章节知识','水资源与生态\n电力系统与负荷'),('项目调查资料','基础设施与接入条件\n相关成本和责任信息')],loc='公众听证会界面 · 当前问题的资料提示',returnto='关闭资料返回当前问题；不限次数且不计分',
 interact=3,iloc='I04-01｜公众听证会现场的决策界面',steps=['示例问题：新增变电站、输电线路费用由谁承担？','A 公司承担项目直接产生的新增电网建设成本','B 与电力公司协商成本分配，并向公众公开','C 纳入城市整体基础设施建设计划'],note='题目、积分变化与阈值待定；界面示例的初始50分尚未锁定。',loop=True),
 dict(title='第6章：沙漠中的机器',subtitle='结局在听证会结束时已判定；终章通过共同场景展现差异。',
 main=[('前置状态｜听证会已结束','最终积分已经确定对应结局'),('S05-01｜酒店房间','数日后收到总部邮件，内容随结果变化'),('S05-02｜拟建数据中心空地','重访开篇场地，与项目联络员告别'),('可选交互｜复用开篇3D场景','自由移动与观察，不新增调查任务'),('S05-03｜飞机上','离开图森，画面与开篇呼应'),('展示结局｜项目状态与决策影响','按已确定的分支显示结局文案'),('游戏结束','制作人员名单')],
 branch=None,branches=[], loc='',returnto='',
 interact=3,iloc='可选3D探索｜序章考察过的同一片空地',steps=['进入时机：S05-02 故地重访期间','与项目联络员的对话随项目结果变化','可自由走动与观察，无新增调查任务或决策','结束重访 → S05-03 离开图森'],note='主要复用开篇资产；预计2至4分钟，正式结局台词待定。',endings=True)
]

# Sync the editable Markdown with explicit chapter-level branches and locations.
s=MD.read_text().split('\n## 六、章节详细流程图')[0]
extra=['\n## 六、章节详细流程图（含可选分支与交互位置）\n','以下详图展开可选话题、交互所在场景和回归主线的位置。待定内容保持待定，不推定尚未设计的操作。\n']
for ci,d in enumerate(chapters,1):
 extra += [f'### {d["title"]}\n',f'交互位置：{d["iloc"]}。\n','```mermaid','flowchart TD']
 for i,(a,b) in enumerate(d['main']):
  extra.append(f'    M{i}["{a}<br/>{b}"]')
  if i: extra.append(f'    M{i-1} --> M{i}')
 if d['branch'] is not None:
  bi=d['branch']
  for j,(a,b) in enumerate(d['branches']):
   extra.append(f'    M{bi} -. 可选 .-> B{j}["{a}<br/>{b.replace(chr(10), "<br/>")}"]')
   extra.append(f'    B{j} -. 返回菜单或当前问题 .-> M{bi}')
 ii=d['interact']
 for j,line in enumerate(d['steps']):
  extra.append(f'    M{ii} -. 交互说明 .-> I{j}["{line}"]')
 if d.get('loop'): extra.append('    M5 -- 未结束：下一题 --> M1')
 if d.get('endings'):
  for j,v in enumerate(['A 沙漠中的机器：附条件批准','B 等待中的土地：暂缓审批','C 另一种未来：政府否决','D 下一个目的地：企业退出']):
   extra.append(f'    M5 --> E{j}["{v}"] --> M6')
 extra += ['```\n',f'说明：{d["note"]}\n']
MD.write_text(s+'\n'.join(extra))

styles={
 'body':ParagraphStyle('body',fontName='CJK',fontSize=10,leading=16,textColor=colors.HexColor(INK),wordWrap='CJK',spaceAfter=7),
 'h1':ParagraphStyle('h1',fontName='CJK',fontSize=23,leading=31,textColor=colors.HexColor(BLUE),spaceAfter=16),
 'h2':ParagraphStyle('h2',fontName='CJK',fontSize=16,leading=23,textColor=colors.HexColor(BLUE),spaceAfter=13,keepWithNext=True),
 'h3':ParagraphStyle('h3',fontName='CJK',fontSize=13,leading=20,textColor=colors.HexColor(BLUE),spaceAfter=10,keepWithNext=True),
 'cell':ParagraphStyle('cell',fontName='CJK',fontSize=8.5,leading=13,wordWrap='CJK',textColor=colors.HexColor(INK)),
 'quote':ParagraphStyle('quote',fontName='CJK',fontSize=8.5,leading=13,wordWrap='CJK',textColor=colors.HexColor('#62717D'),spaceAfter=7)
}
def fmt(t):
 t=html.escape(t)
 t=re.sub(r'\*\*(.*?)\*\*',r'<font color="'+BLUE+r'">\1</font>',t)
 return t.replace('`','')
def para(t,style='body'): return Paragraph(fmt(t),styles[style])
def footer(c,doc):
 w,h=A4;c.setStrokeColor(colors.HexColor('#D7E0E6'));c.line(42,38,w-42,38)
 c.setFont('CJK',8);c.setFillColor(colors.HexColor('#6A7885'));c.drawString(42,25,'大实践  /  六章总结与整体流程图');c.drawRightString(w-42,25,str(doc.page))
body=s.split('## 五、最终整体流程图')[0]
lines=body.splitlines(); story=[];i=0
while i<len(lines):
 l=lines[i].strip();i+=1
 if not l:continue
 if l.startswith('|'):
  rows=[l]
  while i<len(lines) and lines[i].strip().startswith('|'): rows.append(lines[i].strip());i+=1
  data=[[para(c.strip(),'cell') for c in r.strip('|').split('|')] for r in rows if not re.match(r'^\|[\s:|\-]+\|$',r)]
  n=len(data[0]); avail=A4[0]-84
  widths=([65,83,125,110,avail-383] if n==5 else ([75,120,avail-195] if n==3 else [110,avail-110]))
  t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
  t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E5EEF3')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F6F8FA')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#AFC3CF'))]))
  story.extend([t,Spacer(1,12)]);continue
 if l.startswith('# '):story.append(para(l[2:],'h1'));continue
 if l.startswith('## '):
  if not l.startswith('## 一、'):story.append(PageBreak())
  story.append(para(l[3:],'h2'));continue
 if l.startswith('### '):
  if l.startswith('### 第') and not l.startswith('### 第1章'):story.append(PageBreak())
  story.append(para(l[4:],'h3'));continue
 if l.startswith('>'):story.append(para(l[1:].strip(),'quote'));continue
 if l.startswith('- '):l='• '+l[2:]
 story.append(para(l))
SimpleDocTemplate(str(TMP/'body.pdf'),pagesize=A4,rightMargin=42,leftMargin=42,topMargin=43,bottomMargin=54,title='大实践：六章总结与整体流程图',author='').build(story,onFirstPage=footer,onLaterPages=footer)

W,H=landscape(A4);c=canvas.Canvas(str(TMP/'charts.pdf'),pagesize=(W,H))
def text(x,y,t,size=10,color=INK):
 c.setFont('CJK',size);c.setFillColor(colors.HexColor(color));c.drawString(x,H-y,t)
def box(x,y,w,h,title,detail='',fill='#F0F5F8',stroke='#A7BDC9',size=10):
 c.setFillColor(colors.HexColor(fill));c.setStrokeColor(colors.HexColor(stroke));c.roundRect(x,H-y-h,w,h,6,fill=1,stroke=1)
 text(x+10,y+17,title,size,BLUE)
 for k,line in enumerate(detail.split('\n')):
  if line:text(x+10,y+32+k*13,line,9)
def arrow(points,color='#7A929F',dash=False):
 c.setStrokeColor(colors.HexColor(color));c.setFillColor(colors.HexColor(color));c.setLineWidth(.85)
 c.setDash(3,2) if dash else c.setDash()
 p=c.beginPath();p.moveTo(points[0][0],H-points[0][1])
 for x,y in points[1:]:p.lineTo(x,H-y)
 c.drawPath(p);c.setDash()
 x,y=points[-1];x0,y0=points[-2];a=math.atan2(y-y0,x-x0)
 p=c.beginPath();p.moveTo(x,H-y)
 for da in [-.48,.48]:
  xx=x-6*math.cos(a+da);yy=y-6*math.sin(a+da);p.lineTo(xx,H-yy)
 p.close();c.drawPath(p,fill=1,stroke=0)
def head(title,sub,page):
 text(35,36,title,20,BLUE);text(35,59,sub,10)
 c.setStrokeColor(colors.HexColor('#D7E0E6'));c.line(35, H-73,W-35,H-73)
 text(35,H-18,'大实践  /  流程图附录 · 实线为主线，虚线为可选分支或操作展开',8,'#6A7885');text(W-110,H-18,page,8,'#6A7885')
head('整体流程图：从一片空地到公共决策','阅读顺序：上排从左向右，下排从右向左；后续六张详图展开全部可选分支与交互位置。','总览')
xs=[35,302,569];ys=[96,322];ww=237;hh=191
cards=[(0,0,0),(1,1,0),(2,2,0),(3,2,1),(4,1,1),(5,0,1)]
briefs=[['飞机抵达 → 城市 → 闭门会议','可选：商业 / 基建 / 地方社会','交互：拟建空地3D勘探','出口：供水尚未落实'],['水务部门 → 水系统调查','可选：地表水 / 地下水 / 再生水','交互：供水地图调查与接入规划','出口：初步可行，尚待正式审批'],['曝光 → 紧急会议 → 社区说明会','可选：居民 / 环保 / 记者 / 支持者','原供水受阻 → 工程团队讨论','待定：冷却重设及章节衔接'],['继续推进 → 电网受限 → 能源调查','可选：传统能源 / 电网 / 太阳能 / 负荷','太阳能考察 → 日夜供需错位','待定：能源交互与新供电方案'],['听证提问 → 可选查阅资料 → 决策','交互：每题选择，更新四项积分','未结束则下一题；结束后结算','出口：最终积分组合确定结局'],['总部邮件 → 空地重访 → 离开图森','可选交互：复用3D场景自由探索','附条件批准 / 暂缓审批','政府否决 / 企业退出 → 游戏结束']]
for idx,col,row in cards:
 x=xs[col];y=ys[row];box(x,y,ww,hh,chapters[idx]['title'],fill='#F3F7F9',size=12)
 for j,t in enumerate(briefs[idx]):text(x+11,y+54+j*29,t,9)
arrow([(272,190),(302,190)]);arrow([(539,190),(569,190)]);arrow([(687,287),(687,322)]);arrow([(569,417),(539,417)]);arrow([(302,417),(272,417)])
text(35,548,'阶段性技术认可不等于正式批准；待定节点未补造具体技术方案或游戏规则。',9,GOLD)
c.showPage()
for ci,d in enumerate(chapters,1):
 head(d['title']+'｜详细流程',d['subtitle'],f'详图 {ci} / 6')
 lx=40;lw=317;top=91;step=63;bh=49
 for j,(a,b) in enumerate(d['main']):
  y=top+j*step
  pending='待定' in a
  fill='#FFF4DC' if pending else ('#E9F5EF' if j==d['interact'] else '#F0F5F8')
  box(lx,y,lw,bh,a,b,fill=fill,size=10.5)
  if j<6:arrow([(lx+lw/2,y+bh),(lx+lw/2,y+step)])
 rx=415;rw=385
 if d['branch'] is not None:
  box(rx,91,rw,232,'可选分支｜'+d['loc'],fill='#FAF6ED',stroke='#CBB98E',size=10)
  n=len(d['branches']);bw=177
  for j,(a,b) in enumerate(d['branches']):
   bx=rx+10+(j%2)*188;by=126+(j//2)*77
   box(bx,by,bw,66,a,b,fill='#FFFFFF',stroke='#D8CAAC',size=10)
  text(rx+10,310,d['returnto'],8.5,GOLD)
  by=top+d['branch']*step+24
  arrow([(lx+lw,by),(389,by),(389,110),(rx,110)],GOLD,True)
  text(365,by-5,'可选',8,GOLD)
 else:
  box(rx,91,rw,232,'四种结局｜听证会结束时已判定',fill='#FAF6ED',stroke='#CBB98E',size=11)
  endings=[('A 沙漠中的机器','附条件批准，接受资源、成本与监督要求'),('B 等待中的土地','暂缓审批，保留意向并继续修改方案'),('C 另一种未来','政府否决，终止原开发计划'),('D 下一个目的地','企业退出，主角收到新的选址任务')]
  for j,(a,b) in enumerate(endings):
   text(rx+12,135+j*45,a,10,BLUE);text(rx+12,151+j*45,b,9)
  arrow([(lx+lw,top+5*step+24),(398,top+5*step+24),(398,207),(rx,207)],GOLD,True)
 iy=344
 box(rx,iy,rw,174,d['iloc'],fill='#FFF4DC' if d.get('pending') else '#E9F5EF',stroke='#9CBDB0',size=10)
 for j,t in enumerate(d['steps']):
  # Keep long CJK lines within the callout width.
  p=Paragraph(fmt(f'{j+1}. {t}'),ParagraphStyle('call'+str(j),fontName='CJK',fontSize=9,leading=13,wordWrap='CJK',textColor=colors.HexColor(INK)))
  pw,ph=p.wrap(rw-24,40);p.drawOn(c,rx+12,H-(iy+43+j*30)-ph+10)
 by=top+d['interact']*step+24
 arrow([(lx+lw,by),(rx,by if iy+25<by<iy+160 else iy+25)],GREEN,True)
 if d.get('loop'):
  arrow([(lx,top+5*step+24),(24,top+5*step+24),(24,top+step+24),(lx,top+step+24)],BLUE)
  text(39,top+5*step+bh+10,'结束 → 结算；未结束沿左侧回到下一题',8,BLUE)
 text(40,546,d['note'],9,GOLD)
 c.showPage()
c.save()
writer=PdfWriter()
for file in ['body.pdf','charts.pdf']:writer.append(str(TMP/file))
writer.add_metadata({'/Title':'大实践：六章总结与详细流程图','/Author':''})
output=OUT/'chapter-summary-and-flowcharts.pdf'
with output.open('wb') as f:writer.write(f)
r=PdfReader(str(output))
print(f'PDF: {output}\nPages: {len(r.pages)}')
for i,p in enumerate(r.pages):print(i+1,len(p.extract_text()),p.mediabox.width,p.mediabox.height)

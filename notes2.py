section='组内讨论'
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
d=Document()
s=d.sections[0]
s.page_width=Inches(8.5);s.page_height=Inches(11)
s.left_margin=s.right_margin=s.top_margin=s.bottom_margin=Inches(1)
s.header_distance=s.footer_distance=Inches(.46)
def xml(tag,**attrs):
 a=OxmlElement('w:'+tag)
 for k,v in attrs.items():a.set(qn('w:'+k),str(v))
 return a
for name,size in [('Normal',12),('Title',18),('Heading 1',17),('Heading 2',13)]:
 st=d.styles[name]; st.font.name='Times New Roman';st.font.size=Pt(size);st.font.bold=name!='Normal';st.font.color.rgb=RGBColor.from_string('161A1D')
 r=st.element.get_or_add_rPr().rFonts
 for k in list(r.attrib):
  if 'theme' in k.lower(): del r.attrib[k]
 r.set(qn('w:eastAsia'),'微软雅黑' if name!='Normal' else '宋体')
 fmt=st.paragraph_format;fmt.space_before=Pt(8 if name=='Heading 2' else 0);fmt.space_after=Pt(6);fmt.line_spacing=1.1
 for b in st.element.xpath('./w:pPr/w:pBdr/w:bottom'):b.set(qn('w:val'),'nil')
def small(p,t,size=10,color='475E6B'):
 r=p.add_run(t);r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(color)
 return r
hd=s.header.paragraphs[0];hd.style='Normal';small(hd,'TIE-1     /     碳氮保留与生物量组成                                   '+section+'     导师审阅稿')
ft=s.footer.paragraphs[0];ft.alignment=1;ft._p.append(xml('fldSimple',instr='PAGE'))
def h(t):d.add_heading(t,2)
def top(t):
 v=d.add_heading(t,1);v.paragraph_format.page_break_before=True
def note(t):small(d.add_paragraph(),t,10.5)
def p(t):
 a=d.add_paragraph()
 for i,v in enumerate(t.split('~')):
  if v:a.add_run(v).italic=bool(i%2)
 return a
def link(a,t,url):
 l=OxmlElement('w:hyperlink');l.set(qn('r:id'),a.part.relate_to(url,RT.HYPERLINK,is_external=True))
 r=xml('r');pr=xml('rPr');pr.append(xml('color',val='115D75'));pr.append(xml('u',val='single'));r.append(pr);v=xml('t');v.text=t;r.append(v);l.append(r);a._p.append(l)
def table(widths,rows,nums=[],size=10.5):
 tab=d.add_table(rows=0,cols=len(widths));tab.autofit=False
 for col,w in zip(tab.columns,widths):col.width=Inches(w)
 pr=tab._tbl.tblPr;b=xml('tblBorders')
 for edge in ['top','left','bottom','right','insideH','insideV']:b.append(xml(edge,val='single',sz=4,color='D9D9D9'))
 pr.append(b)
 mar=xml('tblCellMar')
 for k in ['top','bottom','left','right']:mar.append(xml(k,w=68 if k in ['top','bottom'] else 90,type='dxa'))
 pr.append(mar)
 for i,row in enumerate(rows):
  tr=tab.add_row();rpr=tr._tr.get_or_add_trPr();rpr.append(xml('cantSplit'))
  if i==0:rpr.append(xml('tblHeader'))
  for j,(c,txt,w) in enumerate(zip(tr.cells,row,widths)):
   c.width=Inches(w);c._tc.get_or_add_tcPr().append(xml('shd',fill='244A60' if not i else ('F1F6F8' if not i%2 else 'FFFFFF')))
   a=c.paragraphs[0];a.paragraph_format.space_after=Pt(0);a.paragraph_format.line_spacing=1.06;a.alignment=2 if j in nums else 0
   r=small(a,txt,size,'FFFFFF' if not i else '17232D');r.bold=(not i)
   if not i:a.paragraph_format.keep_with_next=True


d.add_heading('TIE-1 论文讨论提要',1)
h('建议先看图 2、图 S5 和表 S2')
p('把电势从 −0.3 V 调到 −0.5 V 后，96 h 回收干重少了 13.5%，铵来源氮却少了 42.1%。即使按同瓶保留的无机碳来源碳归一化，每 100 mol 来源碳对应的来源氮仍由 21.67 降至 16.34 mol。建议把这一差异作为文章主线。')
p('每组 3 个独立反应器。来源 N/C 的几何均值比为 0.753，参数法 95% CI 为 0.668–0.849。双侧精确置换 P = 0.10，已是该设计可达到的最小值。建议报告差异幅度，保留探索性表述。图 2d 的星号只对应总 C/N，复核见表 S5。')
h('请导师判断的两个问题')
p('1．电荷收支如何影响结论？建议保留讨论 3.4。双标能追踪元素来源，无法识别全部还原当量的来源。电流测量不确定性、接种物带入的有机质及内源物质周转均可能有贡献。本文不计算电极供电子比例。')
p('2．模型能支持多强的结论？建议保留图 4 作为敏感性分析。GS 上限由 glnA 表达设定，模型结果不能独立验证酶活。单独放宽 ATP 合成上限无额外效应，现有证据不足以将氮保留下降归因于 ATP 供应不足。')
h('投稿前的核对项')
table([1.28,5.22],[['位置','核对内容及处理建议'],
['图 1b、S3','核查 5Eh_Qio-abio 的 M 列电势标记和扣减方向，尤其是 −0.5 V 与 −0.4 V 的空白归属。图 S3 保留无菌通道的原始符号，勿重复扣背景。'],
['图 1c','大纲 OCP 柱高与 cell 表第 5 行 CK 记录不一致。核查批次、单位与稀释倍数。本稿沿用大纲原图。'],
['图 3、S4、S6','按表 S3 核查图 3a–c 的误差线定义和 ATP 蛋白归一化依据。膜极化采用大纲值。补核 qPCR 内参、引物、扩增效率、独立重复数及误差线定义。'],
['图 4、图 5','补齐模型版本、约束和计算脚本。图 5 请核对 PioA/PioC 旁的 FoxE/FoxY 标注，避免被读成同义名。PMF 示意须区分电压与 pH 单位，固氮和储碳仅作背景。'],
['方法','核查接种物处理、样品回收范围、背景丰度来源、氢气检出限，以及 −0.1 V 对应的 Fe(II) 体系条件和参比换算。']],size=10.5)
note('正文图 1–5 保留 Word 原图。以上事项供组内讨论，无须为本次讨论重新积分电流。')
d.save('TalkingPoints.docx')

section='核对表'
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

def pic(n,w=6.48):
 a=d.add_paragraph();a.paragraph_format.keep_with_next=True;a.alignment=1
 a.add_run().add_picture('Figures/'+n+'.png',width=Inches(w))
def cap(t):
 a=d.add_paragraph();a.paragraph_format.space_after=Pt(9);a.paragraph_format.line_spacing=1.09
 small(a,t,10.5,'304D60')
def ch(t):
 a=d.add_heading(t,1);a.paragraph_format.space_before=Pt(9)
def ref(i,auth,title,details,doi):
 a=d.add_paragraph();a.paragraph_format.left_indent=Pt(24);a.paragraph_format.first_line_indent=Pt(-24);a.paragraph_format.keep_together=True
 small(a,'['+str(i)+']  '+auth+' ',11,'151D22')
 link(a,title,doi if doi.startswith('https') else 'https://doi.org/'+doi)
 small(a,'. '+details,11,'151D22')
def first(t):d.add_heading(t,0)
def enddoc(n):
 d.core_properties.title=n;d.core_properties.author='TIE-1';d.save(n+'.docx')
first('TIE-1 论文定稿前核对表')
p('建议讨论的主结论是，−0.5 V 与 −0.3 V 相比，单位来源碳对应的铵来源氮更少。回收量下降只能解释部分变化，生物量含氮比例和铵对总氮的贡献均发生变化。该结论限定于本次培养条件和 96 h 终点。')
h('建议导师优先审阅图 2、表 S2 和讨论 4.4')
p('12 个独立反应器的来源量均可从《实验数据表》C,N 工作表第 55–66 行复算。最关键的组间比较为每组 3 瓶。参数检验与精确置换的结论依赖不同假设，正文同时报告，未将事后选择的比较写成预设验证。')
table([1.13,2.75,2.62],[
['核对内容','本稿处理','投稿前需要确认'],
['电流通道','仅用 5Eh_abio 原表 F、B、D 列绘制无菌记录。未使用带 fake 标记的版本。现稿不报告定量净电流、库仑效率。','5Eh_Qio-abio 的 M 列标 −0.4 V，但序列与原表 −0.5 V 一致。表内扣减方向有切换。锁定通道、符号、时钟和漂移规则，再决定净曲线。'],
['细胞计数','图 1a 用 cell 第 5 行三组恒电势数据，与大纲一致。CK 约 1.56×10⁸/mL，与大纲图示不一致，未作图。','确认 OCP 计数及稀释倍数。cell 第 44 行另有 4 倍版本。未采用 Sheet1 中的另一组细胞数。'],
['端元及方法','混合实测 35、25 atom%。按表内背景 1.063、0.6246 atom% 复算，干重来自 15 mL 样品。','核实背景取值来源、气液交换、接种与洗菌记录、干燥及附着细胞回收范围，补仪器型号和 H₂ 检出限。'],
['生理与表达','辅酶用两张 (2) 表的末组比值，ATP 用第 44 行。膜极化沿用大纲，图 S4 为原始汇报图。','确认 ATP 第 43 行蛋白折半依据、流式门控、引物与内参、效率和误差线。未恢复原始记录前，不作酶活推断。'],
['模型与其他 SI','仅列大纲已有模型情景。光谱用菌绿素表。未将旧批铵消耗、单细胞蛋白和死亡比例并入主批分析。','模型若保留，需提供版本、边界、通量范围及脚本。若无法复核，移除表 S4 及正文对应段落。']])
note('此页供课题组讨论，单独保存。电子缺口已在正文与 SI 披露。无需为了本稿重新反复积分，也没有将 EPS 或仪器误差写成已证实原因。')
enddoc('ReviewNotes')


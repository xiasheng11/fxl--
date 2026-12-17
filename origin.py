from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
import re
p=Path('C:/Users/admin/xwechat_files/wxid_k4k703vt6y2f22_0b87/msg/file/2026-12')
files=[next(p.glob(k)) for k in ['TIE1* (2).docx','260701*.pptx','261115*.pptx']]
from docx import Document
from docx.shared import Pt, Inches,RGBColor
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from copy import deepcopy
from docx.text.paragraph import Paragraph
import hashlib
d=Document(files[0]);o=list(d.paragraphs)
m=Document('Manuscript.docx');src=m.paragraphs
body=d._element.body
for par in o:body.remove(par._p)
def put(a):
 body.insert(len(body)-1,a._p)
 return a
def new(t='',style='Normal',br=False,sz=None,ls=None):
 a=d.add_paragraph(style=style)
 if br:a.paragraph_format.page_break_before=True
 for seg in re.split(r'(Rhodopseudomonas palustris|R\. palustris|glnA|gltB|cbbM|cbbL|pioA|prkB)',t):
  if not seg:continue
  r=a.add_run(seg)
  if re.fullmatch(r'Rhodopseudomonas palustris|R\. palustris|glnA|gltB|cbbM|cbbL|pioA|prkB',seg):r.italic=True
  if sz:r.font.size=Pt(sz)
 if ls:a.paragraph_format.line_spacing=Pt(ls)
 return a
def h(t,br=False):
 a=new(t,'Heading 1',br)
 a.paragraph_format.first_line_indent=Pt(0)
 return a
def h2(t,br=False):
 a=new(t,'Heading 2',br)
 for r in a.runs:
  r.font.name='Times New Roman';r.font.color.rgb=RGBColor(0,0,0);r.font.size=Pt(13);r._r.rPr.rFonts.set(qn('w:eastAsia'),'宋体')
 a.paragraph_format.first_line_indent=Pt(0);a.paragraph_format.space_before=Pt(0 if br else 6);a.paragraph_format.space_after=Pt(4)
 return a
def fig(j,title,cap):
 a=new('图'+str(j)+'．'+title+'\n'+cap,sz=10.5,ls=15)
 a.runs[0].bold=True if len(a.runs)>1 and len(a.runs[0].text)<50 else False
 a.paragraph_format.keep_with_next=True;a.paragraph_format.keep_together=True
 a.paragraph_format.first_line_indent=Pt(0)
 p=put(o[[0,19,24,30,36,43][j]])
 p.paragraph_format.keep_with_next=False
def fromms(i,**kw):return new(src[i].text,**kw)
def results(t):return new(t,ls=19)
for i in (0,1):
 a=h(src[i].text)
 a.paragraph_format.line_spacing=Pt(21);a.paragraph_format.space_after=Pt(6)
 if i==0:
  for r in a.runs:r.font.size=Pt(15)
h('摘要')
fromms(3,ls=19)
a=fromms(4,sz=10.5,ls=15);a.paragraph_format.first_line_indent=Pt(0)
h('ABSTRACT')
a=fromms(6,sz=11.5,ls=15.5);a.paragraph_format.first_line_indent=Pt(0)
a=new('Keywords   Rhodopseudomonas palustris, electrode potential, dual-isotope tracing, ammonium assimilation, biomass stoichiometry',sz=10.5,ls=14);a.paragraph_format.first_line_indent=Pt(0)
h('1　INTRODUCTION',True)
for i in [8,9,10,11]:fromms(i)
new('本研究参照溶解态 Fe(II) 体系及不同钛含量磁铁矿的电位，设置 −0.1、−0.3 和 −0.5 V（相对于 Ag/AgCl）三个恒电势处理及开路对照。在同一反应器中用 ¹³C 和 ¹⁵N 同时示踪无机碳和铵，检验两种来源元素在 96 h 回收生物量中的保留量是否等比例变化。若差异仅由回收量决定，则每摩尔来源碳对应的铵来源氮应保持稳定。我们进一步结合 48 h 生理指标与 RT-qPCR 结果，利用代谢模型比较 GS 反应容量及 ATP 合成上限对预测摄取通量的影响。')
h('2　RESULTS',True)
h2('2.1　生物量形成对电极电势呈非单调响应')
fig(1,'不同电极电势下 TIE-1 的电化学响应与生物量形成。','（a）光照缺氧条件下的三电极体系。（b）五个设定电势下的电流密度随时间变化，按图内图例识别。（c）96 h 细胞密度，虚线标示初始水平。（d）回收干重浓度。生物量比较包括开路对照（OCP）与三个恒电势处理。')
results('在 −0.1 至 −0.5 V 的电势范围内，电流响应随电势负移而增强（图 1b）。在三个用于生物学比较的恒电势中，−0.5 V 下的电流信号最强，−0.3 V 下的终点细胞密度和回收干重却最高（图 1c、d）。无菌背景也随时间变化（图 S3），因此电流仅用于描述体系的电化学响应。')
results('培养 96 h 后，OCP、−0.1、−0.3 和 −0.5 V 组的回收干重依次为 108.89 ± 23.41、137.78 ± 3.85、213.33 ± 13.33 和 184.44 ± 3.85 mg/L。与 −0.3 V 相比，−0.5 V 组的干重低 13.5%，细胞密度低 15.3%。')
h2('2.2　来源碳、氮保留量及生物量碳氮组成的变化',True)
fig(2,'不同电极电势下来源碳、氮的保留与生物量元素组成。','（a、b）96 h 无机碳来源碳和铵来源氮的保留量。（c）按终点干重归一化的来源元素含量。（d）生物量总 C/N 摩尔比。均值 ± SD，n = 3。*** 表示总 C/N 的组间比较经 Bonferroni 校正后 P < 0.001。来源 N/C 另见图 S5。')
results('−0.3 V 下的来源碳和来源氮保留量分别为 105.29 ± 8.66 mg C/L 和 26.58 ± 1.34 mg N/L。−0.5 V 下分别为 80.76 ± 2.64 mg C/L 和 15.39 ± 0.81 mg N/L，较前者低 23.3% 和 42.1%（图 2a、b）。按干重归一化后，两者仍分别低 11.2% 和 33.1%（图 2c）。')
results('−0.1、−0.3 和 −0.5 V 组的总 C/N 摩尔比分别为 6.17 ± 0.14、4.77 ± 0.16 和 5.92 ± 0.22（图 2d）。按同瓶双标结果计算，−0.3 与 −0.5 V 组每保留 100 mol 来源碳，分别对应 21.67 ± 0.75 和 16.34 ± 0.94 mol 来源氮。两组来源 N/C 的几何均值比为 0.753（−0.5 V 相对 −0.3 V，95% CI 0.668–0.849）。该比较为探索性分析（表 S2、图 S5）。')
h2('2.3　辅酶还原比与 ATP 含量对电势变化呈不同响应',True)
fig(3,'48 h 辅酶氧化还原状态、ATP 含量及膜极化指标。','（a、b）NADH/NAD⁺ 与 NADPH/NADP⁺。（c）按蛋白量归一化的 ATP 含量。（d）DiOC₂(3) 红绿荧光比，以 OCP 均值为 1。该比值未标定为绝对膜电势。各组样本均值和样本标准差见表 S3。')
results(src[46].text)
results('−0.3 和 −0.5 V 组的 ATP 含量分别为 28.11 和 18.49 nmol/mg protein，后者低 34.2%（图 3c）。相对红绿荧光比分别为 0.897 ± 0.133 和 0.536 ± 0.067（图 3d）。OCP 组的平均荧光比最高，ATP 含量却只有 12.04 nmol/mg protein，低于这两个恒电势处理。')
results('−0.3 V 组的 glnA 相对转录水平高于 −0.5 V 组，gltB 均值则呈相反排序（图 S4）。−0.5 V 组在 770 nm 附近的菌绿素吸收信号较强（图 S2）。其他胞外电子摄取及固碳相关基因的表达见图 S6。')
h2('2.4　模型中铵摄取对 GS 容量上限的响应',True)
fig(4,'GS 反应容量互换与 ATP 合成上限放宽的模拟结果。','（a）模型输入和生物量最大化目标。（b）无机碳与铵的代表性摄取通量，范围线为模型计算范围。（c）各情景相对于相应基准的变化。（d）实验观察与模型输出之间的关系。图中交换通量单位为 mmol/(g DW·h)。')
results('根据 glnA 相对表达量为不同电势背景设置 GS 反应上限。在基准约束下，−0.3 和 −0.5 V 背景的铵摄取通量分别为 1.097 × 10⁻³ 和 0.815 × 10⁻³ mmol/(g DW·h)，后者低 25.7%。无机碳摄取的代表值分别为 2.3098 × 10⁻² 和 3.2397 × 10⁻² mmol/(g DW·h)，两个可行范围重叠，代表值的排序与终点来源碳保留量相反。')
results('在 −0.3 V 背景采用 −0.5 V 的 GS 上限时，铵摄取降低 25.76%。反向互换后，−0.5 V 背景的铵摄取提高 34.70%。两种情景中无机碳摄取代表值的变化幅度均小于 0.4%（图 4c）。')
results('单独将 ATP 合成上限加倍，两个背景的碳、氮摄取代表值均未变化。联合放宽 ATP 合成上限与互换 GS 上限所得结果与单独互换 GS 上限一致（表 S4）。在给定约束下，铵摄取预测对 GS 上限更敏感。')
h('3　DISCUSSION',True)
fig(5,'TIE-1 光合电子传递与碳氮代谢的概念框架。','图示结合已报道的电子传递和代谢途径 [3–9]。本研究测定了辅酶比值、ATP 含量、膜极化指标、转录水平和来源元素保留量。箭头表示可能的代谢联系，不表示已测得的通量。完整质子动力势、储碳和 N₂ 固定均未在本实验中定量。')
h2('3.1　生物量差异只能解释部分氮保留变化')
for i in [53,54,55]:results(src[i].text)
h2('3.2　辅酶还原比升高为何未伴随更多碳氮积累',True)
for i in [57,58,59]:new(src[i].text,ls=20)
h2('3.3　铵同化容量能解释哪些现象')
for i in [61,62]:new(src[i].text.replace('（表 S4）','（图 4、表 S4）'),ls=20)
new('图 5 中的固氮和储碳分支提供了不同培养条件下分配还原当量的背景。本研究的 ¹⁵N 标记对象为铵，不能以此推断 N₂ 固定。类似地，即使生物量总 C/N 升高，仍可能主要由氮含量降低造成，尚不能据此判定碳流转向了聚羟基丁酸酯。',ls=20)
h2('3.4　无机碳的来源与还原电子的来源',True)
for i in [64,65]:new(src[i].text.replace('本体系中，扣除无菌背景后的电极电荷不足以按单一电极供电子的假设解释全部来源碳保留。','按现有电流记录估算，即使假定净电荷全部用于还原无机碳，仍不足以解释全部来源碳保留。'))
new('这种区分对于理解自然环境中的光养过程同样重要。矿物表面的实际电位还受到 Fe(II) 浓度和 pH 的影响 [2]，恒电势体系仅控制其中一个条件。因此，−0.3 V 代表本研究所测电势中的高保留处理，不能直接外推为自然环境中的最适电位。')
h('4　CONCLUSIONS')
new(src[67].text.split('评估光养')[0])
new('这些结果支持在评估光养生物量形成时，同时报告单位体积的来源元素保留量和每摩尔来源碳对应的来源氮。现有证据尚不足以确定 ATP 合成或 GS 活性是否介导了电势处理间的差异。')
h('5　MATERIALS AND METHODS',True)
for i in range(14,23):
 if i in [14,18]:h2(src[i].text.replace('2.','5.',1))
 else:fromms(i,ls=20)
for i in range(23,32):
 if i in [23,26,29]:h2(src[i].text.replace('2.','5.',1),i==23)
 else:fromms(i,ls=17).paragraph_format.space_after=Pt(4)
new('对图 2d 的总元素 C/N，在单因素模型下采用合并组内方差作双侧两两比较，对全部六个比较作 Bonferroni 校正。该检验与来源 N/C 的两组比较分别报告。',ls=17)
h2('5.6　代谢模型情景')
new('以生物量合成为优化目标，在各背景下固定设定的电子摄取通量，以 glnA 表达倍数参数化 GS 反应上限。分别互换 GS 上限、将 ATP 合成上限加倍，或同时施加两项变更。各情景保持其他约束不变，通量比较以相应背景的代表解为基准（表 S4）。',ls=17)
h('参考文献',True)
for i in range(69,79):
 a=new('',ls=17)
 a.paragraph_format.first_line_indent=Pt(-22);a.paragraph_format.left_indent=Pt(22)
 a.paragraph_format.keep_together=True
 for e in src[i]._p:
  if e.tag==qn('w:pPr'):continue
  f=deepcopy(e)
  if f.tag==qn('w:hyperlink'):
   rid=f.get(qn('r:id')); f.set(qn('r:id'),d.part.relate_to(m.part.rels[rid].target_ref,RT.HYPERLINK,is_external=True))
  a._p.append(f)
h('补充材料')
new('补充方法、表 S1–S5 与图 S1–S6 包括逐反应器计算、来源比例、吸收光谱、无菌电流、RT-qPCR、模型约束及统计检验。')
d.core_properties.title=src[0].text
d.save('OriginalFigures.docx')
for f in (files[0],'OriginalFigures.docx'):
 z=ZipFile(f)
 print([hashlib.sha256(z.read(n)).hexdigest()[:12] for n in sorted(z.namelist()) if n.startswith('word/media/')])


section='正文'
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
first('电极电势改变沼泽红假单胞菌 TIE-1 的碳氮相对保留')
a=p('Electrode potential alters the relative retention of inorganic carbon and ammonium nitrogen in ~Rhodopseudomonas palustris~ TIE-1')
for r in a.runs:r.font.size=Pt(14);r.bold=True
h('摘要')
p('电极可参与非产氧光养细菌的电子交换，但改变电极电势时，生物量中来自无机碳和铵的碳、氮是否等比例积累仍不清楚。本研究在光照、缺氧条件下，设置开路及 −0.1、−0.3、−0.5 V（相对于 Ag/AgCl）三个恒电势处理，每组设 3 个独立反应器，同瓶示踪 ¹³C 和 ¹⁵N。培养 96 h 后，−0.3 V 组的回收干重、无机碳来源碳和铵来源氮保留量最高，分别为 213.33、105.29 和 26.58 mg/L。与该组相比，−0.5 V 组回收干重低 13.5%，来源碳低 23.3%，来源氮低 42.1%。每保留 100 mol 来源碳，对应的来源氮由 21.67 降至 16.34 mol，生物量总 C/N 摩尔比则由 4.77 升至 5.92。−0.5 V 组在 48 h 时的两类辅酶还原比均较高，蛋白归一化 ATP 含量较低。结果表明，在所测条件下，电势处理间的差异既表现为回收生物量不同，也表现为单位生物量含氮量及氮来源构成的变化。')
note('关键词　沼泽红假单胞菌，电极电势，双稳定同位素示踪，铵同化，生物量化学计量')
h('Abstract')
p('How electrode potential affects the relative incorporation of inorganic carbon and ammonium into phototrophic biomass remains unclear. We traced ¹³C-bicarbonate and ¹⁵N-ammonium in the same illuminated, anoxic cultures of ~Rhodopseudomonas palustris~ TIE-1 under open circuit and at −0.1, −0.3 and −0.5 V versus Ag/AgCl (three independent reactors per treatment). After 96 h, recovered dry mass and retention of both elements were highest at −0.3 V. Relative to this treatment, cultures at −0.5 V retained 23.3% less carbon from inorganic sources and 42.1% less nitrogen from ammonium, while dry mass was 13.5% lower. Ammonium-derived nitrogen retained per 100 mol of inorganic carbon incorporated fell from 21.67 to 16.34 mol, whereas bulk biomass C/N rose from 4.77 to 5.92. At 48 h, both NADH/NAD⁺ and NADPH/NADP⁺ were higher at −0.5 V, but ATP content per unit protein was lower. Lower nitrogen retention reflected both a smaller nitrogen mass fraction in biomass and a smaller fraction of biomass nitrogen derived from the labeled ammonium pool. These results distinguish changes in biomass composition from changes in recovered biomass across electrode potentials.')
top('1　引言')
p('在光照可达的缺氧水层中，光合铁氧化菌利用光能和亚铁氧化提供的电子将无机碳转入有机质。卡布诺湾的研究表明，这类初级生产可与异养铁还原相联系 [1]。若要理解这种生产过程向后续微生物群落提供的有机质，除了测量积累了多少碳，还需知道伴随这些碳进入生物量的氮有多少。即使固定碳的数量相近，生成的生物量也可能具有不同的元素组成。')
p('不同铁矿物与溶解态 Fe(II) 共存时，界面电位随矿物组成、溶液 pH 和 Fe(II) 浓度变化 [2]。恒电势电极提供了一种控制界面电化学条件的手段，使研究者能够在相同培养基中比较微生物对不同电势的响应。沼泽红假单胞菌（~Rhodopseudomonas palustris~）TIE-1 既能氧化 Fe(II)，也能从电极摄取电子 [3]。PioAB 复合体参与跨外膜电子传递，胞外电子摄取与光合电子传递链和卡尔文循环存在功能联系 [4,5]。这些发现为研究电极条件如何影响生物量合成提供了依据。')
p('已有工作在不同电子供体和氮源下考察了 TIE-1 的聚羟基丁酸酯积累 [6]，也有研究发现向阳极输出电子可与固氮酶竞争电子 [7]。然而，利用铵合成有机氮与还原 N₂ 所涉及的代谢步骤不同。即便在外源铵充足的培养基中，铵进入有机氮仍需碳骨架和能量。谷氨酰胺合成酶（GS）催化 ATP 依赖的铵同化反应，其催化活性还受翻译后修饰调节 [8]。因此，碳与铵来源氮对电势变化未必具有相同的响应幅度。')
p('判断这种差异有两个困难。首先，单位体积培养物保留的碳和氮都随收获量改变，分别比较两种元素的总量，难以识别相对组成的变化。其次，终点生物量既包含培养期间摄入的元素，也包含接种时已有的元素。总 C/N 无法单独区分这些贡献。沼泽红假单胞菌在有机物存在时也可利用 CO₂ 固定参与氧化还原平衡 [9]，因此还需将无机碳的掺入与电子的来源区分开来。')
p('本研究在同一反应器内同时标记无机碳和铵，比较三种电极电势及开路条件下两种来源元素在 96 h 回收生物量中的保留量。若处理间差异仅来自生物量多少，则两种来源元素的保留量应等比例变化。为检验这一预期，我们逐瓶计算每摩尔来源碳对应的铵来源氮，并以总元素分析区分生物量组成与来源构成的贡献。进一步结合 48 h 的辅酶、ATP、膜极化和转录测定，考察不同终点组成所伴随的生理状态。')
top('2　材料与方法')
h('2.1　培养体系与电势设置')
p('在缺氧条件下培养 ~R. palustris~ TIE-1。每个反应器的有效液体体积为 110 mL。淡水培养基中 KH₂PO₄、NH₄Cl、MgSO₄·7H₂O、CaCl₂·2H₂O 和 NaHCO₃ 的终浓度依次为 0.015、0.300、0.500、0.100 和 0.924 g/L。反应器置于 21 ℃ 恒温培养箱，以 55 W 白炽灯照明，照度为 850 lx。')
p('三电极体系包括石墨棒工作电极、铂片对电极及 Ag/AgCl 参比电极（3 mol/L KCl），工作电极面积为 2.17 cm²。参照 Fe(II) 体系选取 −0.1 V，并参考磁铁矿及钛磁铁矿的开路电位选取 −0.3 和 −0.5 V。所有电势均相对于上述参比电极。另设接种并光照的开路对照（OCP），不施加固定电势。每组设 3 个独立反应器。')
p('各恒电势条件设置无菌对照，用于扣除电流背景。记录的电流用于描述电化学响应，不将净电荷等同于进入细胞的总电子量。培养 96 h 时采用气相色谱检测顶空 H₂。无菌对照见图 S3。')
h('2.2　同瓶双标与终点生物量测定')
p('将 NaH¹³CO₃ 和 ¹⁵NH₄Cl 分别与对应的未标记试剂混合，同瓶加入两种标记物。混合后实测碳源 ¹³C 原子百分数为 35 atom%，铵源 ¹⁵N 原子百分数为 25 atom%。培养 96 h 后，以流式细胞术测定细胞密度，按取样体积 15 mL 将回收样品干重换算为单位培养液的干重浓度。采用元素分析与同位素比值质谱联用测定回收生物量的总碳、总氮质量分数及相应同位素丰度。')
p('以 X 表示 C 或 N，以 A 表示对应重同位素的原子百分数。按两端元混合关系计算来源比例 fₓ，再由回收干重浓度 D 和元素质量分数 wₓ 计算来源元素保留量 Sₓ。')
p('fₓ = (A样品 − A背景) / (A底物 − A背景)　　　 Sₓ = D × wₓ × fₓ')
p('下文将无机碳来源的碳和铵来源的氮分别简称为来源碳和来源氮。Sₓ 以 mg C/L 或 mg N/L 表示，反映采样时仍保留在回收生物量中的来源元素。该指标未计入培养期间已释放的同位素，不能直接换算为瞬时摄取速率。端元取值与计算实例见补充方法 S1。')
top('2.3　相对保留与生物量元素组成')
p('按反应器计算单位干重的来源碳、氮含量（1 000 Sₓ / D，mg/g DW）。主要比较指标 R 定义为同一反应器内来源氮与来源碳的摩尔比。以常规元素摩尔质量近似换算，R = (S(N) / 14) / (S(C) / 12)。另由总碳、总氮质量分数计算生物量总 C/N 摩尔比。前者描述两种标记来源间的比例，后者包括样品内的全部碳和氮。')
p('由上述关系可得，R = (12 / 14) × (w(N) / w(C)) × (f(N) / f(C))。该表达式消去了反应器间干重的差异。分别计算 w(N)/w(C) 和 f(N)/f(C) 在 −0.5 V 下的几何均值相当于 −0.3 V 的多少倍。将这两个倍数相乘，可得 R 的变化倍数。')
h('2.4　生理指标与基因表达')
p('培养 48 h 后测定 NADH、NAD⁺、NADPH、NADP⁺ 及 ATP。分别计算同一样品的 NADH/NAD⁺ 与 NADPH/NADP⁺，ATP 含量按蛋白质量归一化。以 DiOC₂(3) 染色结合流式细胞术评估相对膜极化 [10]。每个样品的红通道荧光中位数除以绿通道中位数，再除以 OCP 组红绿比的均值。结果为相对指标，未标定为绝对膜电势。')
p('同步采用 RT-qPCR 考察铵同化相关基因的相对转录水平，关注 ~glnA~ 和 ~gltB~。采用转录水平辅助解释生理差异，不据此计算实测酶活或体内通量。补充材料列出相关表达图、菌绿素吸收谱和模型情景分析。')
h('2.5　数据分析')
p('各指标先按样品计算，再报告组均值 ± 样本标准差（SD）。同瓶碳、氮测定构成一对观测，统计单位为独立反应器。开路对照单列，不作为 0 V 纳入电势排序。根据观察到的生物量排序，选取 −0.3 和 −0.5 V 进行探索性比较。')
p('对每瓶的 R 取自然对数，采用双侧 Welch t 检验比较两组独立反应器。对均值差及其 95% 置信区间取指数，得到 −0.5 V 相对 −0.3 V 的几何均值比及区间。另枚举两组各 3 瓶的全部 20 种标签分配，以两组平均对数差的绝对值进行双侧置换检验。其余指标以描述统计为主。按实际重复数展示数据，未将技术重复计作独立反应器。')

top('3　结果')
h('3.1　−0.3 V 下回收干重和生物量氮质量分数最高')
p('在三个恒电势处理中，−0.1 V 下的净电流信号较小，−0.5 V 下的电流响应强于 −0.3 V。无菌对照的电流也随时间变化（图 S3）。以下比较以设定电势为处理变量。')
p('96 h 细胞密度和回收干重均在 −0.3 V 组最高（图 1a、b）。从 −0.1 至 −0.3 V，干重浓度从 137.78 ± 3.85 增至 213.33 ± 13.33 mg/L。在更负的 −0.5 V 下，该值为 184.44 ± 3.85 mg/L，比 −0.3 V 低 13.5%。OCP 组的回收干重为 108.89 ± 23.41 mg/L。')
p('各组干重中总碳的质量分数为 49.39%–52.36%，其中 OCP 与 −0.3 V 的均值接近。氮质量分数呈现不同的分布。−0.3 V 组为 12.79% ± 0.38%，其余三组均值在 9.65%–9.74% 之间（图 1c、d）。因此，−0.3 V 下回收的生物量较多，且单位干重含有更多氮。')
pic('Fig1',6.17)
cap('图 1　电极电势与 96 h 生物量及元素组成。a，三个恒电势处理的细胞密度，开路组稀释记录尚待核实，未纳入该面板。b，回收生物量干重浓度。c、d，干重中总碳和总氮的质量百分数。彩色点为各重复的观测值，黑色横线及误差线为均值 ± SD（n = 3）。OCP 为开路对照。')
top('3.2　来源氮与来源碳在两种电势间的降幅不同')
p('四组均检测到两种来源元素。−0.3 V 下，来源碳和来源氮分别为 105.29 ± 8.66 mg C/L 和 26.58 ± 1.34 mg N/L。−0.5 V 下两者分别为 80.76 ± 2.64 mg C/L 和 15.39 ± 0.81 mg N/L，较 −0.3 V 低 23.3% 和 42.1%（图 2a、b）。在 −0.1 V 下，两者分别为 59.57 和 12.86 mg/L，均高于 OCP 的 14.74 和 3.36 mg/L。')
pic('Fig2')
cap('图 2　同瓶双标测得的来源元素保留与总元素组成。a、b，按培养液体积计的来源碳、氮。c，每摩尔来源碳对应的来源氮。d、e，单位终点干重的来源碳、氮。f，生物量总 C/N 摩尔比。c 和 f 的元素范围及比值方向不同。各点为独立反应器，横线与误差线为均值 ± SD（n = 3）。')
p('每保留 100 mol 来源碳，−0.3 V 组对应的来源氮为 21.67 ± 0.75 mol，−0.5 V 组为 16.34 ± 0.94 mol（图 2c）。后者的三个观测值均低于前者。来源 N/C 的几何均值比为 0.753（Welch 模型 95% CI 0.668–0.849，双侧 P = 0.0042）。双侧精确置换检验 P = 0.10，受限于每组 3 瓶时仅有 20 种分配，故将该比较视为探索性结果。')
p('按干重归一化后，−0.5 V 组的来源碳和来源氮仍分别比 −0.3 V 组低 11.2% 和 33.1%（图 2d、e）。两组总 C/N 则由 4.77 ± 0.16 升至 5.92 ± 0.22（图 2f）。在 −0.3 和 −0.5 V 下，生物量总氮中来自标记铵库的比例分别为 97.46% 和 85.64%，总碳中来自标记无机碳库的比例分别为 94.19% 和 88.64%（图 S1）。')
top('3.3　较高的辅酶还原比与较低的 ATP 含量并存')
p('48 h 时，随恒电势从 −0.1 V 依次变为 −0.3 和 −0.5 V，NADH/NAD⁺ 的平均值由 0.211 增至 0.332 和 0.542，NADPH/NADP⁺ 由 0.905 增至 1.980 和 3.786（图 3a、b）。−0.5 V 组的两种比值分别较 −0.3 V 高 63.5% 和 91.2%。')
p('蛋白归一化 ATP 含量在 −0.3 V 下达到 28.11 ± 0.71 nmol/mg protein，在 −0.5 V 下为 18.49 ± 2.67 nmol/mg protein，低 34.2%（图 3c）。两组相对红绿荧光比分别为 0.897 ± 0.133 和 0.536 ± 0.067（图 3d）。OCP 组的平均荧光比归一为 1，但其 ATP 含量为 12.04 ± 0.35 nmol/mg protein，低于 −0.3 和 −0.5 V 两组。')
pic('Fig3',6.05)
cap('图 3　48 h 辅酶还原比、ATP 和相对膜极化。a–c，各点为样品观测值，黑线为均值 ± SD。d，DiOC₂(3) 相对红绿荧光比仅显示汇总均值 ± SD，虚线为开路组归一化参照。各组 n = 3。')
p('在 48 h 的 RT-qPCR 结果中，−0.3 V 组的 ~glnA~ 相对表达均值高于 −0.5 V，而 ~gltB~ 呈相反排序（图 S4）。两组在菌绿素吸收信号上的排序也与 ATP 不同，−0.5 V 组在 770 nm 附近的吸收较强（图 S2）。')
top('4　讨论')
h('4.1　生物量差异只能解释部分氮保留变化')
p('本研究的关键比较是回收干重最高的 −0.3 V 组与电势更负的 −0.5 V 组。若后者仅因生物量较少而保留较少的碳和氮，两种来源元素的降幅应接近干重的 13.5%。实际上，来源氮保留量低了 42.1%，按单位干重计算仍低 33.1%。在 −0.5 V 下，每摩尔来源碳对应的铵来源氮也更少。因而，单用回收细胞量无法解释这两组的差异。')
p('同瓶测量有助于进一步区分这种差异的组成。−0.5 V 相对 −0.3 V 的总氮碳质量比为 0.807 倍，两种来源比例之比为 0.934 倍，两项相乘得到来源 N/C 的 0.753 倍（表 S2）。其中变化较大的是回收生物量本身的氮碳组成。铵来源氮占总氮的份额也有所降低，进一步放大了来源氮相对来源碳的降幅。这一分解来自同一批元素与丰度测量，不能作为两条相互独立的机制证据。')
p('开路组提供了另一种参照。其来源碳和来源氮的绝对量均最低，来源 N/C 却高于 −0.5 V 组的均值。由此可见，较高的来源 N/C 未必对应较大的铵来源氮积累量。只有将来源量、相对比例和总元素组成结合起来，才能区分有多少氮进入回收生物量，以及这些氮与同期保留的碳之间的关系。')
h('4.2　较高的还原比为何未伴随更大的碳氮积累')
p('胞外电子摄取可接入 TIE-1 的光合电子传递链，并与 CO₂ 固定相联系 [3–5]。在本体系中，−0.5 V 组 48 h 的 NADH/NAD⁺ 和 NADPH/NADP⁺ 较高，96 h 的来源碳与来源氮保留量却较低。辅酶还原比同时取决于还原型辅酶的生成和消耗。合成代谢消耗放缓，也可能使还原型辅酶比例升高。仅凭比值升高，不能确定电子流入增加或光合电子传递受阻。')
p('较低的 ATP 含量和相对膜极化指标提示两组的能量状态存在差异。与此同时，−0.5 V 组的菌绿素吸收信号较高，说明光谱响应与 ATP 积累并未同步。开路组的荧光与 ATP 排序也不一致。膜极化只反映跨膜电化学梯度的一个分量，ATP 池大小则取决于生成和消耗。单时点的这两项测量均不足以确定 ATP 合成速率。')
p('48 h 的生理指标与 96 h 的元素保留还存在时间尺度差异。各组在同一时刻可能处于不同生长阶段，生理差异既可能先于组成变化，也可能反映当时不同的合成需求。若在相同生长阶段比较短时标记掺入，才更有助于区分电势效应和生长进程效应。')
top('4.3　铵同化容量的解释及其限制')
p('GS 将铵并入谷氨酰胺，这一步同时需要碳骨架和 ATP。在 −0.3 V 下，较高的 ~glnA~ 相对表达伴随较高的终点铵来源氮保留量，但 ~gltB~ 的表达排序不同。既往对同种的另一菌株 CGA009 的研究表明，GS 还受到可逆修饰调节 [8]。因此，~glnA~ 转录水平提供了选择候选步骤的线索，尚不足以判断 TIE-1 的实际 GS 催化能力。')
p('在以 ~glnA~ 表达设定 GS 上限的模型中，互换上限会改变预测的铵摄取，单独放宽 ATP 合成上限则没有产生额外响应（表 S4）。这种敏感性部分来自建模时赋予两组不同的 GS 上限。更重要的是，模型的无机碳代表性通量与实测碳保留的组间排序相反。稳态交换通量与 96 h 累积保留量的时间尺度和分母不同，模型只能说明给定约束下的可行响应。区分 GS 活性改变与生物量合成需求变化，仍需独立测定酶活及不同时段的氮掺入。')
h('4.4　无机碳的来源与还原电子的来源')
p('本体系中，扣除无菌背景后的电极电荷不足以按单一电极供电子的假设解释全部来源碳保留。−0.1 V 下净电流较小，来源碳保留量仍高于开路组。无菌信号漂移和电流记录的不确定性可能影响较小净信号的估计。另一方面，开路组本身也有标记无机碳掺入，表明即使没有外电路净电流，生物量中的碳也可发生更新。')
p('在有机底物存在时，沼泽红假单胞菌可以通过 CO₂ 固定参与氧化还原平衡 [9]。接种物可能携带的胞外聚合物及其他有机物、原有细胞组分的周转，均可能贡献还原当量。本研究没有定量区分这些来源。96 h 时顶空未检出 H₂，也不能排除此前的生成和利用。因此，本研究将示踪终点限定为电势处理下来源元素的保留量，不据此估计电极电子利用效率或推断完全自养生长。')
ch('5　结论')
p('在所测电势中，−0.3 V 下回收干重、无机碳来源碳和铵来源氮保留量最高。与之相比，−0.5 V 下每保留 100 mol 来源碳所对应的来源氮少约 5.3 mol，伴随生物量氮质量分数和铵来源氮占比降低。更高的辅酶还原比未伴随更高的 ATP 含量或更多的碳氮保留。评估光养细菌对电势的响应时，应同时考察生物量的数量与元素组成。')
top('参考文献')
ref(1,'Llirós M, et al.','Pelagic photoferrotrophy and iron cycling in a modern ferruginous basin','Scientific Reports. 2015, 5, 13803.','10.1038/srep13803')
ref(2,'Robinson TC, Latta DE, Leddy J, Scherer MM.','Redox potentials of magnetite suspensions under reducing conditions','Environmental Science & Technology. 2022, 56, 17454–17461.','10.1021/acs.est.2c05196')
ref(3,'Bose A, et al.','Electron uptake by iron-oxidizing phototrophic bacteria','Nature Communications. 2014, 5, 3391.','10.1038/ncomms4391')
ref(4,'Gupta D, et al.','Photoferrotrophs produce a PioAB electron conduit for extracellular electron uptake','mBio. 2019, 10, e02668-19.','10.1128/mBio.02668-19')
ref(5,'Guzman MS, et al.','Phototrophic extracellular electron uptake is linked to carbon dioxide fixation in the bacterium Rhodopseudomonas palustris','Nature Communications. 2019, 10, 1355.','10.1038/s41467-019-09377-6')
ref(6,'Ranaivoarisoa TO, et al.','Towards sustainable bioplastic production using the photoautotrophic bacterium Rhodopseudomonas palustris TIE-1','Journal of Industrial Microbiology & Biotechnology. 2019, 46, 1401–1417.','10.1007/s10295-019-02165-7')
ref(7,'Liu X, et al.','Non-respiratory extracellular electron transfer competes with nitrogenase for electrons in Rhodopseudomonas palustris','Advanced Science. 2025, 12, e2501376.','10.1002/advs.202501376')
ref(8,'Jiang M, et al.','The role of glutamine synthetase in regulating ammonium assimilation and iron-only nitrogenase expression in a photosynthetic diazotroph','Microbiology Spectrum. 2023, 11, e04953-22.','10.1128/spectrum.04953-22')
ref(9,'McKinlay JB, Harwood CS.','Carbon dioxide fixation as a central redox cofactor recycling mechanism in bacteria','Proceedings of the National Academy of Sciences USA. 2010, 107, 11669–11675.','10.1073/pnas.1006175107')
ref(10,'Novo D, et al.','Accurate flow cytometric membrane potential measurement in bacteria using diethyloxacarbocyanine and a ratiometric technique','Cytometry. 1999, 35, 55–63.','https://pubmed.ncbi.nlm.nih.gov/10554181/')
h('补充材料')
p('补充方法及表 S1–S4 列出同位素端元、逐反应器结果、统计比较、生理数据和代谢模型的条件性预测。图 S1–S4 展示标记丰度、菌绿素吸收光谱、无菌电流及 RT-qPCR 表达结果。')
enddoc('Manuscript')


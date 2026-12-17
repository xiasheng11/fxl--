section='补充材料'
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
from data import D,cn,stats,np
first('补充材料　同瓶双标与生物量元素组成')
p('电极电势改变沼泽红假单胞菌 TIE-1 的碳氮相对保留')
h('补充方法 S1　端元与反应器水平的换算')
p('¹³C 和 ¹⁵N 的背景值分别取 1.063 和 0.6246 atom%，混合后实测底物丰度分别为 35 和 25 atom%。以样品重同位素原子百分数 A 计算 f(C) = (A₁₃ − 1.063) / (35 − 1.063)，f(N) = (A₁₅ − 0.6246) / (25 − 0.6246)。前者估算总碳中来自标记无机碳库的比例，后者估算总氮中来自标记铵库的比例。')
p('每份样品对应 15 mL 培养液。以样品干重（mg）除以 0.015 L 得 D。总 C/N 按 (C% / N%) × 1.166 换算，以保持原始分析表的取值精度。来源 N/C 则按来源氮和来源碳质量比乘以 12/14 计算。来源保留量沿用常规元素当量口径。')
p('例如，−0.3 V 的 1 号反应器回收 3.00 mg 干物质，D 为 200.00 mg/L。C 和 N 质量分数为 50.9925% 和 12.7456%，¹³C 和 ¹⁵N 丰度为 32.9887 和 24.5805 atom%。据此 f(C) = 0.9407，f(N) = 0.9828。来源碳和来源氮分别为 95.94 和 25.05 mg/L，来源 N/C 为 0.2238。')
h('表 S1　96 h 逐反应器结果')
labs=['OCP','−0.1 V','−0.3 V','−0.5 V']
rows=[['处理','瓶号','干重\nmg/L','来源碳\nmg C/L','来源氮\nmg N/L','来源 N/C\nmol/mol','总 C/N\nmol/mol']]
for g in range(4):
 for i in range(3):rows.append([labs[g],str(i+1)]+[f'{D[k][g,i]:.{nd}f}' for k,nd in [('dw',2),('C',2),('N',2),('R',4),('rct',3)]])
table([.88,.57,.87,1,1,1.13,1.05],rows,[1,2,3,4,5,6],10.5)
note('瓶号只标识处理内的独立反应器。统计使用未舍入值。体积归一化以取样体积为准，反应器有效液体体积为 110 mL。')
top('S2　双标来源比例与统计分析')
pic('FigS1',5.67)
cap('图 S1　生物量的标记丰度与两端元来源比例。a、b，回收生物量的 ¹³C 和 ¹⁵N 原子百分数。c、d，分别以总碳和总氮为分母计算的来源比例。各点为单个反应器，黑线为均值 ± SD。')
h('表 S2　−0.5 V 相对于 −0.3 V 的来源 N/C 分解')
table([2.60,1.2,1.2,1.5],[['几何均值指标','−0.3 V','−0.5 V','组间倍数'],['总 N/C 质量比','0.2443','0.1971','0.807'],['f(N) / f(C)','1.0346','0.9659','0.934'],['来源 N/C 摩尔比','0.2167','0.1632','0.753']],[1,2,3])
p('以反应器为单位取 ln R，Welch t = −7.214，自由度约 3.238，双侧 P = 0.0042。几何均值比为 0.753（95% CI 0.668–0.849）。在标签可交换的假设下，20 种分配中有 2 种达到观测差的绝对值，双侧精确 P = 0.10。这也是该设计下此检验可达到的最小双侧 P 值。')
p('若改用三份 0 h 样品的平均背景（¹³C 1.06453、¹⁵N 0.62367 atom%），几何均值比仍为 0.753。该比较由观察到的处理排序引出。小样本难以检验对数尺度上的分布假设，故以逐瓶数据和效应量为主。混合时实测丰度作为培养期间有效端元，计算未校正后续气液 CO₂ 交换、未标记底物再生或同位素分馏。若上述过程在各处理间不同，来源量估计可能受影响。')
top('S3　胞内生理指标与吸收光谱')
h('表 S3　48 h 生理指标（均值 ± 样本标准差）')
rows=[['处理','NADH/NAD⁺','NADPH/NADP⁺','ATP¹','红/绿比²']]
for g in range(4):
 rows.append([labs[g]]+[f'{stats(D[k])[g,0]:.{t}f} ± {stats(D[k])[g,1]:.{t}f}' for k,t in [('NADH',3),('NADPH',3),('ATP',2)]]+[['1（参照）','0.722 ± 0.113','0.897 ± 0.133','0.536 ± 0.067'][g]])
table([.77,1.44,1.50,1.30,1.49],rows,[1,2,3,4],10)
note('¹ ATP 单位为 nmol/mg protein。² 红/绿比为相对于 OCP 均值的 DiOC₂(3) 荧光比。OCP 归一化参照值不表示组内方差为零。')
p('辅酶比值先由每份样品的还原型与氧化型浓度相除，再汇总三个比值。ATP 按同一测定表内的校正蛋白量归一化。前述数据以各指标自身的重复为单位，不将不同测定中相同的序号假定为同一生物样本。')
h('菌绿素吸收带')
pic('FigS2')
cap('图 S2　720–820 nm 吸收光谱。曲线为各波长的平均吸收信号，阴影为原始汇总表中的 ± SD。各处理按图内图例区分。')
p('−0.1、−0.3 和 −0.5 V 组在 770 nm 处的平均吸收信号依次为 0.0530、0.0772 和 0.0921，开路组为 0.0531。−0.5 V 组较 −0.3 V 组高约 19.3%。吸收信号只用于描述相应波段的变化，未经独立标定，不据此计算色素绝对含量、光化学效率或电子传递速率。')
top('S4　无菌对照与电流的解释范围')
p('工作电极面积为 2.17 cm²。各电势设置不含菌的电化学对照，用于评估背景电流及随时间的变化。图 S3 按无菌原表的通道标识绘制，保留仪器电流的正负号，未作积分、面积归一化或平滑。')
pic('FigS3')
cap('图 S3　无菌对照的电流记录。a–c 分别对应 −0.1、−0.3、−0.5 V。各面板的纵轴范围不同，横轴为原始记录时间。a 中另有 6 个早期观测超出显示范围，数值列于下文，数据文件保留全部观测。曲线为单通道记录。')
h('背景与检测范围')
p('−0.1 V 无菌通道在 60、120、180、240 和 540 s 记录为 10.5 mA，在 300 s 记录为 727.1 μA。其后背景也随时间变化。图中未对超出纵轴范围的观测进行插值。较小的净电流对通道对应关系、时间对齐及背景漂移敏感。')
p('培养 96 h 后顶空未检出 H₂。单一终点的气相测量不能排除早期生成与后续消耗并存，也不能识别电极直接摄电子与间接供电子的相对份额。')
h('电子来源与同位素来源')
p('若将 CO₂ 还原到近似 CH₂O 的平均还原程度，需约 4 mol 电子/mol C。已有电荷核算无法在仅由电极供电子的假设下解释全部来源碳保留。该比较并非完整的生物量氧化还原平衡。接种携带的有机组分和内源碳库周转未被分别量化，因此不报告库仑效率或电极对碳保留的贡献率。')
top('S5　铵同化相关转录与模型情景')
h('48 h 相对转录水平')
a=d.add_paragraph();a.alignment=1;a.paragraph_format.keep_with_next=True
for i in [3,0]:a.add_run().add_picture('PCR%d.png'%i,width=Inches(3.05))
cap('图 S4　48 h 时 glnA（左）和 gltB（右）的 RT-qPCR 相对表达。沿用原始汇报图，CK 为开路参照，三组恒电势依次为 −0.1、−0.3、−0.5 V。保留原图配色。仅作方向性比较，未据图像重建逐样品数值或计算 P 值。')
p('−0.3 V 组的 glnA 相对表达均值高于 −0.5 V 组，gltB 均值则较低。两种转录本的组间差异不能直接换算成 GS 与 GOGAT 的实际通量关系。')
h('表 S4　模型中约束变化引起的代表性摄取通量变化')
table([2.37,1.05,1.03,1.02,1.03],[['约束情景','−0.3 V\n无机碳','−0.3 V\n铵','−0.5 V\n无机碳','−0.5 V\n铵'],['基准通量¹','0.023098','0.001097','0.032397','0.000815'],['互换 GS 上限','−0.36%','−25.76%','+0.26%','+34.70%'],['ATP 合成上限加倍','0.00%','0.00%','0.00%','0.00%'],['两项同时实施','−0.36%','−25.76%','+0.26%','+34.70%']],[1,2,3,4],10.5)
note('¹ 通量单位为 mmol/(g DW·h)。百分比相对于各自基准。表内为既有模型的代表解，非实验重复。')
p('以生物量合成为目标，固定各背景设定的电子摄取通量，按 0.0003 × glnA 相对表达倍数设定 GS 容量上限，分别互换该上限或将 ATP 合成上限加倍，其他约束不变。电子通量为情景输入。GS 上限依赖转录数据，故模型对 GS 的响应不构成独立验证。碳交换存在多解，代表值不能解释终点碳保留的方向。')

top('S6　同瓶来源 N/C 与总元素 C/N 的比较')
a=d.add_paragraph();a.alignment=1;a.add_run().add_picture('Addendum/FigS5.png',width=Inches(4.93))
cap('图 S5　同一反应器中铵来源氮与无机碳来源碳的摩尔比。空心圆表示各独立反应器，柱和误差线表示均值 ± 样本标准差。图中组序和颜色与正文图 2 一致。')
p('每 100 mol 来源碳对应的铵来源氮在 OCP、−0.1、−0.3 和 −0.5 V 组分别为 19.86、18.50、21.67 和 16.34 mol。后三组中，−0.3 V 的比值最高。−0.5 V 相对 −0.3 V 的算术均值低 24.6%，按对数尺度计算的几何均值比见表 S2。')
h('表 S5　正文图 2d 的总 C/N 比较复核')
table([1.92,1.45,1.3,1.83],[['对比（前者减后者）','均值差','t（df = 8）','校正后 P'],['OCP 与 −0.1 V','0.158','1.170','1.000'],['OCP 与 −0.3 V','1.551','11.460','0.0000183'],['OCP 与 −0.5 V','0.407','3.011','0.1007'],['−0.1 与 −0.3 V','1.392','10.290','0.0000411'],['−0.1 与 −0.5 V','0.249','1.841','0.6170'],['−0.3 与 −0.5 V','−1.143','−8.449','0.0001765']],[1,2,3])
note('四组各 3 个独立反应器，采用单因素模型的合并组内方差，双侧 P 值按六次比较进行 Bonferroni 校正。图 2d 的星号仅针对总元素 C/N，不适用于来源 N/C。')
top('S7　胞外电子摄取与碳固定相关转录')
for pair in [(2,0),(3,4)]:
 a=d.add_paragraph();a.alignment=1;a.paragraph_format.keep_with_next=True
 for j in pair:a.add_run().add_picture(f'Addendum/gene{j}.png',width=Inches(3.08))
cap('图 S6　48 h 胞外电子摄取和碳固定相关基因的相对转录水平。由左至右，上排为 pioA、prkB，下排为 cbbL、cbbM。CK 为开路参照，恒电势依次为 −0.1、−0.3、−0.5 V。')
p('在三个恒电势处理中，pioA 相对转录水平随电势负移而升高。prkB 和 cbbL 的均值在 −0.3 V 较高，cbbM 的均值在 −0.5 V 较高。不同基因的排序提示转录响应存在差异。仅凭相对转录水平，无法确定蛋白丰度、酶活性或两种 RuBisCO 对碳固定的贡献。')
p('图 S4 与图 S6 只用于比较同一基因在不同处理下的变化方向。未将不同基因的相对表达量直接相除以估计通量分配，也未对汇报图的柱高做二次显著性检验。')
enddoc('OriginalSI')


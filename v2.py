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
hd=s.header.paragraphs[0];hd.style='Normal';small(hd,'微生物电化学研究                                      TIE-1  论文评阅与导师讨论稿')
ft=s.footer.paragraphs[0];ft.alignment=1;ft._p.append(xml('fldSimple',instr='PAGE'))
def h(t):d.add_heading(t,2)
def top(t):
 p=d.add_heading(t,1);p.paragraph_format.page_break_before=True
def note(t):small(d.add_paragraph(),t,10.5)
def p(t):
 a=d.add_paragraph()
 for i,v in enumerate(t.split('**')):
  if v:a.add_run(v).bold=bool(i%2)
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
d.add_heading('TIE-1 论文评阅与导师讨论稿（修订版）',0)
p('**建议把双同位素揭示的碳氮相对保留放在论文中心。** 目前需要区分两个问题。不同电极电势下，碳氮进入生物量的比例是否变化？电极实际提供了多少还原当量？第一个问题已有同瓶双标数据。第二个问题需要核算电荷。')
h('本次采用的数据与对照')
p('正文以 Word 大纲同批校正数据为准，包括膜电势。表达证据仅用 RT-qPCR。开路对照（OCP）独立于恒电势组。无菌背景已扣除，对照放在 SI。氢气结果限定为 96 h 时未检出。')
table([2.96,1.07,1.07,1.4],[
['96 h 指标','−0.3 V','−0.5 V','相对变化'],
['回收干重（mg/L）','213.33','184.44','−13.5%'],
['无机碳来源碳（mg C/L）','105.29','80.76','−23.3%'],
['铵来源氮（mg N/L）','26.58','15.39','−42.1%'],
['来源碳 / 干重（mg C/g DW）*','493.6','437.9','−11.3%'],
['来源氮 / 干重（mg N/g DW）*','124.6','83.4','−33.0%'],
['来源 N/C（mol N/mol C）*','0.216','0.163','−24.5%'],
['总元素 C/N（mol C/mol N）','4.77','5.92','+24.1%']], [1,2,3],11)
note('据大纲 §2.1–2.2，均以 −0.3 V 为基准。* 为组均值相除的估算，按 C、N 摩尔质量约 12、14 换算，不能代替逐反应器的均值或显著性检验。末两行涉及不同元素库，且分子分母相反。')

h('建议与导师确定的三个决定')
p('**主比较。** 重点解释 −0.3 与 −0.5 V 的差异。−0.1 V 作为参考 Fe(II) 体系选取的电位，保留全部结果，开路单列。三个电势足以报告所测范围内的最高值，不据此确定全局最适电位。')
p('**电荷核算。** 先用同批电流、有效液体体积和工作电极面积核算三个处理。若有明显缺口，优先排查单位与电子来源，暂不把电流直接换算成细胞摄电子通量。')
p('**模型定位。** 当前可作为检验假设的计算情景。若要主张 GS 介导氮保留变化，需独立活性证据。没有独立证据也可先写表型主线。')
a=p('首选讨论 ');link(a,'Bioelectrochemistry','https://www.sciencedirect.com/browse/calls-for-papers?subject=chemistry');a.add_run('（出版社页面列示 IF 4.9，');link(a,'SCIE 收录信息','https://wos-journal.info/journalid/9279');a.add_run('）。该刊已发表');link(a,'同菌株阴极摄电子研究','https://pubmed.ncbi.nlm.nih.gov/29655035/');a.add_run('。是否适合首投取决于电化学证据质量。')


top('01　同瓶双标已经回答了什么')
p('**无需再证明两种元素同时进入同一反应器的回收生物量。** 审稿人更可能追问，来源氮下降得更多，会不会只是因为收获的菌体总量变少？同瓶记录恰好能直接检验这一点。群体数据无需延伸到每一个细胞。')
h('用一瓶里的两个测定值算一个比值')
p('每个反应器分别计算 R = (铵来源 N 的 mg/L ÷ 14) / (无机碳来源 C 的 mg/L ÷ 12)。分子、分母都换成 mmol/L。R 表示每保留 1 mol 来源碳，同时保留多少 mol 铵来源氮。共同的干重因子在相除时消去。')
table([1.10,1.45,1.45,2.50],[
['处理','来源 C（mg/L）','来源 N（mg/L）','每 100 mol 来源 C 对应的来源 N（mol，估算）'],
['−0.1 V','59.57','12.86','18.5'],
['−0.3 V','105.29','26.58','21.6'],
['−0.5 V','80.76','15.39','16.3']],[1,2,3],11)
p('如果只是回收量下降，来源 C 与 N 等比例减少，R 应保持稳定。这里 R 从约 0.216 减至 0.163，降幅约 24.5%。这是组均值给出的线索，正式统计需要保留同瓶 C 与 N 的配对关系。')
h('如何画图、如何统计')
p('**取数。** 假设每组 3 个独立反应器，−0.3 V 和 −0.5 V 各有 3 个 R。每个点代表一瓶。其他处理也画出全部点。相同编号并不自动构成跨电势配对。')
p('**比较。** 对每瓶取 ln R。若两组反应器独立，可采用 Welch 比较，报告两组均值差取指数后的几何均值比及 95% 置信区间。若按实验区组匹配，则按实际匹配设计分析。每组仅 3 个点，须说明小样本限制及比较是预设还是事后选取。')
p('**解释。** 若比值区间整体低于 1，可支持 −0.5 V 时每摩尔来源碳对应更少的铵来源氮。若区间跨 1，只描述平均降幅。无需把同一比较再做成交互检验当作第二份证据。')
note('来源 N/C 与总元素 C/N 是不同指标。前者只包含示踪归属的两种来源元素，后者还包括初始菌体及其他来源。两者可以相互印证，但彼此不是倒数。')

top('02　电极电荷够不够解释来源碳')
p('¹³C 示踪给出碳原子的来源。还原这些碳所需的电子来自何处，须另行核算。把全部来源碳都视为由电极电子将 CO₂ 还原至近似 CH₂O 的产物，是对“完全由电极供电子”这一解释的简化检验。')
h('从 −0.1 V 开始算')
a=p('按 ');link(a,'每摩尔 CO₂ 还原到 CH₂O 约需 4 mol 电子','https://assets.press.princeton.edu/chapters/s8337.pdf#page=5');a.add_run('、');link(a,'法拉第常数','https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=44');a.add_run(' 约 96 485 C/mol 计算，1 mg C 对应约 32.16 C 电荷。假设全部净阴极电荷都用于碳还原，暂不扣除其他电子去向。')
p('**59.57 mg C/L × 32.16 ≈ 1 916 C/L。** 图 1b 的 −0.1 V 曲线平均约为 0.89 μA/cm²，96 h 累积约 0.31 C/cm²。因此，每 mL 培养液需约 6.2 cm² 工作电极面积，才达到这一电荷当量。')
table([1.0,1.35,1.35,1.30,1.50],[
['电势','来源碳\nmg C/L','图估积分\nC/cm²','碳还原当量\nC/L','所需面积/体积\ncm²/mL'],
['−0.1 V','59.57','0.31','1 916','约 6.2'],
['−0.3 V','105.29','5.1','3 386','约 0.66'],
['−0.5 V','80.76','7.5','2 597','约 0.34']],[1,2,3,4],11)
note('曲线来自 Word 图 1b，按图示单位、同一时间窗和阴极电流幅值估算，使用未四舍五入值计算。图像读数只用于诊断，不能作为发表用积分或真实生物量电子需求。')
h('换成真实体系时，只需代入原始电荷和有效体积')
p('若仪器导出总电流 I（mA），按相邻时间点梯形积分，时间用 h，结果乘 3.6 得 C。若导出的是电流密度，再乘图中采用的工作电极面积。保留正负方向，核对电流反向时段，只扣一次无菌背景。')
p('**实测电荷密度（C/L）= 净阴极电荷（C）÷ 有效液体体积（L）。** 与上表第四列比较。远小于参照值时，单靠记录的净阴极电荷难以解释全部来源碳。达到或超过时，也不能据此证明全部电子来自电极。')
p('再做一个对照估算。图 2a 中 OCP 约 15 mg C/L。仅看 −0.1 V 超出 OCP 的约 45 mg C/L，所需面积/体积仍约 4.7 cm²/mL。该差值是处理间比较，不能直接归为电极贡献。')

top('03　电流小但仍有来源碳，怎样回应')
p('**先说明可以确定的事实。** 开路已有无机碳来源碳保留，说明体系存在无外电路净电流时的背景掺入。−0.1 V 的来源碳还高于开路，仅观察到背景掺入，不能解释全部组间差异。')
h('按成本从低到高处理')
table([1.18,2.68,2.64],[
['顺序','先检查什么','结果影响哪句话'],
['1　仪器与单位','核对导出的是 A、mA 还是电流密度，图中是否为瞬时电流或累计量。检查面积、体积、符号、取样与积分时间。','若重新计算即可对齐，报告逐瓶实测电荷与离散程度。若电流小到与空白波动难区分，改称接近背景。'],
['2　碳的计量','比较初始和终点总生物量碳、示踪来源碳和 OCP。检查 ¹³C 有效底物丰度，包括气液 CO₂ 交换。','初始有机碳可周转，终点标记保留和总碳净增量可以不同。两者分别报告，不以其中之一替代另一项。'],
['3　电子来源','列出接种物夹带、细胞储存物质、培养基还原性成分及可能的其他电子供体。核实电极组是否实际加过 Fe(II)。','逐项查有无及数量级。若某项不存在就剔除。电位参考 Fe(II) 不等于电极组加入 Fe(II)。'],
['4　仍有缺口','复核同批初始与终点还原性物质记录。关键记录缺失且缺口很大时，再讨论针对性复测。','保留 −0.1 V 结果。若体系被定义为唯一外源供电子途径，实质性缺口需先解决，不能只靠措辞规避。']])
a=p('同属菌研究显示，光照下有机底物代谢可伴随 CO₂ 固定和还原当量再平衡（');link(a,'McKinlay 与 Harwood，2010','https://pmc.ncbi.nlm.nih.gov/articles/PMC2900684/');a.add_run('）。这提供了待核查的解释，尚不能据此认定本体系存在有机物供电子。光可提供能量，无法补齐净电子缺口。')
h('现阶段可放入 Discussion 的表述')
p('−0.1 V 下记录的净阴极电流较小，但回收生物量中仍检测到高于开路对照均值的无机碳来源碳。示踪结果反映无机碳对终点生物量的贡献，尚不能确定相应的电子来源。96 h 时气相未检出 H₂，这一终点结果不能排除此前的瞬时生成与消耗。')
note('无菌对照、电流处理、气体采样时间及检出限放入 SI。若完成核算，正文应进一步报告电荷与碳还原当量的比较，包括未能解释的部分。')
top('04　重写题目、研究背景与结论')
h('建议沿用题目二的菌株范围，改写研究终点')
p('**电极电势对沼泽红假单胞菌 TIE-1 生物量中碳氮保留与元素组成的影响**')
p('Electrode potential shapes the retention of carbon from inorganic sources and nitrogen from ammonium in the biomass of Rhodopseudomonas palustris TIE-1')
p('题目一把单菌株结果延伸至非产氧光养菌，并预设差异调控。题目二范围更合适，但“同化代谢”容易让人期待通量证据。若示踪和主比较均通过核查，可在摘要强调氮保留的相对降幅更大。')
h('引言建议写成四段')
a=p('**第 1 段　提出电极条件下的问题。** 保留一两句缺氧透光环境的生态动机。用 ');link(a,'Bose 等（2014）','https://www.nature.com/articles/ncomms4391');a.add_run(' 和 ');link(a,'Guzman 等（2019）','https://www.nature.com/articles/s41467-019-09377-6');a.add_run(' 引出 TIE-1 摄取胞外电子与光合电子传递、固碳的联系。把卡布诺湾及异养铁还原背景缩短，避免把生态后果写成本文检验目标。')
a=p('**第 2 段　说明与邻近工作的区别。** ');link(a,'TIE-1 的 PHB 研究','https://pmc.ncbi.nlm.nih.gov/articles/PMC6791910/');a.add_run('涉及电极供电子和不同氮源。');link(a,'2025 年关于向外传电子与固氮酶竞争的研究','https://pmc.ncbi.nlm.nih.gov/articles/PMC12225005/');a.add_run('关注阳极和 N₂ 固定。原引言文献 [5] 同样要标出电子输出方向。把本文问题限定为阴极电势改变时无机碳与铵来源氮的相对保留，不声称首次联系电极与碳氮代谢。')
p('**第 3 段　提出可区分的解释。** 若只有回收生物量改变，两种来源量应近似同比例变化。若单位干重来源含量和来源 N/C 也发生改变，则还需考虑细胞组成、底物来源及周转。辅酶和 ATP 用于描述伴随的生理状态。')

a=p('**第 4 段　电势选择。** 参考 Fe(II) 体系选取 −0.1 V，并结合磁铁矿和钛磁铁矿体系的开路电位选取 −0.3 和 −0.5 V，另设 OCP。三者均相对于 Ag/AgCl（3 M KCl）。注明 −0.1 V 为实测值、计算值或文献参考值中的哪一种，核对参比换算。');link(a,'铁体系电位受 pH、Fe²⁺ 浓度和固相等条件影响','https://pubs.acs.org/doi/full/10.1021/acs.est.8b07190');a.add_run('，不宜写成 Fe²⁺ 的固定电势。')
h('核查通过后，可采用的结论段')
p('光照、缺氧条件下，在所测三个恒电势中，TIE-1 于 −0.3 V 的回收干重及两种来源元素的 96 h 保留量最高。与该处理相比，−0.5 V 下来源氮和来源碳的平均保留量分别低 42.1% 和 23.3%，总元素 C/N 较高。该处理的两种辅酶还原比较高，蛋白归一化 ATP 含量较低。现有结果尚不能判定 ATP 供应或 GS 活性是否导致氮保留差异。')

top('05　正文图与补充材料如何分配')
p('用三张实测图依次回答“长了多少”“保留了多少、组成怎样变”“伴随什么生理状态”。模型有独立信息时再加图 4。原图 5 取消独立编号。')
table([1.12,2.87,2.51],[
['正文图','版面与面板','必须修改'],
['图 1\n体系和生物量','2 × 2。a 反应器与采样时间轴，b 三种主电势的电流密度曲线，c 96 h 细胞密度，d 回收干重。','原 b 有五个电势，c、d 仅三个加开路。将 −0.2、−0.4 V 移入 SI，说明筛选顺序及是否测过生物学终点。'],
['图 2\n核心结果','2 × 3。上排依次为来源 C/L、来源 N/L、来源 N/C。下排为来源 C/g DW、来源 N/g DW、总 C/N。两种比值均用摩尔单位。','碳、氮拆轴，避免氮柱被压缩。上、下两排第三格醒目标注来源与总量。按同瓶双标计算来源 N/C，展示各瓶原始点及组间效应区间。'],
['图 3\n生理状态','上排 NADH/NAD⁺、NADPH/NADP⁺。下排 ATP/蛋白和大纲图 3d 的 DiOC₂(3) 相对红/绿比值。','图 4d 写 48 h，核实后分别标时点。开路组红/绿比高而 ATP 低，保留此反例。相对荧光不能替代完整 PMF。'],
['图 4\n模型备选','a 约束及输入来源，b 碳氮通量可行范围，c GS 与 ATP 敏感性，d 等 GS 或无表达约束的对照。','删文字密集的原 d。将模型范围和重复误差明确分开。若不能提供有区分力的结果，整图移入 SI 或删去。']])
h('SI 只收能追溯、有明确用途的结果')
p('**S1–S2**　矿物开路电位、五档电流、空白及 H₂ 检测。附生长曲线、活死染色与门控。若来自其他批次，独立标注，不与本批终点逐瓶关联。')
p('**S3–S4**　同批示踪换算与元素收支。铵消耗、蛋白结果须交代批次。菌绿素与 805/880 nm 比值只支持光谱特征改变。')

p('**S5–S6**　RT-qPCR 及统计表。若模型进正文，须交代 glnA 表达倍数与 GS 上限的换算。披露模型版本、参数及灵敏度分析。若实际电荷未核实，电子输入只作为情景假设。')
p('**GS 与 ATP 的解释边界。** glnA 表达量用于设置 GS 上限，模型得到相近的铵摄取比例不能独立证明酶活改变。ATP 合成上限放宽后无额外响应，也无法支持 ATP 通过 GS 限制铵同化。建议增加两组使用相同 GS 上限的模型对照。')
note('整套图固定组序和配色。原图 1b 中 −0.3 V 为黄、−0.5 V 为绿，与柱图不一致。设统一面板字母位置，展示单点与均值 ± SD，图注注明 n、误差线、单位、时点和检验。')

d.save('v2.docx')


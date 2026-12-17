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
d.add_heading('TIE-1 论文能否投稿？',0)
p('**值得按影响因子 4 以上的期刊准备，暂缓直接投稿。** 建议把文章定位为受控电极电势下的微生物生理与生物量元素组成研究。先确认双示踪结果能否逐个反应器复算，再决定模型能否进入正文。')
h('和导师先讨论这个发现')
p('从 −0.3 V 到 −0.5 V，电流信号和两种辅酶还原比升高，回收干重却降低。更值得解释的是，铵来源氮保留量的降幅比无机碳来源碳大。**同样保留一摩尔来源碳，生物量中对应多少摩尔铵来源氮？**')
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
h('建议当场确定三件事')
p('**① 定主线。** 同意将 96 h 来源元素保留和总 C/N 作为主结果吗？若氮示踪无法核实，就改为总元素组成研究，并重评目标期刊。')
p('**② 定补充工作的顺序。** 优先核对氮的收支、电流与示踪数据。如果只增加一项机制证据，在前述数据可信后优先考虑 GS 活性。')
p('**③ 定模型位置。** 先按三张实测主图组织。若独立证据与模型稳健性均过关，再将模型作为第四张主图。')
a=p('首选讨论 ');link(a,'Bioelectrochemistry','https://www.sciencedirect.com/browse/calls-for-papers?subject=chemistry');a.add_run('（出版社页面列示 IF 4.9，');link(a,'SCIE 收录信息','https://wos-journal.info/journalid/9279');a.add_run('）。该刊已发表');link(a,'同菌株阴极摄电子研究','https://pubmed.ncbi.nlm.nih.gov/29655035/');a.add_run('。是否适合首投取决于电化学证据质量。')

top('01　投稿前先把各版数据对齐')
p('以下差异可能来自独立批次、重算或图版更新。先查样本编号与计算文件，再决定用哪版。不要从不同批次中挑出趋势最一致的图拼成一组结果。')
table([1.26,2.64,2.60],[
['核对位置','发现的问题','必须给出的解释或修正'],
['氮收支\n11 月第 14 页和大纲图 2','−0.3 V 的总生物量氮约 25–26 mg N/L，液相铵氮净消耗约 14–15 mg N/L。大纲铵来源氮为 26.58 mg N/L。','若为同一批次、回收范围和体积基准，来源氮不能超过总氮。净消耗和来源保留的差距还需查初始库、补料、取样损失、再矿化和标记稀释。'],
['来源碳\n7 月第 8 页，11 月第 14、18 页','−0.3 V 分别出现 10.28 mg C、约 72 mg C/L、约 105 mg C/L。第 18 页图 c 约 68 mg C/g DW，大纲按均值估算约 494。','先分清单瓶质量、浓度、净变化和来源保留。检查有效体积、干重单位与同位素公式。以逐瓶复算表生成所有图。'],
['总元素比\n11 月第 13、18 页','第 13 页三组为 6.413、4.815、6.205，大纲为 6.17、4.77、5.92。7 月第 16 页还写了质量比。','分别注明摩尔比和质量比。逐瓶用总 C、总 N 转成摩尔后再算比值。查明样本筛选、批次和误差定义。'],
['膜电势\n11 月第 19 页和大纲图 3d','红/绿比值在 PPT 中 −0.5 V 约 0.93，高于 −0.3 V 的约 0.68。大纲为 0.536 和 0.897，排序反转。','核对 FCS 文件、样本标签、门控、通道、计算顺序及去极化对照。解释前撤下该面板，正文和 SI 同步处理。'],
['对照和时间\n7 月第 7、11 页，11 月第 17 页','0 V、CK、OCP 混用。早版电流为 48 h、mA，后版为 96 h、mA/cm²。早版 CFU 与终点细胞数口径不同。','查仪器记录区分开路与恒定 0 V。标明电极面积、时间、计数法和批次。禁止由两种计数法拼出生长倍数。']],size=10.5)
h('会前带来一张能逐行复核的表')
p('每行一个反应器，列出批次、处理、采样时间、有效体积、回收范围、干重、C%、N%、底物与样品的同位素原子分数、背景、来源量及原图编号。另附一例完整换算和新旧版差异说明。')
note('页码自 PPT 封面计。图读数均为估计。本次材料未含逐反应器原始表、流式文件和模型脚本，无法据此判定哪版正确。')

top('02　怎样证明碳、氮的响应幅度不同')
h('第一步　确认来源量的含义')
p('先确认 ¹³C 和 ¹⁵N 是同瓶双标、同批分瓶还是不同批实验。说明标记底物、加入时间、初始接种物、未标记背景，以及回收的是悬浮细胞、附着细胞还是两者。只测悬浮部分时，结论限于回收部分。')
p('在两端元、源丰度稳定且分馏可忽略等假设成立时，可用下式核查。F 为原子分数，X 为元素 C 或 N。若输入为 δ 值，先换算，不能直接代入。')
p('**来源比例** f = (F样品 − F背景) / (F有效底物 − F背景)\n**来源保留量** = 干重浓度 × 元素质量分数 × f')
p('逐瓶检查 f 是否在 0–1 之间。11 月第 17 页示意图有 20% CO₂ 顶空，需说明气液无机碳交换及未标记 CO₂ 对丰度的影响。氮端查初始铵、剩余铵与其他氮库。不能用总 N 增量替代 ¹⁵N，也不能把铵同化写成固氮。')
h('第二步　直接检验差异，避免比较两组星号')
p('**同瓶有两种来源量时，** 对每瓶计算 R = (来源 N / 14) / (来源 C / 12)。以 log R 比较 −0.5 与 −0.3 V，反变换得到几何均值比和 95% 置信区间。干重在这个比值中抵消，仍需单列两项绝对量，判断变化来自哪一端。')
p('**分瓶或不同批次时，** 不人为配对。若设计允许，分析 log 保留量的电势 × 元素交互，按实际区组和方差结构建模。若处理与批次混杂或无可靠重复，只描述趋势。图中标出每个反应器，技术重复不增加 n。')
p('大纲图 2 报告 n = 3。公开全部点、效应量和区间，说明主比较如何选定，其他比较校正多重检验。若区间不能排除比值为 1，写“观察到更大的降幅”，慎用“差异化调控”。OCP 单列，不纳入电位数值趋势。')
h('第三步　说明电流究竟能证明什么')
p('提供同电位无菌背景、重复、阴极电流符号与面积定义。对原始电流扣背景后积分得到净电荷，核实数量级与碳保留是否相容。−0.1 V 电流接近基线却有较高来源碳，尤其需要交代接种携带和其他可能供电子物。')
p('7 月第 16 页报告 GC 未检出 H₂。补采样时间、检出限和空白。未检出只限制可测的净积累。若缺少足够对照，写“电势处理下的电流响应”，避免声称已定量测得细胞直接摄电子通量。')

top('03　重写题目、研究背景与结论')
h('建议沿用题目二的菌株范围，改写研究终点')
p('**电极电势影响沼泽红假单胞菌 TIE-1 生物量中无机碳来源碳和铵来源氮的保留**')
p('Electrode potential shapes the retention of inorganic carbon and ammonium nitrogen in the biomass of Rhodopseudomonas palustris TIE-1')
p('题目一把单菌株结果延伸至非产氧光养菌，并预设差异调控。题目二范围更合适，但“同化代谢”容易让人期待通量证据。若示踪和主比较均通过核查，可在摘要强调氮保留的相对降幅更大。')
h('引言建议写成四段')
a=p('**第 1 段　提出电极条件下的问题。** 保留一两句缺氧透光环境的生态动机。用 ');link(a,'Bose 等（2014）','https://www.nature.com/articles/ncomms4391');a.add_run(' 和 ');link(a,'Guzman 等（2019）','https://www.nature.com/articles/s41467-019-09377-6');a.add_run(' 引出 TIE-1 摄取胞外电子与光合电子传递、固碳的联系。把卡布诺湾及异养铁还原背景缩短，避免把生态后果写成本文检验目标。')
a=p('**第 2 段　说明与邻近工作的区别。** ');link(a,'TIE-1 的 PHB 研究','https://pmc.ncbi.nlm.nih.gov/articles/PMC6791910/');a.add_run('涉及电极供电子和不同氮源。');link(a,'2025 年关于向外传电子与固氮酶竞争的研究','https://pmc.ncbi.nlm.nih.gov/articles/PMC12225005/');a.add_run('关注阳极和 N₂ 固定。原引言文献 [5] 同样要标出电子输出方向。把本文问题限定为阴极电势改变时无机碳与铵来源氮的相对保留，不声称首次联系电极与碳氮代谢。')
p('**第 3 段　提出可区分的解释。** 若只有回收生物量改变，两种来源量应近似同比例变化。若单位干重来源含量和来源 N/C 也发生改变，则还需考虑细胞组成、底物来源及周转。辅酶和 ATP 用于描述伴随的生理状态。')
p('**第 4 段　交代电势选择。** 7 月第 6 页开路电位约为 −0.319、−0.402、−0.516 V（vs Ag/AgCl），与三个处理并非逐点对应。写“参考矿物电位设置电势梯度”，说明 −0.1 V 的实际选择理由。删除矿物直接验证及天然环境最优电位的暗示。')
h('核查通过后，可采用的结论段')
p('光照、缺氧条件下，在所测三个恒电势中，TIE-1 于 −0.3 V 的回收干重及两种来源元素的 96 h 保留量最高。与该处理相比，−0.5 V 下来源氮和来源碳的平均保留量分别低 42.1% 和 23.3%，总元素 C/N 较高。该处理的两种辅酶还原比较高，蛋白归一化 ATP 含量较低。现有结果尚不能判定 ATP 供应或 GS 活性是否导致氮保留差异。')

top('04　正文图与补充材料如何分配')
p('用三张实测图依次回答“长了多少”“保留了多少、组成怎样变”“伴随什么生理状态”。模型有独立信息时再加图 4。原图 5 取消独立编号。')
table([1.12,2.87,2.51],[
['正文图','版面与面板','必须修改'],
['图 1\n体系和生物量','2 × 2。a 反应器与采样时间轴，b 三种主电势的电流密度曲线，c 96 h 细胞密度，d 回收干重。','原 b 有五个电势，c、d 仅三个加开路。将 −0.2、−0.4 V 移入 SI，说明筛选顺序及是否测过生物学终点。'],
['图 2\n核心结果','2 × 3。上排依次为来源 C/L、来源 N/L、来源 N/C。下排为来源 C/g DW、来源 N/g DW、总 C/N。两种比值均用摩尔单位。','碳、氮拆轴，避免氮柱被压缩。上、下两排第三格醒目标注来源与总量。若无法配对，改用交互效应及区间，不能虚构单瓶比值。'],
['图 3\n生理状态','上排 NADH/NAD⁺、NADPH/NADP⁺。下排 ATP/蛋白和经核对的膜极化指标。若膜指标未解决，直接改三联图。','图 4d 写 48 h，核实后分别标时点。开路组红/绿比高而 ATP 低，保留此反例。相对荧光不能替代完整 PMF。'],
['图 4\n模型备选','a 约束及输入来源，b 碳氮通量可行范围，c GS 与 ATP 敏感性，d 等 GS 或无表达约束的对照。','删文字密集的原 d。将模型范围和重复误差明确分开。若不能提供有区分力的结果，整图移入 SI 或删去。']])
h('SI 只收能追溯、有明确用途的结果')
p('**S1–S2**　矿物开路电位、五档电流、空白及 H₂ 检测。附生长曲线、活死染色与门控。11 月第 13 页死亡比例不同，需讨论活细胞比例是否影响终点差异。')
p('**S3–S4**　示踪换算、元素收支、铵消耗、总蛋白和单细胞蛋白。若氮收支已闭合，可在图 2 旁正文引用。菌绿素与 805/880 nm 比值只支持光谱特征改变。')
p('**S5–S6**　完整 RT-qPCR、转录组及统计表。若模型进正文，正文须展示 glnA 输入及平台差异。附模型版本、参数、可复算脚本和敏感性结果。')
note('整套图固定组序和配色。原图 1b 中 −0.3 V 为黄、−0.5 V 为绿，与柱图不一致。设统一面板字母位置，展示单点与均值 ± SD，图注注明 n、误差线、单位、时点和检验。')

top('05　GS 模型能解释多少，会上如何决定')
h('不能把转录量作为输入，再用相同趋势证明酶活')
p('7 月第 14 页的 glnA 相对表达约为 3.3 倍和 2.4 倍（−0.3、−0.5 V 相对 CK）。11 月第 15 页内嵌完整热图中，glnA（RPAL_RS16380）对 Ctrl 的 log₂FC 分别为 −0.28、−0.20，均未标 FDR 显著。pioA 的方向也不一致。两列各自对照结果不能替代两电势直接比较。')
a=p('核实两平台菌株位点、时间、同批性、CK 与 Ctrl、内参稳定性及效率。按 ');link(a,'MIQE 2.0','https://academic.oup.com/clinchem/article/71/6/634/8119148');a.add_run(' 补充 RT-qPCR 记录。按 RNA-seq 实际区组重做 −0.5 对 −0.3 V 的对比。');link(a,'Jiang 等','https://pmc.ncbi.nlm.nih.gov/articles/PMC10100968/');a.add_run(' 研究的是 CGA009 且涉及翻译后调节，不能据此确定 TIE-1 实际 GS 活性。')
h('图 4 留在正文前，至少回答三个问题')
p('**1　模型是否主要重述输入？** 图 4a 用 0.0003 × glnA 倍数设 GS 上限。粗读表达比约 0.73，模型铵摄取比 0.815/1.097 ≈ 0.74。列出参数依据、单位、菌株模型来源、固定生物量组成及电子通量换算。比较等 GS、去除表达约束及改变比例系数后，两组差异是否仍存在。')
p('**2　ATP 上限是否真的限制解？** 报告 0.10638 的推导、各组最优通量及距上限的余量。上限加倍无响应只说明在当前约束下未见额外收益。ATP 池降低可以伴随合成减少或消耗增加，不推导 ATP 经 GS 限制同化。')
a=p('**3　模型能否对应实验？** 碳摄取代表值从 0.0231 升到 0.0324，范围重叠且方向与保留量相反。用');link(a,'通量变异分析','https://link.springer.com/article/10.1186/s13059-021-02289-z');a.add_run('明确区间。−0.3 V 来源氮按终点干重和 96 h 粗折约 0.093 mmol N/(g DW·h)，远高于模型 0.001097。此为量级核查，需核对单位、时间窗及生物量积分，不能用于直接验证通量。')
h('与导师商定补实验的边界')
p('**保留表型主线**　先完成第 2–3 页核查。若核心示踪或对照无法恢复，优先补关键处理和必要对照。**主张 GS 参与**　优先补匹配时点的独立 GS 活性与氮表型，因果表述还需干预证据。**本轮暂缓**　PHB、醌池、完整 PMF、NanoSIMS 和矿物扩展。')
a=p('若保留简图，只区分观测、模型和假设。删除固氮及未测储碳分支，勿把 ');link(a,'TIE-1 的 Pio 系统','https://journals.asm.org/doi/10.1128/mBio.02668-19');a.add_run('与 ');link(a,'SW2 的 Fox 系统','https://pmc.ncbi.nlm.nih.gov/articles/PMC1855712/');a.add_run('当作同一套名称。')
d.save('review.docx')


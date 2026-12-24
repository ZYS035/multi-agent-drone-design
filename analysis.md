# 多智能体如何协作设计多旋翼无人机

_GitHub 七个产品开发案例研究　　2026 年 12 月 24 日_

最值得借鉴的是两种做法。第一，把最初的产品要求保留到验收阶段，让测试能发现中途被改写的需求。第二，每次换件或改图，都标明哪些旧结论需要重算。下面两个案例解释了这两条规则为什么重要。

[eljazari.ai](https://github.com/ezzhamed/eljazari.ai/tree/dc755c98d1effa87221eada9f38ea956ff4384a3) 的一项仿真按代码飞完了全程，却偏离了用户要求的高度，见[高度偏差](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/docs/BENCHMARK.md#L146-L155)。[Quiver Dock](https://github.com/thomasgarrison/quiver-dock-experiment/tree/399c7ba4462bd89a7a6ee2de332c89f5de35b128) 扩大了固定站开口，原先碰撞的四个样本中，三个变成落点偏离，只有一个成功入位，见[复算对照](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/landing.html#L74-L109)。因此，任务完成、避免碰撞和成功入位需要分开计数。

## 七个项目分别解决什么问题

|项目|设计对象|可借鉴的协作方式|
|---|---|---|
|[DroneForge AI](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/tree/0d26991bb1db225507899ebd1b2a17951ae65774)|航拍四旋翼整机|按故障类型决定退回哪个专业环节|
|[OpenForge](https://github.com/globalhawk04/OpenForge/tree/0fee93e55ee8330a7129d48940f769fe63a9a10d)|牧场巡检无人机|把自制、采购与零件参数核查分开|
|[NemoClaw](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/tree/56f280f9a6c13fe6d3598d380c32f454a7bb1577)|机架、桨和电机座|将参数建模、工程计算和评审串联|
|[Quadcopter Prop](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop/tree/64017d7efdd80ed0d62d8e22bdc9d0a849998780)|四旋翼螺旋桨|用同一评价函数比较不同来源的方案|
|[eljazari.ai](https://github.com/ezzhamed/eljazari.ai/tree/dc755c98d1effa87221eada9f38ea956ff4384a3)|屋顶巡检四旋翼|两次人工审查，按原始需求验收仿真|
|[Quiver Dock](https://github.com/thomasgarrison/quiver-dock-experiment/tree/399c7ba4462bd89a7a6ee2de332c89f5de35b128)|PT3 无人机停靠站|竞争提案、独立复核、旧版回归对照|
|[InventAI](https://github.com/Sumeet1249/inventai/tree/61bcc4cc5706079a5b77483a75bc65689982ea04)|折叠式桥检四旋翼|将专利、建模、仿真和商业分析分工|

## 选样与证据范围

以民用多旋翼无人机为主线，纳入关键零件及配套停靠站。这些项目各自独立，没有将它们串成一架已验证的整机。优先选有产品输入、角色交接及可查代码或设计记录的项目，排除仅有概念目录或仅研究多机编队的仓库。

在 GitHub 检索 multi-agent CAD design、drone design、quadcopter、propeller 等组合。核对固定提交的代码和档案，复算其中两组公开记录。未运行上游模型、复现仿真或开展实物试验。点击表中项目名可查阅对应版本，正文的蓝色链接指向具体文件。

# 整机方案如何传给选型人员

## 01　[DroneForge AI](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/tree/0d26991bb1db225507899ebd1b2a17951ae65774) 从航拍任务分解到专业节点

[航拍需求](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/blob/0d26991bb1db225507899ebd1b2a17951ae65774/examples/photography_drone.json#L1-L8)给出了具体的设计起点。房产摄影用四旋翼需携带约 300 g 云台相机，续航至少 25 分钟，预算约 1,500 美元。便携性和画面平稳性也写在原文中。质量和时间能直接填写，便携和平稳则需要设计者先定义验收方法。

项目把载荷、续航、预算和币种等写入[需求字段](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/blob/0d26991bb1db225507899ebd1b2a17951ae65774/src/core/state.py#L51-L80)。工作流注册了 17 个节点，依次形成机架、动力、结构、供电、电子、重心和 CAD 等结果，随后校验并生成物料清单与文档。[节点与依赖](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/blob/0d26991bb1db225507899ebd1b2a17951ae65774/src/core/workflow.py#L93-L146)说明了任务分工，节点数不能直接当作独立模型数。

|交接环节|代码中能查到的动作|建议补充的检查|
|---|---|---|
|交付任务|保存载荷质量、续航和成本上限|保留原话，标明单位和预算币种|
|核对续航|用可用飞行时间与所需时间比较|估算值需注明载荷和计算条件|
|分配返工|关键问题按文本关键词分流|记录退回原因和受影响的下游文件|

[续航核验](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/blob/0d26991bb1db225507899ebd1b2a17951ae65774/src/agents/validator_agent.py#L100-L110)把低于目标的结果记为问题。在迭代次数允许时，单独的供电问题可退回供电节点。[故障分流](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/blob/0d26991bb1db225507899ebd1b2a17951ae65774/src/core/workflow.py#L150-L193)还显示，优化节点之后直接进入物料清单。若优化发生换件，工程交接时应另查依赖该件的计算和图纸是否更新。

## 02　[OpenForge](https://github.com/globalhawk04/OpenForge/tree/0fee93e55ee8330a7129d48940f769fe63a9a10d) 让采购信息参与概念设计

在[牧场任务](https://github.com/globalhawk04/OpenForge/blob/0fee93e55ee8330a7129d48940f769fe63a9a10d/drone_4/seed.py#L23-L59)中，角色先提出巡检场景，架构角色再把目标写成约束。工程角色提零件，市场角色找成品，采购角色把两路结果整理为检索词。[角色交接](https://github.com/globalhawk04/OpenForge/blob/0fee93e55ee8330a7129d48940f769fe63a9a10d/drone_4/seed.py#L205-L258)保留了自制与外购两条候选路径，便于早期比较。

参数审核会从网页和截图中补充缺值。[图文提取](https://github.com/globalhawk04/OpenForge/blob/0fee93e55ee8330a7129d48940f769fe63a9a10d/drone_4/refine_arsenal.py#L52-L74)要求同时返回已找到和仍缺失的字段，但[参数回写](https://github.com/globalhawk04/OpenForge/blob/0fee93e55ee8330a7129d48940f769fe63a9a10d/drone_4/refine_arsenal.py#L191-L204)在得到非空结果时就可标记整件已核验。[选件回退](https://github.com/globalhawk04/OpenForge/blob/0fee93e55ee8330a7129d48940f769fe63a9a10d/drone_4/make_fleet.py#L70-L99)也有类似问题，找不到满足尺寸条件的桨时仍可取候选首项。

**设计启示**　建议把“有候选”“参数齐全”“已证实兼容”分成三种状态。只有能给出来源、数值和比较结果的尺寸检查，才允许进入已验证清单。

# 零件设计如何接受工程反馈

## 03　[NemoClaw](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/tree/56f280f9a6c13fe6d3598d380c32f454a7bb1577) 把设计代理和校验程序分开

[机架测试](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/tests/test_pipeline_integration.py#L1-L57)给出四臂机架的参数样例，包含臂长、臂宽、厚度和中心孔半径。设计代理把描述转为参数，CAD 工具按零件模板完成[几何导出](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/tools/cad_tool.py#L37-L90)，生成 STEP 与 STL。后续程序从共享状态读取几何、材料和任务，写回[计算记录](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/main.py#L176-L211)。

|角色或工具|交付物|交接时要核对的内容|
|---|---|---|
|设计代理|零件类别、尺寸、任务条件|是否保留上轮失败原因及用户硬约束|
|CAD 工具|实体交换文件和网格文件|文件是否来自本轮参数，版本能否追溯|
|物理程序|总质量、推重比、载荷余量等|体积取自实体，还是通过参数估算|
|验证代理|判断、问题列表、修改建议|退出原因是通过、异常还是达到轮次上限|

[物理判据](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/agents/validator_agent.py#L507-L559)检查推重比、载荷可行性和结构结果。即使模型给出通过，只要已有工程指标未过检查，程序就能改判失败。[反馈与退出](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/main.py#L306-L356)把问题送回设计端，达到第三轮也会结束。下游应读取最终判定，避免把停止迭代记作通过。

[体积来源](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/tools/physics_engine.py#L492-L501)揭示了一个容易遗漏的差别。缺少 CAD 实体体积时，程序可以用简化几何估算。若要比较两轮减重效果，设计者应先核对两轮用的体积来源是否一致。

## 04　[Quadcopter Prop](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop/tree/64017d7efdd80ed0d62d8e22bdc9d0a849998780) 让不同方法在同一标准下竞争

螺旋桨优化器让提案角色探索新形状，变异角色修改已有候选，分析角色根据结果调整下轮搜索。[混合搜索](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop/blob/64017d7efdd80ed0d62d8e22bdc9d0a849998780/src/autoresearch/researcher.py#L261-L326)还会执行遗传变异和拉丁超立方采样。即使模型暂时不可用，程序也能产生候选，因此要记录每个方案的来源。

[评价函数](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop/blob/64017d7efdd80ed0d62d8e22bdc9d0a849998780/src/optimization/evaluate.py#L33-L97)先检查结构裕量、叶尖马赫数和共振等约束，再比较悬停效率、估计降噪量与推力。保留的折中方案中，没有另一个可行方案能在三项上都不差且至少一项更好。设计者再按产品用途取舍。

[首版结果](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop/blob/64017d7efdd80ed0d62d8e22bdc9d0a849998780/README.md#L368-L392)中的高效率候选靠近参数边界，作者注明分数来自快速解析模型。建议比较相同评价次数下，各生成方法贡献了多少可行且互不支配的方案，再对入选方案做独立仿真或试验。

# 一次仿真通过，能说明什么

## 05　[eljazari.ai](https://github.com/ezzhamed/eljazari.ai/tree/dc755c98d1effa87221eada9f38ea956ff4384a3) 让验收程序回看原始需求

这个项目把巡检任务拆成设计、选件、模型转换、代码生成和软件在环仿真。流程设置了[两次审查](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/apps/api/graph/workflow.py#L162-L245)，分别检查设计与任务代码。[验收程序](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/apps/api/pipelines/simulation_acceptance.py#L39-L135)还会核对机型身份、轨迹和最初请求，允许拒绝已执行完毕的任务。

## 从 48 条记录中分出模型和程序的贡献

按 2026 年 10 月第四轮[逐次记录](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/benchmarks/results/2026-10-26-v4/runs.jsonl#L1-L48)重新计数，并与项目的[第四轮汇总](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/benchmarks/results/2026-10-26-v4/report.md#L5-L16)交叉核对。16 条提示各运行 3 次。同一提示的重复运行不能视为独立的产品样本。

|任务类别|记录数|核对结果|
|---|---|---|
|支持的任务|21|20 次通过，1 次仿真验收失败|
|不可行的要求|15|15 次按预期被拒绝或阻止仿真|
|不支持的机型等|6|6 次按预期在选件阶段拒绝|
|表述有歧义|6|6 次均被接受，原基准不计分|

在支持且通过的 20 次中，14 次采用模型设计，6 次是在模型候选被拒绝后改用基准设计。后者占 30%。这个比例说明替代机制对该批次的贡献，无法据此推断两种设计方式谁更可靠。

## 追到一个具体失误

第 18 条记录要求在 12 m 高度往返。代码把航段的高度偏移叠加到原高度上，远端升至 24 m。模拟器执行了这段代码，任务结束，验收程序仍依据原请求拒绝结果。作者在[高度偏差](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/docs/BENCHMARK.md#L146-L155)中保留了原因和重试判断的局限。

另看 2026 年 12 月 23 日的[新版演示](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/docs/BENCHMARK.md#L21-L40)。屋顶巡检四旋翼携带 300 g 传感器，完成指定方形航线。作者说明这组演示中实际飞行的设计都采用了基准方案，新版本也未重跑完整基准。两个版本的结果应分开引用。

**研究启示**　逐次记下谁提出方案、谁替换方案、替换依据和最终验收对象。这能区分模型贡献、程序纠错与整套流程的表现。上述飞行均限于软件在环。

# 停靠站改图后，旧结论还有效吗

## 06　[Quiver Dock](https://github.com/thomasgarrison/quiver-dock-experiment/tree/399c7ba4462bd89a7a6ee2de332c89f5de35b128) 让不同角色有权推翻设计结论

PT3 停靠站的[首轮分工](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/colophon.html#L86-L106)让四个角色分别提出结构方案，三名评委从不同角度评分，并保留备选方案。进入 CAD 阶段后，建模者分别接受干涉、防风雨、外观和可制造性评审。[第二轮评审](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/colophon.html#L185-L205)记录了评分下降和达到轮次上限时仍未收敛的状态。

## 用同一批样本重测新旧开口

项目要求捕获率和桨叶接触次数分别达标。按作者公布的Rev-1 记录，固定站原开口在指定阵风工况下满足捕获率要求，却仍有 4 次桨叶碰到开口边缘。单看捕获率就会放过这个方案。见[失败工况](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/landing.html#L42-L66)。

|版本或对照|作者记录的结果|这一结果能支持什么|
|---|---|---|
|旧开口 2,500 mm|每 40,000 次出现 4 次接触|原几何未达到零接触要求|
|新开口 2,700 mm|同批样本中接触降至 0 次|在指定模型与样本下，扩大开口有效|
|退回旧开口|重新出现原先 4 次接触|变化可以追溯到几何条件|

[复算对照](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/landing.html#L74-L109)固定了误差模型、随机种子和抽样顺序。原先的四次接触，一次转为成功入位，三次变为横向偏离。这解释了为什么应同时报告接触、偏离和成功入位。可运输版本受宽度限制，单看几何依然未通过该项检查。

## 从变更记录追到未解决的问题

后续版本把导向槽斜面从 20° 调到 40°，但卡滞时的部分后果说明仍沿用旧角度。独立评审在[遗留风险](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/open-items.html#L64-L81)中要求重新计算，并补做卡滞姿态检查。改一处几何可能使多份既有结论同时过期。

复核Rev-2 的[物料清单](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/assets/bom/BOM-REV2.csv#L1-L130)得到 129 条记录，备注中有 19 条含 TODO-VERIFY。这个数只代表文字标记，不能当作缺陷数。该仓库主要提供设计网页、模型和清单，未据此认定已完成实机试验。

# 如何判断一个角色真的完成了任务

## 07　[InventAI](https://github.com/Sumeet1249/inventai/tree/61bcc4cc5706079a5b77483a75bc65689982ea04) 用折叠式桥检无人机检查交付物

项目的[产品简报](https://github.com/Sumeet1249/inventai/blob/61bcc4cc5706079a5b77483a75bc65689982ea04/README.md#L78-L94)提出折叠收纳、桥梁巡检和传感器集成等要求。[任务路由](https://github.com/Sumeet1249/inventai/blob/61bcc4cc5706079a5b77483a75bc65689982ea04/services/innovation-engine/orchestrator/graph.py#L8-L53)让规划角色决定下一步，再调用专利、研究、知识图谱、CAD、物理、商业和报告等节点。这个分工适合讨论概念阶段要收集哪些信息。

源码有多条路径。一个执行器会把服务异常写成替代状态，仍登记步骤已完成，见[异常返回](https://github.com/Sumeet1249/inventai/blob/61bcc4cc5706079a5b77483a75bc65689982ea04/services/innovation-engine/orchestrator/executor.py#L20-L46)。另一个[简化流程](https://github.com/Sumeet1249/inventai/blob/61bcc4cc5706079a5b77483a75bc65689982ea04/services/innovation-engine/workflow/master_workflow.py#L25-L54)只串联专利、CAD 和收尾节点，其中[模拟服务](https://github.com/Sumeet1249/inventai/blob/61bcc4cc5706079a5b77483a75bc65689982ea04/services/innovation-engine/orchestrator/service_tools.py#L15-L33)直接返回固定分数和模型编号。因而这条演示路径无法证明折叠机构已经建模并通过干涉检查。

若要将这个项目用于评审，建议要求 CAD 节点交付展开和收纳两个状态、同版本的几何文件及尺寸复核表。没有这些材料时，报告中只记录接口已调用，保留设计待验证状态。

## 七个案例共同指向的四个交接问题

|交接问题|案例中的具体风险|建议保留的记录|
|---|---|---|
|需求由谁解释|航拍任务中的“便携”无法直接测量|需求原话、量化方式和确认人|
|方案由谁提出|解析搜索或基准设计替代模型提案|候选编号、来源及替换理由|
|谁有权否决|模型通过，程序查出约束冲突|失败判据、使用的数据、退回节点|
|修改影响了什么|改图后仍在引用旧的计算结果|变更编号、受影响项及复核结论|

## 阅读顺序

研究人机分工，先读 eljazari.ai 的两处审查和失败记录。研究可编辑 CAD，先读 NemoClaw 的模型参数与物理判据。研究设计变更，优先看 Quiver Dock 的同样本复算和遗留问题。三个项目可以分别作为研究材料，不能直接按通过率排名。

# 研究方案　四旋翼机架改型

_以下为基于七个案例提出的研究方案，尚未实施。_

**研究问题**　设计者把航拍四旋翼机架改为巡检用途时，结构化交接记录能否减少换件后遗漏的复核项目？节省的返工时间能否抵消填写记录的成本？

## 只改变交接方式

选择两套难度相近的机架任务，给定原始模型、接口图、传感器尺寸和任务要求。两组使用相同模型版本、角色、工具、评审权限和时间上限。一组自由文本交接，另一组使用下表所列的结构化记录。参与者交叉完成不同题目，平衡任务与顺序。

|需求与来源|设计者交付|独立复核动作|失败后的处理|
|---|---|---|---|
|R1　载荷简报给出 300 g|传感器质量表与机架版本|对照质量单位与零件清单，重算质量|退回选型，标记旧质量表失效|
|R2　接口图修订|新版孔位参数和 STEP 文件|核对接口图版本、孔距和轴线|退回 CAD，重做装配检查|
|R3　携行要求|收纳外形与包络尺寸|由设计者先确认尺寸上限，再比较|未确认时保留待定|

## 怎样判断交接是否改善

主要指标为遗漏率，即专家预先列出的应复核项目中，交付时没有合格复核记录的比例。将“已检查但未通过”另列，避免把如实报告问题的人计为遗漏。若两名评审有分歧，记录分歧并复核。

同时记录首次交付用时、填写或阅读记录的时间、返工分钟数、错误接受数和替代方案占比。先用小样本检查任务难度与评分一致性，再按配对差异规划正式样本量。报告每项差异及不确定性，不预设结构化记录更好。

## 最小可交付成果

每轮保留原始简报、候选参数、CAD 版本、核验表和一次变更记录。保留一份已知接口不匹配的旧图，检查同一方法能否拦下旧图、放行修正后的新图。这一步可以检验复核方法是否真的能发现问题。

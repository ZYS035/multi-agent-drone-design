# 哪些多智能体项目能自己完成一轮产品设计？

[返回总目录](README.md) · [固定版本清单](projects.csv) · [源码行号索引](evidence.csv)

2026 年 12 月 25 日核查。**做机械产品先看双指夹爪，研究自动验收先看振荡器，研究结构与控制联合优化先看游泳机器人。** 三者都有从生成、检查到自动修改的代码路径。产出分别停在 CAD 装配、电路仿真和机器人仿真阶段。

## 怎样判断自动化程度

这里允许人在开始前给出目标、准备环境、选择模型和设置预算。启动后，程序应能自己提出方案、检查结果、决定返工或结束。多个角色可以使用同一个模型。仿真器、文件导出器和普通脚本不单独算作智能体。

| 产品与指定入口 | 机器负责做出的关键决定 | 查到的材料 | 人工参与和结论边界 |
| --- | --- | --- | --- |
| 08 双指夹爪 · `mac_assembly` | 改零件、改装配关系，还是退回重新分解 | 三件式夹爪需求、装配图工作流、检查与返工代码 | 未见逐轮人工审批。可降级或停止，缺少本次夹爪的完整合格报告 |
| 09 环形振荡器 · `easy_12.json` | 波形是否持续，失败后如何改网表 | 三级电路网表、响应图、仿真检查程序 | 未见逐轮人工审批。最终仍有模型评审，未覆盖流片 |
| 10 Swimmer · `env=swimmer` | 哪套机体和奖励函数组合进入下一轮 | 机体 XML、奖励函数、训练与评分程序 | 未见逐轮人工审批。只在模拟器内评价 |
| 11 矩形机翼 · `benchmark_case3.py` | 不收敛时是否采纳修改建议 | 原始任务、自动批准逻辑、结果字段 | 仅限指定基准。批准后可能改变原约束 |
| 12 太阳能净水装置 · `water + mas` | 评审后继续生成还是结束 | 需求、批处理入口、两份设计状态图 | 批处理默认关闭交互。产出属于概念设计 |
| 13 离心压缩机组件 · AI-CAD | 评审后交付、重做或暂停 | 作者跨两次会话的复盘和三对 STEP、STL 文件 | 宿主可转人工，单列对照 |

以下判断基于固定版本的源码和作者公开的产物。此次复核只读取文件和计数，未调用付费模型、执行生成代码、重跑仿真或制造样机。示例文件证明上游提供了可检查的材料，无法单独证明每一步都无人介入。运行入口用于定位代码，实际环境和费用见各上游说明。

## 一、启动后可自行检查与返工

### 08　Multi-Agent-CAD · 铰链式双指夹爪

**输入。** [夹爪需求](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/assembly_prompts/natural_language_benchmarks/01_hinged_twin_claw_gripper.md#L1-L10) 指定一块安装板和两只夹爪。[关节、碰撞与交付要求](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/assembly_prompts/natural_language_benchmarks/01_hinged_twin_claw_gripper.md#L49-L57) 给出两根转轴、每侧 ±25° 的范围，以及中立位铰接部位不能发生体积干涉等条件。通过 [命令行入口](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/README.md#L201-L215) 将完整文本传给 `MAC_ASSEMBLY_REQUEST`。

**怎样协作。** 分解智能体先确定需要哪些零件，配合规划智能体再确定转轴、偏置和限位。零件生成后，装配程序依照配合关系生成脚本。程序检查数量、对齐、干涉和运动范围，评审智能体综合这些结果决定下一步。参见 [各角色的职责](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/README.md#L70-L83) 和 [工作流及返工分支](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/graph_assembly.py#L934-L970)。

**值得借鉴。** 缺零件就重建对应零件，配合错误优先修配合，分解本身有误才推倒重来。这样可以保留已通过检查的部件。工作流也允许保留带警告的几何或停止。验收时应同时看状态、碰撞报告和关节定义，仅看到 STEP 文件还不够。参见 [失败分类](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/graph_assembly.py#L436-L464) 和 [降级交付规则](https://github.com/Pan-Chera/Multi-Agent-CAD/blob/fa279076cf412d90533144702f9b11bc953fa989/mac_assembly/README.md#L191-L199)。

### 09　SPICESurfing · 三级 CMOS 环形振荡器

**输入与产物。** [电路任务](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/tasks/easy_12.json#L1-L5) 要求三个反相器首尾相接。沿 [启动参数](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/main.py#L172-L188) 选择 `--task tasks/easy_12.json`。从 [示例网表](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/visualizations/easy_12.ckt#L1-L28) 中可数出 3 个 PMOS 和 3 个 NMOS，作者还提供了 [响应图](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/visualizations/easy_12_response.png)。

**怎样协作。** 生成智能体写 PySpice 脚本，优化智能体调用仿真并诊断失败原因，知识整理智能体提炼可复用经验。下一轮拿到之前的网表和修复意见。默认最多尝试 10 次，仍未通过时会报告失败。见 [三角色迭代](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/main.py#L15-L65)。

**值得借鉴。** 程序先用 [瞬态仿真](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/agents/optimizer.py#L426-L440) 检查输出是否变化，再做 [起振与衰减检查](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/agents/optimizer.py#L548-L563)。即使起初有波动，后半段摆幅低于前半段的四分之一也会被判为衰减。数值检查通过后仍有 [最终评审与诊断](https://github.com/fwilson12/SPICESurfing/blob/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55/agents/optimizer.py#L835-L857)。这套方法可用于区分“有输出”和“持续满足指标”，本例没有证明实际芯片在不同工况下都能工作。

### 10　Debate2Create · Swimmer 仿真游泳机器人

**输入与产物。** 将默认 Hopper 环境切换为 `env=swimmer`，保留 `debate.agent_mode=d2c`。[游泳任务](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/cfg/env/swimmer.yaml#L1-L4) 要求尽快向前运动。作者的 [机体 XML](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/baselines/swimmer/d2c/swimmer_modified.xml#L18-L38) 包含 3 段机体、2 个电机，还配有 [奖励函数](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/baselines/swimmer/d2c/reward_id0.py#L8-L29)。只渲染这组现成文件会跳过设计过程。

**怎样协作。** 设计角色先提出形态，控制角色批评方案并考虑奖励函数，综合角色修订机体。控制角色根据新机体重新生成奖励，随后统一训练和评分。见 [多智能体配置](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/cfg/config.yaml#L30-L39)、[形态提案与批评](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/src/debate.py#L1513-L1543)、[综合提案与新奖励](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/src/debate.py#L1569-L1589) 和 [批量训练](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/src/debate.py#L1620-L1636)。

**值得借鉴。** [保存优胜方案与反馈](https://github.com/kevinxqiu/debate2create/blob/bc4a24a51e0bc4bcb3e793032e801f84f1649bff/src/debate.py#L1800-L1827) 把机体、奖励、训练结果和评语一起保留，便于追查某轮表现为何变好。比较设计时应使用统一的外部任务指标。只看各方案自己定义的奖励值，可能把评分方法变化误当成性能提升。

## 二、需要指定自动运行入口

### 11　OpenAeroStruct LLM Agent · 矩形管梁机翼

[机翼原始约束](https://github.com/ideas-um/openaerostruct-llm-agent/blob/09336bd12e5816cd212ad5b83d35c560599ea803/src/benchmark_case3.py#L19-L26) 给定 12 米翼展、1.2 米弦长和 1,000 公里任务，限制迎角与管壁厚度，目标是降低油耗。代码生成智能体写分析脚本，[代码审计](https://github.com/ideas-um/openaerostruct-llm-agent/blob/09336bd12e5816cd212ad5b83d35c560599ea803/src/agent_logic.py#L437-L480) 检查脚本有没有擅自改变分析假设。优化不收敛时，收敛智能体可提出修改建议。

**只有指定基准采用这里核查的自动批准策略。** [常规交互入口](https://github.com/ideas-um/openaerostruct-llm-agent/blob/09336bd12e5816cd212ad5b83d35c560599ea803/README.md#L10-L13) 可能追问缺失信息。按 [案例入口与输出](https://github.com/ideas-um/openaerostruct-llm-agent/blob/09336bd12e5816cd212ad5b83d35c560599ea803/README.md#L136-L148) 选择 Case Study 3 后，程序会依照 [自动批准策略](https://github.com/ideas-um/openaerostruct-llm-agent/blob/09336bd12e5816cd212ad5b83d35c560599ea803/src/benchmark_case3.py#L425-L435) 接受收敛建议，并保存 [重试及修改记录](https://github.com/ideas-um/openaerostruct-llm-agent/blob/09336bd12e5816cd212ad5b83d35c560599ea803/src/benchmark_case3.py#L316-L345)。应把最终条件与原始要求逐项比较，分别记录原约束下的结果和放宽后的结果。这里只核实了程序如何记录结果，没有据此认定某个油耗值达标。

### 12　Agentic Engineering Design · 太阳能净水装置

按 [上游运行示例](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/README.md#L48-L55) 选择 `--system water --workflow mas`，同时给出模型类型、温度和运行次数。[净水装置需求](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/run_pipeline.py#L36-L49) 和 [批处理调用](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/run_pipeline.py#L80-L95) 将规格送入需求整理、方案生成、编码、反思、排序和监督流程。[多智能体图及交互开关](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/workflows/mas_workflow.py#L37-L80) 的 `interactive` 默认关闭，名为 `human` 的 [消息转发节点](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/agents/human.py#L9-L28) 本身读取已有消息，命令行询问仅在开启交互后执行。

**为什么只列为概念设计。** 同一个 `reasoning_t1.0_mas_run04` 目录里，[第一份快照](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/runs/20250616_125436_IDETC2025/reasoning_t1.0_mas_run04/DSG_1.json#L175-L179) 和 [第二份快照](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/runs/20250616_125436_IDETC2025/reasoning_t1.0_mas_run04/DSG_2.json#L295-L300) 都包含 8 个节点、0 条边，完成标记从假变成真。[过滤模块的验证计划](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/runs/20250616_125436_IDETC2025/reasoning_t1.0_mas_run04/DSG_2.json#L40-L71) 写的是待做的实验。[完成标记与回路](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/agents/supervisor.py#L101-L134) 由监督节点写入，无法证明接口完整、流量达标或水质合格。历史目录还包含 [其他任务的完成快照](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/runs/20250616_123520_IDETC2025/reasoning_t0.5_mas_run00/DSG_2.json#L1-L35)，内容涉及登录与任务管理，也有 [该快照的结束标记](https://github.com/SoheylM/agentic-eng-design/blob/a4d47ad5862f8ab9460db8bc036b1de5b58d6416/runs/20250616_123520_IDETC2025/reasoning_t0.5_mas_run00/DSG_2.json#L180-L183)。跨任务统计前应先核对产品身份。

## 三、能交付几何文件，但允许暂停等人处理

### 13　AI-CAD · 皮带驱动离心压缩机核心组件

[角色清单](https://github.com/ai-cad-labs/ai-cad/blob/578aed92f2856040f24e289f3155fe430eacfee8/README.md#L223-L238) 里有规划、CAD、几何验证、可制造性检查、修复与终审等职责。作者的 [原始复盘](https://github.com/ai-cad-labs/ai-cad-example-projects/blob/9e773e9151079a232d0098c1cc5e820c11c3138e/impeller_assembly/run_reflection.md#L22-L27) 报告了两次会话和 0.8 毫米的运行间隙，目标范围为 0.5 至 1.0 毫米。在配套仓库的 [零件目录](https://github.com/ai-cad-labs/ai-cad-example-projects/tree/9e773e9151079a232d0098c1cc5e820c11c3138e/impeller_assembly/assembly) 中，可找到叶轮、轴承座和一体式带轮轴各一份 STEP 与 STL。配套档案随案例引用，不重复计为设计项目。

**为什么保留对照。** [间隙与评审结果](https://github.com/ai-cad-labs/ai-cad/blob/578aed92f2856040f24e289f3155fe430eacfee8/README.md#L352-L377) 记载了设计意图与加工建议冲突的情形。[制造规则与误判](https://github.com/ai-cad-labs/ai-cad-example-projects/blob/9e773e9151079a232d0098c1cc5e820c11c3138e/impeller_assembly/run_reflection.md#L57-L67) 显示规则库选错加工方式，评审甚至数错叶片。几何测量可以纠正这种错误。该框架有明确的 [转人工与导出条件](https://github.com/ai-cad-labs/ai-cad/blob/578aed92f2856040f24e289f3155fe430eacfee8/.shared/agents/orchestrator/instructions.md#L409-L422)，另有 [输送轴的转人工案例](https://github.com/ai-cad-labs/ai-cad/blob/578aed92f2856040f24e289f3155fe430eacfee8/README.md#L424-L447)。即使存在实质性设计产物，也无法由此推出全程无人值守。

## 设计自己的多智能体流程时

1. **先固定验收条件。** 单独保存原始规格。任何放宽都生成一份条件变更记录，保留原问题的失败状态。
2. **把问题交回能修复它的角色。** 几何问题回到零件生成，装配问题回到配合规划，仿真不收敛先检查输入和求解设置。
3. **把停止原因写进结果。** 分开统计原要求通过、条件变更后通过、降级交付、次数耗尽和等待人工。每项结论附输入版本、检查程序、实际测量值及输出文件。
4. **复核原始产物。** 在资料库根目录按 [复核步骤](README.md#本地复核) 获取固定版本并运行 `recount.py`。它能检查索引、网表、机体与设计图快照，不会执行上游智能体。

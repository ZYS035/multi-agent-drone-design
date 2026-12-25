# 多智能体协作设计开发研究

按具体产品收录多智能体设计项目。当前共 **13 个项目**，覆盖机械装配、模拟电路、仿真机器人、机翼、净水装置和多旋翼无人机。每项保留原仓库、核查版本、设计思路及证据边界。

[自动设计案例分析](autonomous-design.md) · [无人机研究](analysis.md) · [无人机 Word 报告](report.docx) · [项目与版本](projects.csv) · [81 处源码和文档证据](evidence.csv)

## 第二辑　从需求到自动设计与检查

2026 年 12 月 25 日新增 6 项。优先看前 3 项，它们都有启动后可自行评估和返工的代码路径。第 4、5 项限定运行方式，第 6 项保留为可转人工的对照。点击 [逐项分析](autonomous-design.md) 查看运行入口、交付物和仍待验证的环节。

| 项目 | 产品 | 自动化范围 | 核查边界 | 固定版本 |
| --- | --- | --- | --- | --- |
| [Multi-Agent-CAD](https://github.com/Pan-Chera/Multi-Agent-CAD) | 铰链式双指夹爪 | 自动设计与检查 | 有需求、程序与演示索引，允许降级或停机，未验证实物 | [fa279076](https://github.com/Pan-Chera/Multi-Agent-CAD/tree/fa279076cf412d90533144702f9b11bc953fa989) |
| [SPICESurfing](https://github.com/fwilson12/SPICESurfing) | 三级 CMOS 环形振荡器 | 自动设计与检查 | 有网表和响应图，波形检查加模型评审，未验证流片 | [3c2f4d36](https://github.com/fwilson12/SPICESurfing/tree/3c2f4d36c4d238d0c38e70e46f08af2e30a8aa55) |
| [Debate2Create](https://github.com/kevinxqiu/debate2create) | Swimmer 仿真游泳机器人 | 自动设计与检查 | 有机体 XML 和奖励函数，仅覆盖仿真环境 | [bc4a24a5](https://github.com/kevinxqiu/debate2create/tree/bc4a24a51e0bc4bcb3e793032e801f84f1649bff) |
| [OpenAeroStruct LLM Agent](https://github.com/ideas-um/openaerostruct-llm-agent) | 12 米翼展矩形机翼 | 指定基准自动运行 | 仅 Case Study 3 自动批准调整，须对照原始约束 | [09336bd1](https://github.com/ideas-um/openaerostruct-llm-agent/tree/09336bd12e5816cd212ad5b83d35c560599ea803) |
| [Agentic Engineering Design](https://github.com/SoheylM/agentic-eng-design) | 太阳能净水装置 | 指定批处理自动运行 | 只到概念设计，示例完成标记不能证明净水效果 | [a4d47ad5](https://github.com/SoheylM/agentic-eng-design/tree/a4d47ad5862f8ab9460db8bc036b1de5b58d6416) |
| [AI-CAD](https://github.com/ai-cad-labs/ai-cad) | 皮带驱动离心压缩机核心组件 | 可转人工，单列对照 | 有零件文件，依赖宿主且可转人工，跨会话记录 | [578aed92](https://github.com/ai-cad-labs/ai-cad/tree/578aed92f2856040f24e289f3155fe430eacfee8) |

## 推荐其他产品

欢迎补充其他产品的开源案例，也欢迎纠错和建议移除失效条目。可以 [提交 Issue](https://github.com/ZYS035/multi-agent-drone-design/issues/new) 留下上游链接，也可以 Fork 本库后 [提交 Pull Request](https://github.com/ZYS035/multi-agent-drone-design/pulls) 供维护者审核。

建议说明具体产品、输入需求、至少两个角色怎样分工、启动后是否必须等人确认，以及设计文件、测试结果或自动返工的证据。请注明上游许可证和版本。仅收录原址、版本与自行撰写的介绍，避免复制无权分发的源码、图片和模型文件。

## 第一辑　多旋翼无人机与停靠站

2026 年 12 月 24 日核查 7 个独立 GitHub 项目，涵盖需求分解、选件、参数建模、仿真验收和停靠站变更，包含人机协同案例。[在线阅读中文分析](analysis.md) · [下载 Word 报告](report.docx)

### 建议先读的三个案例

- **人工审查和验收**。先看 [eljazari.ai 的逐次结果](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/benchmarks/results/2026-10-26-v4/runs.jsonl#L1-L48)。第四轮的 20 次受支持任务通过记录中，有 6 次使用了替代基准设计。
- **从参数到 CAD**。对照 [NemoClaw 的物理判据](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/agents/validator_agent.py#L507-L559)，看程序如何否决不满足约束的方案。
- **设计变更与复核**。读 [Quiver Dock 的新旧开口对照](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/landing.html#L74-L109)，分别统计碰撞、偏离与成功入位。

### 第一辑项目

点击项目名查看上游最新内容，点击版本号查看本次分析依据的固定提交。

| 项目 | 实体产品 | 协作方式 | 使用证据时的限制 | 固定版本 |
| --- | --- | --- | --- | --- |
| [DroneForge AI](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor) | 航拍四旋翼整机 | 用统一需求表组织专业分工，按故障类型返工 | 17 个图节点，未核实样例机达标 | [0d26991b](https://github.com/AKSHAY-RSOL/LLM-ML_DroneConstructor/tree/0d26991bb1db225507899ebd1b2a17951ae65774) |
| [OpenForge](https://github.com/globalhawk04/OpenForge) | 牧场巡检无人机 | 分开自制与采购，多模态补全零件参数 | 无匹配时仍可返回首项 | [0fee93e5](https://github.com/globalhawk04/OpenForge/tree/0fee93e55ee8330a7129d48940f769fe63a9a10d) |
| [NemoClaw](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion) | 四旋翼机架、桨及电机座 | 参数驱动 CAD，工程计算可否决模型判断 | 迭代结束与合格有区别，体积可为估值 | [56f280f9](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/tree/56f280f9a6c13fe6d3598d380c32f454a7bb1577) |
| [Quadcopter Prop](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop) | 四旋翼螺旋桨 | 多角色提出候选，解析模型筛出多目标折中解 | 首版为解析估计，仍需独立验证 | [64017d7e](https://github.com/ostenjap/LLM-Agent-generated-Quadcopter-Prop/tree/64017d7efdd80ed0d62d8e22bdc9d0a849998780) |
| [eljazari.ai](https://github.com/ezzhamed/eljazari.ai) | 屋顶巡检四旋翼 | 人工审查设计与代码，再用仿真遥测核对原始要求 | 区分基准替代和模型原案，限软件在环 | [dc755c98](https://github.com/ezzhamed/eljazari.ai/tree/dc755c98d1effa87221eada9f38ea956ff4384a3) |
| [Quiver Dock](https://github.com/thomasgarrison/quiver-dock-experiment) | PT3 无人机停靠站 | 并行提案与独立评审，旧版本回归对照 | 设计档案，仍有跨版本未决项 | [399c7ba4](https://github.com/thomasgarrison/quiver-dock-experiment/tree/399c7ba4462bd89a7a6ee2de332c89f5de35b128) |
| [InventAI](https://github.com/Sumeet1249/inventai) | 折叠式桥梁巡检四旋翼 | 将专利、研究、建模、仿真和商业分析串联 | 架构对照，部分路径含模拟返回 | [61bcc4cc](https://github.com/Sumeet1249/inventai/tree/61bcc4cc5706079a5b77483a75bc65689982ea04) |

## 本地复核

使用 Git 和 Python 3.9 或更高版本，在下载的资料库根目录依次运行两条命令。第一条从各项目原址获取指定提交，跳过已有内容的目录。第二条核对版本和文件行号，并按原始记录重新计数。两个脚本均无需安装第三方 Python 包，也不执行上游工程代码。

```sh
python fetch_projects.py
python recount.py
```

预期读到 13 个项目和 81 处证据。第一辑包括 16 条提示的 48 次记录和 129 条物料记录。支持类任务 21 次，20 次通过。物料清单有 19 条备注含 TODO-VERIFY。见 [第一辑分析](analysis.md) 第 4、5 节。

第二辑还会读到振荡器的 3 个 PMOS 和 3 个 NMOS、Swimmer 的 3 段机体和 2 个电机，以及净水装置两份各有 8 个节点、0 条边的快照。获取脚本跳过 Git LFS 大文件内容，复核不依赖这些二进制素材。

本库收录索引、固定版本指针与原创分析。上游作品的许可各自独立，复用前请核对对应版本。Quiver Dock 未见独立许可证，InventAI 的 LICENSE 为空。公开可读不代表可以自由再分发。本次核查没有重跑模型、流体仿真或实物试验。

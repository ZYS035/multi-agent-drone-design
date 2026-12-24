# 多智能体协作设计开发研究
以民用多旋翼无人机为主线，收录 7 个独立 GitHub 项目。可从需求分解追到选件、参数建模、方案筛选、仿真验收和停靠站变更。版本固定于 2026 年 12 月 24 日核查时的提交。

[在线阅读中文分析](analysis.md)　[下载 Word 报告](report.docx)　[项目与版本清单](projects.csv)　[38 处文件与行号](evidence.csv)

## 建议先读的三个案例

- **人工审查和验收**。先看 [eljazari.ai 的逐次结果](https://github.com/ezzhamed/eljazari.ai/blob/dc755c98d1effa87221eada9f38ea956ff4384a3/benchmarks/results/2026-10-26-v4/runs.jsonl#L1-L48)。第四轮的 20 次受支持任务通过记录中，有 6 次使用了替代基准设计。
- **从参数到 CAD**。对照 [NemoClaw 的物理判据](https://github.com/himsjukebox/NemoClaw-Virtual-Twin-Companion/blob/56f280f9a6c13fe6d3598d380c32f454a7bb1577/agents/validator_agent.py#L507-L559)，看程序如何否决不满足约束的方案。
- **设计变更与复核**。读 [Quiver Dock 的新旧开口对照](https://github.com/thomasgarrison/quiver-dock-experiment/blob/399c7ba4462bd89a7a6ee2de332c89f5de35b128/landing.html#L74-L109)，分别统计碰撞、偏离与成功入位。

## 收录项目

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

预期读到 7 个项目、38 处证据、16 条提示的 48 次记录和 129 条物料记录。支持类任务 21 次，20 次通过。物料清单有 19 条备注含 TODO-VERIFY。详见分析文档第 4、5 节。

本库收录索引、固定版本指针与原创分析。上游作品的许可各自独立，复用前请核对对应版本。Quiver Dock 未见独立许可证，InventAI 的 LICENSE 为空。公开可读不代表可以自由再分发。本次核查没有重跑模型、流体仿真或实物试验。

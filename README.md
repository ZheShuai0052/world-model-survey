# World Models for Decision-Making: A Cross-Domain Survey

**世界模型论文导航** · 363 works across seven application domains. Browse by what a world model does for a decision, or start with the environment where the agent acts.

[第一次读世界模型？从这里开始 · Start here](START-HERE.md)　|　[完整论文目录 · All works](CATALOG.md)　|　[Figure 2 路线图 · Roadmap](ROADMAP.md)　|　[背景与评测 · Background](CONTEXT.md)

## 从研究问题出发 · Browse by function

读一篇论文时，可以先问模型交给智能体的是什么：当前状态、可能的未来、任务知识，还是选择或改进行为的依据？同一篇论文可以回答多个问题。

| 4E function | Guiding question | Subcategories / 子类 |
|---|---|---|
| [Encode · 表征当前世界](taxonomy/encode.md) | What information about the present does the agent keep? | [Latent Code](taxonomy/encode.md#latent-code) · [Feature Map](taxonomy/encode.md#feature-map) · [Token Embedding](taxonomy/encode.md#token-embedding) |
| [Envision · 推演可能未来](taxonomy/envision.md) | What future can the model predict or simulate? | [Forecasting](taxonomy/envision.md#forecasting) · [Simulation](taxonomy/envision.md#simulation) · [Counterfactual](taxonomy/envision.md#counterfactual) |
| [Evoke · 形成和修订任务知识](taxonomy/evoke.md) | What can the agent infer, revise or retrieve about the task? | [Reasoning](taxonomy/evoke.md#reasoning) · [Reflecting](taxonomy/evoke.md#reflecting) · [Enriching](taxonomy/evoke.md#enriching) |
| [Evaluate · 评估行动与改进行为](taxonomy/evaluate.md) | How does model feedback change a decision? | [Inner-Loop Assessment and Optimization](taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Outer-Loop Self-Improvement](taxonomy/evaluate.md#outer-loop-self-improvement) |

## 从应用领域出发 · Browse by domain

点击领域名称可看该领域的全部论文，点击数字可看同时带有该领域和功能标签的工作。例如，想看自动驾驶中如何模拟候选动作，就点驾驶一行的 Envision。Counts are distinct works per cell. A work can appear in more than one cell.

| Domain / 领域 | Encode | Envision | Evoke | Evaluate | All |
|---|---:|---:|---:|---:|---:|
| [Robotics and Embodied AI · 机器人与具身智能](domains/robotics.md) | [44](domains/robotics.md#encode) | [68](domains/robotics.md#envision) | [25](domains/robotics.md#evoke) | [41](domains/robotics.md#evaluate) | 139 |
| [Autonomous Driving and Transportation · 自动驾驶与交通](domains/driving.md) | [15](domains/driving.md#encode) | [31](domains/driving.md#envision) | [12](domains/driving.md#evoke) | [17](domains/driving.md#evaluate) | 71 |
| [GUI, Web, and Software Agents · GUI、网页与软件智能体](domains/software-agents.md) | [3](domains/software-agents.md#encode) | [8](domains/software-agents.md#envision) | [4](domains/software-agents.md#evoke) | [11](domains/software-agents.md#evaluate) | 17 |
| [Games and Virtual Environments · 游戏与虚拟环境](domains/games.md) | [17](domains/games.md#encode) | [32](domains/games.md#envision) | [13](domains/games.md#evoke) | [24](domains/games.md#evaluate) | 50 |
| [Scientific Discovery and Engineering · 科学发现与工程](domains/science.md) | [21](domains/science.md#encode) | [32](domains/science.md#envision) | [8](domains/science.md#evoke) | [10](domains/science.md#evaluate) | 57 |
| [Digital Twins, Smart Cities, and Built Environments · 数字孪生、智慧城市与建成环境](domains/digital-twins.md) | [5](domains/digital-twins.md#encode) | [8](domains/digital-twins.md#envision) | [2](domains/digital-twins.md#evoke) | [11](domains/digital-twins.md#evaluate) | 22 |
| [Social, Economic, and Multi-Agent Worlds · 社会、经济与多智能体世界](domains/multi-agent.md) | [5](domains/multi-agent.md#encode) | [11](domains/multi-agent.md#envision) | [8](domains/multi-agent.md#evoke) | [5](domains/multi-agent.md#evaluate) | 18 |

## 收录范围 · Coverage

The index follows the survey materials dated 3 December 2026. It includes **113** works cited in the manuscript, **13** additional works in the Figure 2 companion index, and **237** further readings from the bibliography and research collection. The complete catalog counts each work once.

正文的比较表、专题讨论和 Figure 2 提供分类依据，调研底稿补充扩展阅读的标签。诊断研究和相关背景资料保留各自的阅读角色。逐条分类依据及章节号见 [分类数据](data/classifications.json)，题名、年份、来源及原文入口见 [论文数据](data/papers.json)。

To update the reading lists, edit the two JSON files and run `python tools/build_index.py`.

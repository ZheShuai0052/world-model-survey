# 世界模型从哪里读？ · A first reading path

初读一篇世界模型论文时，可以先画三格：模型收到了什么信息？它产生了什么？谁在什么时候使用这个结果？沿着这条线读下面三篇，再选一个最熟悉的领域。

Start by tracing one decision through each paper. What information goes into the model? What comes out? Who uses that output, and when? Read the three examples below, then pick a domain you know.

## 用三篇论文理解 4E · Three papers that explain the 4E taxonomy

| 论文 · Paper | 沿着一次决策读 | What to trace |
| --- | --- | --- |
| [PlaNet](https://proceedings.mlr.press/v97/hafner19a.html) | 看智能体从图像推断当前状态（Encode），模拟几组动作（Envision），再按预测回报选择当前动作（Evaluate 内环）。如果只给一张图，它会缺少哪些历史信息？ | Follow the path from images to a latent state, then through imagined action sequences to the planner’s choice. What does the agent need to remember from earlier frames? |
| [Dreamer](https://arxiv.org/abs/1912.01603) | 同样在潜空间里想象未来，这次想象轨迹用来训练策略和价值函数（Evaluate 外环）。训练完成后，谁来选择下一步动作？ | Identify what the imagined trajectories train. When the agent interacts with the environment again, which learned component supplies the action? |
| [WorldCoder](https://arxiv.org/abs/2402.12275) | 看一次环境交互如何促使智能体改写可执行规则（Evoke）。遇到新目标时，规划器又如何用这些规则推演动作后果（Envision）？ | Find an interaction that prompts a change to the executable rules. How can the planner reuse the revised rules to explore actions for a new goal? |

## 从自己的领域开始 · Pick a domain

同一行的两篇文章给出两种具体任务。读完摘要和主要实验，试着用最后一列的问题解释两者各自验证了什么。

Read the abstract and main experiment of the two papers in one row. Use the question to identify what each experiment establishes.

| 领域 · Domain | 两篇原文 · Read together | 阅读问题 · What to look for |
| --- | --- | --- |
| 机器人与具身智能 · Robotics & embodied AI | [DINO-WM](https://proceedings.mlr.press/v267/zhou25t.html) · [DayDreamer](https://proceedings.mlr.press/v205/wu23c.html) | 给出目标图像时如何规划动作？在真机上，想象经验如何训练策略？<br>How does one plan toward a goal image? How does the other use imagination to train a policy on a physical robot? |
| 自动驾驶与交通 · Driving & transportation | [OccWorld](https://arxiv.org/abs/2311.16038) · [DriveArena](https://arxiv.org/abs/2408.00415) | 预测交通场景中未来被占用的空间，与让驾驶策略在仿真里持续行动，分别可以检验什么？<br>What can future occupancy tell us? What else can we measure when the driving policy acts repeatedly in a simulator? |
| 图形界面、网页与软件智能体 · GUI, web & software agents | [Web Agents with World Models](https://arxiv.org/abs/2410.13232) · [WebEvolver](https://arxiv.org/abs/2504.21024) | 预测点击后的页面变化，怎样帮助选择当前操作？多步生成的浏览记录又怎样成为训练数据？<br>How can a predicted page change guide a click? How can a sequence of imagined interactions become training data? |
| 游戏与虚拟环境 · Games & virtual environments | [IRIS](https://arxiv.org/abs/2209.00588) · [Genie](https://arxiv.org/abs/2402.15391) | 玩 Atari 的得分和生成环境对动作的响应，各自衡量了什么能力？<br>What does an Atari score measure? What does a generated environment’s response to an action measure? |
| 科学发现与工程 · Science & engineering | [GraphCast](https://arxiv.org/abs/2212.12794) · [MolWorld](https://arxiv.org/abs/2605.08954) | 天气预测用什么观测检验？优化分子性质时，什么信息会改变下一次选择？<br>What observations can check a weather forecast? What information guides the next choice in molecular optimization? |
| 数字孪生、智慧城市与建成环境 · Digital twins, cities & built environments | [CityGPT](https://arxiv.org/abs/2406.13948) · [ThermoForce](https://arxiv.org/abs/2607.03942) | 地图与出行经验怎样支持空间推理？测试楼宇空调控制时，哪些量体现了舒适度和能耗的取舍？<br>How do maps and travel experience support spatial reasoning? Which measurements capture the comfort–energy trade-off in simulated building control? |
| 社会、经济与多智能体世界 · Social, economic & multi-agent worlds | [PIANIST](https://arxiv.org/abs/2411.15998) · [SocioVerse](https://arxiv.org/abs/2504.10157) | 信息不完整时，玩家怎样推演下一步？模拟一群人时，用什么真实统计量核对结果？<br>How does a player search for a move with hidden information? Which observed statistics can check a simulated population’s responses? |

想横向比较时，选两篇**同属一个 4E 子类、应用领域不同**的论文。例如，比较 PlaNet 和网页智能体如何在执行前给候选动作打分。找到各自的评分信号后，再看论文用什么任务结果检验这套评分。[返回论文索引](README.md)

For a cross-domain comparison, pick two papers in the same 4E subcategory. For example, PlaNet and the web agent both score candidate actions before execution. Identify each scoring signal and the task outcome used to test it. [Browse the paper index](README.md)

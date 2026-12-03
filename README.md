# World Models for Decision-Making: A Cross-Domain Survey

**434 papers · 4 functions · 11 subcategories · 7 application domains**

一个机器人如何从图像判断当前状态，推演不同动作的后果，再决定下一步？用 **4E** 追踪世界模型在决策中承担的功能，或选择一个应用领域，直接比较解决相似问题的论文。

[双语入门导读 · Start here](START-HERE.md) · [4E 论文清单](#4e-taxonomy) · [应用领域论文清单](#applications) · [研究路线图](ROADMAP.md) · [去重总目录](CATALOG.md) · [学术插图 · Figures](figures/README.md)

## Contents

点击功能、子类或领域名称可跳到对应清单。各组按论文首次公开年月从早到晚排列，同月按题名字母顺序排列。点击日期可核对来源，点击题名可阅读原文。

| 4E function | Guiding question | Subcategories / 子类 |
|---|---|---|
| [Encode · 表征当前世界](#encode) | What information about the present does the agent keep? | [Latent Code](#latent-code) · [Feature Map](#feature-map) · [Token Embedding](#token-embedding) |
| [Envision · 推演可能未来](#envision) | What future can the model predict or simulate? | [Forecasting](#forecasting) · [Simulation](#simulation) · [Counterfactual](#counterfactual) |
| [Evoke · 形成和修订任务知识](#evoke) | What can the agent infer, revise or retrieve about the task? | [Reasoning](#reasoning) · [Reflecting](#reflecting) · [Enriching](#enriching) |
| [Evaluate · 评估行动与改进行为](#evaluate) | How does model feedback change a decision? | [Inner-Loop Assessment and Optimization](#inner-loop-assessment-and-optimization) · [Outer-Loop Self-Improvement](#outer-loop-self-improvement) |

按领域阅读时，点击左列可查看该领域的研究任务和论文；点击数字可打开该领域与对应 4E 功能的交叉清单。

| Application / 应用领域 | Encode | Envision | Evoke | Evaluate | All |
|---|---:|---:|---:|---:|---:|
| [Robotics and Embodied AI · 机器人与具身智能](#robotics-and-embodied-ai) | [50](domains/robotics.md#encode) | [85](domains/robotics.md#envision) | [26](domains/robotics.md#evoke) | [59](domains/robotics.md#evaluate) | 172 |
| [Autonomous Driving and Transportation · 自动驾驶与交通](#autonomous-driving-and-transportation) | [15](domains/driving.md#encode) | [43](domains/driving.md#envision) | [13](domains/driving.md#evoke) | [21](domains/driving.md#evaluate) | 86 |
| [GUI, Web, and Software Agents · GUI、网页与软件智能体](#gui-web-and-software-agents) | [4](domains/software-agents.md#encode) | [18](domains/software-agents.md#envision) | [6](domains/software-agents.md#evoke) | [15](domains/software-agents.md#evaluate) | 28 |
| [Games and Virtual Environments · 游戏与虚拟环境](#games-and-virtual-environments) | [16](domains/games.md#encode) | [40](domains/games.md#envision) | [13](domains/games.md#evoke) | [31](domains/games.md#evaluate) | 60 |
| [Scientific Discovery and Engineering · 科学发现与工程](#scientific-discovery-and-engineering) | [22](domains/science.md#encode) | [43](domains/science.md#envision) | [8](domains/science.md#evoke) | [14](domains/science.md#evaluate) | 68 |
| [Digital Twins, Smart Cities, and Built Environments · 数字孪生、智慧城市与建成环境](#digital-twins-smart-cities-and-built-environments) | [5](domains/digital-twins.md#encode) | [11](domains/digital-twins.md#envision) | [2](domains/digital-twins.md#evoke) | [15](domains/digital-twins.md#evaluate) | 28 |
| [Social, Economic, and Multi-Agent Worlds · 社会、经济与多智能体世界](#social-economic-and-multi-agent-worlds) | [6](domains/multi-agent.md#encode) | [14](domains/multi-agent.md#envision) | [11](domains/multi-agent.md#evoke) | [8](domains/multi-agent.md#evaluate) | 27 |

[背景与评测论文](CONTEXT.md) · [评测基准与工具](#evaluation-benchmarks)

方法论文的 4E 标签对应其机制。基准标签对应测量能力或提供的交互接口，综述标签对应其讨论的功能，工具标明支持用途。应用任务沿用第 8 章的小节，补充主题单独注明。各组也收录来自调研底稿的相关论文。

**文献来源（2026-12-03）**　正文引用 193 篇，综述路线图另收 13 篇，参考文献库和调研底稿补充 228 篇。跨类论文在各相关位置展示，总数按论文去重。

**发表记录（2026-12-03）**　281 篇有可追溯的会刊、会议日程或书目记录，6 篇采用作者披露的会场信息，147 篇目前仅核实到预印本。点击会刊名可查看依据。

**首次公开年月**　同一工作的预印本、公开审稿稿件、作者公开的技术报告和正式论文合并计数，取可核实的最早公开时间。arXiv 采用 v1 提交年月。会刊栏单列正式发表或接收年份。Workshop 和 Findings 单独标明。

2026 年首次公开的论文有 182 篇。其中 69 篇有会刊、会议日程或书目记录，3 篇有作者披露的会场信息，110 篇目前仅核实到预印本。

<details>
<summary>按首次公开年月统计 · Monthly counts (one entry per paper)</summary>

| Year | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1990 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1996 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2001 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 2007 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2011 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2015 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| 2016 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 |
| 2017 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| 2018 | 0 | 2 | 1 | 2 | 1 | 1 | 0 | 0 | 0 | 2 | 1 | 2 | 12 |
| 2019 | 0 | 0 | 1 | 0 | 2 | 3 | 0 | 1 | 1 | 1 | 2 | 2 | 13 |
| 2020 | 1 | 2 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 3 | 3 | 2 | 14 |
| 2021 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 2 | 0 | 2 | 0 | 1 | 11 |
| 2022 | 1 | 1 | 1 | 0 | 1 | 2 | 0 | 0 | 1 | 5 | 0 | 1 | 13 |
| 2023 | 3 | 1 | 1 | 1 | 3 | 1 | 2 | 1 | 3 | 8 | 5 | 1 | 30 |
| 2024 | 0 | 4 | 2 | 3 | 6 | 6 | 1 | 3 | 3 | 13 | 4 | 8 | 53 |
| 2025 | 10 | 2 | 7 | 9 | 11 | 11 | 4 | 5 | 5 | 16 | 4 | 11 | 95 |
| 2026 | 6 | 23 | 19 | 11 | 22 | 23 | 14 | 15 | 11 | 4 | 20 | 14 | 182 |

</details>

Select a paper title for the version used in the survey, or a venue name for the publication record, conference program or acceptance evidence. *Author-reported* marks a venue documented by the authors. A preprint label means this index has yet to verify a formal venue. The first author corresponds to the linked manuscript.

## 4E Taxonomy

### Encode

**表征当前世界** · What information about the present does the agent keep? · 109 works

#### Latent Code

潜在编码 · Compress observations and history into an updatable state.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [1996-02](https://cs.brown.edu/research/pubs/techreports/reports/96/cs96-08.pdf) | [Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) · Foundations and theory | Leslie Pack Kaelbling | [Artificial Intelligence 1998](https://doi.org/10.1016/S0004-3702(98)00023-X) |
| [2001-12](https://www.cs.cmu.edu/Groups/NIPS/NIPS2001/brochure.pdf) | [Predictive Representations of State](https://papers.neurips.cc/paper/1983-predictive-representations-of-state.pdf) · Foundations and theory | Michael L. Littman | [NeurIPS 2001](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) |
| [2018-02](https://arxiv.org/abs/1802.07740v1) | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | [ICML 2018](https://proceedings.mlr.press/v80/rabinowitz18a.html) |
| [2018-03](https://arxiv.org/abs/1803.10122v1) | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | [NeurIPS 2018](https://proceedings.neurips.cc/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) |
| [2018-11](https://arxiv.org/abs/1811.04551v1) | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | [ICML 2019](https://proceedings.mlr.press/v97/hafner19a.html) |
| [2019-11](https://arxiv.org/abs/1911.08265v1) | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | [Nature 2020](https://www.nature.com/articles/s41586-020-03051-4) |
| [2019-12](https://arxiv.org/abs/1912.01603v1) | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1737) |
| [2020-11](https://arxiv.org/abs/2011.06619v1) | **LILI** · [Learning Latent Representations to Influence Multi-Agent Interaction](https://arxiv.org/abs/2011.06619) | Annie Xie | [CoRL 2020](https://proceedings.mlr.press/v155/xie21a.html) |
| [2020-12](https://arxiv.org/abs/2012.14228v1) | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv preprint |
| [2021-10](https://arxiv.org/abs/2110.14565v1) | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | Fei Deng | [ICML 2022](https://proceedings.mlr.press/v162/deng22a.html) |
| [2022-10](https://arxiv.org/abs/2210.04017v1) | [Enhance Sample Efficiency and Robustness of End-to-End Urban Autonomous Driving via Semantic Masked World Model](https://doi.org/10.1109/TITS.2024.3400227) | Zeyu Gao | [IEEE Transactions on Intelligent Transportation Systems 2024](https://doi.org/10.1109/TITS.2024.3400227) |
| [2023-01](https://arxiv.org/abs/2301.04104v1) | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | [Nature 2025](https://doi.org/10.1038/s41586-025-08744-2) |
| [2023-07](https://doi.org/10.15607/rss.2023.xix.012) | [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | Russell Mendonca | [RSS 2023](https://doi.org/10.15607/RSS.2023.XIX.012) |
| [2023-10](https://openreview.net/forum?id=Oxh5CstDJU) | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18722) |
| [2024-02](https://arxiv.org/abs/2402.15391v1) | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | [ICML 2024](https://proceedings.mlr.press/v235/bruce24a.html) |
| [2024-07](https://arxiv.org/abs/2407.05679v1) | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | Yumeng Zhang | arXiv preprint |
| [2024-08](https://arxiv.org/abs/2408.14837v1) | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | Dani Valevski | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29770) |
| [2024-10](https://openreview.net/forum?id=lfRYzd8ady) | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | Aidan Scannell | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28506) |
| [2025-01](https://arxiv.org/abs/2501.14622v1) | [ACT-JEPA: Novel Joint-Embedding Predictive Architecture for Efficient Policy Representation Learning](https://arxiv.org/abs/2501.14622) | Aleksandar Vujinovic | [IEEE Access 2026](https://doi.org/10.1109/ACCESS.2026.3696039) |
| [2025-01](https://arxiv.org/abs/2501.03575v1) | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv preprint |
| [2025-01](https://arxiv.org/abs/2501.10116v1) | [GAWM: Global-Aware World Model for Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2501.10116) | Zifeng Shi | arXiv preprint |
| [2025-01](https://arxiv.org/abs/2501.09781v1) | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ren_VideoWorld_Exploring_Knowledge_Learning_from_Unlabeled_Videos_CVPR_2025_paper.html) |
| [2025-03](https://arxiv.org/abs/2503.01411v1) | [Learning Actionable World Models for Industrial Process Control](https://arxiv.org/abs/2503.01411) | Peng Yan | [IEEE Swiss Conference on Data Science 2025](https://ieeexplore.ieee.org/document/11081488) |
| [2025-05](https://arxiv.org/abs/2505.19785v1) | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | [KDD 2026](https://doi.org/10.1145/3770854.3780292) |
| [2025-09](https://arxiv.org/abs/2509.24527v1) | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=UPHlqbZFZB) | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | Yichao Shen | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html) |
| [2025-12](https://arxiv.org/abs/2512.08029v1) | [CLARITY: Medical World Model for Guiding Treatment Decisions by Simulating Context-Aware Disease Trajectories](https://arxiv.org/abs/2512.08029) | Tianxingjian Ding | [ECCV 2026](https://doi.org/10.1007/978-3-032-37038-9_12) |
| [2026-02](https://arxiv.org/abs/2602.15922v1) | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | Seonghyeon Ye | [CoRL 2026](https://openreview.net/forum?id=Bshs9HDDiu) |
| [2026-03](https://arxiv.org/abs/2603.19312v1) | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150076) |
| [2026-03](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1) | [Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1) | Guohui Chuai | bioRxiv preprint |
| [2026-03](https://arxiv.org/abs/2603.10527v1) | [World Model for Battery Degradation Prediction Under Non-Stationary Aging](https://arxiv.org/abs/2603.10527) | Kai Chin Lim | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2605.00078v1) | [Being-H0.7: A Latent World-Action Model from Egocentric Videos](https://arxiv.org/abs/2605.00078) | Hao Luo | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149267) |
| [2026-04](https://arxiv.org/abs/2604.18058v1) | [Sonata: A Hybrid World Model for Inertial Kinematics under Clinical Data Scarcity](https://arxiv.org/abs/2604.18058) | Blaise Delaney | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.28111v1) | [Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction](https://arxiv.org/abs/2605.28111) | Mufan Qiu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.21963v1) | [ChronoMedicalWorld: A Medical World Model for Learning Patient Trajectories from Longitudinal Care Data](https://arxiv.org/abs/2605.21963) | Jiangyuan Wang | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.06337v1) | [Earth-o1: A Grid-free Observation-native Atmospheric World Model](https://arxiv.org/abs/2605.06337) | Junchao Gong | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.17580v1) | [ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation](https://arxiv.org/abs/2605.17580) | Zhikang Chen | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.07079v1) | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | Xinyu Zhang | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148146) |
| [2026-05](https://arxiv.org/abs/2605.18303v1) | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv preprint |
| [2026-06](https://openreview.net/forum?id=YQmrP0zjmh) | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | [ICML 2026](https://proceedings.mlr.press/v306/jiang26ae.html) |
| [2026-06](https://arxiv.org/abs/2606.30534v1) | [Orca: The World is in Your Mind](https://arxiv.org/abs/2606.30534) | Yihao Wang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.16076v1) | [Phys-JEPA: Physics-Informed Latent World Models for Multivariate Time-Series Forecasting](https://arxiv.org/abs/2606.16076) | Weizhi Nie | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.13651v1) | [From Surface Forecasting to Observability Forecasting: A Latent World Model for Cloud-Aware EO Monitoring](https://arxiv.org/abs/2607.13651) | Mohanad Albughdadi | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.03701v1) | [LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipulation](https://arxiv.org/abs/2608.03701) | Fan Yang | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.17542v1) | [No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models](https://arxiv.org/abs/2608.17542) | Jack Boylan | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.32921v1) | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.20377v1) | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.10464v1) | [Semigroup-JEPA: Latent Dynamics Consistency for Zero-Shot Physics Generalization](https://arxiv.org/abs/2609.10464) | Andy Zeyi Liu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32776v1) | [Learning World Models through Contrastive Identification of Actions](https://arxiv.org/abs/2611.32776) | Hayeong Lee | arXiv preprint |

#### Feature Map

特征图 · Keep spatial correspondence between the representation and the scene.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2022-06](https://arxiv.org/abs/2206.14244v1) | **MWM** · [Masked World Models for Visual Control](https://proceedings.mlr.press/v205/seo23a.html) | Younggyo Seo | [CoRL 2022](https://proceedings.mlr.press/v205/seo23a.html) |
| [2023-01](https://arxiv.org/abs/2301.08243v1) | **I-JEPA（表征学习先驱）** · [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243) · Representation precursor | Mahmoud Assran | [CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Assran_Self-Supervised_Learning_From_Images_With_a_Joint-Embedding_Predictive_Architecture_CVPR_2023_paper.html) |
| [2023-02](https://arxiv.org/abs/2302.02408v1) | [Multi-View Masked World Models for Visual Robotic Manipulation](https://proceedings.mlr.press/v202/seo23a.html) | Younggyo Seo | [ICML 2023](https://proceedings.mlr.press/v202/seo23a.html) |
| [2023-08](https://arxiv.org/abs/2308.07234v1) | [UniWorld: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) | Chen Min | arXiv preprint |
| [2024-02](https://arxiv.org/abs/2404.08471v1) | **V-JEPA（表征学习先驱）** · [Revisiting Feature Prediction for Learning Visual Representations from Video](https://openreview.net/forum?id=QaCCuDfBk2) · Representation precursor | Adrien Bardes | [TMLR 2024](https://openreview.net/forum?id=QaCCuDfBk2) |
| [2024-05](https://arxiv.org/abs/2405.04390v1) | [DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://arxiv.org/abs/2405.04390) | Chen Min | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Min_DriveWorld_4D_Pre-trained_Scene_Understanding_via_World_Models_for_Autonomous_CVPR_2024_paper.html) |
| [2024-10](https://openreview.net/forum?id=GARbxyCV13) | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | [ICML 2025](https://proceedings.mlr.press/v267/zhou25t.html) |
| [2024-12](https://arxiv.org/abs/2412.11673v1) | [DINO-Foresight: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) | Efstathios Karypidis | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/efaca9631eb6bd5df8f6761c5d9a9fe3-Abstract-Conference.html) |
| [2025-04](https://arxiv.org/abs/2504.16693v1) | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | Wenxuan Li | [RSS 2025](https://roboticsproceedings.org/rss21/p153.html) |
| [2025-05](https://arxiv.org/abs/2505.19239v1) | [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://arxiv.org/abs/2505.19239) | Chen Shi | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Shi_DriveX_Omni_Scene_Modeling_for_Learning_Generalizable_World_Knowledge_in_ICCV_2025_paper.html) |
| [2025-05](https://arxiv.org/abs/2505.15659v1) | [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) | Ruijie Zheng | [CoRL 2025](https://proceedings.mlr.press/v305/zheng25a.html) |
| [2025-06](https://arxiv.org/abs/2506.09985v1) | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv preprint |
| [2025-07](https://arxiv.org/abs/2507.01424v1) | [TriVLA: A Triple-System-Based Unified Vision-Language-Action Model with Episodic World Modeling for General Robot Control](https://arxiv.org/abs/2507.01424) | Zhenyang Liu | [ACM Multimedia 2026 (author-reported)](https://yanweifu.github.io/Papers) |
| [2025-09](https://arxiv.org/abs/2509.17808v1) | [Remote Sensing-Oriented World Model](https://arxiv.org/abs/2509.17808) | Yuxi Lu | arXiv preprint |
| [2025-10](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | [Gaussian-Based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | Tuo Feng | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) |
| [2026-01](https://arxiv.org/abs/2602.00096v1) | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | Zhengqing Gao | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.17259v1) | [FRAPPE: Infusing World Modeling into Generalist Policies via Multiple Future Representation Alignment](https://arxiv.org/abs/2602.17259) | Han Zhao | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.12215v1) | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](https://arxiv.org/abs/2602.12215) | Jiangran Lyu | [RSS 2026](https://www.roboticsproceedings.org/rss22/p210.html) |
| [2026-02](https://arxiv.org/abs/2602.10098v1) | [VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model](https://arxiv.org/abs/2602.10098) | Jingwen Sun | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3580) |
| [2026-03](https://arxiv.org/abs/2603.14482v1) | [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | Lorenzo Mur-Labadia | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4392) |
| [2026-04](https://arxiv.org/abs/2604.16484v1) | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | Yueci Deng | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.10564v1) | [DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://arxiv.org/abs/2605.10564) | Lingjun Zhang | [ICML 2026](https://proceedings.mlr.press/v306/zhang26gq.html) |
| [2026-05](https://arxiv.org/abs/2605.06388v1) | [Reconstruction or Semantics? What Makes a Latent Space Useful for Robotic World Models](https://arxiv.org/abs/2605.06388) | Nilaksh | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139014) |
| [2026-05](https://arxiv.org/abs/2605.18743v1) | [WorldString: Actionable World Representation](https://arxiv.org/abs/2605.18743) | Kunqi Xu | [CoRL Workshop (TAG) 2026](https://openreview.net/forum?id=AclXLFoFLt) |
| [2026-06](https://arxiv.org/abs/2606.03609v1) | [A 3D Isovist World Model – Revealing a City's Unseen Geometry and Its Emergent Cross-City Signature](https://arxiv.org/abs/2606.03609) | Xuhui Lin | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.07619v1) | [GWM-VLA: Geometry-Aware Latent World Modeling for Vision-Language-Action Learning](https://arxiv.org/abs/2608.07619) | Yanping Zhao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.09381v1) | [JEPA-WAM: Learning Vision-Language-Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381) | Yihan Lin | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.10540v1) | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41351v1) | **E2EWAM** · [Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models](https://arxiv.org/abs/2611.41351) | Junming Zhao | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.04357v1) | [Grounded Policy Learning for Computer Use Agents](https://arxiv.org/abs/2612.04357) · Diagnostic study · Measured capability | Hyunseo Yang | arXiv preprint |

#### Token Embedding

词元嵌入 · Represent patches, objects or visual codes as separately addressable units.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2018-02](https://arxiv.org/abs/1802.04687v1) | **NRI** · [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | [ICML 2018](https://proceedings.mlr.press/v80/kipf18a.html) |
| [2018-06](https://arxiv.org/abs/1806.01242v1) | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | [ICML 2018](https://proceedings.mlr.press/v80/sanchez-gonzalez18a.html) |
| [2019-11](https://arxiv.org/abs/1911.12247v1) | **C-SWM** · [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | Thomas Kipf | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1813) |
| [2020-02](https://arxiv.org/abs/2002.09405v1) | [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | Alvaro Sanchez-Gonzalez | [ICML 2020](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) |
| [2022-09](https://arxiv.org/abs/2209.00588v1) | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | [ICLR 2023](https://iclr.cc/virtual/2023/poster/11839) |
| [2023-09](https://arxiv.org/abs/2309.17080v1) | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv preprint |
| [2023-11](https://arxiv.org/abs/2311.16038v1) | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | Wenzhao Zheng | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) |
| [2024-02](https://arxiv.org/abs/2402.15391v1) | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | [ICML 2024](https://proceedings.mlr.press/v235/bruce24a.html) |
| [2024-06](https://arxiv.org/abs/2406.15836v1) | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | [TMLR 2025](https://openreview.net/pdf/831b296fbbb1e554ca38b45eb783ba0e3ce8eda2.pdf) |
| [2024-10](https://openreview.net/forum?id=VYOe2eBQeh) | [Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758) | Seonghyeon Ye | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29409) |
| [2024-12](https://arxiv.org/abs/2412.18607v1) | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | Yuntao Chen | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) |
| [2024-12](https://arxiv.org/abs/2501.00296v1) | [From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models](https://arxiv.org/abs/2501.00296) | Ashay Athalye | [IEEE RA-L 2026](https://doi.org/10.1109/LRA.2026.3662533) |
| [2025-01](https://arxiv.org/abs/2501.03575v1) | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv preprint |
| [2025-05](https://arxiv.org/abs/2505.05512v1) | [Occupancy World Model for Robots](https://arxiv.org/abs/2505.05512) | Zhang Zhang | arXiv preprint |
| [2025-08](https://arxiv.org/abs/2509.00559v1) | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | [COLM 2026](https://openreview.net/forum?id=JGSDyABvPH) |
| [2025-09](https://openreview.net/forum?id=1P9LOCLE2G) | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | [IROS 2026](https://doi.org/10.1109/iros61738.2026.11777425) |
| [2025-10](https://arxiv.org/abs/2511.05540v1) | [Constructing the Umwelt: Cognitive Planning through Belief-Intent Co-Evolution](https://arxiv.org/abs/2511.05540) | Shiyao Sang | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.22304v1) | [ODesign: A World Model for Biomolecular Interaction Design](https://arxiv.org/abs/2510.22304) | Odin Zhang | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=hhq89Hs7T3) | [VCWorld: A Biological World Model for Virtual Cell Simulation](https://arxiv.org/abs/2512.00306) | Zhijian Wei | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008030) |
| [2026-01](https://arxiv.org/abs/2601.04035v1) | [MobileDreamer: Generative Sketch World Model for GUI Agent](https://arxiv.org/abs/2601.04035) | Yilin Cao | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1337/) |
| [2026-02](https://arxiv.org/abs/2602.09856v1) | [Code2World: A GUI World Model via Renderable Code Generation](https://arxiv.org/abs/2602.09856) | Yuhao Zheng | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151489) |
| [2026-02](https://arxiv.org/abs/2602.17365v1) | [Computer-Using World Model](https://arxiv.org/abs/2602.17365) | Yiming Guan | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=wAuawx6o2e) |
| [2026-03](https://arxiv.org/abs/2603.16666v1) | [Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | Tianyuan Yuan | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149922) |
| [2026-03](https://arxiv.org/abs/2603.25240v1) | [Lingshu-Cell: A generative cellular world model for transcriptome modeling toward virtual cells](https://arxiv.org/abs/2603.25240) | Han Zhang | arXiv preprint |
| [2026-03](https://arxiv.org/abs/2603.14941v1) | [RS-WorldModel: a Unified Model for Remote Sensing Understanding and Future Sense Forecasting](https://arxiv.org/abs/2603.14941) | Linrui Xu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.16457v1) | [Identifiable Token Correspondence for World Models](https://arxiv.org/abs/2605.16457) | Youngin Kim | [ICML 2026](https://proceedings.mlr.press/v306/kim26bq.html) |
| [2026-05](https://arxiv.org/abs/2605.08954v1) | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.06481v1) | [OA-WAM: Object-Addressable World Action Model for Robust Robot Manipulation](https://arxiv.org/abs/2605.06481) | Yushan Liu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.15465v1) | [Toward World Modeling of Physiological Signals with Chaos-Theoretic Balancing and Latent Dynamics](https://arxiv.org/abs/2605.15465) | Yunfei Luo | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.20562v1) | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | Sizhe Yang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.01935v1) | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | Ziyang Yao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.22294v1) | [Semantic Role-Structured World Model for Physical Interaction Planning](https://arxiv.org/abs/2608.22294) | Juntao Cheng | [ECCV Workshop (X-Reason) 2026](https://openreview.net/forum?id=jYRMVZx6mM) |
| [2026-09](https://arxiv.org/abs/2609.20377v1) | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv preprint |

[逐篇归类依据 · Classification notes](taxonomy/encode.md#classification-notes)

[↑ 返回目录 · Contents](#contents)

### Envision

**推演可能未来** · What future can the model predict or simulate? · 229 works

#### Forecasting

预测 · Estimate what follows under the given conditions.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2015-09](https://arxiv.org/abs/1509.03580v1) | [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580) | Steven L. Brunton | [PNAS 2016](https://doi.org/10.1073/pnas.1517384113) |
| [2018-02](https://arxiv.org/abs/1802.07740v1) | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | [ICML 2018](https://proceedings.mlr.press/v80/rabinowitz18a.html) |
| [2018-02](https://arxiv.org/abs/1802.04687v1) | **NRI** · [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | [ICML 2018](https://proceedings.mlr.press/v80/kipf18a.html) |
| [2019-06](https://arxiv.org/abs/1906.01563v1) | **HNN** · [Hamiltonian Neural Networks](https://arxiv.org/abs/1906.01563) | Sam Greydanus | [NeurIPS 2019](https://proceedings.neurips.cc/paper/2019/hash/26cd8ecadce0d4efd6cc8a8725cbd1f8-Abstract.html) |
| [2020-02](https://arxiv.org/abs/2002.09405v1) | [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | Alvaro Sanchez-Gonzalez | [ICML 2020](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) |
| [2020-02](https://arxiv.org/abs/2002.00469v1) | [WeatherBench: A Benchmark Data Set for Data-Driven Weather Forecasting](https://arxiv.org/abs/2002.00469) · Diagnostic study · Measured capability | Stephan Rasp | [JAMES 2020](https://doi.org/10.1029/2020MS002203) |
| [2020-10](https://arxiv.org/abs/2010.08895v1) | [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) | Zongyi Li | [ICLR 2021](https://iclr.cc/virtual/2021/poster/3281) |
| [2021-06](https://arxiv.org/abs/2106.08261v1) | [Physion: Evaluating Physical Prediction from Vision in Humans and Machines](https://arxiv.org/abs/2106.08261) · Diagnostic study · Measured capability | Daniel M. Bear | [NeurIPS Datasets and Benchmarks 2021](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/d09bf41544a3365a46c9077ebb5e35c3-Abstract-round1.html) |
| [2021-08](https://arxiv.org/abs/2108.08481v1) | [Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs](https://jmlr.org/papers/v24/21-1524.html) | Nikola Kovachki | [JMLR 2023](https://jmlr.org/papers/v24/21-1524.html) |
| [2022-02](https://arxiv.org/abs/2202.11214v1) | [FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators](https://arxiv.org/abs/2202.11214) | Jaideep Pathak | arXiv preprint |
| [2022-10](https://arxiv.org/abs/2210.07182v1) | [PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://arxiv.org/abs/2210.07182) · Diagnostic study · Measured capability | Makoto Takamoto | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) |
| [2022-12](https://arxiv.org/abs/2212.12794v1) | [GraphCast: Learning skillful medium-range global weather forecasting](https://arxiv.org/abs/2212.12794) | Remi Lam | [Science 2023](https://doi.org/10.1126/science.adi2336) |
| [2023-01](https://arxiv.org/abs/2302.00111v1) | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | Yilun Du | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) |
| [2023-09](https://arxiv.org/abs/2309.17080v1) | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv preprint |
| [2023-10](https://arxiv.org/abs/2310.08576v1) | [Learning to Act from Actionless Videos through Dense Correspondences](https://arxiv.org/abs/2310.08576) | Po-Chen Ko | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18812) |
| [2023-10](https://openreview.net/forum?id=rPpRyGVVnt) | [Learning to Play Atari in a World of Tokens](https://arxiv.org/abs/2406.01361) | Pranav Agarwal | [ICML 2024](https://proceedings.mlr.press/v235/agarwal24b.html) |
| [2023-10](https://openreview.net/forum?id=NxoFmGgWC9) | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | Hongtao Wu | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18762) |
| [2023-11](https://arxiv.org/abs/2311.11762v1) | [MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://arxiv.org/abs/2311.11762) | Daniel Bogdoll | [IEEE IV 2025](https://doi.org/10.1109/IV64158.2025.11097718) |
| [2023-11](https://arxiv.org/abs/2311.07222v1) | [Neural General Circulation Models for Weather and Climate](https://arxiv.org/abs/2311.07222) | Dmitrii Kochkov | [Nature 2024](https://www.nature.com/articles/s41586-024-07744-y) |
| [2023-11](https://arxiv.org/abs/2311.16038v1) | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | Wenzhao Zheng | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) |
| [2023-11](https://arxiv.org/abs/2311.17982v1) | [VBench: Comprehensive Benchmark Suite for Video Generative Models](https://arxiv.org/abs/2311.17982) · Diagnostic study · Measured capability | Ziqi Huang | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/papers/Huang_VBench_Comprehensive_Benchmark_Suite_for_Video_Generative_Models_CVPR_2024_paper.pdf) |
| [2024-04](https://arxiv.org/abs/2404.18400v1) | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28487) |
| [2024-10](https://openreview.net/forum?id=nlpCeFsSYJ) | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | Songen Gu | arXiv preprint |
| [2024-10](https://openreview.net/forum?id=xJtWqVBZya) | [DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) | Xiaotao Hu | [ICPR 2026](https://doi.org/10.1007/978-3-032-31583-0_19) |
| [2024-10](https://openreview.net/forum?id=rCX9l4OTCT) | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | Xiang Li | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28213) |
| [2024-10](https://arxiv.org/abs/2410.18072v1) | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | Yiran Qin | [ICML 2025](https://proceedings.mlr.press/v267/qin25f.html) |
| [2024-11](https://arxiv.org/abs/2411.14499v1) | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | Jingtao Ding | [ACM Computing Surveys 2026](https://doi.org/10.1145/3746449) |
| [2024-12](https://arxiv.org/abs/2412.14803v1) | [Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | Yucheng Hu | [ICML 2025](https://proceedings.mlr.press/v267/hu25g.html) |
| [2024-12](https://seerkfang.github.io/world-model-benchmark.github.io/) | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | Dacheng Li | [NeurIPS Datasets and Benchmarks 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ec03ed08a3fcb59e1c815b5598beff1-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-01](https://openreview.net/forum?id=tU3IpPQCEc) | [4D-VQ-GAN: A World Model for Synthesizing Medical Scans at Any Time Point for Personalized Disease Progression Modeling of Idiopathic Pulmonary Fibrosis](https://openreview.net/forum?id=tU3IpPQCEc) | An Zhao | [MIDL 2025](https://openreview.net/forum?id=tU3IpPQCEc) |
| [2025-01](https://arxiv.org/abs/2501.03575v1) | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv preprint |
| [2025-01](https://arxiv.org/abs/2501.09038v1) | [Do generative video models understand physical principles?](https://arxiv.org/abs/2501.09038) · Diagnostic study · Measured capability | Saman Motamed | [WACV 2026](https://doi.org/10.1109/WACV61042.2026.00099) |
| [2025-01](https://arxiv.org/abs/2501.01895v1) | [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/abs/2501.01895) | Siyuan Huang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/360052c2c6d0c8ec24c476d43236ab25-Abstract-Conference.html) |
| [2025-01](https://arxiv.org/abs/2501.09781v1) | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ren_VideoWorld_Exploring_Knowledge_Learning_from_Unlabeled_Videos_CVPR_2025_paper.html) |
| [2025-02](https://arxiv.org/abs/2502.11663v1) | [MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction](https://arxiv.org/abs/2502.11663) | Jingcheng Ni | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_MaskGWM_A_Generalizable_Driving_World_Model_with_Video_Mask_Reconstruction_CVPR_2025_paper.html) |
| [2025-03](https://arxiv.org/abs/2503.15875v1) | [MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) | Haiguang Wang | arXiv preprint |
| [2025-03](https://arxiv.org/abs/2503.13587v1) | [UniFuture: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) | Dingkang Liang | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11697184) |
| [2025-05](https://arxiv.org/abs/2505.12705v1) | [DreamGen: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705) | Joel Jang | [CoRL 2025](https://proceedings.mlr.press/v305/jang25a.html) |
| [2025-06](https://arxiv.org/abs/2506.24113v1) | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | Kaiwen Zhang | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) |
| [2025-06](https://arxiv.org/abs/2506.23919v1) | [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | Haonan Chen | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696379) |
| [2025-07](https://arxiv.org/abs/2507.12898v1) | [Vidar: Embodied Video Diffusion Model for Generalist Manipulation](https://arxiv.org/abs/2507.12898) | Yao Feng | arXiv preprint |
| [2025-09](https://arxiv.org/abs/2509.21027v1) | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | Sibo Li | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=UPHlqbZFZB) | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | Yichao Shen | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html) |
| [2025-12](https://arxiv.org/abs/2512.23421v1) | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | Tianze Xia | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.13030v1) | [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | Hongzhe Bi | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.17661v1) | [Vidarc: Embodied Video Diffusion Model for Closed-loop Control](https://arxiv.org/abs/2512.17661) | Yao Feng | arXiv preprint |
| [2026-01](https://arxiv.org/abs/2601.22086v1) | [Learning Transient Convective Heat Transfer with Geometry Aware World Models](https://arxiv.org/abs/2601.22086) | Onur T. Doganay | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.04821v1) | [Safe Urban Traffic Control via Uncertainty-Aware Conformal Prediction and World-Model Reinforcement Learning](https://arxiv.org/abs/2602.04821) | Joydeep Chandra | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.15922v1) | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | Seonghyeon Ye | [CoRL 2026](https://openreview.net/forum?id=Bshs9HDDiu) |
| [2026-02](https://arxiv.org/abs/2602.22010v1) | [World Guidance: World Modeling in Condition Space for Action Generation](https://arxiv.org/abs/2602.22010) | Yue Su | [ICML 2026](https://proceedings.mlr.press/v306/su26c.html) |
| [2026-03](https://arxiv.org/abs/2603.21315v1) | [FluidWorld: Reaction-Diffusion Dynamics as a Predictive Substrate for World Models](https://arxiv.org/abs/2603.21315) | Fabien Polly | arXiv preprint |
| [2026-03](https://arxiv.org/abs/2603.19201v1) | [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | Yuhang Zheng | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.27792v1) | [Motubrain: An Advanced World Action Model for Robot Control](https://arxiv.org/abs/2604.27792) | Motubrain Team | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.06337v1) | [Earth-o1: A Grid-free Observation-native Atmospheric World Model](https://arxiv.org/abs/2605.06337) | Junchao Gong | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.11482v1) | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | [ICML 2026](https://proceedings.mlr.press/v306/yu26bu.html) |
| [2026-06](https://arxiv.org/abs/2606.27277v1) | [EO-WM: A Physically Informed World Model for Probabilistic Earth Observation Forecasting](https://arxiv.org/abs/2606.27277) | Junwei Luo | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153039) |
| [2026-06](https://arxiv.org/abs/2606.16076v1) | [Phys-JEPA: Physics-Informed Latent World Models for Multivariate Time-Series Forecasting](https://arxiv.org/abs/2606.16076) | Weizhi Nie | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.11184v1) | [TacForeSight: Force-Guided Tactile World Model for Contact-Rich Manipulation](https://arxiv.org/abs/2606.11184) | Yujie Zang | [IEEE RA-L 2026](https://doi.org/10.1109/lra.2026.3751971) |
| [2026-07](https://arxiv.org/abs/2607.18367v1) | [AlayaWorld: Interactive Long-Horizon World Modeling – Full Technical Report](https://arxiv.org/abs/2607.18367) | AlayaWorld Team | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.13651v1) | [From Surface Forecasting to Observability Forecasting: A Latent World Model for Cloud-Aware EO Monitoring](https://arxiv.org/abs/2607.13651) | Mohanad Albughdadi | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.06559v1) | [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/abs/2607.06559) | Haoyu Zhao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.04404v1) | [Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models](https://arxiv.org/abs/2608.04404) | Weiheng Zhao | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.20377v1) | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.16644v1) | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | Zhuo Li | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.24840v1) | **Singh & Lobo** · [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) · Diagnostic study · Measured capability | Binay Kumar Singh | [WACV WAM-AD Workshop 2027 (author-reported)](https://arxiv.org/abs/2611.24840) |
| [2026-11](https://arxiv.org/abs/2611.32663v1) | [Economic World Model](https://arxiv.org/abs/2611.32663) | Qirui Mi | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.37674v1) | [M-WAM: Motion-Centric World Action Model](https://arxiv.org/abs/2611.37674) | Guangyang Wu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.34130v1) | [WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics](https://arxiv.org/abs/2611.34130) · Diagnostic study · Measured capability | Ziyuan Chu | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01086v1) | [Contact-WAM: Unifying Geometry and Touch in World Action Models](https://arxiv.org/abs/2612.01086) | Arman Akbari | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.00716v1) | [EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning](https://arxiv.org/abs/2612.00716) | Kanglin Ning | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01242v1) | [Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics](https://arxiv.org/abs/2612.01242) | Daniel Platnick | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150345) |
| [2026-12](https://arxiv.org/abs/2612.02723v1) | [Observation-space verification of AI weather models in JEDI](https://arxiv.org/abs/2612.02723) · Diagnostic study · Measured capability | Clémentine Hardy Gas | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.02020v1) | [World Action Models Are Strong Semi-Supervised Imitation Learners](https://arxiv.org/abs/2612.02020) | Jiachen Jiang | arXiv preprint |

#### Simulation

模拟 · Roll the world forward under proposed actions or policies.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [1990-06](https://www.sciencedirect.com/science/article/abs/pii/B9781558601413500304) | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) · Foundations and theory | Richard S. Sutton | [ICML 1990](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) |
| [2001-12](https://www.cs.cmu.edu/Groups/NIPS/NIPS2001/brochure.pdf) | [Predictive Representations of State](https://papers.neurips.cc/paper/1983-predictive-representations-of-state.pdf) · Foundations and theory | Michael L. Littman | [NeurIPS 2001](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) |
| [2007-07](https://doi.org/10.1613/jair.2113) | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | [Journal of Artificial Intelligence Research 2007](https://doi.org/10.1613/jair.2113) |
| [2011-06](https://icml.cc/Conferences/2011/) | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | Marc Peter Deisenroth | [ICML 2011](https://icml.cc/2011/papers/323_icmlpaper.pdf) |
| [2016-05](https://arxiv.org/abs/1605.06682v1) | [Sparse Identification of Nonlinear Dynamics with Control (SINDYc)](https://arxiv.org/abs/1605.06682) | Steven L. Brunton | [IFAC-PapersOnLine 2016](https://doi.org/10.1016/j.ifacol.2016.10.249) |
| [2016-12](https://arxiv.org/abs/1612.08810v1) | [The Predictron: End-To-End Learning and Planning](https://proceedings.mlr.press/v70/silver17a/silver17a.pdf) · Foundations and theory | David Silver | [ICML 2017](https://proceedings.mlr.press/v70/silver17a.html) |
| [2017-07](https://arxiv.org/abs/1707.03497v1) | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | Junhyuk Oh | [NeurIPS 2017](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) |
| [2017-11](https://arxiv.org/abs/1711.03938v1) | [CARLA: An Open Urban Driving Simulator](https://arxiv.org/abs/1711.03938) · Benchmark environment · Benchmark task interface | Alexey Dosovitskiy | [CoRL 2017](https://proceedings.mlr.press/v78/dosovitskiy17a.html) |
| [2018-03](https://arxiv.org/abs/1803.10122v1) | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | [NeurIPS 2018](https://proceedings.neurips.cc/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) |
| [2018-04](https://doi.org/10.1109/ICST.2018.00020) | [QBE: QLearning-Based Exploration of Android Applications](https://research.itu.edu.tr/en/publications/qbe-qlearning-based-exploration-of-android-applications/) · Model-based UI testing precursor | Yavuz Koroglu | [ICST 2018](https://doi.org/10.1109/ICST.2018.00020) |
| [2018-05](https://arxiv.org/abs/1805.12114v1) | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | Kurtland Chua | [NeurIPS 2018](https://proceedings.neurips.cc/paper_files/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) |
| [2018-06](https://arxiv.org/abs/1806.01242v1) | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | [ICML 2018](https://proceedings.mlr.press/v80/sanchez-gonzalez18a.html) |
| [2018-10](https://arxiv.org/abs/1810.01566v1) | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | [ICLR 2019](https://iclr.cc/virtual/2019/poster/852) |
| [2018-11](https://arxiv.org/abs/1811.04551v1) | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | [ICML 2019](https://proceedings.mlr.press/v97/hafner19a.html) |
| [2018-12](https://arxiv.org/abs/1812.00568v1) | [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) | Frederik Ebert | arXiv preprint |
| [2019-03](https://arxiv.org/abs/1903.00374v1) | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | Lukasz Kaiser | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1766) |
| [2019-05](https://doi.org/10.1109/ICSE.2019.00042) | **APE** · [Practical GUI Testing of Android Applications via Model Abstraction and Refinement](https://www.swag.uwaterloo.ca/www/publications/practical-gui-testing-of-android-applications-via-model-abstraction-and-refinement.html) · Model-based UI testing precursor | Tianxiao Gu | [ICSE 2019](https://doi.org/10.1109/ICSE.2019.00042) |
| [2019-05](https://arxiv.org/abs/1905.01296v1) | [PRECOG: PREdiction Conditioned on Goals in Visual Multi-Agent Settings](https://arxiv.org/html/1905.01296v1) | Nicholas Rhinehart | [ICCV 2019](https://openaccess.thecvf.com/content_ICCV_2019/html/Rhinehart_PRECOG_PREdiction_Conditioned_on_Goals_in_Visual_Multi-Agent_Settings_ICCV_2019_paper.html) |
| [2019-06](https://arxiv.org/abs/1906.08253v1) | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | Michael Janner | [NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/5faf461eff3099671ad63c6f3f094f7f-Abstract.html) |
| [2019-10](https://arxiv.org/abs/1910.05313v1) | [Building HVAC Scheduling Using Reinforcement Learning via Neural Network Based Model Approximation](https://arxiv.org/abs/1910.05313) | Chi Zhang | [ACM BuildSys 2019](https://doi.org/10.1145/3360322.3360861) |
| [2019-11](https://arxiv.org/abs/1911.08265v1) | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | [Nature 2020](https://www.nature.com/articles/s41586-020-03051-4) |
| [2019-12](https://arxiv.org/abs/1912.01603v1) | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1737) |
| [2020-03](https://arxiv.org/abs/2003.11476v1) | [PiP: Planning-informed Trajectory Prediction for Autonomous Driving](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123660596.pdf) | Haoran Song | [ECCV 2020](https://link.springer.com/chapter/10.1007/978-3-030-58589-1_36) |
| [2020-05](https://arxiv.org/abs/2005.12126v1) | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | Seung Wook Kim | [CVPR 2020](https://openaccess.thecvf.com/content_CVPR_2020/html/Kim_Learning_to_Simulate_Dynamic_Environments_With_GameGAN_CVPR_2020_paper.html) |
| [2020-10](https://arxiv.org/abs/2010.04296v1) | [CausalWorld: A Robotic Manipulation Benchmark for Causal Structure and Transfer Learning](https://arxiv.org/abs/2010.04296v1) · Benchmark environment · Benchmark task interface | Ossama Ahmed | [ICLR 2021](https://openreview.net/forum?id=SK7A5pdrgov) |
| [2020-10](https://arxiv.org/abs/2010.02193v1) | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | Danijar Hafner | [ICLR 2021](https://iclr.cc/virtual/2021/poster/2742) |
| [2020-11](https://doi.org/10.1145/3408308.3431122) | [The CityLearn Challenge 2020](https://doi.org/10.1145/3408308.3431122) · Benchmark environment · Benchmark task interface | José R. Vázquez-Canteli | [BuildSys 2020](https://doi.org/10.1145/3408308.3431122) |
| [2020-11](https://arxiv.org/abs/2011.03506v1) | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | Christopher Grimm | [NeurIPS 2020](https://proceedings.neurips.cc/paper_files/paper/2020/hash/3bb585ea00014b0e3ebe4c6dd165a358-Abstract.html) |
| [2020-12](https://arxiv.org/abs/2012.02471v1) | **ATUA** · [Automated, Cost-effective, and Update-driven App Testing](https://arxiv.org/abs/2012.02471) · Model-based UI testing precursor | Chanh Duc Ngo | [ACM Transactions on Software Engineering and Methodology 2022](https://doi.org/10.1145/3502297) |
| [2021-01](https://arxiv.org/abs/2101.06557v1) | [TrafficSim: Learning to Simulate Realistic Multi-Agent Behaviors](https://arxiv.org/abs/2101.06557) | Simon Suo | [CVPR 2021](https://openaccess.thecvf.com/content/CVPR2021/papers/Suo_TrafficSim_Learning_To_Simulate_Realistic_Multi-Agent_Behaviors_CVPR_2021_paper.pdf) |
| [2021-02](https://www.mdpi.com/2073-8994/13/2/310) | [DroidbotX: Test Case Generation Tool for Android Applications Using Q-Learning](https://www.mdpi.com/2073-8994/13/2/310) · Model-based UI testing precursor | Husam N. Yasin | [Symmetry 2021](https://doi.org/10.3390/sym13020310) |
| [2021-07](https://arxiv.org/abs/2107.12544v1) | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | [Philosophical Transactions of the Royal Society A 2026](https://doi.org/10.1098/rsta.2024.0529) |
| [2021-10](https://arxiv.org/abs/2111.00210v1) | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | [NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d5eca8dc3820cad9fe56a3bafda65ca1-Abstract.html) |
| [2022-01](https://arxiv.org/abs/2201.12085v1) | **NaviDroid** · [Guided Bug Crush: Assist Manual GUI Testing of Android Apps via Hint Moves](https://arxiv.org/abs/2201.12085) · Model-based UI testing precursor | Zhe Liu | [CHI 2022](https://doi.org/10.1145/3491102.3501903) |
| [2022-05](https://arxiv.org/abs/2205.15023v1) | [Scalable Multi-Agent Model-Based Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) | Vladimir Egorov | [AAMAS 2022](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) |
| [2022-06](https://arxiv.org/abs/2206.14176v1) | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | Philipp Wu | [CoRL 2022](https://proceedings.mlr.press/v205/wu23c.html) |
| [2022-09](https://arxiv.org/abs/2209.00588v1) | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | [ICLR 2023](https://iclr.cc/virtual/2023/poster/11839) |
| [2022-10](https://arxiv.org/abs/2210.14413v1) | [InterSim: Interactive Traffic Simulation via Explicit Relation Modeling](https://mers-papers.csail.mit.edu/Conference/2022/IROS_Sun/E18a_IROS_2022_InterSim.pdf) | Qiao Sun | [IROS 2022](https://ieeexplore.ieee.org/document/9982008) |
| [2023-01](https://arxiv.org/abs/2301.04104v1) | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | [Nature 2025](https://doi.org/10.1038/s41586-025-08744-2) |
| [2023-03](https://arxiv.org/abs/2303.04116v1) | [TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://arxiv.org/abs/2303.04116) | Zhejun Zhang | [ICRA 2023](https://ieeexplore.ieee.org/document/10161243) |
| [2023-09](https://arxiv.org/abs/2309.09777v1) | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | Xiaofeng Wang | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6416_ECCV_2024_paper.php) |
| [2023-09](https://arxiv.org/abs/2309.17080v1) | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv preprint |
| [2023-10](https://arxiv.org/abs/2310.06114v1) | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | Sherry Yang | [ICLR 2024](https://iclr.cc/virtual/2024/poster/17660) |
| [2023-10](https://arxiv.org/abs/2310.09615v1) | [STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning](https://arxiv.org/abs/2310.09615) | Weipu Zhang | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/5647763d4245b23e6a1cb0a8947b38c9-Abstract-Conference.html) |
| [2023-10](https://openreview.net/forum?id=Oxh5CstDJU) | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18722) |
| [2023-10](https://openreview.net/forum?id=9pKtcJcMP3) | [Video Language Planning](https://arxiv.org/abs/2310.10625) | Yilun Du | [ICLR 2024](https://iclr.cc/virtual/2024/poster/19282) |
| [2023-11](https://arxiv.org/abs/2311.17918v1) | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | Yuqi Wang | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) |
| [2024-02](https://arxiv.org/abs/2402.15391v1) | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | [ICML 2024](https://proceedings.mlr.press/v235/bruce24a.html) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-03](https://arxiv.org/abs/2403.06845v1) | [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | Guosheng Zhao | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/33130) |
| [2024-03](https://arxiv.org/abs/2403.04133v1) | [Towards Learning-Based Planning: The nuPlan Benchmark for Real-World Autonomous Driving](https://arxiv.org/abs/2403.04133) · Benchmark environment · Benchmark task interface | Napat Karnchanachari | [ICRA 2024](https://ieeexplore.ieee.org/document/10610077) |
| [2024-04](https://arxiv.org/abs/2404.12377v1) | [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | Siyuan Zhou | [ICML 2024](https://proceedings.mlr.press/v235/zhou24f.html) |
| [2024-05](https://arxiv.org/abs/2405.12399v1) | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | Eloi Alonso | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6bdde0373d53d4a501249547084bed43-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.20337v1) | [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) | Lening Wang | [IEEE Transactions on Image Processing 2026](https://doi.org/10.1109/TIP.2026.3687468) |
| [2024-05](https://arxiv.org/abs/2405.17398v1) | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | Shenyuan Gao | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) |
| [2024-06](https://arxiv.org/abs/2406.15836v1) | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | [TMLR 2025](https://openreview.net/pdf/831b296fbbb1e554ca38b45eb783ba0e3ce8eda2.pdf) |
| [2024-06](https://arxiv.org/abs/2406.14540v1) | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | Fangqi Zhu | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhu_IRASim_A_Fine-Grained_World_Model_for_Robot_Manipulation_ICCV_2025_paper.html) |
| [2024-08](https://arxiv.org/abs/2408.14837v1) | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | Dani Valevski | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29770) |
| [2024-08](https://arxiv.org/abs/2408.00415v1) | [DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://arxiv.org/abs/2408.00415) | Xuemeng Yang | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_DriveArena_A_Closed-loop_Generative_Simulation_Platform_for_Autonomous_Driving_ICCV_2025_paper.html) |
| [2024-10](https://openreview.net/forum?id=GARbxyCV13) | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | [ICML 2025](https://proceedings.mlr.press/v267/zhou25t.html) |
| [2024-10](https://openreview.net/forum?id=nlpCeFsSYJ) | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | Songen Gu | arXiv preprint |
| [2024-10](https://openreview.net/forum?id=moWiYJuSGF) | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28448) |
| [2024-11](https://arxiv.org/abs/2411.06559v1) | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | [TMLR 2025](https://openreview.net/forum?id=c617yA0HSq) |
| [2024-12](https://arxiv.org/abs/2412.01522v1) | [InfinityDrive: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) | Xi Guo | arXiv preprint |
| [2024-12](https://arxiv.org/abs/2412.08410v1) | [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) | Zhuoran Yang | [ICLR Workshop on World Models 2026](https://openreview.net/pdf/ee6fc709fed1c5a14309e123a4c91fb8c85b1ad5.pdf) |
| [2025-03](https://arxiv.org/abs/2503.20523v1) | [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | Lloyd Russell | arXiv preprint |
| [2025-03](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1) | [Generative World Models to compute protein folding pathways](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1) | Alan Ianeselli | [Protein Science 2026](https://doi.org/10.1002/pro.70794) |
| [2025-04](https://arxiv.org/abs/2504.13065v1) | [EchoWorld: Learning Motion-Aware World Models for Echocardiography Probe Guidance](https://arxiv.org/abs/2504.13065) | Yang Yue | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yue_EchoWorld_Learning_Motion-Aware_World_Models_for_Echocardiography_Probe_Guidance_CVPR_2025_paper.html) |
| [2025-04](https://arxiv.org/abs/2504.10157v1) | [SocioVerse: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users](https://arxiv.org/abs/2504.10157) | Xinnong Zhang | arXiv preprint |
| [2025-04](https://arxiv.org/abs/2504.02792v1) | [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) | Chuning Zhu | [RSS 2025](https://doi.org/10.15607/rss.2025.xxi.015) |
| [2025-04](https://arxiv.org/abs/2504.13936v1) | [ViMo: A Generative Visual GUI World Model for App Agents](https://arxiv.org/abs/2504.13936) | Dezhao Luo | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007565) |
| [2025-04](https://arxiv.org/abs/2504.21024v1) | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.454/) |
| [2025-05](https://arxiv.org/abs/2505.19785v1) | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | [KDD 2026](https://doi.org/10.1145/3770854.3780292) |
| [2025-05](https://arxiv.org/abs/2505.20922v1) | [Revisiting Multi-Agent World Modeling from a Diffusion-Inspired Perspective](https://arxiv.org/abs/2505.20922) | Yang Zhang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5e85dc044c7e774ebc1ce44963b4755c-Abstract-Conference.html) |
| [2025-05](https://arxiv.org/abs/2506.00613v1) | [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · Benchmark and method · Benchmark task interface | Julian Quevedo | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f5e909ac0324db03506b380c695ffaf-Abstract-Conference.html) |
| [2025-06](https://arxiv.org/abs/2506.23135v1) | [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | Yu Shang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5c1ff00b27ba052039bb41531236baac-Abstract-Conference.html) |
| [2025-06](https://arxiv.org/abs/2506.18537v1) | [Transformer World Model for Sample Efficient Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2506.18537) | Azad Deihim | arXiv preprint |
| [2025-06](https://arxiv.org/abs/2506.09985v1) | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv preprint |
| [2025-06](https://arxiv.org/abs/2506.06725v1) | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv preprint |
| [2025-07](https://arxiv.org/abs/2507.09462v1) | [MobiWorld: World Models for Mobile Wireless Network](https://arxiv.org/abs/2507.09462) | Haoye Chai | arXiv preprint |
| [2025-08](https://arxiv.org/abs/2508.05635v1) | [Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8e773e9e463e97b930c47621b6777159-Abstract-Conference.html) | Yue Liao | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008250) |
| [2025-08](https://arxiv.org/abs/2508.17600v1) | [GWM: Towards Scalable Gaussian World Models for Robotic Manipulation](https://arxiv.org/abs/2508.17600) | Guanxing Lu | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_GWM_Towards_Scalable_Gaussian_World_Models_for_Robotic_Manipulation_ICCV_2025_paper.html) |
| [2025-08](https://arxiv.org/abs/2508.13009v1) | [Matrix-game 2.0: An open-source, real-time, and streaming interactive world model](https://arxiv.org/abs/2508.13009) | Xianglong He | arXiv preprint |
| [2025-08](https://arxiv.org/abs/2509.00559v1) | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | [COLM 2026](https://openreview.net/forum?id=JGSDyABvPH) |
| [2025-09](https://arxiv.org/abs/2510.02387v1) | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv preprint |
| [2025-09](https://openreview.net/forum?id=1P9LOCLE2G) | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | [IROS 2026](https://doi.org/10.1109/iros61738.2026.11777425) |
| [2025-09](https://arxiv.org/abs/2509.24527v1) | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.16732v1) | [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) · Survey or perspective · Function discussed | Xinqing Li | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=wPEIStHxYH) | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732) |
| [2025-10](https://arxiv.org/abs/2510.10125v1) | [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | Yanjiang Guo | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011332) |
| [2025-10](https://openreview.net/forum?id=DwLrBBZfDl) | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=XZ0pRezf4O) | [PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation](https://arxiv.org/abs/2601.03782) | Wenlong Huang | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_PointWorld_Scaling_3D_World_Models_for_In-The-Wild_Robotic_Manipulation_CVPR_2026_paper.html) |
| [2025-10](https://openreview.net/forum?id=5ZaoXB3MdP) | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011447) |
| [2025-10](https://arxiv.org/abs/2510.19270v1) | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a21db07ccc247b6383f78939c8f894c7-Abstract-Conference.html) |
| [2025-12](https://arxiv.org/abs/2512.12751v1) | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | Zhenya Yang | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.17152v1) | [PhysFire-WM: A Physics-Informed World Model for Emulating Fire Spread Dynamics](https://arxiv.org/abs/2512.17152) | Nan Zhou | arXiv preprint |
| [2026-01](https://arxiv.org/abs/2601.09452v1) | [MAD: Motion Appearance Decoupling for efficient Driving World Models](https://arxiv.org/abs/2601.09452) | Ahmad Rahimi | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Rahimi_MAD_Motion_Appearance_Decoupling_for_efficient_Driving_World_Models_CVPR_2026_paper.html) |
| [2026-01](https://arxiv.org/abs/2601.04035v1) | [MobileDreamer: Generative Sketch World Model for GUI Agent](https://arxiv.org/abs/2601.04035) | Yilin Cao | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1337/) |
| [2026-01](https://arxiv.org/abs/2601.04453v1) | [UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://arxiv.org/abs/2601.04453) | Zhexiao Xiong | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4081) |
| [2026-02](https://arxiv.org/abs/2602.09856v1) | [Code2World: A GUI World Model via Renderable Code Generation](https://arxiv.org/abs/2602.09856) | Yuhao Zheng | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151489) |
| [2026-02](https://arxiv.org/abs/2602.06949v1) | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | Shenyuan Gao | [ICML 2026](https://proceedings.mlr.press/v306/gao26q.html) |
| [2026-02](https://arxiv.org/abs/2602.04566v1) | **Dual Mind WM** · [Dual mind world model inspired network digital twin for access scheduling](https://arxiv.org/abs/2602.04566) | Hrishikesh Dutta | [IEEE PerCom Workshops 2026](https://doi.org/10.1109/percomworkshops68308.2026.11585429) |
| [2026-02](https://arxiv.org/abs/2602.03569v1) | [EHRWorld: A Patient-Centric Medical World Model for Long-Horizon Clinical Trajectories](https://arxiv.org/abs/2602.03569) | Linjie Mu | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.19285v1) | [MRI Contrast Enhancement Kinetics World Model](https://arxiv.org/abs/2602.19285) | Jindi Kong | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Kong_MRI_Contrast_Enhancement_Kinetics_World_Model_CVPR_2026_paper.html) |
| [2026-02](https://arxiv.org/abs/2602.14721v1) | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | [ICML 2026](https://proceedings.mlr.press/v306/xiao26o.html) |
| [2026-03](https://arxiv.org/abs/2603.17240v1) | [GigaWorld-Policy: An Efficient Action-Centered World–Action Model](https://arxiv.org/abs/2603.17240) | Angen Ye | [ECCV 2026](https://doi.org/10.1007/978-3-032-37553-7_18) |
| [2026-03](https://arxiv.org/abs/2603.08546v1) | [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546) | Yixuan Wang | [RSS 2026](https://www.roboticsproceedings.org/rss22/p018.html) |
| [2026-03](https://arxiv.org/abs/2603.19312v1) | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150076) |
| [2026-03](https://openreview.net/forum?id=aXxYEmGBtF) | [Reinforcement Learning with World Models for Optimizing Alzheimer’s Disease Treatment Timing and Dosing](https://openreview.net/forum?id=aXxYEmGBtF) | David Scott Lewis | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=aXxYEmGBtF) |
| [2026-04](https://arxiv.org/abs/2604.08199v1) | [Beyond Static Forecasting: Unleashing the Power of World Models for Mobile Traffic Extrapolation](https://arxiv.org/abs/2604.08199) | Xiaoqian Qi | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.14811v1) | [Learning Ad Hoc Network Dynamics via Graph-Structured World Models](https://arxiv.org/abs/2604.14811) | Can Karacelebi | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2605.00080v1) | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | Bohan Hou | [The International Journal of Robotics Research 2026](https://doi.org/10.1177/02783649261488980) |
| [2026-04](https://arxiv.org/abs/2604.23269v1) | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | [Proceedings of the Royal Society A 2026](https://doi.org/10.1098/rspa.2026.0413) |
| [2026-05](https://arxiv.org/abs/2605.10347v1) | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | Weikai Xu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.08954v1) | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.18303v1) | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2606.01027v1) | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | Pengfei Zhou | [CoRL 2026](https://openreview.net/forum?id=qvOl1xOUtn) |
| [2026-06](https://arxiv.org/abs/2606.03609v1) | [A 3D Isovist World Model – Revealing a City's Unseen Geometry and Its Emergent Cross-City Signature](https://arxiv.org/abs/2606.03609) | Xuhui Lin | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.11482v1) | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | [ICML 2026](https://proceedings.mlr.press/v306/yu26bu.html) |
| [2026-06](https://arxiv.org/abs/2606.02800v1) | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | NVIDIA | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.15768v1) | [LaWAM: Latent World Action Models for Efficient Dynamics-Aware Robot Policies](https://arxiv.org/abs/2606.15768) | Jialei Chen | [CoRL 2026](https://openreview.net/forum?id=mw8BgE8ADo) |
| [2026-06](https://openreview.net/forum?id=YQmrP0zjmh) | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | [ICML 2026](https://proceedings.mlr.press/v306/jiang26ae.html) |
| [2026-06](https://arxiv.org/abs/2606.18960v1) | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | Zirui Zheng | [CoRL 2026](https://openreview.net/forum?id=f9grq4Ncx9) |
| [2026-06](https://arxiv.org/abs/2606.21315v1) | [Social World Model for Lifelong Social Intelligence](https://arxiv.org/abs/2606.21315) | Yu Luo | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.05925v1) | [Towards World Models in Biomedical Research](https://arxiv.org/abs/2606.05925) · Survey or perspective · Function discussed | Guangyu Wang | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.01531v1) | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.26754v1) | [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/abs/2607.26754) | Zijun Lin | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.13489v1) | [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/abs/2608.13489) | DreamX Team | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2609.00048v1) | [GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments](https://arxiv.org/abs/2609.00048) · Diagnostic study · Measured capability | Lin Fu | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.371/) |
| [2026-08](https://arxiv.org/abs/2608.13552v1) | [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/abs/2608.13552) · Diagnostic study · Measured capability | Kaixin Ding | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.05799v1) | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) · Diagnostic study · Measured capability | Yixiang Chen | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.06375v1) | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | Zhe Li | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.32921v1) | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.22701v1) | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | [SMC 2026](https://doi.org/10.1109/SMC63593.2026.11788877) |
| [2026-09](https://arxiv.org/abs/2609.02885v1) | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Kelvin Li | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2401/) |
| [2026-09](https://arxiv.org/abs/2609.28931v1) | [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) | Fan Lu | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.10540v1) | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2610.01614v1) | [Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614) | Xindi Yang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.37049v1) | [FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation](https://arxiv.org/abs/2611.37049) | Ziyuan Zhao | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.36088v1) | [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) · Diagnostic study · Measured capability | Jiaming Wang | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.02452v1) | [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/abs/2612.02452) | Junyuan Xiao | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01530v1) | [ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models](https://arxiv.org/abs/2612.01530) · Diagnostic study · Measured capability | Guo An | arXiv preprint |

#### Counterfactual

反事实 · Change an intervention in a specific observed situation and examine the alternative outcome.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2019-09](https://mitibm.mit.edu/research/blog/clevrer-the-first-video-dataset-for-neuro-symbolic-reasoning/) | [CLEVRER: CoLlision Events for Video REpresentation and Reasoning](https://arxiv.org/abs/1910.01442) · Diagnostic study · Measured capability | Kexin Yi | [ICLR 2020](https://openreview.net/forum?id=HkxYzANYDB) |
| [2020-12](https://arxiv.org/abs/2012.14228v1) | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv preprint |
| [2024-10](https://openreview.net/forum?id=3RSLW9YSgk) | [Dream to Manipulate: Compositional World Models Empowering Robot Imitation Learning with Imagination](https://arxiv.org/abs/2412.14957) | Leonardo Barcellona | [ICLR 2025](https://iclr.cc/virtual/2025/poster/31075) |
| [2025-06](https://arxiv.org/abs/2506.02327v1) | [Medical World Model: Generative Simulation of Tumor Evolution for Treatment Planning](https://arxiv.org/abs/2506.02327) | Yijun Yang | arXiv preprint |
| [2025-06](https://arxiv.org/abs/2506.16565v1) | [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/abs/2506.16565) | Yuxin Chen | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696601) |
| [2025-11](https://arxiv.org/abs/2511.17481v1) | **CWMDT** · [Counterfactual World Models via Digital Twin-conditioned Video Diffusion](https://arxiv.org/abs/2511.17481) | Yiqing Shen | arXiv preprint |
| [2026-03](https://arxiv.org/abs/2603.21104v1) | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://arxiv.org/abs/2603.21104) | Bowen Jing | [ECCV Workshop on Safe World Models 2026 (author-reported)](https://github.com/TuojingAI/CounterScene) |
| [2026-03](https://arxiv.org/abs/2603.13528v1) | [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | Dayou Li | arXiv preprint |
| [2026-03](https://openreview.net/forum?id=QByQGddVPV) | [PD-scWorld: Pathway-Guided Disentanglement for Single-Cell Perturbation World Models](https://openreview.net/forum?id=QByQGddVPV) | Azmine Toushik Wasi | [ICLR Workshop on Generative AI in Genomics 2026](https://openreview.net/forum?id=QByQGddVPV) |
| [2026-06](https://arxiv.org/abs/2606.15341v1) | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | Tianyi Yan | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3753) |
| [2026-06](https://arxiv.org/abs/2606.31689v1) | [ScratchWorld: Evaluating If World Models Compute Executable Consequences](https://arxiv.org/abs/2606.31689) · Diagnostic study · Measured capability | Yufeng Lin | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.21961v1) | [VegSim: A Geospatial World Model for Scenario-Conditioned Vegetation Simulation](https://arxiv.org/abs/2606.21961) | Irene Iele | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.02431v1) | [WorldSample: Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431) | Yuquan Xue | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.11601v1) | [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) | Jiaru Zhang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.24778v1) | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | Randall Balestriero | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32663v1) | [Economic World Model](https://arxiv.org/abs/2611.32663) | Qirui Mi | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.04199v1) | [Competing Event World Models: Autoregressive Generation Under Interventions on When and What to Do](https://arxiv.org/abs/2612.04199) | Yoav Wald | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150873) |

[逐篇归类依据 · Classification notes](taxonomy/envision.md#classification-notes)

[↑ 返回目录 · Contents](#contents)

### Evoke

**形成和修订任务知识** · What can the agent infer, revise or retrieve about the task? · 74 works

#### Reasoning

推理 · Derive plans, rules or explanations from information about the world.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2007-07](https://doi.org/10.1613/jair.2113) | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | [Journal of Artificial Intelligence Research 2007](https://doi.org/10.1613/jair.2113) |
| [2018-02](https://arxiv.org/abs/1802.07740v1) | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | [ICML 2018](https://proceedings.mlr.press/v80/rabinowitz18a.html) |
| [2019-09](https://mitibm.mit.edu/research/blog/clevrer-the-first-video-dataset-for-neuro-symbolic-reasoning/) | [CLEVRER: CoLlision Events for Video REpresentation and Reasoning](https://arxiv.org/abs/1910.01442) · Diagnostic study · Measured capability | Kexin Yi | [ICLR 2020](https://openreview.net/forum?id=HkxYzANYDB) |
| [2021-07](https://arxiv.org/abs/2107.12544v1) | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | [Philosophical Transactions of the Royal Society A 2026](https://doi.org/10.1098/rsta.2024.0529) |
| [2021-08](https://arxiv.org/abs/2108.01843v1) | **MBOM** · [Model-Based Opponent Modeling](https://arxiv.org/abs/2108.01843) | Xiaopeng Yu | [NeurIPS 2022](https://papers.nips.cc/paper_files/paper/2022/hash/b528459c99e929718a7d7e1697253d7f-Abstract-Conference.html) |
| [2022-01](https://arxiv.org/abs/2201.12085v1) | **NaviDroid** · [Guided Bug Crush: Assist Manual GUI Testing of Android Apps via Hint Moves](https://arxiv.org/abs/2201.12085) · Model-based UI testing precursor | Zhe Liu | [CHI 2022](https://doi.org/10.1145/3491102.3501903) |
| [2022-10](https://arxiv.org/abs/2210.05359v1) | [Mind's Eye: Grounded Language Model Reasoning through Simulation](https://arxiv.org/abs/2210.05359) | Ruibo Liu | [ICLR 2023](https://iclr.cc/virtual/2023/poster/11291) |
| [2023-04](https://arxiv.org/abs/2304.03442v1) | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | Joon Sung Park | [ACM UIST 2023](https://doi.org/10.1145/3586183.3606763) |
| [2023-05](https://arxiv.org/abs/2305.14223v1) | [Co-Learning Empirical Games & World Models](https://rlj.cs.umass.edu/2024/papers/Paper2.html) | Max Olan Smith | [Reinforcement Learning Journal 2024](https://rlj.cs.umass.edu/2024/papers/Paper2.html) |
| [2023-05](https://arxiv.org/abs/2305.14992v1) | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | Shibo Hao | [EMNLP 2023](https://aclanthology.org/2023.emnlp-main.507/) |
| [2023-05](https://arxiv.org/abs/2305.11358v1) | [Understanding the World to Solve Social Dilemmas Using Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2305.11358) | Manuel Rios | [ICLR Workshop on AI for Agent-Based Modelling 2023](https://slideslive.com/39001196/understanding-the-world-to-solve-social-dilemmas-using-multiagent-reinforcement-learning) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-04](https://arxiv.org/abs/2404.18400v1) | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28487) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.05956v1) | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) · Diagnostic study · Measured capability | Shiva Sreeram | [IEEE RA-L 2025](https://doi.org/10.1109/LRA.2025.3608656) |
| [2024-09](https://arxiv.org/abs/2409.03272v1) | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | Julong Wei | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696643) |
| [2024-10](https://arxiv.org/abs/2410.02664v1) | [Grounded Answers for Multi-agent Decision-making Problem through Generative World Model](https://arxiv.org/abs/2410.02664) | Zeyang Liu | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/52c21a32429a7d6050430b606a286a75-Abstract-Conference.html) |
| [2024-12](https://arxiv.org/abs/2412.09627v1) | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | Wenzhao Zheng | arXiv preprint |
| [2025-03](https://arxiv.org/abs/2503.22020v1) | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | Qingqing Zhao | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.html) |
| [2025-05](https://arxiv.org/abs/2505.17685v1) | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | Shuang Zeng | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html) |
| [2025-06](https://arxiv.org/abs/2506.06725v1) | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv preprint |
| [2025-08](https://arxiv.org/abs/2509.00559v1) | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | [COLM 2026](https://openreview.net/forum?id=JGSDyABvPH) |
| [2025-09](https://arxiv.org/abs/2510.02387v1) | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.04542v1) | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | Wolfgang Lehrach | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011823) |
| [2025-10](https://arxiv.org/abs/2510.03342v1) | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | Gemini Robotics Team | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=DwLrBBZfDl) | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.19270v1) | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a21db07ccc247b6383f78939c8f894c7-Abstract-Conference.html) |
| [2025-12](https://arxiv.org/abs/2512.10226v1) | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | Shuhan Tan | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_Latent_Chain-of-Thought_World_Modeling_for_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) |
| [2026-02](https://arxiv.org/abs/2602.11291v1) | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | Jinbang Huang | [ICLR Workshop on World Models 2026](https://openreview.net/pdf/5922001487467a2df3ddd88a77cd583ca6d9d2e4.pdf) |
| [2026-02](https://arxiv.org/abs/2603.00808v1) | [MetaMind: General and Cognitive World Models in Multi-Agent Systems by Meta-Theory of Mind](https://arxiv.org/abs/2603.00808) | Lingyi Wang | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.20119v1) | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | Jiahui Fu | [CoRL 2026](https://openreview.net/forum?id=5cXsYqAjNs) |
| [2026-03](https://openreview.net/forum?id=T5ACq6FQqh) | [Toward World Models for Epidemiology](https://arxiv.org/abs/2604.09519) | Zeeshan Memon | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=T5ACq6FQqh) |
| [2026-03](https://arxiv.org/abs/2603.14497v1) | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | Stefan Englmeier | [IEEE ITSC 2026 (author-reported)](https://iv.ee.hm.edu/projects/worldvlm/) |
| [2026-05](https://arxiv.org/abs/2605.03413v1) | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | Doojin Baek | [ICML 2026](https://proceedings.mlr.press/v306/baek26b.html) |
| [2026-06](https://arxiv.org/abs/2606.11482v1) | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | [ICML 2026](https://proceedings.mlr.press/v306/yu26bu.html) |
| [2026-06](https://arxiv.org/abs/2606.07089v1) | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | Yinzhou Tang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.05979v1) | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | Yi Yang | [CoRL 2026](https://openreview.net/forum?id=OIhLrULoIq) |
| [2026-07](https://arxiv.org/abs/2607.04927v1) | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | Jian Zhu | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.01531v1) | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.28624v1) | [PhiZero: A World Model Built Around Physical Language](https://arxiv.org/abs/2607.28624) | Shuyao Shang | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.13103v1) | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | Shuzhe Zhang | arXiv preprint |
| [2026-09](https://openreview.net/forum?id=KPuFM0WmRO) | **Djaffal et al.** · [Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning](https://arxiv.org/abs/2611.14419) · Diagnostic study · Measured capability | Souhaila Djaffal | [NeurIPS Workshop (NEmo) 2026](https://openreview.net/forum?id=KPuFM0WmRO) |
| [2026-09](https://arxiv.org/abs/2609.10540v1) | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2610.30136v1) | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | Zhuoyang Liu | arXiv preprint |
| [2026-11](https://aclanthology.org/2026.aacl-long.162/) | [WebWorld: Web-Simulated World Model](https://aclanthology.org/2026.aacl-long.162/) | Ting Huang | [IJCNLP–AACL 2026](https://aclanthology.org/2026.aacl-long.162/) |

#### Reflecting

反思 · Revise an existing account when new feedback exposes a mismatch.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2023-04](https://arxiv.org/abs/2304.03442v1) | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | Joon Sung Park | [ACM UIST 2023](https://doi.org/10.1145/3586183.3606763) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2024-10](https://openreview.net/forum?id=NEu8wgPctU) | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | Hang Wang | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29891) |
| [2024-11](https://arxiv.org/abs/2411.06559v1) | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | [TMLR 2025](https://openreview.net/forum?id=c617yA0HSq) |
| [2025-02](https://arxiv.org/abs/2502.16707v1) | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | Yunhai Feng | [CoRL 2025](https://proceedings.mlr.press/v305/feng25b.html) |
| [2025-06](https://arxiv.org/abs/2506.06725v1) | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv preprint |
| [2025-12](https://arxiv.org/abs/2512.08188v1) | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | Wenjiang Xu | [IEEE RA-L 2026](https://doi.org/10.1109/LRA.2026.3716133) |
| [2026-01](https://arxiv.org/abs/2601.13247v1) | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | Baochang Ren | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.668/) |
| [2026-02](https://arxiv.org/abs/2602.12063v1) | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | Yanjiang Guo | [ICML 2026](https://proceedings.mlr.press/v306/guo26i.html) |
| [2026-02](https://arxiv.org/abs/2602.06508v1) | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | Xiaokang Liu | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.13977v1) | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | Zhennan Jiang | [CoRL 2026](https://openreview.net/forum?id=QHIz2k4E88) |
| [2026-04](https://arxiv.org/abs/2604.09059v1) | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | Guoqing Wang | [CVPR Findings 2026](https://doi.org/10.1109/CVPRF71909.2026.00108) |
| [2026-05](https://arxiv.org/abs/2605.15705v1) | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | Tuo An | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152267) |
| [2026-05](https://arxiv.org/abs/2605.10347v1) | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | Weikai Xu | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.03603v1) | [World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning](https://arxiv.org/abs/2606.03603) | Yucheng Zhou | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1644/) |
| [2026-07](https://arxiv.org/abs/2607.15901v1) | [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/abs/2607.15901) | Zherui Yang | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.01531v1) | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.09516v1) | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | Zhaopeng Gu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41827v1) | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | Yifei Dong | arXiv preprint |

#### Enriching

知识补充 · Retrieve experience or external knowledge relevant to the current task.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2023-04](https://arxiv.org/abs/2304.03442v1) | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | Joon Sung Park | [ACM UIST 2023](https://doi.org/10.1145/3586183.3606763) |
| [2024-06](https://arxiv.org/abs/2406.13948v1) | [Citygpt: Empowering urban spatial cognition of large language models](https://arxiv.org/abs/2406.13948) | Jie Feng | [KDD 2025](https://doi.org/10.1145/3711896.3736878) |
| [2024-06](https://arxiv.org/abs/2406.08481v1) | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | Yingyan Li | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28868) |
| [2024-10](https://arxiv.org/abs/2410.13571v1) | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | Guosheng Zhao | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_DriveDreamer4D_World_Models_Are_Effective_Data_Machines_for_4D_Driving_CVPR_2025_paper.html) |
| [2024-10](https://arxiv.org/abs/2410.10738v1) | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | Yuqi Wang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/178f4666a84ecdd61e3b85145ed56484-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-01](https://arxiv.org/abs/2501.14729v1) | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | Xin Zhou | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_HERMES_A_Unified_Self-Driving_World_Model_for_Simultaneous_3D_Scene_ICCV_2025_paper.html) |
| [2025-10](https://openreview.net/forum?id=DwLrBBZfDl) | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=5ZaoXB3MdP) | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011447) |
| [2025-11](https://aclanthology.org/2025.findings-emnlp.504/) | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | Chang Yang | [Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.504/) |
| [2025-11](https://arxiv.org/abs/2511.02824v1) | [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | Ludovico Mitchener | arXiv preprint |
| [2025-12](https://arxiv.org/abs/2512.23180v1) | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | Tianchen Deng | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) |
| [2026-04](https://arxiv.org/abs/2604.15483v1) | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | Physical Intelligence | [CoRL 2026](https://openreview.net/forum?id=5XKFwWrW0v) |
| [2026-05](https://arxiv.org/abs/2605.06247v1) | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | Yuhua Jiang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.27677v1) | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | Kai Wang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.20562v1) | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | Sizhe Yang | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.18840v1) | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | Haisheng Su | arXiv preprint |

[逐篇归类依据 · Classification notes](taxonomy/evoke.md#classification-notes)

[↑ 返回目录 · Contents](#contents)

### Evaluate

**评估行动与改进行为** · How does model feedback change a decision? · 147 works

#### Inner-Loop Assessment and Optimization

内环评估与优化 · Compare candidate actions for the decision at hand.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2017-07](https://arxiv.org/abs/1707.03497v1) | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | Junhyuk Oh | [NeurIPS 2017](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) |
| [2018-04](https://repository.upenn.edu/mlab_papers/115) | **DPC** · [Data-driven model predictive control using random forests for building energy optimization and climate control](https://doi.org/10.1016/j.apenergy.2018.02.126) | Francesco Smarra | [Applied Energy 2018](https://doi.org/10.1016/j.apenergy.2018.02.126) |
| [2018-05](https://arxiv.org/abs/1805.12114v1) | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | Kurtland Chua | [NeurIPS 2018](https://proceedings.neurips.cc/paper_files/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) |
| [2018-06](https://arxiv.org/abs/1806.01242v1) | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | [ICML 2018](https://proceedings.mlr.press/v80/sanchez-gonzalez18a.html) |
| [2018-10](https://arxiv.org/abs/1810.06544v1) | [Deep Imitative Models for Flexible Inference, Planning, and Control](https://arxiv.org/html/1810.06544v1) | Nicholas Rhinehart | [ICLR 2020](https://iclr.cc/virtual_2020/poster_Skl4mRNYDr.html) |
| [2018-10](https://arxiv.org/abs/1810.01566v1) | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | [ICLR 2019](https://iclr.cc/virtual/2019/poster/852) |
| [2018-11](https://arxiv.org/abs/1811.04551v1) | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | [ICML 2019](https://proceedings.mlr.press/v97/hafner19a.html) |
| [2018-12](https://arxiv.org/abs/1812.00568v1) | [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) | Frederik Ebert | arXiv preprint |
| [2019-06](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) | **NMP** · [End-to-End Interpretable Neural Motion Planner](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) | Wenyuan Zeng | [CVPR 2019](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) |
| [2019-08](https://arxiv.org/abs/1908.05656v1) | [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) · Diagnostic study · Measured capability | Anton Bakhtin | [NeurIPS 2019](https://proceedings.neurips.cc/paper/2019/hash/4191ef5f6c1576762869ac49281130c9-Abstract.html) |
| [2019-10](https://arxiv.org/abs/1910.05313v1) | [Building HVAC Scheduling Using Reinforcement Learning via Neural Network Based Model Approximation](https://arxiv.org/abs/1910.05313) | Chi Zhang | [ACM BuildSys 2019](https://doi.org/10.1145/3360322.3360861) |
| [2019-11](https://arxiv.org/abs/1911.08265v1) | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | [Nature 2020](https://www.nature.com/articles/s41586-020-03051-4) |
| [2019-12](https://arxiv.org/abs/1912.01588v1) | [Leveraging Procedural Generation to Benchmark Reinforcement Learning](https://arxiv.org/abs/1912.01588) · Downstream task benchmark · Measured capability | Karl Cobbe | [ICML 2020](https://proceedings.mlr.press/v119/cobbe20a.html) |
| [2020-01](https://arxiv.org/abs/2001.07831v1) | [NeurOpt: Neural Network Based Optimization for Building Energy Management and Climate Control](https://arxiv.org/abs/2001.07831) | Achin Jain | [L4DC 2020](https://proceedings.mlr.press/v120/jain20a.html) |
| [2020-11](https://arxiv.org/abs/2011.03506v1) | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | Christopher Grimm | [NeurIPS 2020](https://proceedings.neurips.cc/paper_files/paper/2020/hash/3bb585ea00014b0e3ebe4c6dd165a358-Abstract.html) |
| [2021-07](https://arxiv.org/abs/2107.12544v1) | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | [Philosophical Transactions of the Royal Society A 2026](https://doi.org/10.1098/rsta.2024.0529) |
| [2021-07](https://arxiv.org/abs/2107.06857v1) | [Scalable Evaluation of Multi-Agent Reinforcement Learning with Melting Pot](https://arxiv.org/abs/2107.06857) · Downstream task benchmark · Measured capability | Joel Z. Leibo | [ICML 2021](https://proceedings.mlr.press/v139/leibo21a.html) |
| [2021-10](https://arxiv.org/abs/2111.00210v1) | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | [NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d5eca8dc3820cad9fe56a3bafda65ca1-Abstract.html) |
| [2021-12](https://arxiv.org/abs/2112.03227v1) | [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) · Downstream task benchmark · Measured capability | Oier Mees | [IEEE RA-L 2022](https://ieeexplore.ieee.org/document/9788026) |
| [2022-03](https://arxiv.org/abs/2203.04955v1) | **TD-MPC** · [Temporal Difference Learning for Model Predictive Control](https://arxiv.org/abs/2203.04955) | Nicklas Hansen | [ICML 2022](https://proceedings.mlr.press/v162/hansen22a.html) |
| [2023-07](https://arxiv.org/abs/2307.13854v1) | [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · Downstream task benchmark · Measured capability | Shuyan Zhou | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4410c0711e9154a7a2d26f9b3816d1ef-Abstract-Conference.html) |
| [2023-10](https://arxiv.org/abs/2310.11667v1) | [SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents](https://arxiv.org/abs/2310.11667) · Downstream task benchmark · Measured capability | Xuhui Zhou | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b3075b88e583a0e98d8b24338a613060-Abstract-Conference.html) |
| [2023-10](https://openreview.net/forum?id=Oxh5CstDJU) | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18722) |
| [2023-10](https://openreview.net/forum?id=9pKtcJcMP3) | [Video Language Planning](https://arxiv.org/abs/2310.10625) | Yilun Du | [ICLR 2024](https://iclr.cc/virtual/2024/poster/19282) |
| [2023-11](https://arxiv.org/abs/2311.17918v1) | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | Yuqi Wang | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) |
| [2023-12](https://openreview.net/forum?id=QM9fIbFCW6) | [Learning Discrete World Models for Heuristic Search](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) | Forest Agostinelli | [Reinforcement Learning Journal 2024](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-04](https://arxiv.org/abs/2404.18400v1) | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28487) |
| [2024-04](https://arxiv.org/abs/2404.07972v1) | [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972) · Downstream task benchmark · Measured capability | Tianbao Xie | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2024-06](https://arxiv.org/abs/2406.10714v1) | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | Arun Balajee Vasudevan | [ICRA 2025](https://ieeexplore.ieee.org/document/11127860) |
| [2024-06](https://arxiv.org/abs/2406.10667v1) | [UniZero: Generalized and Efficient Planning with Scalable Latent World Models](https://arxiv.org/abs/2406.10667) | Yuan Pu | [TMLR 2025](https://openreview.net/pdf/a9ab3ee7dbe630675d13d549d4adc3a11aa96b32.pdf) |
| [2024-08](https://arxiv.org/abs/2408.14197v1) | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | Yu Yang | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/33010) |
| [2024-09](https://arxiv.org/abs/2409.15730v1) | [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) | Lingyu Xiao | [ICRA 2025](https://ieeexplore.ieee.org/document/11127996/) |
| [2024-09](https://arxiv.org/abs/2409.02920v1) | [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) · Downstream task benchmark · Measured capability | Yao Mu | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Mu_RoboTwin_Dual-Arm_Robot_Benchmark_with_Generative_Digital_Twins_CVPR_2025_paper.html) |
| [2024-10](https://openreview.net/forum?id=GARbxyCV13) | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | [ICML 2025](https://proceedings.mlr.press/v267/zhou25t.html) |
| [2024-10](https://openreview.net/forum?id=moWiYJuSGF) | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28448) |
| [2024-11](https://arxiv.org/abs/2411.06559v1) | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | [TMLR 2025](https://openreview.net/forum?id=c617yA0HSq) |
| [2024-11](https://arxiv.org/abs/2411.15998v1) | [PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making](https://arxiv.org/abs/2411.15998) | Jonathan Light | [NeurIPS Workshop on Language Gamification 2024](https://openreview.net/forum?id=h1CNolYZnk) |
| [2025-04](https://arxiv.org/abs/2504.01941v1) | [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://arxiv.org/abs/2504.01941) | Yingyan Li | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Li_End-to-End_Driving_with_Online_Trajectory_Evaluation_via_BEV_World_Model_ICCV_2025_paper.html) |
| [2025-04](https://arxiv.org/abs/2504.13936v1) | [ViMo: A Generative Visual GUI World Model for App Agents](https://arxiv.org/abs/2504.13936) | Dezhao Luo | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007565) |
| [2025-04](https://arxiv.org/abs/2504.21024v1) | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.454/) |
| [2025-05](https://arxiv.org/abs/2505.21432v1) | [Hume: Introducing System-2 Thinking in Visual-Language-Action Model](https://arxiv.org/abs/2505.21432) | Haoming Song | arXiv preprint |
| [2025-05](https://arxiv.org/abs/2506.00613v1) | [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · Benchmark and method · Benchmark task interface | Julian Quevedo | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f5e909ac0324db03506b380c695ffaf-Abstract-Conference.html) |
| [2025-06](https://arxiv.org/abs/2506.13761v1) | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | Chuanruo Ning | [RSS 2025](https://doi.org/10.15607/rss.2025.xxi.145) |
| [2025-06](https://arxiv.org/abs/2506.18088v1) | [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088) · Downstream task benchmark · Measured capability | Tianxing Chen | [ICML 2026](https://proceedings.mlr.press/v306/chen26j.html) |
| [2025-06](https://arxiv.org/abs/2506.09985v1) | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv preprint |
| [2025-07](https://arxiv.org/abs/2507.00603v1) | [World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://arxiv.org/abs/2507.00603) | Yupeng Zheng | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_World4Drive_End-to-End_Autonomous_Driving_via_Intention-aware_Physical_Latent_World_Model_ICCV_2025_paper.html) |
| [2025-08](https://arxiv.org/abs/2508.11428v1) | [ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) | Jingyu Li | [ICRA 2026](https://ieeexplore.ieee.org/document/11696410) |
| [2025-08](https://arxiv.org/abs/2509.00559v1) | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | [COLM 2026](https://openreview.net/forum?id=JGSDyABvPH) |
| [2025-09](https://openreview.net/forum?id=1P9LOCLE2G) | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | [IROS 2026](https://doi.org/10.1109/iros61738.2026.11777425) |
| [2025-10](https://openreview.net/forum?id=wPEIStHxYH) | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732) |
| [2025-10](https://openreview.net/forum?id=DwLrBBZfDl) | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=5ZaoXB3MdP) | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011447) |
| [2025-10](https://openreview.net/forum?id=ptGmMFGWmk) | [ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2602.10884) | Jinqing Zhang | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007296) |
| [2025-12](https://arxiv.org/abs/2601.00844v1) | [Value-guided action planning with JEPA world models](https://arxiv.org/abs/2601.00844) | Matthieu Destrade | [Mila World Modeling Workshop 2026 (author-reported)](https://arxiv.org/abs/2601.00844) |
| [2026-02](https://arxiv.org/abs/2602.06949v1) | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | Shenyuan Gao | [ICML 2026](https://proceedings.mlr.press/v306/gao26q.html) |
| [2026-02](https://arxiv.org/abs/2602.04566v1) | **Dual Mind WM** · [Dual mind world model inspired network digital twin for access scheduling](https://arxiv.org/abs/2602.04566) | Hrishikesh Dutta | [IEEE PerCom Workshops 2026](https://doi.org/10.1109/percomworkshops68308.2026.11585429) |
| [2026-02](https://arxiv.org/abs/2602.01725v1) | [SafePred: A Predictive Guardrail for Computer-Using Agents via World Models](https://arxiv.org/abs/2602.01725) | Yurun Chen | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.19372v1) | [Seeing Farther and Smarter: Value-Guided Multi-Path Reflection for VLM Policy Optimization](https://arxiv.org/abs/2602.19372) | Yanting Yang | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11695749) |
| [2026-02](https://arxiv.org/abs/2602.14721v1) | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | [ICML 2026](https://proceedings.mlr.press/v306/xiao26o.html) |
| [2026-03](https://arxiv.org/abs/2603.21340v1) | [ARYA: A Physics-Constrained Composable & Deterministic World Model Architecture](https://arxiv.org/abs/2603.21340) | Seth Dobrin | [Journal of Advanced Robotics, Autonomous Systems and Human-Machine Interaction 2026](https://doi.org/10.66311/3070-6491.02.02.05) |
| [2026-03](https://arxiv.org/abs/2603.19312v1) | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150076) |
| [2026-03](https://openreview.net/forum?id=aXxYEmGBtF) | [Reinforcement Learning with World Models for Optimizing Alzheimer’s Disease Treatment Timing and Dosing](https://openreview.net/forum?id=aXxYEmGBtF) | David Scott Lewis | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=aXxYEmGBtF) |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.23269v1) | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | [Proceedings of the Royal Society A 2026](https://doi.org/10.1098/rspa.2026.0413) |
| [2026-05](https://arxiv.org/abs/2605.14723v1) | [Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model](https://arxiv.org/abs/2605.14723) | Minghao Wu | arXiv preprint |
| [2026-05](https://www.mdpi.com/2079-9292/15/11/2231) | [Graph Spatiotemporal World-Model-Driven Rolling MPC for Low-Carbon Economic Dispatch of Industrial-Park Integrated Electricity–Heat–Hydrogen Energy Systems](https://www.mdpi.com/2079-9292/15/11/2231) | Junling Liu | [Electronics 2026](https://www.mdpi.com/2079-9292/15/11/2231) |
| [2026-05](https://arxiv.org/abs/2605.15960v1) | [Imperfect World Models are Exploitable](https://arxiv.org/abs/2605.15960) · Foundations and theory | Logan Mondal Bhamidipaty | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154874) |
| [2026-05](https://doi.org/10.1109/noms69089.2026.11668257) | [Mobile Network Control with a World Model](https://arxiv.org/abs/2607.17747) | Maxime Bouton | [NOMS 2026](https://doi.org/10.1109/NOMS69089.2026.11668257) |
| [2026-05](https://arxiv.org/abs/2605.08954v1) | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2606.01027v1) | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | Pengfei Zhou | [CoRL 2026](https://openreview.net/forum?id=qvOl1xOUtn) |
| [2026-06](https://arxiv.org/abs/2606.32026v1) | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | Ying Wang | [NeurIPS Workshop (CWM) 2026](https://openreview.net/forum?id=yASi8okLc5) |
| [2026-06](https://openreview.net/forum?id=YQmrP0zjmh) | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | [ICML 2026](https://proceedings.mlr.press/v306/jiang26ae.html) |
| [2026-07](https://arxiv.org/abs/2607.01531v1) | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.03198v1) | [Reduced-Order Models: The Mother of World Models](https://arxiv.org/abs/2607.03198) · Survey or perspective · Function discussed | Rajat Ghosh | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.04434v1) | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) · Downstream task benchmark · Measured capability | Tianxing Chen | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.03942v1) | [ThermoForce: A Physics-Structured Interventional World Model for Building HVAC Control](https://arxiv.org/abs/2607.03942) | Yifan Wang | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.00917v1) | [Valdi: Value Diffusion World Models](https://arxiv.org/abs/2607.00917) | Christopher Lindenberg | [RLC Workshop (WMW) 2026](https://openreview.net/forum?id=HidwQVZZIe) |
| [2026-08](https://arxiv.org/abs/2608.16885v1) | [τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | Xiaowei Cai | [CoRL Workshop (LEAP) 2026](https://openreview.net/forum?id=g52Xqypuwy) |
| [2026-09](https://arxiv.org/abs/2609.32921v1) | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.02885v1) | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Kelvin Li | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2401/) |
| [2026-09](https://arxiv.org/abs/2609.20377v1) | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.32322v1) | [Not All Errors Matter: Decision-Relevant Prediction Error Predicts Planning Quality](https://arxiv.org/abs/2609.32322) · Diagnostic study · Measured capability | Linhao Wang | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2610.20609v1) | [SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) | Shaoyuan Xie | [CoRL 2026](https://openreview.net/forum?id=7vjPgJ7x2b) |
| [2026-11](https://arxiv.org/abs/2611.32483v1) | [CodeWAM: A Code World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.32483) | Zhisheng Chen | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32654v1) | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.35702v1) | [From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model](https://arxiv.org/abs/2611.35702) | Yao Tong | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.33764v1) | **HVAC CAL** · [Improving Building Energy Efficiency with an Indoor Environmental World Model and Counterfactual Adaptive Learning](https://arxiv.org/abs/2611.33764) | Xu Yang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41001v1) | **Yin et al.** · [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/abs/2611.41001) · Diagnostic study · Measured capability | Kaixuan Yin | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.06544v1) | [MKD2World: A Typed Spatial MarkDown World Model For Web Agents](https://arxiv.org/abs/2611.06544) | Zhihao Nan | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.10392v1) | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | Fengyi Wu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41757v1) | [WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation](https://arxiv.org/abs/2611.41757) · Benchmark and method · Measured capability | Chengzhi Wang | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.03945v1) | [CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models](https://arxiv.org/abs/2612.03945) | Hengjie Xie | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.03548v1) | [From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making](https://arxiv.org/abs/2612.03548) | Peng-zhe Mao | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.04040v1) | [Predictive-reactive digital twin for thermal-aware scheduling in multi-part wire arc additive manufacturing](https://arxiv.org/abs/2612.04040) | Xiaohan Li | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01237v1) | [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/abs/2612.01237) · Benchmark and method · Measured capability | Xu-Jing Ye | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.00814v1) | **Andreani** · [What do elite plans tell us? Matched controls for visual world-model planning](https://arxiv.org/abs/2612.00814) · Diagnostic study · Measured capability | Alexandre Cassimiro Andreani | arXiv preprint |

#### Outer-Loop Self-Improvement

外环自我改进 · Use feedback to update a policy or model that will be used again.

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [1990-06](https://www.sciencedirect.com/science/article/abs/pii/B9781558601413500304) | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) · Foundations and theory | Richard S. Sutton | [ICML 1990](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) |
| [2011-06](https://icml.cc/Conferences/2011/) | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | Marc Peter Deisenroth | [ICML 2011](https://icml.cc/2011/papers/323_icmlpaper.pdf) |
| [2016-12](https://academic.sologen.net/publications/) | [Value-Aware Loss Function for Model-based Reinforcement Learning](https://proceedings.mlr.press/v54/farahmand17a/farahmand17a.pdf) · Foundations and theory | Amir-massoud Farahmand | [AISTATS 2017](https://proceedings.mlr.press/v54/farahmand17a.html) |
| [2018-03](https://arxiv.org/abs/1803.10122v1) | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | [NeurIPS 2018](https://proceedings.neurips.cc/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) |
| [2018-06](https://arxiv.org/abs/1806.01242v1) | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | [ICML 2018](https://proceedings.mlr.press/v80/sanchez-gonzalez18a.html) |
| [2018-10](https://arxiv.org/abs/1810.01566v1) | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | [ICLR 2019](https://iclr.cc/virtual/2019/poster/852) |
| [2018-12](https://neurips.cc/Conferences/2018) | [Iterative Value-Aware Model Learning](https://proceedings.neurips.cc/paper_files/paper/2018/file/7a2347d96752880e3d58d72e9813cc14-Paper.pdf) · Foundations and theory | Amir-massoud Farahmand | [NeurIPS 2018](https://proceedings.neurips.cc/paper_files/paper/2018/hash/7a2347d96752880e3d58d72e9813cc14-Abstract.html) |
| [2019-03](https://arxiv.org/abs/1903.00374v1) | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | Lukasz Kaiser | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1766) |
| [2019-06](https://arxiv.org/abs/1906.08253v1) | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | Michael Janner | [NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/5faf461eff3099671ad63c6f3f094f7f-Abstract.html) |
| [2019-11](https://arxiv.org/abs/1911.08265v1) | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | [Nature 2020](https://www.nature.com/articles/s41586-020-03051-4) |
| [2019-12](https://arxiv.org/abs/1912.01603v1) | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1737) |
| [2020-05](https://arxiv.org/abs/2005.12126v1) | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | Seung Wook Kim | [CVPR 2020](https://openaccess.thecvf.com/content_CVPR_2020/html/Kim_Learning_to_Simulate_Dynamic_Environments_With_GameGAN_CVPR_2020_paper.html) |
| [2020-05](https://arxiv.org/abs/2005.05960v1) | **Plan2Explore** · [Planning to Explore via Self-Supervised World Models](https://arxiv.org/abs/2005.05960) | Ramanan Sekar | [ICML 2020](https://proceedings.mlr.press/v119/sekar20a.html) |
| [2020-10](https://arxiv.org/abs/2010.02193v1) | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | Danijar Hafner | [ICLR 2021](https://iclr.cc/virtual/2021/poster/2742) |
| [2021-05](https://arxiv.org/abs/2105.00636v1) | [Learning to drive from a world on rails](https://arxiv.org/abs/2105.00636) | Dian Chen | [ICCV 2021](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Learning_To_Drive_From_a_World_on_Rails_ICCV_2021_paper.html) |
| [2021-07](https://arxiv.org/abs/2107.12544v1) | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | [Philosophical Transactions of the Royal Society A 2026](https://doi.org/10.1098/rsta.2024.0529) |
| [2021-10](https://arxiv.org/abs/2111.00210v1) | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | [NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d5eca8dc3820cad9fe56a3bafda65ca1-Abstract.html) |
| [2022-05](https://arxiv.org/abs/2205.15023v1) | [Scalable Multi-Agent Model-Based Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) | Vladimir Egorov | [AAMAS 2022](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) |
| [2022-06](https://arxiv.org/abs/2206.14176v1) | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | Philipp Wu | [CoRL 2022](https://proceedings.mlr.press/v205/wu23c.html) |
| [2022-09](https://arxiv.org/abs/2209.00588v1) | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | [ICLR 2023](https://iclr.cc/virtual/2023/poster/11839) |
| [2022-10](https://arxiv.org/abs/2210.07729v1) | [Model-Based Imitation Learning for Urban Driving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) | Anthony Hu | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) |
| [2023-01](https://arxiv.org/abs/2301.04104v1) | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | [Nature 2025](https://doi.org/10.1038/s41586-025-08744-2) |
| [2023-06](https://arxiv.org/abs/2306.03310v1) | [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) · Downstream task benchmark · Measured capability | Bo Liu | [NeurIPS 2023](https://papers.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) |
| [2023-09](https://arxiv.org/abs/2309.14236v1) | [MoDem-V2: Visuo-Motor World Models for Real-World Robot Manipulation](https://arxiv.org/abs/2309.14236) | Patrick Lancaster | [ICRA 2024](https://doi.org/10.1109/ICRA57147.2024.10611121) |
| [2023-10](https://arxiv.org/abs/2310.06114v1) | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | Sherry Yang | [ICLR 2024](https://iclr.cc/virtual/2024/poster/17660) |
| [2023-10](https://openreview.net/forum?id=Oxh5CstDJU) | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18722) |
| [2024-02](https://arxiv.org/abs/2402.16720v1) | [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](https://arxiv.org/abs/2402.16720) | Qifeng Li | [ECCV 2024](https://doi.org/10.1007/978-3-031-72995-9_9) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.12399v1) | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | Eloi Alonso | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6bdde0373d53d4a501249547084bed43-Abstract-Conference.html) |
| [2024-06](https://arxiv.org/abs/2406.15836v1) | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | [TMLR 2025](https://openreview.net/pdf/831b296fbbb1e554ca38b45eb783ba0e3ce8eda2.pdf) |
| [2024-11](https://arxiv.org/abs/2411.10171v1) | [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) | Anant Garg | [IROS 2025](https://ieeexplore.ieee.org/document/11246663/) |
| [2025-01](https://arxiv.org/abs/2501.06605v1) | [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | Zixuan Chen | [Science China Information Sciences 2026 (author-reported)](https://chenzixuan99.github.io/homepage/) |
| [2025-01](https://arxiv.org/abs/2501.10100v1) | [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/abs/2501.10100) | Chenhao Li | [NeurIPS Workshop on Embodied World Models for Decision Making 2025](https://embodied-world-models.github.io/) |
| [2025-03](https://arxiv.org/abs/2503.10370v1) | [LUMOS: Language-Conditioned Imitation Learning with World Models](https://arxiv.org/abs/2503.10370) | Iman Nematollahi | [ICRA 2025](https://doi.org/10.1109/ICRA55743.2025.11127988) |
| [2025-04](https://arxiv.org/abs/2504.19077v1) | [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077) | Mitchell Goff | [CVPR Workshop on Data-Driven Autonomous Driving Simulation 2025](https://openaccess.thecvf.com/content/CVPR2025W/DDADS/html/Goff_Learning_to_Drive_from_a_World_Model_CVPRW_2025_paper.html) |
| [2025-04](https://arxiv.org/abs/2504.16680v1) | [Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots](https://arxiv.org/abs/2504.16680) | Chenhao Li | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=mcwLgO93ym) |
| [2025-04](https://arxiv.org/abs/2504.21024v1) | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.454/) |
| [2025-05](https://arxiv.org/abs/2505.19785v1) | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | [KDD 2026](https://doi.org/10.1145/3770854.3780292) |
| [2025-05](https://arxiv.org/abs/2505.16394v1) | [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://arxiv.org/abs/2505.16394) | Zhenjie Yang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c2915bc5961edb04e209a524ec167522-Abstract-Conference.html) |
| [2025-05](https://arxiv.org/abs/2505.19095v1) | [ScreenExplorer: Training a Vision-Language Model for Diverse Exploration in Open GUI World](https://arxiv.org/abs/2505.19095) | Runliang Niu | arXiv preprint |
| [2025-06](https://openreview.net/forum?id=B066epymUG) | [DiWA: Diffusion Policy Adaptation with World Models](https://arxiv.org/abs/2508.03645) | Akshay L Chandra | [CoRL 2025](https://proceedings.mlr.press/v305/chandra25a.html) |
| [2025-06](https://arxiv.org/abs/2506.06725v1) | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv preprint |
| [2025-09](https://arxiv.org/abs/2510.02387v1) | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv preprint |
| [2025-09](https://arxiv.org/abs/2509.24527v1) | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=wPEIStHxYH) | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732) |
| [2025-10](https://openreview.net/forum?id=DwLrBBZfDl) | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.19270v1) | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a21db07ccc247b6383f78939c8f894c7-Abstract-Conference.html) |
| [2025-10](https://openreview.net/forum?id=qE2FyvRvuF) | [WMPO: World Model-based Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2511.09515) | Fangqi Zhu | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007263) |
| [2025-11](https://www.ebiotrade.com/newsf/2025-11/20251103171121057.htm) | [Optimal microgrid operation considering accurate battery degradation–-World model-based reinforcement learning approach](https://doi.org/10.1016/j.est.2025.119151) | Jaemin Park | [Journal of Energy Storage 2026](https://doi.org/10.1016/j.est.2025.119151) |
| [2025-12](https://www.booksci.cn/literature/145926796.htm) | [A World Model framework with digital twin for scheduling demand-side resources under systemic complexity](https://doi.org/10.1016/j.egyai.2025.100660) | Xing He | [Energy and AI 2026](https://doi.org/10.1016/j.egyai.2025.100660) |
| [2026-02](https://arxiv.org/abs/2602.11075v1) | [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | Jiazhi Yang | [RSS 2026](https://doi.org/10.15607/rss.2026.xxii.012) |
| [2026-02](https://arxiv.org/abs/2602.04821v1) | [Safe Urban Traffic Control via Uncertainty-Aware Conformal Prediction and World-Model Reinforcement Learning](https://arxiv.org/abs/2602.04821) | Joydeep Chandra | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.14721v1) | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | [ICML 2026](https://proceedings.mlr.press/v306/xiao26o.html) |
| [2026-03](https://doi.org/10.1609/aaai.v40i22.38925) | [WorldAgen: Unified State-Action Prediction with Test-Time World Model Training](https://arxiv.org/abs/2609.08162) | Chi Wan | [AAAI 2026](https://doi.org/10.1609/aaai.v40i22.38925) |
| [2026-05](https://arxiv.org/abs/2605.18303v1) | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.32026v1) | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | Ying Wang | [NeurIPS Workshop (CWM) 2026](https://openreview.net/forum?id=yASi8okLc5) |
| [2026-06](https://arxiv.org/abs/2606.30639v1) | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | Xuan Zhang | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2221/) |
| [2026-07](https://arxiv.org/abs/2607.01531v1) | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.22701v1) | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | [SMC 2026](https://doi.org/10.1109/SMC63593.2026.11788877) |
| [2026-09](https://arxiv.org/abs/2609.09941v1) | [HaWMPO: Hallucination-Aware World Model-based Policy Optimization for Generalist Robot Policy](https://arxiv.org/abs/2609.09941) | Zengjue Chen | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2611.03690v1) | **Shi et al.** · [From Forecasting to Feedback: Evaluating Learned Dynamics for Tokamak Control](https://arxiv.org/abs/2611.03690) · Diagnostic study · Measured capability | Guoyang Shi | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32654v1) | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.36982v1) | [Which World-Model Errors Matter for Training Language Agents?](https://arxiv.org/abs/2611.36982) · Diagnostic study · Measured capability | Yuchen Mao | arXiv preprint |

[逐篇归类依据 · Classification notes](taxonomy/evaluate.md#classification-notes)

[↑ 返回目录 · Contents](#contents)

## Applications

### Robotics and Embodied AI

**机器人与具身智能** · 172 works. From visual goal planning to manipulation and recovery after failed actions. [Browse this domain by 4E](domains/robotics.md).

#### Visual planning and goal-conditioned control

Task from survey §8.1.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [1990-06](https://www.sciencedirect.com/science/article/abs/pii/B9781558601413500304) | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) · Foundations and theory | Richard S. Sutton | [ICML 1990](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) |
| [1996-02](https://cs.brown.edu/research/pubs/techreports/reports/96/cs96-08.pdf) | [Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) · Foundations and theory | Leslie Pack Kaelbling | [Artificial Intelligence 1998](https://doi.org/10.1016/S0004-3702(98)00023-X) |
| [2007-07](https://doi.org/10.1613/jair.2113) | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | [Journal of Artificial Intelligence Research 2007](https://doi.org/10.1613/jair.2113) |
| [2018-05](https://arxiv.org/abs/1805.12114v1) | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | Kurtland Chua | [NeurIPS 2018](https://proceedings.neurips.cc/paper_files/paper/2018/hash/3de568f8597b94bda53149c7d7f5958c-Abstract.html) |
| [2018-06](https://arxiv.org/abs/1806.01242v1) | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | [ICML 2018](https://proceedings.mlr.press/v80/sanchez-gonzalez18a.html) |
| [2018-10](https://arxiv.org/abs/1810.01566v1) | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | [ICLR 2019](https://iclr.cc/virtual/2019/poster/852) |
| [2018-11](https://arxiv.org/abs/1811.04551v1) | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | [ICML 2019](https://proceedings.mlr.press/v97/hafner19a.html) |
| [2018-12](https://arxiv.org/abs/1812.00568v1) | [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) | Frederik Ebert | arXiv preprint |
| [2020-11](https://arxiv.org/abs/2011.03506v1) | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | Christopher Grimm | [NeurIPS 2020](https://proceedings.neurips.cc/paper_files/paper/2020/hash/3bb585ea00014b0e3ebe4c6dd165a358-Abstract.html) |
| [2021-10](https://arxiv.org/abs/2111.00210v1) | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | [NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d5eca8dc3820cad9fe56a3bafda65ca1-Abstract.html) |
| [2022-03](https://arxiv.org/abs/2203.04955v1) | **TD-MPC** · [Temporal Difference Learning for Model Predictive Control](https://arxiv.org/abs/2203.04955) | Nicklas Hansen | [ICML 2022](https://proceedings.mlr.press/v162/hansen22a.html) |
| [2023-01](https://arxiv.org/abs/2302.00111v1) | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | Yilun Du | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) |
| [2023-09](https://arxiv.org/abs/2309.14236v1) | [MoDem-V2: Visuo-Motor World Models for Real-World Robot Manipulation](https://arxiv.org/abs/2309.14236) | Patrick Lancaster | [ICRA 2024](https://doi.org/10.1109/ICRA57147.2024.10611121) |
| [2023-10](https://openreview.net/forum?id=Oxh5CstDJU) | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18722) |
| [2023-10](https://openreview.net/forum?id=9pKtcJcMP3) | [Video Language Planning](https://arxiv.org/abs/2310.10625) | Yilun Du | [ICLR 2024](https://iclr.cc/virtual/2024/poster/19282) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2024-10](https://openreview.net/forum?id=GARbxyCV13) | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | [ICML 2025](https://proceedings.mlr.press/v267/zhou25t.html) |
| [2024-11](https://arxiv.org/abs/2411.14499v1) | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | Jingtao Ding | [ACM Computing Surveys 2026](https://doi.org/10.1145/3746449) |
| [2024-12](https://arxiv.org/abs/2501.00296v1) | [From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models](https://arxiv.org/abs/2501.00296) | Ashay Athalye | [IEEE RA-L 2026](https://doi.org/10.1109/LRA.2026.3662533) |
| [2025-06](https://arxiv.org/abs/2506.23919v1) | [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | Haonan Chen | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696379) |
| [2025-06](https://arxiv.org/abs/2506.13761v1) | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | Chuanruo Ning | [RSS 2025](https://doi.org/10.15607/rss.2025.xxi.145) |
| [2025-06](https://arxiv.org/abs/2506.16565v1) | [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/abs/2506.16565) | Yuxin Chen | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696601) |
| [2025-06](https://arxiv.org/abs/2506.09985v1) | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv preprint |
| [2025-09](https://openreview.net/forum?id=1P9LOCLE2G) | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | [IROS 2026](https://doi.org/10.1109/iros61738.2026.11777425) |
| [2025-10](https://arxiv.org/abs/2510.16732v1) | [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) · Survey or perspective · Function discussed | Xinqing Li | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=wPEIStHxYH) | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732) |
| [2025-10](https://openreview.net/forum?id=XZ0pRezf4O) | [PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation](https://arxiv.org/abs/2601.03782) | Wenlong Huang | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Huang_PointWorld_Scaling_3D_World_Models_for_In-The-Wild_Robotic_Manipulation_CVPR_2026_paper.html) |
| [2026-01](https://arxiv.org/abs/2601.13247v1) | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | Baochang Ren | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.668/) |
| [2026-02](https://arxiv.org/abs/2602.06949v1) | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | Shenyuan Gao | [ICML 2026](https://proceedings.mlr.press/v306/gao26q.html) |
| [2026-02](https://arxiv.org/abs/2602.19372v1) | [Seeing Farther and Smarter: Value-Guided Multi-Path Reflection for VLM Policy Optimization](https://arxiv.org/abs/2602.19372) | Yanting Yang | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11695749) |
| [2026-03](https://arxiv.org/abs/2603.19312v1) | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150076) |
| [2026-03](https://arxiv.org/abs/2603.14482v1) | [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | Lorenzo Mur-Labadia | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4392) |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2605.00080v1) | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | Bohan Hou | [The International Journal of Robotics Research 2026](https://doi.org/10.1177/02783649261488980) |
| [2026-04](https://arxiv.org/abs/2604.23269v1) | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | [Proceedings of the Royal Society A 2026](https://doi.org/10.1098/rspa.2026.0413) |
| [2026-05](https://arxiv.org/abs/2605.06388v1) | [Reconstruction or Semantics? What Makes a Latent Space Useful for Robotic World Models](https://arxiv.org/abs/2605.06388) | Nilaksh | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/139014) |
| [2026-06](https://arxiv.org/abs/2606.32026v1) | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | Ying Wang | [NeurIPS Workshop (CWM) 2026](https://openreview.net/forum?id=yASi8okLc5) |
| [2026-08](https://arxiv.org/abs/2608.17542v1) | [No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models](https://arxiv.org/abs/2608.17542) | Jack Boylan | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.22294v1) | [Semantic Role-Structured World Model for Physical Interaction Planning](https://arxiv.org/abs/2608.22294) | Juntao Cheng | [ECCV Workshop (X-Reason) 2026](https://openreview.net/forum?id=jYRMVZx6mM) |
| [2026-09](https://arxiv.org/abs/2609.32921v1) | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.24778v1) | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | Randall Balestriero | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32654v1) | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32776v1) | [Learning World Models through Contrastive Identification of Actions](https://arxiv.org/abs/2611.32776) | Hayeong Lee | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41001v1) | **Yin et al.** · [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/abs/2611.41001) · Diagnostic study · Measured capability | Kaixuan Yin | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41827v1) | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | Yifei Dong | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.10392v1) | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | Fengyi Wu | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.00814v1) | **Andreani** · [What do elite plans tell us? Matched controls for visual world-model planning](https://arxiv.org/abs/2612.00814) · Diagnostic study · Measured capability | Alexandre Cassimiro Andreani | arXiv preprint |

#### Multi-task manipulation and action generation

Task from survey §8.1.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2020-10](https://arxiv.org/abs/2010.04296v1) | [CausalWorld: A Robotic Manipulation Benchmark for Causal Structure and Transfer Learning](https://arxiv.org/abs/2010.04296v1) · Benchmark environment · Benchmark task interface | Ossama Ahmed | [ICLR 2021](https://openreview.net/forum?id=SK7A5pdrgov) |
| [2021-12](https://arxiv.org/abs/2112.03227v1) | [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) · Downstream task benchmark · Measured capability | Oier Mees | [IEEE RA-L 2022](https://ieeexplore.ieee.org/document/9788026) |
| [2023-01](https://arxiv.org/abs/2302.00111v1) | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | Yilun Du | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1d5b9233ad716a43be5c0d3023cb82d0-Abstract-Conference.html) |
| [2023-06](https://arxiv.org/abs/2306.03310v1) | [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) · Downstream task benchmark · Measured capability | Bo Liu | [NeurIPS 2023](https://papers.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) |
| [2023-07](https://doi.org/10.15607/rss.2023.xix.012) | [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | Russell Mendonca | [RSS 2023](https://doi.org/10.15607/RSS.2023.XIX.012) |
| [2023-10](https://arxiv.org/abs/2310.08576v1) | [Learning to Act from Actionless Videos through Dense Correspondences](https://arxiv.org/abs/2310.08576) | Po-Chen Ko | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18812) |
| [2023-10](https://openreview.net/forum?id=NxoFmGgWC9) | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | Hongtao Wu | [ICLR 2024](https://iclr.cc/virtual/2024/poster/18762) |
| [2024-02](https://arxiv.org/abs/2402.15391v1) | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | [ICML 2024](https://proceedings.mlr.press/v235/bruce24a.html) |
| [2024-04](https://arxiv.org/abs/2404.12377v1) | [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | Siyuan Zhou | [ICML 2024](https://proceedings.mlr.press/v235/zhou24f.html) |
| [2024-06](https://arxiv.org/abs/2406.14540v1) | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | Fangqi Zhu | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhu_IRASim_A_Fine-Grained_World_Model_for_Robot_Manipulation_ICCV_2025_paper.html) |
| [2024-09](https://arxiv.org/abs/2409.02920v1) | [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) · Downstream task benchmark · Measured capability | Yao Mu | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Mu_RoboTwin_Dual-Arm_Robot_Benchmark_with_Generative_Digital_Twins_CVPR_2025_paper.html) |
| [2024-10](https://openreview.net/forum?id=lfRYzd8ady) | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | Aidan Scannell | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28506) |
| [2024-10](https://openreview.net/forum?id=VYOe2eBQeh) | [Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758) | Seonghyeon Ye | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29409) |
| [2024-10](https://arxiv.org/abs/2410.18072v1) | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | Yiran Qin | [ICML 2025](https://proceedings.mlr.press/v267/qin25f.html) |
| [2024-12](https://arxiv.org/abs/2412.14803v1) | [Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | Yucheng Hu | [ICML 2025](https://proceedings.mlr.press/v267/hu25g.html) |
| [2025-01](https://arxiv.org/abs/2501.14622v1) | [ACT-JEPA: Novel Joint-Embedding Predictive Architecture for Efficient Policy Representation Learning](https://arxiv.org/abs/2501.14622) | Aleksandar Vujinovic | [IEEE Access 2026](https://doi.org/10.1109/ACCESS.2026.3696039) |
| [2025-01](https://arxiv.org/abs/2501.03575v1) | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv preprint |
| [2025-01](https://arxiv.org/abs/2501.01895v1) | [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/abs/2501.01895) | Siyuan Huang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/360052c2c6d0c8ec24c476d43236ab25-Abstract-Conference.html) |
| [2025-01](https://arxiv.org/abs/2501.09781v1) | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ren_VideoWorld_Exploring_Knowledge_Learning_from_Unlabeled_Videos_CVPR_2025_paper.html) |
| [2025-03](https://arxiv.org/abs/2503.22020v1) | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | Qingqing Zhao | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_CoT-VLA_Visual_Chain-of-Thought_Reasoning_for_Vision-Language-Action_Models_CVPR_2025_paper.html) |
| [2025-04](https://arxiv.org/abs/2504.02792v1) | [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) | Chuning Zhu | [RSS 2025](https://doi.org/10.15607/rss.2025.xxi.015) |
| [2025-05](https://arxiv.org/abs/2505.15659v1) | [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) | Ruijie Zheng | [CoRL 2025](https://proceedings.mlr.press/v305/zheng25a.html) |
| [2025-05](https://arxiv.org/abs/2505.21432v1) | [Hume: Introducing System-2 Thinking in Visual-Language-Action Model](https://arxiv.org/abs/2505.21432) | Haoming Song | arXiv preprint |
| [2025-06](https://arxiv.org/abs/2506.18088v1) | [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088) · Downstream task benchmark · Measured capability | Tianxing Chen | [ICML 2026](https://proceedings.mlr.press/v306/chen26j.html) |
| [2025-07](https://arxiv.org/abs/2507.12898v1) | [Vidar: Embodied Video Diffusion Model for Generalist Manipulation](https://arxiv.org/abs/2507.12898) | Yao Feng | arXiv preprint |
| [2025-08](https://arxiv.org/abs/2508.05635v1) | [Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8e773e9e463e97b930c47621b6777159-Abstract-Conference.html) | Yue Liao | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008250) |
| [2025-09](https://arxiv.org/abs/2509.21027v1) | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | Sibo Li | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=wPEIStHxYH) | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10006732) |
| [2025-10](https://arxiv.org/abs/2510.03342v1) | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | Gemini Robotics Team | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=UPHlqbZFZB) | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | Yichao Shen | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/89a3b655a8b68ae1c76b768152c9c19d-Abstract-Conference.html) |
| [2025-12](https://arxiv.org/abs/2512.13030v1) | [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | Hongzhe Bi | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Bi_Motus_A_Unified_Latent_Action_World_Model_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.17661v1) | [Vidarc: Embodied Video Diffusion Model for Closed-loop Control](https://arxiv.org/abs/2512.17661) | Yao Feng | arXiv preprint |
| [2026-01](https://arxiv.org/abs/2602.00096v1) | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | Zhengqing Gao | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.17259v1) | [FRAPPE: Infusing World Modeling into Generalist Policies via Multiple Future Representation Alignment](https://arxiv.org/abs/2602.17259) | Han Zhao | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.12215v1) | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](https://arxiv.org/abs/2602.12215) | Jiangran Lyu | [RSS 2026](https://www.roboticsproceedings.org/rss22/p210.html) |
| [2026-02](https://arxiv.org/abs/2602.22818v1) | [LeRobot: An Open-Source Library for End-to-End Robot Learning](https://arxiv.org/abs/2602.22818) · Evaluation software · Supporting software | Remi Cadene | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c702175bc31584c52c28cc20731db371-Abstract-Conference.html) |
| [2026-02](https://arxiv.org/abs/2602.10098v1) | [VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model](https://arxiv.org/abs/2602.10098) | Jingwen Sun | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3580) |
| [2026-02](https://arxiv.org/abs/2602.15922v1) | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | Seonghyeon Ye | [CoRL 2026](https://openreview.net/forum?id=Bshs9HDDiu) |
| [2026-02](https://arxiv.org/abs/2602.22010v1) | [World Guidance: World Modeling in Condition Space for Action Generation](https://arxiv.org/abs/2602.22010) | Yue Su | [ICML 2026](https://proceedings.mlr.press/v306/su26c.html) |
| [2026-03](https://arxiv.org/abs/2603.16666v1) | [Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | Tianyuan Yuan | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149922) |
| [2026-03](https://arxiv.org/abs/2603.17240v1) | [GigaWorld-Policy: An Efficient Action-Centered World–Action Model](https://arxiv.org/abs/2603.17240) | Angen Ye | [ECCV 2026](https://doi.org/10.1007/978-3-032-37553-7_18) |
| [2026-03](https://arxiv.org/abs/2603.19201v1) | [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | Yuhang Zheng | arXiv preprint |
| [2026-03](https://doi.org/10.1609/aaai.v40i22.38925) | [WorldAgen: Unified State-Action Prediction with Test-Time World Model Training](https://arxiv.org/abs/2609.08162) | Chi Wan | [AAAI 2026](https://doi.org/10.1609/aaai.v40i22.38925) |
| [2026-04](https://arxiv.org/abs/2605.00078v1) | [Being-H0.7: A Latent World-Action Model from Egocentric Videos](https://arxiv.org/abs/2605.00078) | Hao Luo | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149267) |
| [2026-04](https://arxiv.org/abs/2604.16484v1) | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | Yueci Deng | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.27792v1) | [Motubrain: An Advanced World Action Model for Robot Control](https://arxiv.org/abs/2604.27792) | Motubrain Team | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2605.00080v1) | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | Bohan Hou | [The International Journal of Robotics Research 2026](https://doi.org/10.1177/02783649261488980) |
| [2026-04](https://arxiv.org/abs/2604.15483v1) | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | Physical Intelligence | [CoRL 2026](https://openreview.net/forum?id=5XKFwWrW0v) |
| [2026-05](https://arxiv.org/abs/2605.06247v1) | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | Yuhua Jiang | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.15705v1) | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | Tuo An | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152267) |
| [2026-05](https://arxiv.org/abs/2605.07079v1) | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | Xinyu Zhang | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148146) |
| [2026-05](https://arxiv.org/abs/2605.06481v1) | [OA-WAM: Object-Addressable World Action Model for Robust Robot Manipulation](https://arxiv.org/abs/2605.06481) | Yushan Liu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2606.01027v1) | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | Pengfei Zhou | [CoRL 2026](https://openreview.net/forum?id=qvOl1xOUtn) |
| [2026-06](https://arxiv.org/abs/2606.02800v1) | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | NVIDIA | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.07089v1) | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | Yinzhou Tang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.15768v1) | [LaWAM: Latent World Action Models for Efficient Dynamics-Aware Robot Policies](https://arxiv.org/abs/2606.15768) | Jialei Chen | [CoRL 2026](https://openreview.net/forum?id=mw8BgE8ADo) |
| [2026-06](https://arxiv.org/abs/2606.30534v1) | [Orca: The World is in Your Mind](https://arxiv.org/abs/2606.30534) | Yihao Wang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.11184v1) | [TacForeSight: Force-Guided Tactile World Model for Contact-Rich Manipulation](https://arxiv.org/abs/2606.11184) | Yujie Zang | [IEEE RA-L 2026](https://doi.org/10.1109/lra.2026.3751971) |
| [2026-06](https://arxiv.org/abs/2606.05979v1) | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | Yi Yang | [CoRL 2026](https://openreview.net/forum?id=OIhLrULoIq) |
| [2026-07](https://arxiv.org/abs/2607.04927v1) | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | Jian Zhu | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.04434v1) | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) · Downstream task benchmark · Measured capability | Tianxing Chen | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.06559v1) | [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/abs/2607.06559) | Haoyu Zhao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.13489v1) | [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/abs/2608.13489) | DreamX Team | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.04404v1) | [Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models](https://arxiv.org/abs/2608.04404) | Weiheng Zhao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.07619v1) | [GWM-VLA: Geometry-Aware Latent World Modeling for Vision-Language-Action Learning](https://arxiv.org/abs/2608.07619) | Yanping Zhao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.09381v1) | [JEPA-WAM: Learning Vision-Language-Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381) | Yihan Lin | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.03701v1) | [LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipulation](https://arxiv.org/abs/2608.03701) | Fan Yang | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.05799v1) | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) · Diagnostic study · Measured capability | Yixiang Chen | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.06375v1) | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | Zhe Li | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.10464v1) | [Semigroup-JEPA: Latent Dynamics Consistency for Zero-Shot Physics Generalization](https://arxiv.org/abs/2609.10464) | Andy Zeyi Liu | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.16644v1) | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | Zhuo Li | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2610.30136v1) | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | Zhuoyang Liu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41351v1) | **E2EWAM** · [Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models](https://arxiv.org/abs/2611.41351) | Junming Zhao | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.37674v1) | [M-WAM: Motion-Centric World Action Model](https://arxiv.org/abs/2611.37674) | Guangyang Wu | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41757v1) | [WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation](https://arxiv.org/abs/2611.41757) · Benchmark and method · Measured capability | Chengzhi Wang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.34130v1) | [WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics](https://arxiv.org/abs/2611.34130) · Diagnostic study · Measured capability | Ziyuan Chu | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01086v1) | [Contact-WAM: Unifying Geometry and Touch in World Action Models](https://arxiv.org/abs/2612.01086) | Arman Akbari | arXiv preprint |

#### Policy improvement through imagination

Task from survey §8.1.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2011-06](https://icml.cc/Conferences/2011/) | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | Marc Peter Deisenroth | [ICML 2011](https://icml.cc/2011/papers/323_icmlpaper.pdf) |
| [2019-06](https://arxiv.org/abs/1906.08253v1) | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | Michael Janner | [NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/5faf461eff3099671ad63c6f3f094f7f-Abstract.html) |
| [2019-12](https://arxiv.org/abs/1912.01603v1) | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1737) |
| [2020-05](https://arxiv.org/abs/2005.05960v1) | **Plan2Explore** · [Planning to Explore via Self-Supervised World Models](https://arxiv.org/abs/2005.05960) | Ramanan Sekar | [ICML 2020](https://proceedings.mlr.press/v119/sekar20a.html) |
| [2021-10](https://arxiv.org/abs/2110.14565v1) | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | Fei Deng | [ICML 2022](https://proceedings.mlr.press/v162/deng22a.html) |
| [2022-06](https://arxiv.org/abs/2206.14176v1) | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | Philipp Wu | [CoRL 2022](https://proceedings.mlr.press/v205/wu23c.html) |
| [2022-06](https://arxiv.org/abs/2206.14244v1) | **MWM** · [Masked World Models for Visual Control](https://proceedings.mlr.press/v205/seo23a.html) | Younggyo Seo | [CoRL 2022](https://proceedings.mlr.press/v205/seo23a.html) |
| [2023-01](https://arxiv.org/abs/2301.04104v1) | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | [Nature 2025](https://doi.org/10.1038/s41586-025-08744-2) |
| [2023-02](https://arxiv.org/abs/2302.02408v1) | [Multi-View Masked World Models for Visual Robotic Manipulation](https://proceedings.mlr.press/v202/seo23a.html) | Younggyo Seo | [ICML 2023](https://proceedings.mlr.press/v202/seo23a.html) |
| [2023-10](https://arxiv.org/abs/2310.06114v1) | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | Sherry Yang | [ICLR 2024](https://iclr.cc/virtual/2024/poster/17660) |
| [2024-10](https://openreview.net/forum?id=3RSLW9YSgk) | [Dream to Manipulate: Compositional World Models Empowering Robot Imitation Learning with Imagination](https://arxiv.org/abs/2412.14957) | Leonardo Barcellona | [ICLR 2025](https://iclr.cc/virtual/2025/poster/31075) |
| [2025-01](https://arxiv.org/abs/2501.10100v1) | [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/abs/2501.10100) | Chenhao Li | [NeurIPS Workshop on Embodied World Models for Decision Making 2025](https://embodied-world-models.github.io/) |
| [2025-03](https://arxiv.org/abs/2503.10370v1) | [LUMOS: Language-Conditioned Imitation Learning with World Models](https://arxiv.org/abs/2503.10370) | Iman Nematollahi | [ICRA 2025](https://doi.org/10.1109/ICRA55743.2025.11127988) |
| [2025-04](https://arxiv.org/abs/2504.16693v1) | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | Wenxuan Li | [RSS 2025](https://roboticsproceedings.org/rss21/p153.html) |
| [2025-04](https://arxiv.org/abs/2504.16680v1) | [Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots](https://arxiv.org/abs/2504.16680) | Chenhao Li | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=mcwLgO93ym) |
| [2025-05](https://arxiv.org/abs/2505.12705v1) | [DreamGen: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705) | Joel Jang | [CoRL 2025](https://proceedings.mlr.press/v305/jang25a.html) |
| [2025-05](https://arxiv.org/abs/2506.00613v1) | [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · Benchmark and method · Benchmark task interface | Julian Quevedo | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f5e909ac0324db03506b380c695ffaf-Abstract-Conference.html) |
| [2025-06](https://openreview.net/forum?id=B066epymUG) | [DiWA: Diffusion Policy Adaptation with World Models](https://arxiv.org/abs/2508.03645) | Akshay L Chandra | [CoRL 2025](https://proceedings.mlr.press/v305/chandra25a.html) |
| [2025-06](https://arxiv.org/abs/2506.23135v1) | [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | Yu Shang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5c1ff00b27ba052039bb41531236baac-Abstract-Conference.html) |
| [2025-08](https://arxiv.org/abs/2508.17600v1) | [GWM: Towards Scalable Gaussian World Models for Robotic Manipulation](https://arxiv.org/abs/2508.17600) | Guanxing Lu | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Lu_GWM_Towards_Scalable_Gaussian_World_Models_for_Robotic_Manipulation_ICCV_2025_paper.html) |
| [2025-10](https://arxiv.org/abs/2510.10125v1) | [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | Yanjiang Guo | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011332) |
| [2025-10](https://openreview.net/forum?id=qE2FyvRvuF) | [WMPO: World Model-based Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2511.09515) | Fangqi Zhu | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007263) |
| [2026-02](https://arxiv.org/abs/2602.11075v1) | [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | Jiazhi Yang | [RSS 2026](https://doi.org/10.15607/rss.2026.xxii.012) |
| [2026-02](https://arxiv.org/abs/2602.12063v1) | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | Yanjiang Guo | [ICML 2026](https://proceedings.mlr.press/v306/guo26i.html) |
| [2026-02](https://arxiv.org/abs/2602.06508v1) | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | Xiaokang Liu | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.13977v1) | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | Zhennan Jiang | [CoRL 2026](https://openreview.net/forum?id=QHIz2k4E88) |
| [2026-03](https://arxiv.org/abs/2603.08546v1) | [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546) | Yixuan Wang | [RSS 2026](https://www.roboticsproceedings.org/rss22/p018.html) |
| [2026-04](https://arxiv.org/abs/2605.00080v1) | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | Bohan Hou | [The International Journal of Robotics Research 2026](https://doi.org/10.1177/02783649261488980) |
| [2026-05](https://arxiv.org/abs/2605.07079v1) | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | Xinyu Zhang | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148146) |
| [2026-05](https://arxiv.org/abs/2605.18303v1) | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.18960v1) | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | Zirui Zheng | [CoRL 2026](https://openreview.net/forum?id=f9grq4Ncx9) |
| [2026-07](https://arxiv.org/abs/2607.02431v1) | [WorldSample: Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431) | Yuquan Xue | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.09941v1) | [HaWMPO: Hallucination-Aware World Model-based Policy Optimization for Generalist Robot Policy](https://arxiv.org/abs/2609.09941) | Zengjue Chen | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.32654v1) | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.02020v1) | [World Action Models Are Strong Semi-Supervised Imitation Learners](https://arxiv.org/abs/2612.02020) | Jiachen Jiang | arXiv preprint |

#### State maintenance and recovery in long tasks

Task from survey §8.1.4

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2025-01](https://arxiv.org/abs/2501.06605v1) | [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | Zixuan Chen | [Science China Information Sciences 2026 (author-reported)](https://chenzixuan99.github.io/homepage/) |
| [2025-02](https://arxiv.org/abs/2502.16707v1) | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | Yunhai Feng | [CoRL 2025](https://proceedings.mlr.press/v305/feng25b.html) |
| [2025-07](https://arxiv.org/abs/2507.01424v1) | [TriVLA: A Triple-System-Based Unified Vision-Language-Action Model with Episodic World Modeling for General Robot Control](https://arxiv.org/abs/2507.01424) | Zhenyang Liu | [ACM Multimedia 2026 (author-reported)](https://yanweifu.github.io/Papers) |
| [2025-10](https://arxiv.org/abs/2510.03342v1) | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | Gemini Robotics Team | arXiv preprint |
| [2025-12](https://arxiv.org/abs/2512.08188v1) | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | Wenjiang Xu | [IEEE RA-L 2026](https://doi.org/10.1109/LRA.2026.3716133) |
| [2026-02](https://arxiv.org/abs/2602.11291v1) | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | Jinbang Huang | [ICLR Workshop on World Models 2026](https://openreview.net/pdf/5922001487467a2df3ddd88a77cd583ca6d9d2e4.pdf) |
| [2026-02](https://arxiv.org/abs/2602.20119v1) | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | Jiahui Fu | [CoRL 2026](https://openreview.net/forum?id=5cXsYqAjNs) |
| [2026-03](https://arxiv.org/abs/2603.13528v1) | [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | Dayou Li | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.16484v1) | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | Yueci Deng | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.27677v1) | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | Kai Wang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.18960v1) | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | Zirui Zheng | [CoRL 2026](https://openreview.net/forum?id=f9grq4Ncx9) |
| [2026-06](https://arxiv.org/abs/2606.20562v1) | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | Sizhe Yang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.05979v1) | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | Yi Yang | [CoRL 2026](https://openreview.net/forum?id=OIhLrULoIq) |
| [2026-07](https://arxiv.org/abs/2607.18840v1) | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | Haisheng Su | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.09516v1) | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | Zhaopeng Gu | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.13103v1) | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | Shuzhe Zhang | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.16885v1) | [τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | Xiaowei Cai | [CoRL Workshop (LEAP) 2026](https://openreview.net/forum?id=g52Xqypuwy) |
| [2026-10](https://arxiv.org/abs/2610.30136v1) | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | Zhuoyang Liu | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01530v1) | [ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models](https://arxiv.org/abs/2612.01530) · Diagnostic study · Measured capability | Guo An | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.03548v1) | [From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making](https://arxiv.org/abs/2612.03548) | Peng-zhe Mao | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01237v1) | [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/abs/2612.01237) · Benchmark and method · Measured capability | Xu-Jing Ye | arXiv preprint |

#### Scene prediction and robot simulation

Additional reading topic

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2024-06](https://arxiv.org/abs/2406.14540v1) | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | Fangqi Zhu | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhu_IRASim_A_Fine-Grained_World_Model_for_Robot_Manipulation_ICCV_2025_paper.html) |
| [2024-12](https://seerkfang.github.io/world-model-benchmark.github.io/) | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | Dacheng Li | [NeurIPS Datasets and Benchmarks 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ec03ed08a3fcb59e1c815b5598beff1-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-05](https://arxiv.org/abs/2505.05512v1) | [Occupancy World Model for Robots](https://arxiv.org/abs/2505.05512) | Zhang Zhang | arXiv preprint |
| [2025-09](https://arxiv.org/abs/2509.21027v1) | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | Sibo Li | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.05799v1) | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) · Diagnostic study · Measured capability | Yixiang Chen | arXiv preprint |

[↑ 返回目录 · Contents](#contents)

### Autonomous Driving and Transportation

**自动驾驶与交通** · 86 works. From predicting occupancy and motion to comparing maneuvers in a closed driving loop. [Browse this domain by 4E](domains/driving.md).

#### Traffic state and multi-agent motion

Task from survey §8.2.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2019-05](https://arxiv.org/abs/1905.01296v1) | [PRECOG: PREdiction Conditioned on Goals in Visual Multi-Agent Settings](https://arxiv.org/html/1905.01296v1) | Nicholas Rhinehart | [ICCV 2019](https://openaccess.thecvf.com/content_ICCV_2019/html/Rhinehart_PRECOG_PREdiction_Conditioned_on_Goals_in_Visual_Multi-Agent_Settings_ICCV_2019_paper.html) |
| [2020-03](https://arxiv.org/abs/2003.11476v1) | [PiP: Planning-informed Trajectory Prediction for Autonomous Driving](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123660596.pdf) | Haoran Song | [ECCV 2020](https://link.springer.com/chapter/10.1007/978-3-030-58589-1_36) |
| [2021-01](https://arxiv.org/abs/2101.06557v1) | [TrafficSim: Learning to Simulate Realistic Multi-Agent Behaviors](https://arxiv.org/abs/2101.06557) | Simon Suo | [CVPR 2021](https://openaccess.thecvf.com/content/CVPR2021/papers/Suo_TrafficSim_Learning_To_Simulate_Realistic_Multi-Agent_Behaviors_CVPR_2021_paper.pdf) |
| [2023-03](https://arxiv.org/abs/2303.04116v1) | [TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://arxiv.org/abs/2303.04116) | Zhejun Zhang | [ICRA 2023](https://ieeexplore.ieee.org/document/10161243) |
| [2023-08](https://arxiv.org/abs/2308.07234v1) | [UniWorld: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) | Chen Min | arXiv preprint |
| [2023-11](https://arxiv.org/abs/2311.11762v1) | [MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://arxiv.org/abs/2311.11762) | Daniel Bogdoll | [IEEE IV 2025](https://doi.org/10.1109/IV64158.2025.11097718) |
| [2023-11](https://arxiv.org/abs/2311.16038v1) | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | Wenzhao Zheng | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/2024_ECCV_2024_paper.php) |
| [2024-05](https://arxiv.org/abs/2405.04390v1) | [DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://arxiv.org/abs/2405.04390) | Chen Min | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Min_DriveWorld_4D_Pre-trained_Scene_Understanding_via_World_Models_for_Autonomous_CVPR_2024_paper.html) |
| [2024-05](https://arxiv.org/abs/2405.05956v1) | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) · Diagnostic study · Measured capability | Shiva Sreeram | [IEEE RA-L 2025](https://doi.org/10.1109/LRA.2025.3608656) |
| [2024-06](https://arxiv.org/abs/2406.10714v1) | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | Arun Balajee Vasudevan | [ICRA 2025](https://ieeexplore.ieee.org/document/11127860) |
| [2024-07](https://arxiv.org/abs/2407.05679v1) | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | Yumeng Zhang | arXiv preprint |
| [2024-08](https://arxiv.org/abs/2408.14197v1) | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | Yu Yang | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/33010) |
| [2024-09](https://arxiv.org/abs/2409.03272v1) | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | Julong Wei | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696643) |
| [2024-10](https://openreview.net/forum?id=nlpCeFsSYJ) | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | Songen Gu | arXiv preprint |
| [2024-10](https://openreview.net/forum?id=rCX9l4OTCT) | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | Xiang Li | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28213) |
| [2024-12](https://arxiv.org/abs/2412.11673v1) | [DINO-Foresight: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) | Efstathios Karypidis | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/efaca9631eb6bd5df8f6761c5d9a9fe3-Abstract-Conference.html) |
| [2025-01](https://arxiv.org/abs/2501.14729v1) | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | Xin Zhou | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhou_HERMES_A_Unified_Self-Driving_World_Model_for_Simultaneous_3D_Scene_ICCV_2025_paper.html) |
| [2025-03](https://arxiv.org/abs/2503.13587v1) | [UniFuture: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) | Dingkang Liang | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11697184) |
| [2025-05](https://arxiv.org/abs/2505.19239v1) | [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://arxiv.org/abs/2505.19239) | Chen Shi | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Shi_DriveX_Omni_Scene_Modeling_for_Learning_Generalizable_World_Knowledge_in_ICCV_2025_paper.html) |
| [2025-10](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | [Gaussian-Based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | Tuo Feng | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.23180v1) | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | Tianchen Deng | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.12751v1) | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | Zhenya Yang | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) |
| [2026-11](https://arxiv.org/abs/2611.24778v1) | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | Randall Balestriero | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.24840v1) | **Singh & Lobo** · [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) · Diagnostic study · Measured capability | Binay Kumar Singh | [WACV WAM-AD Workshop 2027 (author-reported)](https://arxiv.org/abs/2611.24840) |
| [2026-12](https://arxiv.org/abs/2612.00716v1) | [EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning](https://arxiv.org/abs/2612.00716) | Kanglin Ning | arXiv preprint |

#### Controllable generation and safety testing

Task from survey §8.2.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2022-10](https://arxiv.org/abs/2210.14413v1) | [InterSim: Interactive Traffic Simulation via Explicit Relation Modeling](https://mers-papers.csail.mit.edu/Conference/2022/IROS_Sun/E18a_IROS_2022_InterSim.pdf) | Qiao Sun | [IROS 2022](https://ieeexplore.ieee.org/document/9982008) |
| [2023-09](https://arxiv.org/abs/2309.09777v1) | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | Xiaofeng Wang | [ECCV 2024](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/6416_ECCV_2024_paper.php) |
| [2023-09](https://arxiv.org/abs/2309.17080v1) | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv preprint |
| [2023-11](https://arxiv.org/abs/2311.17918v1) | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | Yuqi Wang | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Wang_Driving_into_the_Future_Multiview_Visual_Forecasting_and_Planning_with_CVPR_2024_paper.html) |
| [2024-03](https://arxiv.org/abs/2403.06845v1) | [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | Guosheng Zhao | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/33130) |
| [2024-05](https://arxiv.org/abs/2405.20337v1) | [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) | Lening Wang | [IEEE Transactions on Image Processing 2026](https://doi.org/10.1109/TIP.2026.3687468) |
| [2024-05](https://arxiv.org/abs/2405.17398v1) | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | Shenyuan Gao | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) |
| [2024-07](https://arxiv.org/abs/2407.05679v1) | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | Yumeng Zhang | arXiv preprint |
| [2024-08](https://arxiv.org/abs/2408.00415v1) | [DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://arxiv.org/abs/2408.00415) | Xuemeng Yang | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Yang_DriveArena_A_Closed-loop_Generative_Simulation_Platform_for_Autonomous_Driving_ICCV_2025_paper.html) |
| [2024-10](https://openreview.net/forum?id=nlpCeFsSYJ) | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | Songen Gu | arXiv preprint |
| [2024-10](https://arxiv.org/abs/2410.13571v1) | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | Guosheng Zhao | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Zhao_DriveDreamer4D_World_Models_Are_Effective_Data_Machines_for_4D_Driving_CVPR_2025_paper.html) |
| [2024-10](https://arxiv.org/abs/2410.10738v1) | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | Yuqi Wang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/178f4666a84ecdd61e3b85145ed56484-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2024-10](https://openreview.net/forum?id=xJtWqVBZya) | [DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) | Xiaotao Hu | [ICPR 2026](https://doi.org/10.1007/978-3-032-31583-0_19) |
| [2024-12](https://arxiv.org/abs/2412.09627v1) | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | Wenzhao Zheng | arXiv preprint |
| [2024-12](https://arxiv.org/abs/2412.18607v1) | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | Yuntao Chen | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) |
| [2024-12](https://arxiv.org/abs/2412.01522v1) | [InfinityDrive: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) | Xi Guo | arXiv preprint |
| [2024-12](https://arxiv.org/abs/2412.08410v1) | [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) | Zhuoran Yang | [ICLR Workshop on World Models 2026](https://openreview.net/pdf/ee6fc709fed1c5a14309e123a4c91fb8c85b1ad5.pdf) |
| [2024-12](https://seerkfang.github.io/world-model-benchmark.github.io/) | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | Dacheng Li | [NeurIPS Datasets and Benchmarks 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ec03ed08a3fcb59e1c815b5598beff1-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-01](https://arxiv.org/abs/2501.03575v1) | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv preprint |
| [2025-02](https://arxiv.org/abs/2502.11663v1) | [MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction](https://arxiv.org/abs/2502.11663) | Jingcheng Ni | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ni_MaskGWM_A_Generalizable_Driving_World_Model_with_Video_Mask_Reconstruction_CVPR_2025_paper.html) |
| [2025-03](https://arxiv.org/abs/2503.20523v1) | [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | Lloyd Russell | arXiv preprint |
| [2025-03](https://arxiv.org/abs/2503.15875v1) | [MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) | Haiguang Wang | arXiv preprint |
| [2025-06](https://arxiv.org/abs/2506.24113v1) | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | Kaiwen Zhang | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.23421v1) | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | Tianze Xia | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.23180v1) | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | Tianchen Deng | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Deng_GaussianDWM_3D_Gaussian_Driving_World_Model_for_Unified_Scene_Understanding_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.12751v1) | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | Zhenya Yang | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Yang_GenieDrive_Towards_Physics-Aware_Driving_World_Model_with_4D_Occupancy_Guided_CVPR_2026_paper.html) |
| [2026-01](https://arxiv.org/abs/2601.09452v1) | [MAD: Motion Appearance Decoupling for efficient Driving World Models](https://arxiv.org/abs/2601.09452) | Ahmad Rahimi | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Rahimi_MAD_Motion_Appearance_Decoupling_for_efficient_Driving_World_Models_CVPR_2026_paper.html) |
| [2026-03](https://arxiv.org/abs/2603.21104v1) | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://arxiv.org/abs/2603.21104) | Bowen Jing | [ECCV Workshop on Safe World Models 2026 (author-reported)](https://github.com/TuojingAI/CounterScene) |
| [2026-06](https://arxiv.org/abs/2606.15341v1) | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | Tianyi Yan | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3753) |
| [2026-06](https://arxiv.org/abs/2606.02800v1) | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | NVIDIA | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.01935v1) | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | Ziyang Yao | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.11601v1) | [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) | Jiaru Zhang | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.28931v1) | [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) | Fan Lu | arXiv preprint |

#### Planning and driving policies

Task from survey §8.2.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2017-11](https://arxiv.org/abs/1711.03938v1) | [CARLA: An Open Urban Driving Simulator](https://arxiv.org/abs/1711.03938) · Benchmark environment · Benchmark task interface | Alexey Dosovitskiy | [CoRL 2017](https://proceedings.mlr.press/v78/dosovitskiy17a.html) |
| [2018-10](https://arxiv.org/abs/1810.06544v1) | [Deep Imitative Models for Flexible Inference, Planning, and Control](https://arxiv.org/html/1810.06544v1) | Nicholas Rhinehart | [ICLR 2020](https://iclr.cc/virtual_2020/poster_Skl4mRNYDr.html) |
| [2019-06](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) | **NMP** · [End-to-End Interpretable Neural Motion Planner](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) | Wenyuan Zeng | [CVPR 2019](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) |
| [2021-05](https://arxiv.org/abs/2105.00636v1) | [Learning to drive from a world on rails](https://arxiv.org/abs/2105.00636) | Dian Chen | [ICCV 2021](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Learning_To_Drive_From_a_World_on_Rails_ICCV_2021_paper.html) |
| [2022-10](https://arxiv.org/abs/2210.04017v1) | [Enhance Sample Efficiency and Robustness of End-to-End Urban Autonomous Driving via Semantic Masked World Model](https://doi.org/10.1109/TITS.2024.3400227) | Zeyu Gao | [IEEE Transactions on Intelligent Transportation Systems 2024](https://doi.org/10.1109/TITS.2024.3400227) |
| [2022-10](https://arxiv.org/abs/2210.07729v1) | [Model-Based Imitation Learning for Urban Driving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) | Anthony Hu | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) |
| [2024-02](https://arxiv.org/abs/2402.16720v1) | [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](https://arxiv.org/abs/2402.16720) | Qifeng Li | [ECCV 2024](https://doi.org/10.1007/978-3-031-72995-9_9) |
| [2024-03](https://arxiv.org/abs/2403.04133v1) | [Towards Learning-Based Planning: The nuPlan Benchmark for Real-World Autonomous Driving](https://arxiv.org/abs/2403.04133) · Benchmark environment · Benchmark task interface | Napat Karnchanachari | [ICRA 2024](https://ieeexplore.ieee.org/document/10610077) |
| [2024-05](https://arxiv.org/abs/2405.17398v1) | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | Shenyuan Gao | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a6a066fb44f2fe0d36cf740c873b8890-Abstract-Conference.html) |
| [2024-06](https://arxiv.org/abs/2406.08481v1) | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | Yingyan Li | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28868) |
| [2024-06](https://arxiv.org/abs/2406.10714v1) | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | Arun Balajee Vasudevan | [ICRA 2025](https://ieeexplore.ieee.org/document/11127860) |
| [2024-08](https://arxiv.org/abs/2408.14197v1) | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | Yu Yang | [AAAI 2025](https://ojs.aaai.org/index.php/AAAI/article/view/33010) |
| [2024-09](https://arxiv.org/abs/2409.15730v1) | [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) | Lingyu Xiao | [ICRA 2025](https://ieeexplore.ieee.org/document/11127996/) |
| [2024-09](https://arxiv.org/abs/2409.03272v1) | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | Julong Wei | [ICRA 2026](https://doi.org/10.1109/ICRA57385.2026.11696643) |
| [2024-10](https://openreview.net/forum?id=NEu8wgPctU) | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | Hang Wang | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29891) |
| [2024-10](https://openreview.net/forum?id=rCX9l4OTCT) | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | Xiang Li | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28213) |
| [2024-10](https://arxiv.org/abs/2410.18072v1) | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | Yiran Qin | [ICML 2025](https://proceedings.mlr.press/v267/qin25f.html) |
| [2024-11](https://arxiv.org/abs/2411.10171v1) | [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) | Anant Garg | [IROS 2025](https://ieeexplore.ieee.org/document/11246663/) |
| [2024-11](https://arxiv.org/abs/2411.14499v1) | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | Jingtao Ding | [ACM Computing Surveys 2026](https://doi.org/10.1145/3746449) |
| [2024-12](https://arxiv.org/abs/2412.09627v1) | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | Wenzhao Zheng | arXiv preprint |
| [2024-12](https://arxiv.org/abs/2412.18607v1) | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | Yuntao Chen | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_DrivingGPT_Unifying_Driving_World_Modeling_and_Planning_with_Multi-modal_Autoregressive_ICCV_2025_paper.html) |
| [2025-04](https://arxiv.org/abs/2504.01941v1) | [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://arxiv.org/abs/2504.01941) | Yingyan Li | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Li_End-to-End_Driving_with_Online_Trajectory_Evaluation_via_BEV_World_Model_ICCV_2025_paper.html) |
| [2025-04](https://arxiv.org/abs/2504.19077v1) | [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077) | Mitchell Goff | [CVPR Workshop on Data-Driven Autonomous Driving Simulation 2025](https://openaccess.thecvf.com/content/CVPR2025W/DDADS/html/Goff_Learning_to_Drive_from_a_World_Model_CVPRW_2025_paper.html) |
| [2025-05](https://arxiv.org/abs/2505.17685v1) | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | Shuang Zeng | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/61466f2c7a87edfa5898665c70af0e90-Abstract-Conference.html) |
| [2025-05](https://arxiv.org/abs/2505.16394v1) | [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://arxiv.org/abs/2505.16394) | Zhenjie Yang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c2915bc5961edb04e209a524ec167522-Abstract-Conference.html) |
| [2025-06](https://arxiv.org/abs/2506.24113v1) | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | Kaiwen Zhang | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Epona_Autoregressive_Diffusion_World_Model_for_Autonomous_Driving_ICCV_2025_paper.html) |
| [2025-07](https://arxiv.org/abs/2507.00603v1) | [World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://arxiv.org/abs/2507.00603) | Yupeng Zheng | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zheng_World4Drive_End-to-End_Autonomous_Driving_via_Intention-aware_Physical_Latent_World_Model_ICCV_2025_paper.html) |
| [2025-08](https://arxiv.org/abs/2508.11428v1) | [ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) | Jingyu Li | [ICRA 2026](https://ieeexplore.ieee.org/document/11696410) |
| [2025-10](https://arxiv.org/abs/2511.05540v1) | [Constructing the Umwelt: Cognitive Planning through Belief-Intent Co-Evolution](https://arxiv.org/abs/2511.05540) | Shiyao Sang | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=ptGmMFGWmk) | [ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2602.10884) | Jinqing Zhang | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007296) |
| [2025-12](https://arxiv.org/abs/2512.23421v1) | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | Tianze Xia | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Xia_DriveLaW_Unifying_Planning_and_Video_Generation_in_a_Latent_Driving_CVPR_2026_paper.html) |
| [2025-12](https://arxiv.org/abs/2512.10226v1) | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | Shuhan Tan | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Tan_Latent_Chain-of-Thought_World_Modeling_for_End-to-End_Autonomous_Driving_CVPR_2026_paper.html) |
| [2026-01](https://arxiv.org/abs/2601.04453v1) | [UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://arxiv.org/abs/2601.04453) | Zhexiao Xiong | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/4081) |
| [2026-03](https://arxiv.org/abs/2603.14497v1) | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | Stefan Englmeier | [IEEE ITSC 2026 (author-reported)](https://iv.ee.hm.edu/projects/worldvlm/) |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.09059v1) | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | Guoqing Wang | [CVPR Findings 2026](https://doi.org/10.1109/CVPRF71909.2026.00108) |
| [2026-05](https://arxiv.org/abs/2605.10564v1) | [DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://arxiv.org/abs/2605.10564) | Lingjun Zhang | [ICML 2026](https://proceedings.mlr.press/v306/zhang26gq.html) |
| [2026-06](https://arxiv.org/abs/2606.15341v1) | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | Tianyi Yan | [ECCV 2026](https://eccv.ecva.net/virtual/2026/poster/3753) |
| [2026-06](https://arxiv.org/abs/2606.01935v1) | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | Ziyang Yao | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.20377v1) | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2610.20609v1) | [SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) | Shaoyuan Xie | [CoRL 2026](https://openreview.net/forum?id=7vjPgJ7x2b) |
| [2026-11](https://arxiv.org/abs/2611.32483v1) | [CodeWAM: A Code World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.32483) | Zhisheng Chen | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.10392v1) | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | Fengyi Wu | arXiv preprint |

[↑ 返回目录 · Contents](#contents)

### GUI, Web, and Software Agents

**GUI、网页与软件智能体** · 28 works. From predicting the interface after a click to using interaction history in a long task. [Browse this domain by 4E](domains/software-agents.md).

#### Interface prediction and functional state

Task from survey §8.3.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2019-05](https://doi.org/10.1109/ICSE.2019.00042) | **APE** · [Practical GUI Testing of Android Applications via Model Abstraction and Refinement](https://www.swag.uwaterloo.ca/www/publications/practical-gui-testing-of-android-applications-via-model-abstraction-and-refinement.html) · Model-based UI testing precursor | Tianxiao Gu | [ICSE 2019](https://doi.org/10.1109/ICSE.2019.00042) |
| [2024-10](https://openreview.net/forum?id=moWiYJuSGF) | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28448) |
| [2025-04](https://arxiv.org/abs/2504.13936v1) | [ViMo: A Generative Visual GUI World Model for App Agents](https://arxiv.org/abs/2504.13936) | Dezhao Luo | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10007565) |
| [2025-09](https://arxiv.org/abs/2510.02387v1) | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv preprint |
| [2026-01](https://arxiv.org/abs/2601.04035v1) | [MobileDreamer: Generative Sketch World Model for GUI Agent](https://arxiv.org/abs/2601.04035) | Yilin Cao | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1337/) |
| [2026-02](https://arxiv.org/abs/2602.09856v1) | [Code2World: A GUI World Model via Renderable Code Generation](https://arxiv.org/abs/2602.09856) | Yuhao Zheng | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/151489) |
| [2026-02](https://arxiv.org/abs/2602.17365v1) | [Computer-Using World Model](https://arxiv.org/abs/2602.17365) | Yiming Guan | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=wAuawx6o2e) |
| [2026-06](https://arxiv.org/abs/2606.31689v1) | [ScratchWorld: Evaluating If World Models Compute Executable Consequences](https://arxiv.org/abs/2606.31689) · Diagnostic study · Measured capability | Yufeng Lin | arXiv preprint |

#### Action selection and risk control

Task from survey §8.3.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2018-04](https://doi.org/10.1109/ICST.2018.00020) | [QBE: QLearning-Based Exploration of Android Applications](https://research.itu.edu.tr/en/publications/qbe-qlearning-based-exploration-of-android-applications/) · Model-based UI testing precursor | Yavuz Koroglu | [ICST 2018](https://doi.org/10.1109/ICST.2018.00020) |
| [2020-12](https://arxiv.org/abs/2012.02471v1) | **ATUA** · [Automated, Cost-effective, and Update-driven App Testing](https://arxiv.org/abs/2012.02471) · Model-based UI testing precursor | Chanh Duc Ngo | [ACM Transactions on Software Engineering and Methodology 2022](https://doi.org/10.1145/3502297) |
| [2021-02](https://www.mdpi.com/2073-8994/13/2/310) | [DroidbotX: Test Case Generation Tool for Android Applications Using Q-Learning](https://www.mdpi.com/2073-8994/13/2/310) · Model-based UI testing precursor | Husam N. Yasin | [Symmetry 2021](https://doi.org/10.3390/sym13020310) |
| [2022-01](https://arxiv.org/abs/2201.12085v1) | **NaviDroid** · [Guided Bug Crush: Assist Manual GUI Testing of Android Apps via Hint Moves](https://arxiv.org/abs/2201.12085) · Model-based UI testing precursor | Zhe Liu | [CHI 2022](https://doi.org/10.1145/3491102.3501903) |
| [2024-10](https://openreview.net/forum?id=moWiYJuSGF) | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28448) |
| [2024-11](https://arxiv.org/abs/2411.06559v1) | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | [TMLR 2025](https://openreview.net/forum?id=c617yA0HSq) |
| [2026-02](https://arxiv.org/abs/2602.17365v1) | [Computer-Using World Model](https://arxiv.org/abs/2602.17365) | Yiming Guan | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=wAuawx6o2e) |
| [2026-02](https://arxiv.org/abs/2602.01725v1) | [SafePred: A Predictive Guardrail for Computer-Using Agents via World Models](https://arxiv.org/abs/2602.01725) | Yurun Chen | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.10347v1) | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | Weikai Xu | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.02885v1) | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Kelvin Li | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2401/) |
| [2026-11](https://arxiv.org/abs/2611.06544v1) | [MKD2World: A Typed Spatial MarkDown World Model For Web Agents](https://arxiv.org/abs/2611.06544) | Zhihao Nan | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.04357v1) | [Grounded Policy Learning for Computer Use Agents](https://arxiv.org/abs/2612.04357) · Diagnostic study · Measured capability | Hyunseo Yang | arXiv preprint |

#### Long tasks and interaction experience

Task from survey §8.3.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2023-07](https://arxiv.org/abs/2307.13854v1) | [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · Downstream task benchmark · Measured capability | Shuyan Zhou | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4410c0711e9154a7a2d26f9b3816d1ef-Abstract-Conference.html) |
| [2024-04](https://arxiv.org/abs/2404.07972v1) | [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972) · Downstream task benchmark · Measured capability | Tianbao Xie | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-04](https://arxiv.org/abs/2504.21024v1) | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | [EMNLP 2025](https://aclanthology.org/2025.emnlp-main.454/) |
| [2025-05](https://arxiv.org/abs/2505.19095v1) | [ScreenExplorer: Training a Vision-Language Model for Diverse Exploration in Open GUI World](https://arxiv.org/abs/2505.19095) | Runliang Niu | arXiv preprint |
| [2025-09](https://arxiv.org/abs/2510.02387v1) | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=5ZaoXB3MdP) | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011447) |
| [2026-02](https://arxiv.org/abs/2602.14721v1) | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | [ICML 2026](https://proceedings.mlr.press/v306/xiao26o.html) |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2609.00048v1) | [GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments](https://arxiv.org/abs/2609.00048) · Diagnostic study · Measured capability | Lin Fu | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.371/) |
| [2026-11](https://aclanthology.org/2026.aacl-long.162/) | [WebWorld: Web-Simulated World Model](https://aclanthology.org/2026.aacl-long.162/) | Ting Huang | [IJCNLP–AACL 2026](https://aclanthology.org/2026.aacl-long.162/) |
| [2026-11](https://arxiv.org/abs/2611.36982v1) | [Which World-Model Errors Matter for Training Language Agents?](https://arxiv.org/abs/2611.36982) · Diagnostic study · Measured capability | Yuchen Mao | arXiv preprint |

[↑ 返回目录 · Contents](#contents)

### Games and Virtual Environments

**游戏与虚拟环境** · 60 works. From learning an Atari policy in imagination to simulating a world that responds to a player. [Browse this domain by 4E](domains/games.md).

#### Model-assisted game learning and search

Task from survey §8.4.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2016-12](https://arxiv.org/abs/1612.08810v1) | [The Predictron: End-To-End Learning and Planning](https://proceedings.mlr.press/v70/silver17a/silver17a.pdf) · Foundations and theory | David Silver | [ICML 2017](https://proceedings.mlr.press/v70/silver17a.html) |
| [2017-07](https://arxiv.org/abs/1707.03497v1) | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | Junhyuk Oh | [NeurIPS 2017](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) |
| [2018-03](https://arxiv.org/abs/1803.10122v1) | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | [NeurIPS 2018](https://proceedings.neurips.cc/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) |
| [2019-03](https://arxiv.org/abs/1903.00374v1) | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | Lukasz Kaiser | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1766) |
| [2019-08](https://arxiv.org/abs/1908.05656v1) | [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) · Diagnostic study · Measured capability | Anton Bakhtin | [NeurIPS 2019](https://proceedings.neurips.cc/paper/2019/hash/4191ef5f6c1576762869ac49281130c9-Abstract.html) |
| [2019-11](https://arxiv.org/abs/1911.08265v1) | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | [Nature 2020](https://www.nature.com/articles/s41586-020-03051-4) |
| [2019-12](https://arxiv.org/abs/1912.01603v1) | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1737) |
| [2020-10](https://arxiv.org/abs/2010.02193v1) | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | Danijar Hafner | [ICLR 2021](https://iclr.cc/virtual/2021/poster/2742) |
| [2020-11](https://arxiv.org/abs/2011.03506v1) | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | Christopher Grimm | [NeurIPS 2020](https://proceedings.neurips.cc/paper_files/paper/2020/hash/3bb585ea00014b0e3ebe4c6dd165a358-Abstract.html) |
| [2020-12](https://arxiv.org/abs/2012.14228v1) | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv preprint |
| [2021-07](https://arxiv.org/abs/2107.12544v1) | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | [Philosophical Transactions of the Royal Society A 2026](https://doi.org/10.1098/rsta.2024.0529) |
| [2021-10](https://arxiv.org/abs/2110.14565v1) | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | Fei Deng | [ICML 2022](https://proceedings.mlr.press/v162/deng22a.html) |
| [2021-10](https://arxiv.org/abs/2111.00210v1) | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | [NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/hash/d5eca8dc3820cad9fe56a3bafda65ca1-Abstract.html) |
| [2022-09](https://arxiv.org/abs/2209.00588v1) | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | [ICLR 2023](https://iclr.cc/virtual/2023/poster/11839) |
| [2023-01](https://arxiv.org/abs/2301.04104v1) | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | [Nature 2025](https://doi.org/10.1038/s41586-025-08744-2) |
| [2023-05](https://arxiv.org/abs/2305.14992v1) | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | Shibo Hao | [EMNLP 2023](https://aclanthology.org/2023.emnlp-main.507/) |
| [2023-10](https://openreview.net/forum?id=rPpRyGVVnt) | [Learning to Play Atari in a World of Tokens](https://arxiv.org/abs/2406.01361) | Pranav Agarwal | [ICML 2024](https://proceedings.mlr.press/v235/agarwal24b.html) |
| [2023-10](https://arxiv.org/abs/2310.09615v1) | [STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning](https://arxiv.org/abs/2310.09615) | Weipu Zhang | [NeurIPS 2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/5647763d4245b23e6a1cb0a8947b38c9-Abstract-Conference.html) |
| [2023-12](https://openreview.net/forum?id=QM9fIbFCW6) | [Learning Discrete World Models for Heuristic Search](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) | Forest Agostinelli | [Reinforcement Learning Journal 2024](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) |
| [2024-02](https://arxiv.org/abs/2402.12275v1) | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.12399v1) | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | Eloi Alonso | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6bdde0373d53d4a501249547084bed43-Abstract-Conference.html) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2024-06](https://arxiv.org/abs/2406.10667v1) | [UniZero: Generalized and Efficient Planning with Scalable Latent World Models](https://arxiv.org/abs/2406.10667) | Yuan Pu | [TMLR 2025](https://openreview.net/pdf/a9ab3ee7dbe630675d13d549d4adc3a11aa96b32.pdf) |
| [2024-10](https://openreview.net/forum?id=lfRYzd8ady) | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | Aidan Scannell | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28506) |
| [2025-09](https://arxiv.org/abs/2509.24527v1) | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.04542v1) | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | Wolfgang Lehrach | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011823) |
| [2025-10](https://openreview.net/forum?id=DwLrBBZfDl) | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv preprint |
| [2025-12](https://arxiv.org/abs/2601.00844v1) | [Value-guided action planning with JEPA world models](https://arxiv.org/abs/2601.00844) | Matthieu Destrade | [Mila World Modeling Workshop 2026 (author-reported)](https://arxiv.org/abs/2601.00844) |
| [2026-03](https://arxiv.org/abs/2603.19312v1) | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150076) |
| [2026-05](https://arxiv.org/abs/2605.16457v1) | [Identifiable Token Correspondence for World Models](https://arxiv.org/abs/2605.16457) | Youngin Kim | [ICML 2026](https://proceedings.mlr.press/v306/kim26bq.html) |
| [2026-06](https://arxiv.org/abs/2606.30639v1) | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | Xuan Zhang | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2221/) |
| [2026-07](https://arxiv.org/abs/2607.00917v1) | [Valdi: Value Diffusion World Models](https://arxiv.org/abs/2607.00917) | Christopher Lindenberg | [RLC Workshop (WMW) 2026](https://openreview.net/forum?id=HidwQVZZIe) |
| [2026-09](https://arxiv.org/abs/2609.32322v1) | [Not All Errors Matter: Decision-Relevant Prediction Error Predicts Planning Quality](https://arxiv.org/abs/2609.32322) · Diagnostic study · Measured capability | Linhao Wang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.35702v1) | [From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model](https://arxiv.org/abs/2611.35702) | Yao Tong | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.41827v1) | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | Yifei Dong | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.10392v1) | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | Fengyi Wu | arXiv preprint |

#### Action control and continuous game simulation

Task from survey §8.4.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2019-11](https://arxiv.org/abs/1911.12247v1) | **C-SWM** · [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | Thomas Kipf | [ICLR 2020](https://iclr.cc/virtual/2020/poster/1813) |
| [2019-12](https://arxiv.org/abs/1912.01588v1) | [Leveraging Procedural Generation to Benchmark Reinforcement Learning](https://arxiv.org/abs/1912.01588) · Downstream task benchmark · Measured capability | Karl Cobbe | [ICML 2020](https://proceedings.mlr.press/v119/cobbe20a.html) |
| [2020-05](https://arxiv.org/abs/2005.12126v1) | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | Seung Wook Kim | [CVPR 2020](https://openaccess.thecvf.com/content_CVPR_2020/html/Kim_Learning_to_Simulate_Dynamic_Environments_With_GameGAN_CVPR_2020_paper.html) |
| [2020-12](https://arxiv.org/abs/2012.14228v1) | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv preprint |
| [2024-02](https://arxiv.org/abs/2402.15391v1) | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | [ICML 2024](https://proceedings.mlr.press/v235/bruce24a.html) |
| [2024-08](https://arxiv.org/abs/2408.14837v1) | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | Dani Valevski | [ICLR 2025](https://iclr.cc/virtual/2025/poster/29770) |
| [2024-10](https://arxiv.org/abs/2410.18072v1) | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | Yiran Qin | [ICML 2025](https://proceedings.mlr.press/v267/qin25f.html) |
| [2024-11](https://arxiv.org/abs/2411.14499v1) | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | Jingtao Ding | [ACM Computing Surveys 2026](https://doi.org/10.1145/3746449) |
| [2024-12](https://seerkfang.github.io/world-model-benchmark.github.io/) | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | Dacheng Li | [NeurIPS Datasets and Benchmarks 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ec03ed08a3fcb59e1c815b5598beff1-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-08](https://arxiv.org/abs/2508.13009v1) | [Matrix-game 2.0: An open-source, real-time, and streaming interactive world model](https://arxiv.org/abs/2508.13009) | Xianglong He | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.02452v1) | [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/abs/2612.02452) | Junyuan Xiao | arXiv preprint |

#### Game rules and long-term state

Task from survey §8.4.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2007-07](https://doi.org/10.1613/jair.2113) | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | [Journal of Artificial Intelligence Research 2007](https://doi.org/10.1613/jair.2113) |
| [2021-07](https://arxiv.org/abs/2107.12544v1) | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | [Philosophical Transactions of the Royal Society A 2026](https://doi.org/10.1098/rsta.2024.0529) |
| [2024-05](https://arxiv.org/abs/2405.15383v1) | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6f479ea488e0908ac8b1b37b27fd134c-Abstract-Conference.html) |
| [2025-01](https://arxiv.org/abs/2501.09781v1) | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Ren_VideoWorld_Exploring_Knowledge_Learning_from_Unlabeled_Videos_CVPR_2025_paper.html) |
| [2025-06](https://arxiv.org/abs/2506.06725v1) | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.04542v1) | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | Wolfgang Lehrach | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10011823) |
| [2025-11](https://aclanthology.org/2025.findings-emnlp.504/) | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | Chang Yang | [Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.504/) |
| [2026-05](https://arxiv.org/abs/2605.03413v1) | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | Doojin Baek | [ICML 2026](https://proceedings.mlr.press/v306/baek26b.html) |
| [2026-06](https://arxiv.org/abs/2606.30639v1) | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | Xuan Zhang | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2221/) |
| [2026-07](https://arxiv.org/abs/2607.18367v1) | [AlayaWorld: Interactive Long-Horizon World Modeling – Full Technical Report](https://arxiv.org/abs/2607.18367) | AlayaWorld Team | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.01531v1) | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.26754v1) | [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/abs/2607.26754) | Zijun Lin | arXiv preprint |
| [2026-08](https://arxiv.org/abs/2608.13552v1) | [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/abs/2608.13552) · Diagnostic study · Measured capability | Kaixin Ding | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.10540v1) | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv preprint |
| [2026-10](https://arxiv.org/abs/2610.01614v1) | [Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614) | Xindi Yang | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.37049v1) | [FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation](https://arxiv.org/abs/2611.37049) | Ziyuan Zhao | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.36088v1) | [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) · Diagnostic study · Measured capability | Jiaming Wang | arXiv preprint |

[↑ 返回目录 · Contents](#contents)

### Scientific Discovery and Engineering

**科学发现与工程** · 68 works. From forecasting physical systems to comparing interventions and design candidates. [Browse this domain by 4E](domains/science.md).

#### Natural-system forecasting and conditional response

Task from survey §8.5.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2018-02](https://arxiv.org/abs/1802.04687v1) | **NRI** · [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | [ICML 2018](https://proceedings.mlr.press/v80/kipf18a.html) |
| [2019-06](https://arxiv.org/abs/1906.01563v1) | **HNN** · [Hamiltonian Neural Networks](https://arxiv.org/abs/1906.01563) | Sam Greydanus | [NeurIPS 2019](https://proceedings.neurips.cc/paper/2019/hash/26cd8ecadce0d4efd6cc8a8725cbd1f8-Abstract.html) |
| [2020-02](https://arxiv.org/abs/2002.00469v1) | [WeatherBench: A Benchmark Data Set for Data-Driven Weather Forecasting](https://arxiv.org/abs/2002.00469) · Diagnostic study · Measured capability | Stephan Rasp | [JAMES 2020](https://doi.org/10.1029/2020MS002203) |
| [2022-02](https://arxiv.org/abs/2202.11214v1) | [FourCastNet: A Global Data-driven High-resolution Weather Model using Adaptive Fourier Neural Operators](https://arxiv.org/abs/2202.11214) | Jaideep Pathak | arXiv preprint |
| [2022-10](https://arxiv.org/abs/2210.07182v1) | [PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://arxiv.org/abs/2210.07182) · Diagnostic study · Measured capability | Makoto Takamoto | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) |
| [2022-12](https://arxiv.org/abs/2212.12794v1) | [GraphCast: Learning skillful medium-range global weather forecasting](https://arxiv.org/abs/2212.12794) | Remi Lam | [Science 2023](https://doi.org/10.1126/science.adi2336) |
| [2023-11](https://arxiv.org/abs/2311.07222v1) | [Neural General Circulation Models for Weather and Climate](https://arxiv.org/abs/2311.07222) | Dmitrii Kochkov | [Nature 2024](https://www.nature.com/articles/s41586-024-07744-y) |
| [2025-12](https://arxiv.org/abs/2512.17152v1) | [PhysFire-WM: A Physics-Informed World Model for Emulating Fire Spread Dynamics](https://arxiv.org/abs/2512.17152) | Nan Zhou | arXiv preprint |
| [2026-03](https://arxiv.org/abs/2603.14941v1) | [RS-WorldModel: a Unified Model for Remote Sensing Understanding and Future Sense Forecasting](https://arxiv.org/abs/2603.14941) | Linrui Xu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.06337v1) | [Earth-o1: A Grid-free Observation-native Atmospheric World Model](https://arxiv.org/abs/2605.06337) | Junchao Gong | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.27277v1) | [EO-WM: A Physically Informed World Model for Probabilistic Earth Observation Forecasting](https://arxiv.org/abs/2606.27277) | Junwei Luo | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153039) |
| [2026-06](https://arxiv.org/abs/2606.16076v1) | [Phys-JEPA: Physics-Informed Latent World Models for Multivariate Time-Series Forecasting](https://arxiv.org/abs/2606.16076) | Weizhi Nie | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.21961v1) | [VegSim: A Geospatial World Model for Scenario-Conditioned Vegetation Simulation](https://arxiv.org/abs/2606.21961) | Irene Iele | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.13651v1) | [From Surface Forecasting to Observability Forecasting: A Latent World Model for Cloud-Aware EO Monitoring](https://arxiv.org/abs/2607.13651) | Mohanad Albughdadi | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.02723v1) | [Observation-space verification of AI weather models in JEDI](https://arxiv.org/abs/2612.02723) · Diagnostic study · Measured capability | Clémentine Hardy Gas | arXiv preprint |

#### Engineering interventions and molecular design

Task from survey §8.5.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2016-05](https://arxiv.org/abs/1605.06682v1) | [Sparse Identification of Nonlinear Dynamics with Control (SINDYc)](https://arxiv.org/abs/1605.06682) | Steven L. Brunton | [IFAC-PapersOnLine 2016](https://doi.org/10.1016/j.ifacol.2016.10.249) |
| [2018-10](https://arxiv.org/abs/1810.01566v1) | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | [ICLR 2019](https://iclr.cc/virtual/2019/poster/852) |
| [2020-02](https://arxiv.org/abs/2002.09405v1) | [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | Alvaro Sanchez-Gonzalez | [ICML 2020](https://proceedings.mlr.press/v119/sanchez-gonzalez20a.html) |
| [2020-10](https://arxiv.org/abs/2010.08895v1) | [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) | Zongyi Li | [ICLR 2021](https://iclr.cc/virtual/2021/poster/3281) |
| [2021-08](https://arxiv.org/abs/2108.08481v1) | [Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs](https://jmlr.org/papers/v24/21-1524.html) | Nikola Kovachki | [JMLR 2023](https://jmlr.org/papers/v24/21-1524.html) |
| [2025-03](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1) | [Generative World Models to compute protein folding pathways](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1) | Alan Ianeselli | [Protein Science 2026](https://doi.org/10.1002/pro.70794) |
| [2025-10](https://arxiv.org/abs/2510.22304v1) | [ODesign: A World Model for Biomolecular Interaction Design](https://arxiv.org/abs/2510.22304) | Odin Zhang | arXiv preprint |
| [2026-01](https://arxiv.org/abs/2601.22086v1) | [Learning Transient Convective Heat Transfer with Geometry Aware World Models](https://arxiv.org/abs/2601.22086) | Onur T. Doganay | arXiv preprint |
| [2026-03](https://arxiv.org/abs/2603.21340v1) | [ARYA: A Physics-Constrained Composable & Deterministic World Model Architecture](https://arxiv.org/abs/2603.21340) | Seth Dobrin | [Journal of Advanced Robotics, Autonomous Systems and Human-Machine Interaction 2026](https://doi.org/10.66311/3070-6491.02.02.05) |
| [2026-03](https://arxiv.org/abs/2603.10527v1) | [World Model for Battery Degradation Prediction Under Non-Stationary Aging](https://arxiv.org/abs/2603.10527) | Kai Chin Lim | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.23269v1) | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | [Proceedings of the Royal Society A 2026](https://doi.org/10.1098/rspa.2026.0413) |
| [2026-05](https://arxiv.org/abs/2605.08954v1) | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv preprint |
| [2026-06](https://openreview.net/forum?id=YQmrP0zjmh) | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | [ICML 2026](https://proceedings.mlr.press/v306/jiang26ae.html) |
| [2026-09](https://arxiv.org/abs/2609.22701v1) | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | [SMC 2026](https://doi.org/10.1109/SMC63593.2026.11788877) |
| [2026-10](https://arxiv.org/abs/2611.03690v1) | **Shi et al.** · [From Forecasting to Feedback: Evaluating Learned Dynamics for Tokamak Control](https://arxiv.org/abs/2611.03690) · Diagnostic study · Measured capability | Guoyang Shi | arXiv preprint |
| [2026-11](https://arxiv.org/abs/2611.24778v1) | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | Randall Balestriero | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.03945v1) | [CALICO: Why Planning Agents Become Overconfident When Composing Heterogeneous World Models](https://arxiv.org/abs/2612.03945) | Hengjie Xie | arXiv preprint |

#### Living systems and clinical trajectories

Task from survey §8.5.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2025-01](https://openreview.net/forum?id=tU3IpPQCEc) | [4D-VQ-GAN: A World Model for Synthesizing Medical Scans at Any Time Point for Personalized Disease Progression Modeling of Idiopathic Pulmonary Fibrosis](https://openreview.net/forum?id=tU3IpPQCEc) | An Zhao | [MIDL 2025](https://openreview.net/forum?id=tU3IpPQCEc) |
| [2025-04](https://arxiv.org/abs/2504.13065v1) | [EchoWorld: Learning Motion-Aware World Models for Echocardiography Probe Guidance](https://arxiv.org/abs/2504.13065) | Yang Yue | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Yue_EchoWorld_Learning_Motion-Aware_World_Models_for_Echocardiography_Probe_Guidance_CVPR_2025_paper.html) |
| [2025-05](https://arxiv.org/abs/2505.19785v1) | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | [KDD 2026](https://doi.org/10.1145/3770854.3780292) |
| [2025-06](https://arxiv.org/abs/2506.02327v1) | [Medical World Model: Generative Simulation of Tumor Evolution for Treatment Planning](https://arxiv.org/abs/2506.02327) | Yijun Yang | arXiv preprint |
| [2025-10](https://openreview.net/forum?id=hhq89Hs7T3) | [VCWorld: A Biological World Model for Virtual Cell Simulation](https://arxiv.org/abs/2512.00306) | Zhijian Wei | [ICLR 2026](https://iclr.cc/virtual/2026/poster/10008030) |
| [2025-12](https://arxiv.org/abs/2512.08029v1) | [CLARITY: Medical World Model for Guiding Treatment Decisions by Simulating Context-Aware Disease Trajectories](https://arxiv.org/abs/2512.08029) | Tianxingjian Ding | [ECCV 2026](https://doi.org/10.1007/978-3-032-37038-9_12) |
| [2026-02](https://arxiv.org/abs/2602.03569v1) | [EHRWorld: A Patient-Centric Medical World Model for Long-Horizon Clinical Trajectories](https://arxiv.org/abs/2602.03569) | Linjie Mu | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.19285v1) | [MRI Contrast Enhancement Kinetics World Model](https://arxiv.org/abs/2602.19285) | Jindi Kong | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Kong_MRI_Contrast_Enhancement_Kinetics_World_Model_CVPR_2026_paper.html) |
| [2026-03](https://arxiv.org/abs/2603.25240v1) | [Lingshu-Cell: A generative cellular world model for transcriptome modeling toward virtual cells](https://arxiv.org/abs/2603.25240) | Han Zhang | arXiv preprint |
| [2026-03](https://openreview.net/forum?id=QByQGddVPV) | [PD-scWorld: Pathway-Guided Disentanglement for Single-Cell Perturbation World Models](https://openreview.net/forum?id=QByQGddVPV) | Azmine Toushik Wasi | [ICLR Workshop on Generative AI in Genomics 2026](https://openreview.net/forum?id=QByQGddVPV) |
| [2026-03](https://openreview.net/forum?id=aXxYEmGBtF) | [Reinforcement Learning with World Models for Optimizing Alzheimer’s Disease Treatment Timing and Dosing](https://openreview.net/forum?id=aXxYEmGBtF) | David Scott Lewis | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=aXxYEmGBtF) |
| [2026-03](https://openreview.net/forum?id=T5ACq6FQqh) | [Toward World Models for Epidemiology](https://arxiv.org/abs/2604.09519) | Zeeshan Memon | [ICLR Workshop on World Models 2026](https://openreview.net/forum?id=T5ACq6FQqh) |
| [2026-03](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1) | [Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1) | Guohui Chuai | bioRxiv preprint |
| [2026-04](https://arxiv.org/abs/2604.18058v1) | [Sonata: A Hybrid World Model for Inertial Kinematics under Clinical Data Scarcity](https://arxiv.org/abs/2604.18058) | Blaise Delaney | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.14723v1) | [Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model](https://arxiv.org/abs/2605.14723) | Minghao Wu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.28111v1) | [Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction](https://arxiv.org/abs/2605.28111) | Mufan Qiu | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.21963v1) | [ChronoMedicalWorld: A Medical World Model for Learning Patient Trajectories from Longitudinal Care Data](https://arxiv.org/abs/2605.21963) | Jiangyuan Wang | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.17580v1) | [ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation](https://arxiv.org/abs/2605.17580) | Zhikang Chen | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.15465v1) | [Toward World Modeling of Physiological Signals with Chaos-Theoretic Balancing and Latent Dynamics](https://arxiv.org/abs/2605.15465) | Yunfei Luo | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.05925v1) | [Towards World Models in Biomedical Research](https://arxiv.org/abs/2606.05925) · Survey or perspective · Function discussed | Guangyu Wang | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.04199v1) | [Competing Event World Models: Autoregressive Generation Under Interventions on When and What to Do](https://arxiv.org/abs/2612.04199) | Yoav Wald | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150873) |

#### Knowledge state in the research process

Task from survey §8.5.4

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2015-09](https://arxiv.org/abs/1509.03580v1) | [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580) | Steven L. Brunton | [PNAS 2016](https://doi.org/10.1073/pnas.1517384113) |
| [2024-04](https://arxiv.org/abs/2404.18400v1) | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | [ICLR 2025](https://iclr.cc/virtual/2025/poster/28487) |
| [2025-11](https://arxiv.org/abs/2511.02824v1) | [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | Ludovico Mitchener | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.15901v1) | [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/abs/2607.15901) | Zherui Yang | arXiv preprint |

#### Visual reasoning about physical systems

Additional reading topic

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2019-08](https://arxiv.org/abs/1908.05656v1) | [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) · Diagnostic study · Measured capability | Anton Bakhtin | [NeurIPS 2019](https://proceedings.neurips.cc/paper/2019/hash/4191ef5f6c1576762869ac49281130c9-Abstract.html) |
| [2019-09](https://mitibm.mit.edu/research/blog/clevrer-the-first-video-dataset-for-neuro-symbolic-reasoning/) | [CLEVRER: CoLlision Events for Video REpresentation and Reasoning](https://arxiv.org/abs/1910.01442) · Diagnostic study · Measured capability | Kexin Yi | [ICLR 2020](https://openreview.net/forum?id=HkxYzANYDB) |
| [2020-12](https://arxiv.org/abs/2012.14228v1) | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv preprint |
| [2021-06](https://arxiv.org/abs/2106.08261v1) | [Physion: Evaluating Physical Prediction from Vision in Humans and Machines](https://arxiv.org/abs/2106.08261) · Diagnostic study · Measured capability | Daniel M. Bear | [NeurIPS Datasets and Benchmarks 2021](https://datasets-benchmarks-proceedings.neurips.cc/paper_files/paper/2021/hash/d09bf41544a3365a46c9077ebb5e35c3-Abstract-round1.html) |
| [2022-10](https://arxiv.org/abs/2210.05359v1) | [Mind's Eye: Grounded Language Model Reasoning through Simulation](https://arxiv.org/abs/2210.05359) | Ruibo Liu | [ICLR 2023](https://iclr.cc/virtual/2023/poster/11291) |
| [2024-12](https://seerkfang.github.io/world-model-benchmark.github.io/) | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | Dacheng Li | [NeurIPS Datasets and Benchmarks 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4ec03ed08a3fcb59e1c815b5598beff1-Abstract-Datasets_and_Benchmarks_Track.html) |
| [2025-01](https://arxiv.org/abs/2501.09038v1) | [Do generative video models understand physical principles?](https://arxiv.org/abs/2501.09038) · Diagnostic study · Measured capability | Saman Motamed | [WACV 2026](https://doi.org/10.1109/WACV61042.2026.00099) |
| [2026-06](https://arxiv.org/abs/2606.03603v1) | [World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning](https://arxiv.org/abs/2606.03603) | Yucheng Zhou | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1644/) |
| [2026-07](https://arxiv.org/abs/2607.28624v1) | [PhiZero: A World Model Built Around Physical Language](https://arxiv.org/abs/2607.28624) | Shuyao Shang | arXiv preprint |

#### Spatial inference from Earth observations

Additional reading topic

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2025-09](https://arxiv.org/abs/2509.17808v1) | [Remote Sensing-Oriented World Model](https://arxiv.org/abs/2509.17808) | Yuxi Lu | arXiv preprint |

[↑ 返回目录 · Contents](#contents)

### Digital Twins, Smart Cities, and Built Environments

**数字孪生、智慧城市与建成环境** · 28 works. From modeling urban space to choosing controls for buildings and infrastructure. [Browse this domain by 4E](domains/digital-twins.md).

#### Understanding and predicting urban space

Task from survey §8.6.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2024-06](https://arxiv.org/abs/2406.13948v1) | [Citygpt: Empowering urban spatial cognition of large language models](https://arxiv.org/abs/2406.13948) | Jie Feng | [KDD 2025](https://doi.org/10.1145/3711896.3736878) |
| [2024-11](https://arxiv.org/abs/2411.14499v1) | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | Jingtao Ding | [ACM Computing Surveys 2026](https://doi.org/10.1145/3746449) |
| [2026-06](https://arxiv.org/abs/2606.03609v1) | [A 3D Isovist World Model – Revealing a City's Unseen Geometry and Its Emergent Cross-City Signature](https://arxiv.org/abs/2606.03609) | Xuhui Lin | arXiv preprint |

#### Facility operation and equipment control

Task from survey §8.6.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2018-04](https://repository.upenn.edu/mlab_papers/115) | **DPC** · [Data-driven model predictive control using random forests for building energy optimization and climate control](https://doi.org/10.1016/j.apenergy.2018.02.126) | Francesco Smarra | [Applied Energy 2018](https://doi.org/10.1016/j.apenergy.2018.02.126) |
| [2019-10](https://arxiv.org/abs/1910.05313v1) | [Building HVAC Scheduling Using Reinforcement Learning via Neural Network Based Model Approximation](https://arxiv.org/abs/1910.05313) | Chi Zhang | [ACM BuildSys 2019](https://doi.org/10.1145/3360322.3360861) |
| [2020-01](https://arxiv.org/abs/2001.07831v1) | [NeurOpt: Neural Network Based Optimization for Building Energy Management and Climate Control](https://arxiv.org/abs/2001.07831) | Achin Jain | [L4DC 2020](https://proceedings.mlr.press/v120/jain20a.html) |
| [2020-11](https://doi.org/10.1145/3408308.3431122) | [The CityLearn Challenge 2020](https://doi.org/10.1145/3408308.3431122) · Benchmark environment · Benchmark task interface | José R. Vázquez-Canteli | [BuildSys 2020](https://doi.org/10.1145/3408308.3431122) |
| [2025-03](https://arxiv.org/abs/2503.01411v1) | [Learning Actionable World Models for Industrial Process Control](https://arxiv.org/abs/2503.01411) | Peng Yan | [IEEE Swiss Conference on Data Science 2025](https://ieeexplore.ieee.org/document/11081488) |
| [2025-11](https://www.ebiotrade.com/newsf/2025-11/20251103171121057.htm) | [Optimal microgrid operation considering accurate battery degradation–-World model-based reinforcement learning approach](https://doi.org/10.1016/j.est.2025.119151) | Jaemin Park | [Journal of Energy Storage 2026](https://doi.org/10.1016/j.est.2025.119151) |
| [2025-12](https://www.booksci.cn/literature/145926796.htm) | [A World Model framework with digital twin for scheduling demand-side resources under systemic complexity](https://doi.org/10.1016/j.egyai.2025.100660) | Xing He | [Energy and AI 2026](https://doi.org/10.1016/j.egyai.2025.100660) |
| [2026-05](https://www.mdpi.com/2079-9292/15/11/2231) | [Graph Spatiotemporal World-Model-Driven Rolling MPC for Low-Carbon Economic Dispatch of Industrial-Park Integrated Electricity–Heat–Hydrogen Energy Systems](https://www.mdpi.com/2079-9292/15/11/2231) | Junling Liu | [Electronics 2026](https://www.mdpi.com/2079-9292/15/11/2231) |
| [2026-07](https://arxiv.org/abs/2607.03198v1) | [Reduced-Order Models: The Mother of World Models](https://arxiv.org/abs/2607.03198) · Survey or perspective · Function discussed | Rajat Ghosh | arXiv preprint |
| [2026-07](https://arxiv.org/abs/2607.03942v1) | [ThermoForce: A Physics-Structured Interventional World Model for Building HVAC Control](https://arxiv.org/abs/2607.03942) | Yifan Wang | arXiv preprint |
| [2026-09](https://arxiv.org/abs/2609.22701v1) | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | [SMC 2026](https://doi.org/10.1109/SMC63593.2026.11788877) |
| [2026-11](https://arxiv.org/abs/2611.33764v1) | **HVAC CAL** · [Improving Building Energy Efficiency with an Indoor Environmental World Model and Counterfactual Adaptive Learning](https://arxiv.org/abs/2611.33764) | Xu Yang | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.04040v1) | [Predictive-reactive digital twin for thermal-aware scheduling in multi-part wire arc additive manufacturing](https://arxiv.org/abs/2612.04040) | Xiaohan Li | arXiv preprint |

#### Communication and road-infrastructure resources

Task from survey §8.6.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2025-07](https://arxiv.org/abs/2507.09462v1) | [MobiWorld: World Models for Mobile Wireless Network](https://arxiv.org/abs/2507.09462) | Haoye Chai | arXiv preprint |
| [2026-02](https://arxiv.org/abs/2602.04566v1) | **Dual Mind WM** · [Dual mind world model inspired network digital twin for access scheduling](https://arxiv.org/abs/2602.04566) | Hrishikesh Dutta | [IEEE PerCom Workshops 2026](https://doi.org/10.1109/percomworkshops68308.2026.11585429) |
| [2026-02](https://arxiv.org/abs/2602.04821v1) | [Safe Urban Traffic Control via Uncertainty-Aware Conformal Prediction and World-Model Reinforcement Learning](https://arxiv.org/abs/2602.04821) | Joydeep Chandra | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.08199v1) | [Beyond Static Forecasting: Unleashing the Power of World Models for Mobile Traffic Extrapolation](https://arxiv.org/abs/2604.08199) | Xiaoqian Qi | arXiv preprint |
| [2026-04](https://arxiv.org/abs/2604.14811v1) | [Learning Ad Hoc Network Dynamics via Graph-Structured World Models](https://arxiv.org/abs/2604.14811) | Can Karacelebi | arXiv preprint |
| [2026-05](https://doi.org/10.1109/noms69089.2026.11668257) | [Mobile Network Control with a World Model](https://arxiv.org/abs/2607.17747) | Maxime Bouton | [NOMS 2026](https://doi.org/10.1109/NOMS69089.2026.11668257) |

#### Interactive object and scene twins

Additional reading topic

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2025-04](https://arxiv.org/abs/2504.16693v1) | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | Wenxuan Li | [RSS 2025](https://roboticsproceedings.org/rss21/p153.html) |
| [2025-06](https://arxiv.org/abs/2506.13761v1) | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | Chuanruo Ning | [RSS 2025](https://doi.org/10.15607/rss.2025.xxi.145) |
| [2025-11](https://arxiv.org/abs/2511.17481v1) | **CWMDT** · [Counterfactual World Models via Digital Twin-conditioned Video Diffusion](https://arxiv.org/abs/2511.17481) | Yiqing Shen | arXiv preprint |
| [2025-12](https://arxiv.org/abs/2512.08188v1) | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | Wenjiang Xu | [IEEE RA-L 2026](https://doi.org/10.1109/LRA.2026.3716133) |
| [2026-01](https://arxiv.org/abs/2602.00096v1) | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | Zhengqing Gao | arXiv preprint |
| [2026-05](https://arxiv.org/abs/2605.18743v1) | [WorldString: Actionable World Representation](https://arxiv.org/abs/2605.18743) | Kunqi Xu | [CoRL Workshop (TAG) 2026](https://openreview.net/forum?id=AclXLFoFLt) |

[↑ 返回目录 · Contents](#contents)

### Social, Economic, and Multi-Agent Worlds

**社会、经济与多智能体世界** · 27 works. From inferring another agent’s state to simulating the response of a population. [Browse this domain by 4E](domains/multi-agent.md).

#### Cooperative control and partially observed games

Task from survey §8.7.1

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2021-07](https://arxiv.org/abs/2107.06857v1) | [Scalable Evaluation of Multi-Agent Reinforcement Learning with Melting Pot](https://arxiv.org/abs/2107.06857) · Downstream task benchmark · Measured capability | Joel Z. Leibo | [ICML 2021](https://proceedings.mlr.press/v139/leibo21a.html) |
| [2022-05](https://arxiv.org/abs/2205.15023v1) | [Scalable Multi-Agent Model-Based Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) | Vladimir Egorov | [AAMAS 2022](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) |
| [2023-05](https://arxiv.org/abs/2305.14223v1) | [Co-Learning Empirical Games & World Models](https://rlj.cs.umass.edu/2024/papers/Paper2.html) | Max Olan Smith | [Reinforcement Learning Journal 2024](https://rlj.cs.umass.edu/2024/papers/Paper2.html) |
| [2023-05](https://arxiv.org/abs/2305.11358v1) | [Understanding the World to Solve Social Dilemmas Using Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2305.11358) | Manuel Rios | [ICLR Workshop on AI for Agent-Based Modelling 2023](https://slideslive.com/39001196/understanding-the-world-to-solve-social-dilemmas-using-multiagent-reinforcement-learning) |
| [2024-06](https://arxiv.org/abs/2406.15836v1) | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | [TMLR 2025](https://openreview.net/pdf/831b296fbbb1e554ca38b45eb783ba0e3ce8eda2.pdf) |
| [2024-10](https://arxiv.org/abs/2410.02664v1) | [Grounded Answers for Multi-agent Decision-making Problem through Generative World Model](https://arxiv.org/abs/2410.02664) | Zeyang Liu | [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/52c21a32429a7d6050430b606a286a75-Abstract-Conference.html) |
| [2024-11](https://arxiv.org/abs/2411.15998v1) | [PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making](https://arxiv.org/abs/2411.15998) | Jonathan Light | [NeurIPS Workshop on Language Gamification 2024](https://openreview.net/forum?id=h1CNolYZnk) |
| [2025-01](https://arxiv.org/abs/2501.10116v1) | [GAWM: Global-Aware World Model for Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2501.10116) | Zifeng Shi | arXiv preprint |
| [2025-05](https://arxiv.org/abs/2505.20922v1) | [Revisiting Multi-Agent World Modeling from a Diffusion-Inspired Perspective](https://arxiv.org/abs/2505.20922) | Yang Zhang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5e85dc044c7e774ebc1ce44963b4755c-Abstract-Conference.html) |
| [2025-06](https://arxiv.org/abs/2506.18537v1) | [Transformer World Model for Sample Efficient Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2506.18537) | Azad Deihim | arXiv preprint |
| [2026-09](https://openreview.net/forum?id=KPuFM0WmRO) | **Djaffal et al.** · [Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning](https://arxiv.org/abs/2611.14419) · Diagnostic study · Measured capability | Souhaila Djaffal | [NeurIPS Workshop (NEmo) 2026](https://openreview.net/forum?id=KPuFM0WmRO) |

#### Others’ states and social interaction

Task from survey §8.7.2

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2018-02](https://arxiv.org/abs/1802.07740v1) | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | [ICML 2018](https://proceedings.mlr.press/v80/rabinowitz18a.html) |
| [2018-02](https://arxiv.org/abs/1802.04687v1) | **NRI** · [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | [ICML 2018](https://proceedings.mlr.press/v80/kipf18a.html) |
| [2020-11](https://arxiv.org/abs/2011.06619v1) | **LILI** · [Learning Latent Representations to Influence Multi-Agent Interaction](https://arxiv.org/abs/2011.06619) | Annie Xie | [CoRL 2020](https://proceedings.mlr.press/v155/xie21a.html) |
| [2021-08](https://arxiv.org/abs/2108.01843v1) | **MBOM** · [Model-Based Opponent Modeling](https://arxiv.org/abs/2108.01843) | Xiaopeng Yu | [NeurIPS 2022](https://papers.nips.cc/paper_files/paper/2022/hash/b528459c99e929718a7d7e1697253d7f-Abstract-Conference.html) |
| [2023-04](https://arxiv.org/abs/2304.03442v1) | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | Joon Sung Park | [ACM UIST 2023](https://doi.org/10.1145/3586183.3606763) |
| [2023-10](https://arxiv.org/abs/2310.11667v1) | [SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents](https://arxiv.org/abs/2310.11667) · Downstream task benchmark · Measured capability | Xuhui Zhou | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b3075b88e583a0e98d8b24338a613060-Abstract-Conference.html) |
| [2025-08](https://arxiv.org/abs/2509.00559v1) | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | [COLM 2026](https://openreview.net/forum?id=JGSDyABvPH) |
| [2026-02](https://arxiv.org/abs/2603.00808v1) | [MetaMind: General and Cognitive World Models in Multi-Agent Systems by Meta-Theory of Mind](https://arxiv.org/abs/2603.00808) | Lingyi Wang | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.21315v1) | [Social World Model for Lifelong Social Intelligence](https://arxiv.org/abs/2606.21315) | Yu Luo | arXiv preprint |
| [2026-12](https://arxiv.org/abs/2612.01242v1) | [Imagine, Don't Narrate: The Generative Bottleneck in World Models of Interaction Dynamics](https://arxiv.org/abs/2612.01242) | Daniel Platnick | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150345) |

#### Population response and social mechanisms

Task from survey §8.7.3

| First public | Paper | First author | Venue / source |
|---|---|---|---|
| [2023-05](https://arxiv.org/abs/2305.11358v1) | [Understanding the World to Solve Social Dilemmas Using Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2305.11358) | Manuel Rios | [ICLR Workshop on AI for Agent-Based Modelling 2023](https://slideslive.com/39001196/understanding-the-world-to-solve-social-dilemmas-using-multiagent-reinforcement-learning) |
| [2024-11](https://arxiv.org/abs/2411.14499v1) | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | Jingtao Ding | [ACM Computing Surveys 2026](https://doi.org/10.1145/3746449) |
| [2025-04](https://arxiv.org/abs/2504.10157v1) | [SocioVerse: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users](https://arxiv.org/abs/2504.10157) | Xinnong Zhang | arXiv preprint |
| [2025-10](https://arxiv.org/abs/2510.19270v1) | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/a21db07ccc247b6383f78939c8f894c7-Abstract-Conference.html) |
| [2026-04](https://arxiv.org/abs/2604.22748v1) | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | Meng Chu | arXiv preprint |
| [2026-06](https://arxiv.org/abs/2606.11482v1) | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | [ICML 2026](https://proceedings.mlr.press/v306/yu26bu.html) |
| [2026-11](https://arxiv.org/abs/2611.32663v1) | [Economic World Model](https://arxiv.org/abs/2611.32663) | Qirui Mi | arXiv preprint |

[↑ 返回目录 · Contents](#contents)

## Data and maintenance

正文的比较表、专题讨论和研究路线图提供分类依据，调研底稿补充扩展阅读的标签。诊断研究和相关背景资料保留各自的阅读角色。逐条分类依据及章节号见 [分类数据](data/classifications.json)，题名、年份、来源及原文入口见 [论文数据](data/papers.json)。

Edit the paper and classification records in `data/` to update the reading lists. Additional application benchmarks and evaluation software are in [the benchmark supplement](data/benchmark_supplement.json). Rebuild with `python tools/build_index.py`.

## Evaluation benchmarks

此处收录 30 项评测。日期链接指向相应版本最早可核实的论文、公告、模型或数据发布。正式发表记录见论文链接。

| Year/Month | Benchmark / paper | Task | Metric | Scope |
|---|---|---|---|---|
| [2017-11](https://arxiv.org/abs/1711.03938v1) | **CARLA (CoRL 2017)** · [CARLA: An Open Urban Driving Simulator](https://arxiv.org/abs/1711.03938) · [CoRL 2017](https://proceedings.mlr.press/v78/dosovitskiy17a.html) | Drive to a goal in a simulated town | Route success, distance between infractions | Autonomous driving · four simulated driving tasks in the original CoRL protocol. |
| [2019-08](https://arxiv.org/abs/1908.05656v1) | [PHYRE](https://github.com/facebookresearch/phyre) · [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) | Place one or two balls to solve a 2D physics puzzle. | AUCCESS summarizes the fraction of tasks solved over 1–100 attempts, weighting early success more heavily. | Scores depend on the action search strategy and the split between familiar and unseen puzzle templates. |
| [2019-09](https://mitibm.mit.edu/research/blog/clevrer-the-first-video-dataset-for-neuro-symbolic-reasoning/) | [CLEVRER](https://clevrer.csail.mit.edu/) · [CLEVRER: CoLlision Events for Video REpresentation and Reasoning](https://arxiv.org/abs/1910.01442) | Answer descriptive, explanatory, predictive and counterfactual questions about videos of simulated collisions. | Accuracy by question type; for multiple-choice questions, per-option and per-question accuracy. | The benchmark scores answers about collisions in controlled, rendered scenes. |
| [2019-12](https://openai.com/index/procgen-benchmark/) | **Procgen** · [Leveraging Procedural Generation to Benchmark Reinforcement Learning](https://arxiv.org/abs/1912.01588) · [ICML 2020](https://proceedings.mlr.press/v119/cobbe20a.html) | Play unseen levels of procedural games | Mean normalized return on test levels | Games · generalization from training levels to unseen procedurally generated levels. |
| [2020-01](https://onebuilding.org/archive-part2/bldg-sim-onebuilding.org/2020-January/000964.html) | **CityLearn 2020** · [The CityLearn Challenge 2020](https://doi.org/10.1145/3408308.3431122) · BuildSys 2020 | Coordinate energy storage across buildings | District load cost relative to rule-based control | Built environments · the 2020 district energy challenge and its rule-based baseline. |
| [2020-02](https://arxiv.org/abs/2002.00469v1) | **WeatherBench** · [WeatherBench: A Benchmark Data Set for Data-Driven Weather Forecasting](https://arxiv.org/abs/2002.00469) · [JAMES 2020](https://doi.org/10.1029/2020MS002203) | Forecast global atmospheric fields | Latitude-weighted RMSE by lead time | Science · gridded forecasts evaluated against atmospheric reanalysis. |
| [2020-10](https://ossamaahmed.github.io/project/causal_world/) | **CausalWorld** · [CausalWorld: A Robotic Manipulation Benchmark for Causal Structure and Transfer Learning](https://arxiv.org/abs/2010.04296) · [ICLR 2021](https://openreview.net/forum?id=SK7A5pdrgov) | Manipulate blocks under controlled interventions | Final fractional success by intervention | Robotics · in simulation the authors vary object or scene properties and measure final target-shape occupancy. This tests transfer under controlled changes. |
| [2021-06](https://arxiv.org/abs/2106.08261v1) | [Physion](https://physion-benchmark.github.io/) · [Physion: Evaluating Physical Prediction from Vision in Humans and Machines](https://arxiv.org/abs/2106.08261) | From a short initial clip, predict whether two designated objects will touch later. | Binary object-contact prediction accuracy by physical scenario, with human responses for comparison. | Scores measure the ability to anticipate a particular physical event in a simulation. |
| [2021-06](https://arxiv.org/abs/2106.11810v1) | **nuPlan** · [Towards Learning-Based Planning: The nuPlan Benchmark for Real-World Autonomous Driving](https://arxiv.org/abs/2403.04133) · [ICRA 2024](https://ieeexplore.ieee.org/document/10610077) | Plan a route in closed-loop traffic | At-fault collisions, progress, comfort | Autonomous driving · closed-loop planning in simulated traffic. |
| [2021-07](https://deepmind.google/blog/melting-pot-an-evaluation-suite-for-multi-agent-reinforcement-learning/) | **Melting Pot** · [Scalable Evaluation of Multi-Agent Reinforcement Learning with Melting Pot](https://arxiv.org/abs/2107.06857) · [ICML 2021](https://proceedings.mlr.press/v139/leibo21a.html) | Interact with unfamiliar agent populations | Mean return of the evaluated agents | Social and multi-agent systems · unfamiliar combinations of partners and opponents. |
| [2021-12](https://arxiv.org/abs/2112.03227v1) | **CALVIN** · [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) · [IEEE RA-L 2022](https://ieeexplore.ieee.org/document/9788026) | Follow a chain of manipulation commands | Consecutive tasks completed | Robotics · long-horizon language-conditioned tabletop manipulation. |
| [2022-06](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-2987&version=1.0) | **PDEBench** · [PDEBench: An Extensive Benchmark for Scientific Machine Learning](https://arxiv.org/abs/2210.07182) · [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/0a9747136d411fb83f0cf81820d44afb-Abstract-Datasets_and_Benchmarks.html) | Predict fields governed by physical equations | Normalized RMSE, boundary error | Science · numerical fields on a suite of parametrized differential equations. |
| [2023-06](https://arxiv.org/abs/2306.03310v1) | **LIBERO** · [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) · [NeurIPS 2023](https://papers.neurips.cc/paper_files/paper/2023/hash/8c3c666820ea055a77726d66fc7d447f-Abstract-Datasets_and_Benchmarks.html) | Learn a sequence of robot manipulation tasks | Task success, forgetting | Robotics · transfer across manipulation tasks and retention across a task sequence. |
| [2023-07](https://arxiv.org/abs/2307.13854v1) | **WebArena** · [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) · [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4410c0711e9154a7a2d26f9b3816d1ef-Abstract-Conference.html) | Complete tasks on functional websites | End-to-end task success | Software agents · final task state in functional self-hosted websites. |
| [2023-10](https://arxiv.org/abs/2310.11667v1) | **SOTOPIA** · [SOTOPIA: Interactive Evaluation for Social Intelligence in Language Agents](https://arxiv.org/abs/2310.11667) · [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b3075b88e583a0e98d8b24338a613060-Abstract-Conference.html) | Pursue social goals in dialogue | Goal achievement, relationship change | Social and multi-agent systems · role-play in interactive social scenarios. |
| [2023-11](https://arxiv.org/abs/2311.17982v1) | [VBench](https://vchitect.github.io/VBench-project/) · [VBench: Comprehensive Benchmark Suite for Video Generative Models](https://arxiv.org/abs/2311.17982) | Generate clips for prompts designed to isolate aspects of video quality and text alignment. | Sixteen dimension-specific scores cover properties such as subject consistency, temporal flicker and motion smoothness. | The original suite evaluates prompt-conditioned clips and supplies a visual-quality baseline for world-model outputs. |
| [2024-04](https://arxiv.org/abs/2404.07972v1) | **OSWorld** · [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972) · [NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5d413e48f84dc61244b6be550f1cd8f5-Abstract-Datasets_and_Benchmarks_Track.html) | Operate real desktop applications | Execution-checked task success | Software agents · final desktop or application state checked by task-specific evaluators. |
| [2024-09](https://arxiv.org/abs/2409.02920v1) | **RoboTwin** · [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) · [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/html/Mu_RoboTwin_Dual-Arm_Robot_Benchmark_with_Generative_Digital_Twins_CVPR_2025_paper.html) | Manipulate objects with two robot arms | Task success rate | Robotics · simulated bimanual manipulation with generative digital twins. |
| [2024-10](https://arxiv.org/abs/2410.18072v1) | [WorldSimBench](https://iranqin.github.io/WorldSimBench.github.io/) · [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) | Rate generated futures, then decode their frames into actions in three embodied settings. | Human-preference ratings and task-specific outcomes, including CARLA route completion and CALVIN manipulation success. | Closed-loop performance measures the video generator together with its video-to-action decoder. |
| [2024-12](https://seerkfang.github.io/world-model-benchmark.github.io/) | [WorldModelBench](https://worldmodelbench-team.github.io/) · [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) | Generate clips from 350 prompts spanning seven application domains. | Human or human-aligned judge scores for instruction following, common sense and physical adherence. | Judges score the visible response to a prompt in the generated clip. |
| [2025-01](https://arxiv.org/abs/2501.09038v1) | **Physics-IQ** · [Do generative video models understand physical principles?](https://arxiv.org/abs/2501.09038) · [WACV 2026](https://doi.org/10.1109/WACV61042.2026.00099) | Continue videos of physical experiments | Motion-mask IoU, pixel MSE | Physical reasoning · measured motion in real video provides the reference for predicted continuations across five areas of physics. |
| [2025-05](https://arxiv.org/abs/2506.00613v1) | **WorldGym** · [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/7f5e909ac0324db03506b380c695ffaf-Abstract-Conference.html) | Evaluate robot policies in a learned simulator | Correlation with real task success | Robotics · policy-conditioned video rollouts use a learned reward. Per-policy, per-task success rates are compared with real trials. |
| [2025-06](https://github.com/RoboTwin-Platform/RoboTwin) | **[RoboTwin 2.0](https://robotwin-platform.github.io/)** · [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088) · [ICML 2026](https://proceedings.mlr.press/v306/chen26j.html) | Manipulate objects under scene changes | Success under clean and randomized conditions | Robotics · report the clean and domain-randomized test conditions separately. |
| [2026-06](https://zenodo.org/records/20581179) | **ScratchWorld** · [ScratchWorld: Evaluating If World Models Compute Executable Consequences](https://arxiv.org/abs/2606.31689) · arXiv 2026 | Predict which program fields change and how | Value-aware changed-field F1 | Software and virtual worlds · benchmark labels come from deterministic Scratch VM replay and separate persistent fields from executed changes. |
| [2026-07](https://arxiv.org/abs/2607.04434v1) | **[RoboDojo](https://robodojo-benchmark.com/)** · [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) · arXiv preprint | Execute manipulation tasks in simulation and on hardware | Task success, partial progress | Robotics · progress and completion across simulated and physical manipulation tasks. |
| [2026-11](https://arxiv.org/abs/2611.36088v1) | **LongWM-Bench** · [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) · arXiv 2026 | Return to previously visited viewpoints | Global and local revisit memory scores | Interactive generation · visual similarity is measured against the initial view and across successive revisits in controlled navigation sequences. |
| [2026-11](https://arxiv.org/abs/2611.41757v1) | **WorldOlympiad 2.0** · [WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation](https://arxiv.org/abs/2611.41757) · arXiv preprint | Reconstruct motions from generated rollouts | Path fidelity, timing agreement | Embodied world models · continuous motion in generated video rollouts. |
| [2026-11](https://arxiv.org/abs/2611.34130v1) | **WorldPhy** · [WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics](https://arxiv.org/abs/2611.34130) · arXiv 2026 | Generate robot videos from a frame and instruction | Six physics scores, instruction following | Robotics · an evaluator trained on human ratings scores visible properties of generated robot videos and separately rates instruction following. A physical execution test addresses robot task success separately. |
| [2026-12](https://arxiv.org/abs/2612.01530v1) | **ContextWorld** · [ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models](https://arxiv.org/abs/2612.01530) · arXiv 2026 | Distinguish dynamics from interaction history | Adaptation accuracy, history win rate | Latent prediction · tasks pair current observations and future actions while the history reveals which dynamics regime generated the outcome. |
| [2026-12](https://arxiv.org/abs/2612.01237v1) | **ShiftWM-Bench** · [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/abs/2612.01237) · arXiv 2026 | Replan after a hidden dynamics change | Task success and post-trigger success | Robotics · freeze the latent world model and evaluate four simulated manipulation or navigation tasks after within-episode regime changes. |

### Evaluation software

**LeRobot** · Robot-learning software for training policies and running benchmark evaluations. For RoboTwin 2.0, record the task set, clean or randomized condition, number of episodes, and LeRobot version. [LeRobot: An Open-Source Library for End-to-End Robot Learning (ICLR 2026)](https://proceedings.iclr.cc/paper_files/paper/2026/hash/c702175bc31584c52c28cc20731db371-Abstract-Conference.html) · [Evaluation guide](https://huggingface.co/docs/lerobot/en/robotwin)

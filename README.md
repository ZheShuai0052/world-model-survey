# World Models for Decision-Making: A Cross-Domain Survey

**363 papers · 4 functions · 11 subcategories · 7 application domains**

一个机器人如何从图像判断当前状态，推演不同动作的后果，再决定下一步？用 **4E** 追踪世界模型在决策中承担的功能，或选择一个应用领域，直接比较解决相似问题的论文。

[双语入门导读 · Start here](START-HERE.md) · [4E 论文清单](#4e-taxonomy) · [应用领域论文清单](#applications) · [Figure 2 路线图](ROADMAP.md) · [去重总目录](CATALOG.md)

## Contents

选择功能、子类或领域名称，可跳到本页的论文列表。Follow a function to compare mechanisms, or choose an application to compare tasks. Each list starts with the newest papers. Select a title to read the paper.

| 4E function | Guiding question | Subcategories / 子类 |
|---|---|---|
| [Encode · 表征当前世界](#encode) | What information about the present does the agent keep? | [Latent Code](#latent-code) · [Feature Map](#feature-map) · [Token Embedding](#token-embedding) |
| [Envision · 推演可能未来](#envision) | What future can the model predict or simulate? | [Forecasting](#forecasting) · [Simulation](#simulation) · [Counterfactual](#counterfactual) |
| [Evoke · 形成和修订任务知识](#evoke) | What can the agent infer, revise or retrieve about the task? | [Reasoning](#reasoning) · [Reflecting](#reflecting) · [Enriching](#enriching) |
| [Evaluate · 评估行动与改进行为](#evaluate) | How does model feedback change a decision? | [Inner-Loop Assessment and Optimization](#inner-loop-assessment-and-optimization) · [Outer-Loop Self-Improvement](#outer-loop-self-improvement) |

按领域阅读时，点击左列可查看该领域的研究任务和论文；点击数字可打开该领域与对应 4E 功能的交叉清单。

| Application / 应用领域 | Encode | Envision | Evoke | Evaluate | All |
|---|---:|---:|---:|---:|---:|
| [Robotics and Embodied AI · 机器人与具身智能](#robotics-and-embodied-ai) | [44](domains/robotics.md#encode) | [68](domains/robotics.md#envision) | [25](domains/robotics.md#evoke) | [41](domains/robotics.md#evaluate) | 139 |
| [Autonomous Driving and Transportation · 自动驾驶与交通](#autonomous-driving-and-transportation) | [15](domains/driving.md#encode) | [31](domains/driving.md#envision) | [12](domains/driving.md#evoke) | [17](domains/driving.md#evaluate) | 71 |
| [GUI, Web, and Software Agents · GUI、网页与软件智能体](#gui-web-and-software-agents) | [3](domains/software-agents.md#encode) | [8](domains/software-agents.md#envision) | [4](domains/software-agents.md#evoke) | [11](domains/software-agents.md#evaluate) | 17 |
| [Games and Virtual Environments · 游戏与虚拟环境](#games-and-virtual-environments) | [17](domains/games.md#encode) | [32](domains/games.md#envision) | [13](domains/games.md#evoke) | [24](domains/games.md#evaluate) | 50 |
| [Scientific Discovery and Engineering · 科学发现与工程](#scientific-discovery-and-engineering) | [21](domains/science.md#encode) | [32](domains/science.md#envision) | [8](domains/science.md#evoke) | [10](domains/science.md#evaluate) | 57 |
| [Digital Twins, Smart Cities, and Built Environments · 数字孪生、智慧城市与建成环境](#digital-twins-smart-cities-and-built-environments) | [5](domains/digital-twins.md#encode) | [8](domains/digital-twins.md#envision) | [2](domains/digital-twins.md#evoke) | [11](domains/digital-twins.md#evaluate) | 22 |
| [Social, Economic, and Multi-Agent Worlds · 社会、经济与多智能体世界](#social-economic-and-multi-agent-worlds) | [5](domains/multi-agent.md#encode) | [11](domains/multi-agent.md#envision) | [8](domains/multi-agent.md#evoke) | [5](domains/multi-agent.md#evaluate) | 18 |

[背景与评测论文](#background-and-evaluation) · [跨领域阅读](#cross-domain-reading)

**收录口径（2026-12-03）**　Text 为正文引用的 113 篇，Roadmap 为 Figure 2 另收的 13 篇，Further reading 为参考文献库和调研底稿补充的 237 篇。跨类论文在各相关位置展示，总数按论文去重。

Years follow the recorded publication or preprint year. Venue / source identifies the outlet or source recorded for that work. The first author is shown for quick identification.

## 4E Taxonomy

### Encode

**表征当前世界** · What information about the present does the agent keep? · 104 works

#### Latent Code

潜在编码 · Compress observations and history into an updatable state.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [ACT-JEPA: Novel Joint-Embedding Predictive Architecture for Efficient Policy Representation Learning](https://arxiv.org/abs/2501.14622) | Aleksandar Vujinovic | IEEE Access 2026 | Further reading |
| 2026 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv | Further reading |
| 2026 | [Being-H0.7: A Latent World-Action Model from Egocentric Videos](https://arxiv.org/abs/2605.00078) | Hao Luo | arXiv | Further reading |
| 2026 | [Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction](https://arxiv.org/abs/2605.28111) | Mufan Qiu | arXiv | Text |
| 2026 | [ChronoMedicalWorld: A Medical World Model for Learning Patient Trajectories from Longitudinal Care Data](https://arxiv.org/abs/2605.21963) | Jiangyuan Wang | arXiv | Further reading |
| 2026 | [ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation](https://arxiv.org/abs/2605.17580) | Zhikang Chen | arXiv | Text |
| 2026 | [From Surface Forecasting to Observability Forecasting: A Latent World Model for Cloud-Aware EO Monitoring](https://arxiv.org/abs/2607.13651) | Mohanad Albughdadi | arXiv | Further reading |
| 2026 | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | Xinyu Zhang | arXiv | Further reading |
| 2026 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | arXiv | Further reading |
| 2026 | [LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipulation](https://arxiv.org/abs/2608.03701) | Fan Yang | arXiv | Further reading |
| 2026 | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | arXiv | Text |
| 2026 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv | Further reading |
| 2026 | [No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models](https://arxiv.org/abs/2608.17542) | Jack Boylan | arXiv | Further reading |
| 2026 | [Orca: The World is in Your Mind](https://arxiv.org/abs/2606.30534) | Yihao Wang | arXiv | Further reading |
| 2026 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv | Further reading |
| 2026 | [Phys-JEPA: Physics-Informed Latent World Models for Multivariate Time-Series Forecasting](https://arxiv.org/abs/2606.16076) | Weizhi Nie | arXiv | Further reading |
| 2026 | [Semigroup-JEPA: Latent Dynamics Consistency for Zero-Shot Physics Generalization](https://arxiv.org/abs/2609.10464) | Andy Zeyi Liu | arXiv | Roadmap |
| 2026 | [Sonata: A Hybrid World Model for Inertial Kinematics under Clinical Data Scarcity](https://arxiv.org/abs/2604.18058) | Blaise Delaney | arXiv | Further reading |
| 2026 | [Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1) | Guohui Chuai | bioRxiv | Further reading |
| 2026 | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | Seonghyeon Ye | arXiv | Text |
| 2026 | [World Model for Battery Degradation Prediction Under Non-Stationary Aging](https://arxiv.org/abs/2603.10527) | Kai Chin Lim | arXiv | Further reading |
| 2025 | [CLARITY: Medical World Model for Guiding Treatment Decisions by Simulating Context-Aware Disease Trajectories](https://arxiv.org/abs/2512.08029) | Tianxingjian Ding | arXiv | Further reading |
| 2025 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv | Roadmap |
| 2025 | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | Aidan Scannell | arXiv | Further reading |
| 2025 | [GAWM: Global-Aware World Model for Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2501.10116) | Zifeng Shi | arXiv | Text |
| 2025 | [Learning Actionable World Models for Industrial Process Control](https://arxiv.org/abs/2503.01411) | Peng Yan | arXiv | Text |
| 2025 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | Nature | Text |
| 2025 | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | arXiv | Text |
| 2025 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv | Further reading |
| 2025 | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | Yichao Shen | arXiv | Roadmap |
| 2025 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | arXiv | Further reading |
| 2024 | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | Yumeng Zhang | arXiv | Further reading |
| 2024 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | Dani Valevski | arXiv | Text |
| 2024 | [Enhance Sample Efficiency and Robustness of End-to-End Urban Autonomous Driving via Semantic Masked World Model](https://doi.org/10.1109/TITS.2024.3400227) | Zeyu Gao | IEEE Transactions on Intelligent Transportation Systems | Further reading |
| 2024 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | arXiv | Text |
| 2024 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | International Conference on Learning Representations | Text |
| 2023 | [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | Russell Mendonca | RSS 2023 | Further reading |
| 2021 | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | Fei Deng | arXiv | Text |
| 2020 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv | Further reading |
| 2019 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | arXiv | Text |
| 2019 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | Proceedings of the 36th International Conference on Machine Learning | Text |
| 2019 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | arXiv | Text |
| 2018 | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | arXiv | Further reading |
| 2018 | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | arXiv | Text |

#### Feature Map

特征图 · Keep spatial correspondence between the representation and the scene.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [A 3D Isovist World Model – Revealing a City's Unseen Geometry and Its Emergent Cross-City Signature](https://arxiv.org/abs/2606.03609) | Xuhui Lin | arXiv | Text |
| 2026 | [DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://arxiv.org/abs/2605.10564) | Lingjun Zhang | arXiv | Further reading |
| 2026 | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | Yueci Deng | arXiv | Further reading |
| 2026 | **E2EWAM** · [Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models](https://arxiv.org/abs/2611.41351) | Junming Zhao | arXiv | Text |
| 2026 | [FRAPPE: Infusing World Modeling into Generalist Policies via Multiple Future Representation Alignment](https://arxiv.org/abs/2602.17259) | Han Zhao | arXiv | Further reading |
| 2026 | [GWM-VLA: Geometry-Aware Latent World Modeling for Vision-Language-Action Learning](https://arxiv.org/abs/2608.07619) | Yanping Zhao | arXiv | Further reading |
| 2026 | [JEPA-WAM: Learning Vision-Language-Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381) | Yihan Lin | arXiv | Roadmap |
| 2026 | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](https://arxiv.org/abs/2602.12215) | Jiangran Lyu | RSS 2026 | Further reading |
| 2026 | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | Zhengqing Gao | arXiv | Further reading |
| 2026 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv | Further reading |
| 2026 | [Reconstruction or Semantics? What Makes a Latent Space Useful for Robotic World Models](https://arxiv.org/abs/2605.06388) | Nilaksh | arXiv | Further reading |
| 2026 | [TriVLA: A Triple-System-Based Unified Vision-Language-Action Model with Episodic World Modeling for General Robot Control](https://arxiv.org/abs/2507.01424) | Zhenyang Liu | ACM Multimedia 2026 | Further reading |
| 2026 | [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | Lorenzo Mur-Labadia | arXiv | Further reading |
| 2026 | [VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model](https://arxiv.org/abs/2602.10098) | Jingwen Sun | arXiv | Roadmap |
| 2026 | [WorldString: Actionable World Representation](https://arxiv.org/abs/2605.18743) | Kunqi Xu | arXiv | Further reading |
| 2025 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | Proceedings of the 42nd International Conference on Machine Learning | Text |
| 2025 | [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://arxiv.org/abs/2505.19239) | Chen Shi | arXiv | Further reading |
| 2025 | [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) | Ruijie Zheng | CoRL 2025 | Further reading |
| 2025 | [Gaussian-Based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | Tuo Feng | Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV) | Further reading |
| 2025 | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | Wenxuan Li | arXiv | Further reading |
| 2025 | [Remote Sensing-Oriented World Model](https://arxiv.org/abs/2509.17808) | Yuxi Lu | arXiv | Further reading |
| 2025 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv | Text |
| 2024 | [DINO-Foresight: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) | Efstathios Karypidis | arXiv | Further reading |
| 2024 | [DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://arxiv.org/abs/2405.04390) | Chen Min | arXiv | Text |
| 2023 | **MWM** · [Masked World Models for Visual Control](https://proceedings.mlr.press/v205/seo23a.html) | Younggyo Seo | Proceedings of The 6th Conference on Robot Learning | Text |
| 2023 | [Multi-View Masked World Models for Visual Robotic Manipulation](https://proceedings.mlr.press/v202/seo23a.html) | Younggyo Seo | Proceedings of the 40th International Conference on Machine Learning | Further reading |
| 2023 | [UniWorld: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) | Chen Min | arXiv | Roadmap |

#### Token Embedding

词元嵌入 · Represent patches, objects or visual codes as separately addressable units.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Code2World: A GUI World Model via Renderable Code Generation](https://arxiv.org/abs/2602.09856) | Yuhao Zheng | arXiv | Text |
| 2026 | [Computer-Using World Model](https://arxiv.org/abs/2602.17365) | Yiming Guan | arXiv | Text |
| 2026 | [Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | Tianyuan Yuan | arXiv | Text |
| 2026 | [From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models](https://arxiv.org/abs/2501.00296) | Ashay Athalye | IEEE RA-L 2026 | Further reading |
| 2026 | [Identifiable Token Correspondence for World Models](https://arxiv.org/abs/2605.16457) | Youngin Kim | arXiv | Further reading |
| 2026 | [Lingshu-Cell: A generative cellular world model for transcriptome modeling toward virtual cells](https://arxiv.org/abs/2603.25240) | Han Zhang | arXiv | Further reading |
| 2026 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | Sizhe Yang | arXiv | Roadmap |
| 2026 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv | Further reading |
| 2026 | [MobileDreamer: Generative Sketch World Model for GUI Agent](https://arxiv.org/abs/2601.04035) | Yilin Cao | arXiv | Text |
| 2026 | [OA-WAM: Object-Addressable World Action Model for Robust Robot Manipulation](https://arxiv.org/abs/2605.06481) | Yushan Liu | arXiv | Further reading |
| 2026 | [RS-WorldModel: a Unified Model for Remote Sensing Understanding and Future Sense Forecasting](https://arxiv.org/abs/2603.14941) | Linrui Xu | arXiv | Further reading |
| 2026 | [Semantic Role-Structured World Model for Physical Interaction Planning](https://arxiv.org/abs/2608.22294) | Juntao Cheng | arXiv | Further reading |
| 2026 | [Toward World Modeling of Physiological Signals with Chaos-Theoretic Balancing and Latent Dynamics](https://arxiv.org/abs/2605.15465) | Yunfei Luo | arXiv | Further reading |
| 2026 | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | Ziyang Yao | arXiv | Further reading |
| 2025 | [Constructing the Umwelt: Cognitive Planning through Belief-Intent Co-Evolution](https://arxiv.org/abs/2511.05540) | Shiyao Sang | arXiv | Further reading |
| 2025 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv | Roadmap |
| 2025 | [Occupancy World Model for Robots](https://arxiv.org/abs/2505.05512) | Zhang Zhang | arXiv | Further reading |
| 2025 | [ODesign: A World Model for Biomolecular Interaction Design](https://arxiv.org/abs/2510.22304) | Odin Zhang | arXiv | Further reading |
| 2025 | [VCWorld: A Biological World Model for Virtual Cell Simulation](https://arxiv.org/abs/2512.00306) | Zhijian Wei | arXiv | Further reading |
| 2024 | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | arXiv | Further reading |
| 2024 | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | Yuntao Chen | arXiv | Further reading |
| 2024 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | arXiv | Text |
| 2023 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv | Text |
| 2023 | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | Wenzhao Zheng | arXiv | Text |
| 2022 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | arXiv | Text |
| 2019 | **C-SWM** · [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | Thomas Kipf | arXiv | Text |

#### Other Encode papers

综述将以下工作归入本功能，未进一步指定子类。

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv | Text |
| 2026 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | IROS 2026 | Further reading |
| 2025 | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | arXiv | Text |
| 2024 | [Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758) | Seonghyeon Ye | arXiv | Further reading |
| 2024 | **V-JEPA（表征学习先驱）** · [Revisiting Feature Prediction for Learning Visual Representations from Video](https://openreview.net/forum?id=QaCCuDfBk2) | Adrien Bardes | Transactions on Machine Learning Research | Text |
| 2023 | **I-JEPA（表征学习先驱）** · [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243) | Mahmoud Assran | arXiv | Text |
| 2020 | [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | arXiv | Further reading |
| 2001 | [Predictive Representations of State](https://papers.neurips.cc/paper/1983-predictive-representations-of-state.pdf) | Michael L. Littman | papers.neurips.cc | Further reading |

[↑ 返回目录 · Contents](#contents)

### Envision

**推演可能未来** · What future can the model predict or simulate? · 176 works

#### Forecasting

预测 · Estimate what follows under the given conditions.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [AlayaWorld: Interactive Long-Horizon World Modeling – Full Technical Report](https://arxiv.org/abs/2607.18367) | AlayaWorld Team | arXiv | Text |
| 2026 | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | arXiv | Further reading |
| 2026 | [DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) | Xiaotao Hu | International Conference on Pattern Recognition | Further reading |
| 2026 | [Earth-o1: A Grid-free Observation-native Atmospheric World Model](https://arxiv.org/abs/2605.06337) | Junchao Gong | arXiv | Text |
| 2026 | [EO-WM: A Physically Informed World Model for Probabilistic Earth Observation Forecasting](https://arxiv.org/abs/2606.27277) | Junwei Luo | arXiv | Text |
| 2026 | [Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models](https://arxiv.org/abs/2608.04404) | Weiheng Zhao | arXiv | Text |
| 2026 | [From Surface Forecasting to Observability Forecasting: A Latent World Model for Cloud-Aware EO Monitoring](https://arxiv.org/abs/2607.13651) | Mohanad Albughdadi | arXiv | Further reading |
| 2026 | [Learning Transient Convective Heat Transfer with Geometry Aware World Models](https://arxiv.org/abs/2601.22086) | Onur T. Doganay | arXiv | Further reading |
| 2026 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv | Further reading |
| 2026 | [Motubrain: An Advanced World Action Model for Robot Control](https://arxiv.org/abs/2604.27792) | Motubrain Team | arXiv | Further reading |
| 2026 | [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | Yuhang Zheng | arXiv | Further reading |
| 2026 | [Phys-JEPA: Physics-Informed Latent World Models for Multivariate Time-Series Forecasting](https://arxiv.org/abs/2606.16076) | Weizhi Nie | arXiv | Further reading |
| 2026 | [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/abs/2607.06559) | Haoyu Zhao | arXiv | Further reading |
| 2026 | [Safe Urban Traffic Control via Uncertainty-Aware Conformal Prediction and World-Model Reinforcement Learning](https://arxiv.org/abs/2602.04821) | Joydeep Chandra | arXiv | Text |
| 2026 | [TacForeSight: Force-Guided Tactile World Model for Contact-Rich Manipulation](https://arxiv.org/abs/2606.11184) | Yujie Zang | arXiv | Further reading |
| 2026 | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | Zhuo Li | arXiv | Further reading |
| 2026 | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | Seonghyeon Ye | arXiv | Text |
| 2026 | [World Guidance: World Modeling in Condition Space for Action Generation](https://arxiv.org/abs/2602.22010) | Yue Su | ICML2026 | Further reading |
| 2025 | [4D-VQ-GAN: A World Model for Synthesizing Medical Scans at Any Time Point for Personalized Disease Progression Modeling of Idiopathic Pulmonary Fibrosis](https://openreview.net/forum?id=tU3IpPQCEc) | An Zhao | Medical Imaging with Deep Learning | Further reading |
| 2025 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv | Roadmap |
| 2025 | [DreamGen: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705) | Joel Jang | CoRL 2025 | Further reading |
| 2025 | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | Tianze Xia | arXiv | Further reading |
| 2025 | [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/abs/2501.01895) | Siyuan Huang | NeurIPS 2025 | Further reading |
| 2025 | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | Kaiwen Zhang | arXiv | Further reading |
| 2025 | [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | Haonan Chen | arXiv | Further reading |
| 2025 | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | Sibo Li | arXiv | Further reading |
| 2025 | [MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction](https://arxiv.org/abs/2502.11663) | Jingcheng Ni | arXiv | Text |
| 2025 | [MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) | Haiguang Wang | arXiv | Further reading |
| 2025 | [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | Hongzhe Bi | arXiv | Roadmap |
| 2025 | [MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://arxiv.org/abs/2311.11762) | Daniel Bogdoll | IEEE Intelligent Vehicles Symposium | Further reading |
| 2025 | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | Xiang Li | arXiv | Further reading |
| 2025 | [UniFuture: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) | Dingkang Liang | arXiv | Further reading |
| 2025 | [Vidarc: Embodied Video Diffusion Model for Closed-loop Control](https://arxiv.org/abs/2512.17661) | Yao Feng | arXiv | Further reading |
| 2025 | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | Yichao Shen | arXiv | Roadmap |
| 2025 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | arXiv | Further reading |
| 2024 | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | Songen Gu | arXiv | Further reading |
| 2024 | [Learning to Act from Actionless Videos through Dense Correspondences](https://arxiv.org/abs/2310.08576) | Po-Chen Ko | ICLR 2024 | Further reading |
| 2024 | [Learning to Play Atari in a World of Tokens](https://arxiv.org/abs/2406.01361) | Pranav Agarwal | arXiv | Further reading |
| 2024 | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | arXiv | Further reading |
| 2024 | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | Hongtao Wu | ICLR | Further reading |
| 2024 | [Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | Yucheng Hu | arXiv | Further reading |
| 2023 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv | Text |
| 2023 | [Neural General Circulation Models for Weather and Climate](https://arxiv.org/abs/2311.07222) | Dmitrii Kochkov | arXiv | Further reading |
| 2023 | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | Wenzhao Zheng | arXiv | Text |
| 2022 | [GraphCast: Learning skillful medium-range global weather forecasting](https://arxiv.org/abs/2212.12794) | Remi Lam | arXiv | Text |
| 2021 | [Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs](https://jmlr.org/papers/v24/21-1524.html) | Nikola Kovachki | jmlr.org | Further reading |
| 2020 | [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) | Zongyi Li | arXiv | Further reading |
| 2020 | [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | arXiv | Further reading |
| 2018 | [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | arXiv | Further reading |
| 2015 | [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580) | Steven L. Brunton | arXiv | Further reading |

#### Simulation

模拟 · Roll the world forward under proposed actions or policies.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [A 3D Isovist World Model – Revealing a City's Unseen Geometry and Its Emergent Cross-City Signature](https://arxiv.org/abs/2606.03609) | Xuhui Lin | arXiv | Text |
| 2026 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv | Further reading |
| 2026 | [Beyond Static Forecasting: Unleashing the Power of World Models for Mobile Traffic Extrapolation](https://arxiv.org/abs/2604.08199) | Xiaoqian Qi | arXiv | Text |
| 2026 | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | arXiv | Further reading |
| 2026 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | NVIDIA | arXiv | Roadmap |
| 2026 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | ICLR 2026 | Further reading |
| 2026 | [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | Yanjiang Guo | ICLR 2026 | Further reading |
| 2026 | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Kelvin Li | arXiv | Further reading |
| 2026 | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | Shenyuan Gao | arXiv | Further reading |
| 2026 | [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/abs/2608.13489) | DreamX Team | arXiv | Further reading |
| 2026 | **Dual Mind WM** · [Dual mind world model inspired network digital twin for access scheduling](https://arxiv.org/abs/2602.04566) | Hrishikesh Dutta | 2026 IEEE International Conference on Pervasive Computing and Communications Workshops and other Affiliated Events (PerCom Workshops) | Text |
| 2026 | [EHRWorld: A Patient-Centric Medical World Model for Long-Horizon Clinical Trajectories](https://arxiv.org/abs/2602.03569) | Linjie Mu | arXiv | Further reading |
| 2026 | [FluidWorld: Reaction-Diffusion Dynamics as a Predictive Substrate for World Models](https://arxiv.org/abs/2603.21315) | Fabien Polly | arXiv | Further reading |
| 2026 | [Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8e773e9e463e97b930c47621b6777159-Abstract-Conference.html) | Yue Liao | ICLR2026 | Further reading |
| 2026 | [GigaWorld-Policy: An Efficient Action-Centered World–Action Model](https://arxiv.org/abs/2603.17240) | Angen Ye | arXiv | Further reading |
| 2026 | [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) | Fan Lu | arXiv | Further reading |
| 2026 | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | Weikai Xu | arXiv | Text |
| 2026 | [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546) | Yixuan Wang | arXiv | Further reading |
| 2026 | [LaWAM: Latent World Action Models for Efficient Dynamics-Aware Robot Policies](https://arxiv.org/abs/2606.15768) | Jialei Chen | arXiv | Text |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv | Further reading |
| 2026 | [Learning Ad Hoc Network Dynamics via Graph-Structured World Models](https://arxiv.org/abs/2604.14811) | Can Karacelebi | arXiv | Further reading |
| 2026 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | arXiv | Further reading |
| 2026 | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | arXiv | Text |
| 2026 | [MAD: Motion Appearance Decoupling for efficient Driving World Models](https://arxiv.org/abs/2601.09452) | Ahmad Rahimi | arXiv | Further reading |
| 2026 | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | Zirui Zheng | CoRL 2026 | Further reading |
| 2026 | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv | Text |
| 2026 | [MRI Contrast Enhancement Kinetics World Model](https://arxiv.org/abs/2602.19285) | Jindi Kong | arXiv | Further reading |
| 2026 | [Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614) | Xindi Yang | arXiv | Text |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv | Further reading |
| 2026 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv | Further reading |
| 2026 | [PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation](https://arxiv.org/abs/2601.03782) | Wenlong Huang | CVPR 2026 | Further reading |
| 2026 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv | Further reading |
| 2026 | [Reinforcement Learning with World Models for Optimizing Alzheimer’s Disease Treatment Timing and Dosing](https://openreview.net/forum?id=aXxYEmGBtF) | David Scott Lewis | ICLR 2026 the 2nd Workshop on World Models: Understanding, Modelling and Scaling | Further reading |
| 2026 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | IROS 2026 | Further reading |
| 2026 | [Social World Model for Lifelong Social Intelligence](https://arxiv.org/abs/2606.21315) | Yu Luo | arXiv | Text |
| 2026 | [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/abs/2607.26754) | Zijun Lin | arXiv | Text |
| 2026 | [UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://arxiv.org/abs/2601.04453) | Zhexiao Xiong | arXiv | Further reading |
| 2026 | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | arXiv | Further reading |
| 2026 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | arXiv | Further reading |
| 2026 | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | Pengfei Zhou | arXiv | Further reading |
| 2026 | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | Zhe Li | arXiv | Further reading |
| 2025 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv | Further reading |
| 2025 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | Proceedings of the 42nd International Conference on Machine Learning | Text |
| 2025 | [EchoWorld: Learning Motion-Aware World Models for Echocardiography Probe Guidance](https://arxiv.org/abs/2504.13065) | Yang Yue | arXiv | Further reading |
| 2025 | [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | Lloyd Russell | arXiv | Further reading |
| 2025 | [Generative World Models to compute protein folding pathways](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1) | Alan Ianeselli | bioRxiv | Further reading |
| 2025 | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | Zhenya Yang | arXiv | Further reading |
| 2025 | [GWM: Towards Scalable Gaussian World Models for Robotic Manipulation](https://arxiv.org/abs/2508.17600) | Guanxing Lu | ICCV 2025 | Further reading |
| 2025 | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | Fangqi Zhu | ICCV 2025 | Further reading |
| 2025 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | Nature | Text |
| 2025 | [Matrix-game 2.0: An open-source, real-time, and streaming interactive world model](https://arxiv.org/abs/2508.13009) | Xianglong He | arXiv | Text |
| 2025 | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | arXiv | Text |
| 2025 | [MobiWorld: World Models for Mobile Wireless Network](https://arxiv.org/abs/2507.09462) | Haoye Chai | arXiv | Further reading |
| 2025 | [PhysFire-WM: A Physics-Informed World Model for Emulating Fire Spread Dynamics](https://arxiv.org/abs/2512.17152) | Nan Zhou | arXiv | Text |
| 2025 | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | arXiv | Text |
| 2025 | [Revisiting Multi-Agent World Modeling from a Diffusion-Inspired Perspective](https://arxiv.org/abs/2505.20922) | Yang Zhang | arXiv | Further reading |
| 2025 | [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | Yu Shang | NeurIPS 2025 | Further reading |
| 2025 | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | arXiv | Text |
| 2025 | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | arXiv | Text |
| 2025 | [SocioVerse: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users](https://arxiv.org/abs/2504.10157) | Xinnong Zhang | arXiv | Text |
| 2025 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv | Further reading |
| 2025 | [Transformer World Model for Sample Efficient Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2506.18537) | Azad Deihim | arXiv | Further reading |
| 2025 | [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) | Chuning Zhu | RSS 2025 | Further reading |
| 2025 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv | Text |
| 2025 | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | arXiv | Text |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv | Further reading |
| 2024 | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | arXiv | Further reading |
| 2024 | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | Eloi Alonso | arXiv | Text |
| 2024 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | Dani Valevski | arXiv | Text |
| 2024 | [DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://arxiv.org/abs/2408.00415) | Xuemeng Yang | arXiv | Text |
| 2024 | [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | Guosheng Zhao | arXiv | Further reading |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | arXiv | Further reading |
| 2024 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | arXiv | Text |
| 2024 | [InfinityDrive: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) | Xi Guo | arXiv | Further reading |
| 2024 | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | arXiv | Further reading |
| 2024 | [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) | Lening Wang | arXiv | Further reading |
| 2024 | [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) | Zhuoran Yang | arXiv | Further reading |
| 2024 | [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | Siyuan Zhou | ICML 2024 | Further reading |
| 2024 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | International Conference on Learning Representations | Text |
| 2024 | [Video Language Planning](https://arxiv.org/abs/2310.10625) | Yilun Du | ICLR 2024 | Further reading |
| 2024 | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | Shenyuan Gao | arXiv | Further reading |
| 2024 | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | arXiv | Text |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |
| 2023 | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | Philipp Wu | Proceedings of The 6th Conference on Robot Learning | Text |
| 2023 | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | Xiaofeng Wang | arXiv | Roadmap |
| 2023 | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | Yuqi Wang | arXiv | Text |
| 2023 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv | Text |
| 2023 | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | Sherry Yang | arXiv | Roadmap |
| 2023 | [STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning](https://arxiv.org/abs/2310.09615) | Weipu Zhang | arXiv | Further reading |
| 2023 | [TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://arxiv.org/abs/2303.04116) | Zhejun Zhang | arXiv | Text |
| 2022 | [Scalable Multi-Agent Model-Based Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) | Vladimir Egorov | AAMAS | Text |
| 2022 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | arXiv | Text |
| 2021 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | arXiv | Further reading |
| 2021 | [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | proceedings.neurips.cc | Further reading |
| 2021 | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | Danijar Hafner | ICLR | Text |
| 2020 | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | Seung Wook Kim | arXiv | Text |
| 2020 | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | Lukasz Kaiser | ICLR | Further reading |
| 2020 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) | Christopher Grimm | arXiv | Further reading |
| 2019 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | arXiv | Text |
| 2019 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | Proceedings of the 36th International Conference on Machine Learning | Text |
| 2019 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | arXiv | Text |
| 2019 | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | Michael Janner | arXiv | Text |
| 2018 | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | Kurtland Chua | arXiv | Roadmap |
| 2018 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | arXiv | Further reading |
| 2018 | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | arXiv | Text |
| 2017 | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | Junhyuk Oh | proceedings.neurips.cc | Further reading |
| 2016 | [Sparse Identification of Nonlinear Dynamics with Control (SINDYc)](https://arxiv.org/abs/1605.06682) | Steven L. Brunton | arXiv | Further reading |
| 2011 | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | Marc Peter Deisenroth | icml.cc | Further reading |
| 2007 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | homes.cs.washington.edu | Further reading |
| 2001 | [Predictive Representations of State](https://papers.neurips.cc/paper/1983-predictive-representations-of-state.pdf) | Michael L. Littman | papers.neurips.cc | Further reading |
| 1990 | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) | Richard S. Sutton | doi.org | Further reading |

#### Counterfactual

反事实 · Change an intervention in a specific observed situation and examine the alternative outcome.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | Tianyi Yan | arXiv | Further reading |
| 2026 | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://arxiv.org/abs/2603.21104) | Bowen Jing | arXiv | Text |
| 2026 | [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) | Jiaru Zhang | arXiv | Text |
| 2026 | [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | Dayou Li | arXiv | Further reading |
| 2026 | [PD-scWorld: Pathway-Guided Disentanglement for Single-Cell Perturbation World Models](https://openreview.net/forum?id=QByQGddVPV) | Azmine Toushik Wasi | ICLR 2026 Workshop on Generative AI in Genomics (Gen2): Barriers and Frontiers | Further reading |
| 2026 | [VegSim: A Geospatial World Model for Scenario-Conditioned Vegetation Simulation](https://arxiv.org/abs/2606.21961) | Irene Iele | arXiv | Text |
| 2026 | [WorldSample: Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431) | Yuquan Xue | arXiv | Further reading |
| 2025 | **CWMDT** · [Counterfactual World Models via Digital Twin-conditioned Video Diffusion](https://arxiv.org/abs/2511.17481) | Yiqing Shen | arXiv | Text |
| 2025 | [Dream to Manipulate: Compositional World Models Empowering Robot Imitation Learning with Imagination](https://arxiv.org/abs/2412.14957) | Leonardo Barcellona | ICLR 2025 | Further reading |
| 2025 | [Medical World Model: Generative Simulation of Tumor Evolution for Treatment Planning](https://arxiv.org/abs/2506.02327) | Yijun Yang | arXiv | Further reading |
| 2025 | [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/abs/2506.16565) | Yuxin Chen | arXiv | Further reading |
| 2020 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv | Further reading |

#### Other Envision papers

综述将以下工作归入本功能，未进一步指定子类。

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | arXiv | Further reading |
| 2025 | [Vidar: Embodied Video Diffusion Model for Generalist Manipulation](https://arxiv.org/abs/2507.12898) | Yao Feng | arXiv | Further reading |
| 2023 | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | Yilun Du | NeurIPS 2023 | Further reading |

[↑ 返回目录 · Contents](#contents)

### Evoke

**形成和修订任务知识** · What can the agent infer, revise or retrieve about the task? · 67 works

#### Reasoning

推理 · Derive plans, rules or explanations from information about the world.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | Zhuoyang Liu | arXiv | Text |
| 2026 | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | arXiv | Further reading |
| 2026 | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | Wolfgang Lehrach | International Conference on Learning Representations | Further reading |
| 2026 | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | Yinzhou Tang | arXiv | Further reading |
| 2026 | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | Jian Zhu | arXiv | Text |
| 2026 | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | Jinbang Huang | ICML 2026 | Further reading |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv | Further reading |
| 2026 | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | Doojin Baek | arXiv | Text |
| 2026 | [MetaMind: General and Cognitive World Models in Multi-Agent Systems by Meta-Theory of Mind](https://arxiv.org/abs/2603.00808) | Lingyi Wang | arXiv | Text |
| 2026 | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | Jiahui Fu | arXiv | Further reading |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv | Further reading |
| 2026 | [PhiZero: A World Model Built Around Physical Language](https://arxiv.org/abs/2607.28624) | Shuyao Shang | arXiv | Further reading |
| 2026 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv | Further reading |
| 2026 | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | Shuzhe Zhang | arXiv | Further reading |
| 2026 | [Toward World Models for Epidemiology](https://arxiv.org/abs/2604.09519) | Zeeshan Memon | arXiv | Further reading |
| 2026 | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | Yi Yang | arXiv | Further reading |
| 2026 | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | Stefan Englmeier | arXiv | Further reading |
| 2025 | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | Qingqing Zhao | CVPR 2025 | Further reading |
| 2025 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv | Further reading |
| 2025 | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | Shuang Zeng | arXiv | Further reading |
| 2025 | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | Gemini Robotics Team | arXiv | Further reading |
| 2025 | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | Shuhan Tan | arXiv | Further reading |
| 2025 | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | arXiv | Text |
| 2025 | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | arXiv | Text |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv | Further reading |
| 2024 | [Co-Learning Empirical Games & World Models](https://rlj.cs.umass.edu/2024/papers/Paper2.html) | Max Olan Smith | Reinforcement Learning Journal | Further reading |
| 2024 | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | Wenzhao Zheng | arXiv | Further reading |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | arXiv | Further reading |
| 2024 | [Grounded Answers for Multi-agent Decision-making Problem through Generative World Model](https://arxiv.org/abs/2410.02664) | Zeyang Liu | arXiv | Further reading |
| 2024 | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | arXiv | Further reading |
| 2024 | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | Julong Wei | arXiv | Further reading |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |
| 2023 | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | Shibo Hao | arXiv | Text |
| 2023 | [Understanding the World to Solve Social Dilemmas Using Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2305.11358) | Manuel Rios | arXiv | Further reading |
| 2022 | [Mind's Eye: Grounded Language Model Reasoning through Simulation](https://arxiv.org/abs/2210.05359) | Ruibo Liu | arXiv | Further reading |
| 2021 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | arXiv | Further reading |
| 2018 | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | arXiv | Further reading |
| 2007 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | homes.cs.washington.edu | Further reading |

#### Reflecting

反思 · Revise an existing account when new feedback exposes a mismatch.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | Baochang Ren | arXiv | Text |
| 2026 | [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/abs/2607.15901) | Zherui Yang | arXiv | Further reading |
| 2026 | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | Wenjiang Xu | IEEE Robotics and Automation Letters | Further reading |
| 2026 | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | Tuo An | arXiv | Further reading |
| 2026 | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | Zhaopeng Gu | arXiv | Text |
| 2026 | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | Weikai Xu | arXiv | Text |
| 2026 | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | Guoqing Wang | arXiv | Further reading |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv | Further reading |
| 2026 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | Yifei Dong | arXiv | Text |
| 2026 | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | Yanjiang Guo | ICML 2026 | Further reading |
| 2026 | [World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning](https://arxiv.org/abs/2606.03603) | Yucheng Zhou | arXiv | Further reading |
| 2026 | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | Xiaokang Liu | arXiv | Further reading |
| 2026 | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | Zhennan Jiang | arXiv | Further reading |
| 2025 | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | Hang Wang | arXiv | Further reading |
| 2025 | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | Yunhai Feng | CoRL 2025 | Further reading |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv | Further reading |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | arXiv | Further reading |
| 2024 | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | arXiv | Further reading |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |

#### Enriching

知识补充 · Retrieve experience or external knowledge relevant to the current task.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | Yuhua Jiang | arXiv | Further reading |
| 2026 | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | Kai Wang | arXiv | Further reading |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv | Further reading |
| 2026 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | Sizhe Yang | arXiv | Roadmap |
| 2026 | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | Haisheng Su | arXiv | Text |
| 2026 | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | Physical Intelligence | arXiv | Further reading |
| 2025 | [Citygpt: Empowering urban spatial cognition of large language models](https://arxiv.org/abs/2406.13948) | Jie Feng | Proceedings of the 31st ACM SIGKDD conference on knowledge discovery and data mining v. 2 | Text |
| 2025 | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | Chang Yang | Findings of the Association for Computational Linguistics: EMNLP 2025 | Text |
| 2025 | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | Tianchen Deng | arXiv | Further reading |
| 2025 | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | Xin Zhou | arXiv | Text |
| 2025 | [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | Ludovico Mitchener | arXiv | Text |
| 2025 | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | arXiv | Text |
| 2024 | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | Guosheng Zhao | arXiv | Further reading |
| 2024 | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | Yuqi Wang | arXiv | Further reading |
| 2024 | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | Yingyan Li | arXiv | Further reading |

[↑ 返回目录 · Contents](#contents)

### Evaluate

**评估行动与改进行为** · How does model feedback change a decision? · 111 works

#### Inner-Loop Assessment and Optimization

内环评估与优化 · Compare candidate actions for the decision at hand.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | Ying Wang | arXiv | Text |
| 2026 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv | Further reading |
| 2026 | [Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model](https://arxiv.org/abs/2605.14723) | Minghao Wu | arXiv | Further reading |
| 2026 | [ARYA: A Physics-Constrained Composable & Deterministic World Model Architecture](https://arxiv.org/abs/2603.21340) | Seth Dobrin | arXiv | Further reading |
| 2026 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | ICLR 2026 | Further reading |
| 2026 | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv | Text |
| 2026 | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Kelvin Li | arXiv | Further reading |
| 2026 | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | Shenyuan Gao | arXiv | Further reading |
| 2026 | **Dual Mind WM** · [Dual mind world model inspired network digital twin for access scheduling](https://arxiv.org/abs/2602.04566) | Hrishikesh Dutta | 2026 IEEE International Conference on Pervasive Computing and Communications Workshops and other Affiliated Events (PerCom Workshops) | Text |
| 2026 | [Graph Spatiotemporal World-Model-Driven Rolling MPC for Low-Carbon Economic Dispatch of Industrial-Park Integrated Electricity–Heat–Hydrogen Energy Systems](https://www.mdpi.com/2079-9292/15/11/2231) | Junling Liu | Electronics | Further reading |
| 2026 | **HVAC CAL** · [Improving Building Energy Efficiency with an Indoor Environmental World Model and Counterfactual Adaptive Learning](https://arxiv.org/abs/2611.33764) | Xu Yang | arXiv | Text |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv | Further reading |
| 2026 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | arXiv | Further reading |
| 2026 | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | arXiv | Text |
| 2026 | [MKD2World: A Typed Spatial MarkDown World Model For Web Agents](https://arxiv.org/abs/2611.06544) | Zhihao Nan | arXiv | Text |
| 2026 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv | Further reading |
| 2026 | [Mobile Network Control with a World Model](https://arxiv.org/abs/2607.17747) | Maxime Bouton | arXiv | Text |
| 2026 | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv | Text |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv | Further reading |
| 2026 | [Reinforcement Learning with World Models for Optimizing Alzheimer’s Disease Treatment Timing and Dosing](https://openreview.net/forum?id=aXxYEmGBtF) | David Scott Lewis | ICLR 2026 the 2nd Workshop on World Models: Understanding, Modelling and Scaling | Further reading |
| 2026 | [ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2602.10884) | Jinqing Zhang | arXiv | Further reading |
| 2026 | [SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) | Shaoyuan Xie | arXiv | Text |
| 2026 | [SafePred: A Predictive Guardrail for Computer-Using Agents via World Models](https://arxiv.org/abs/2602.01725) | Yurun Chen | arXiv | Text |
| 2026 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | IROS 2026 | Further reading |
| 2026 | [Seeing Farther and Smarter: Value-Guided Multi-Path Reflection for VLM Policy Optimization](https://arxiv.org/abs/2602.19372) | Yanting Yang | ICRA 2026 | Further reading |
| 2026 | [ThermoForce: A Physics-Structured Interventional World Model for Building HVAC Control](https://arxiv.org/abs/2607.03942) | Yifan Wang | arXiv | Text |
| 2026 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) | Fengyi Wu | arXiv | Text |
| 2026 | [Valdi: Value Diffusion World Models](https://arxiv.org/abs/2607.00917) | Christopher Lindenberg | arXiv | Further reading |
| 2026 | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | arXiv | Further reading |
| 2026 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | arXiv | Further reading |
| 2026 | [τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | Xiaowei Cai | arXiv | Further reading |
| 2026 | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | Pengfei Zhou | arXiv | Further reading |
| 2025 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | Proceedings of the 42nd International Conference on Machine Learning | Text |
| 2025 | [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://arxiv.org/abs/2504.01941) | Yingyan Li | arXiv | Further reading |
| 2025 | [Hume: Introducing System-2 Thinking in Visual-Language-Action Model](https://arxiv.org/abs/2505.21432) | Haoming Song | arXiv | Further reading |
| 2025 | [ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) | Jingyu Li | arXiv | Text |
| 2025 | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | Chuanruo Ning | arXiv | Further reading |
| 2025 | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | arXiv | Text |
| 2025 | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | arXiv | Text |
| 2025 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv | Text |
| 2025 | [Value-guided action planning with JEPA world models](https://arxiv.org/abs/2601.00844) | Matthieu Destrade | arXiv | Further reading |
| 2025 | [ViMo: A Generative Visual GUI World Model for App Agents](https://arxiv.org/abs/2504.13936) | Dezhao Luo | arXiv | Text |
| 2025 | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | arXiv | Text |
| 2025 | [World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://arxiv.org/abs/2507.00603) | Yupeng Zheng | arXiv | Further reading |
| 2024 | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | Yu Yang | arXiv | Further reading |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | arXiv | Further reading |
| 2024 | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | arXiv | Further reading |
| 2024 | [Learning Discrete World Models for Heuristic Search](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) | Forest Agostinelli | Reinforcement Learning Journal | Further reading |
| 2024 | [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) | Lingyu Xiao | arXiv | Further reading |
| 2024 | [PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making](https://arxiv.org/abs/2411.15998) | Jonathan Light | arXiv | Text |
| 2024 | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | Arun Balajee Vasudevan | arXiv | Further reading |
| 2024 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | International Conference on Learning Representations | Text |
| 2024 | [UniZero: Generalized and Efficient Planning with Scalable Latent World Models](https://arxiv.org/abs/2406.10667) | Yuan Pu | arXiv | Further reading |
| 2024 | [Video Language Planning](https://arxiv.org/abs/2310.10625) | Yilun Du | ICLR 2024 | Further reading |
| 2024 | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | arXiv | Text |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |
| 2023 | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | Yuqi Wang | arXiv | Text |
| 2022 | **TD-MPC** · [Temporal Difference Learning for Model Predictive Control](https://arxiv.org/abs/2203.04955) | Nicklas Hansen | arXiv | Roadmap |
| 2021 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | arXiv | Further reading |
| 2021 | [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | proceedings.neurips.cc | Further reading |
| 2020 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) | Christopher Grimm | arXiv | Further reading |
| 2019 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | Proceedings of the 36th International Conference on Machine Learning | Text |
| 2019 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | arXiv | Text |
| 2018 | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | Kurtland Chua | arXiv | Roadmap |
| 2018 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | arXiv | Further reading |
| 2017 | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | Junhyuk Oh | proceedings.neurips.cc | Further reading |

#### Outer-Loop Self-Improvement

外环自我改进 · Use feedback to update a policy or model that will be used again.

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | Ying Wang | arXiv | Text |
| 2026 | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | arXiv | Further reading |
| 2026 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | ICLR 2026 | Further reading |
| 2026 | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv | Text |
| 2026 | [HaWMPO: Hallucination-Aware World Model-based Policy Optimization for Generalist Robot Policy](https://arxiv.org/abs/2609.09941) | Zengjue Chen | arXiv | Further reading |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv | Further reading |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv | Further reading |
| 2026 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv | Further reading |
| 2026 | [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | Jiazhi Yang | arXiv | Text |
| 2026 | [Safe Urban Traffic Control via Uncertainty-Aware Conformal Prediction and World-Model Reinforcement Learning](https://arxiv.org/abs/2602.04821) | Joydeep Chandra | arXiv | Text |
| 2026 | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | Xuan Zhang | Findings of EMNLP 2026 | Further reading |
| 2026 | [Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots](https://arxiv.org/abs/2504.16680) | Chenhao Li | ICLR 2026 Workshop: World Models | Further reading |
| 2026 | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | arXiv | Further reading |
| 2026 | [WMPO: World Model-based Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2511.09515) | Fangqi Zhu | ICLR 2026 | Further reading |
| 2026 | [WorldAgen: Unified State-Action Prediction with Test-Time World Model Training](https://arxiv.org/abs/2609.08162) | Chi Wan | arXiv | Text |
| 2025 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv | Further reading |
| 2025 | [DiWA: Diffusion Policy Adaptation with World Models](https://arxiv.org/abs/2508.03645) | Akshay L Chandra | CoRL 2025 | Further reading |
| 2025 | [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077) | Mitchell Goff | arXiv | Further reading |
| 2025 | [LUMOS: Language-Conditioned Imitation Learning with World Models](https://arxiv.org/abs/2503.10370) | Iman Nematollahi | ICRA 2025 | Further reading |
| 2025 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | Nature | Text |
| 2025 | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | arXiv | Text |
| 2025 | [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://arxiv.org/abs/2505.16394) | Zhenjie Yang | arXiv | Further reading |
| 2025 | [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | Zixuan Chen | arXiv | Further reading |
| 2025 | [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/abs/2501.10100) | Chenhao Li | NeurIPS 2025 Workshop: Embodied World Models | Further reading |
| 2025 | [ScreenExplorer: Training a Vision-Language Model for Diverse Exploration in Open GUI World](https://arxiv.org/abs/2505.19095) | Runliang Niu | arXiv | Further reading |
| 2025 | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | arXiv | Text |
| 2025 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv | Further reading |
| 2025 | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | arXiv | Text |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv | Further reading |
| 2024 | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | arXiv | Further reading |
| 2024 | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | Eloi Alonso | arXiv | Text |
| 2024 | [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) | Anant Garg | arXiv | Further reading |
| 2024 | [MoDem-V2: Visuo-Motor World Models for Real-World Robot Manipulation](https://arxiv.org/abs/2309.14236) | Patrick Lancaster | ICRA 2024 | Further reading |
| 2024 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | International Conference on Learning Representations | Text |
| 2024 | [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](https://arxiv.org/abs/2402.16720) | Qifeng Li | arXiv | Text |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |
| 2023 | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | Sherry Yang | arXiv | Roadmap |
| 2022 | [Model-Based Imitation Learning for Urban Driving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) | Anthony Hu | Advances in Neural Information Processing Systems | Further reading |
| 2022 | [Scalable Multi-Agent Model-Based Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) | Vladimir Egorov | AAMAS | Text |
| 2022 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | arXiv | Text |
| 2021 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | arXiv | Further reading |
| 2021 | [Learning to drive from a world on rails](https://arxiv.org/abs/2105.00636) | Dian Chen | arXiv | Further reading |
| 2021 | [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | proceedings.neurips.cc | Further reading |
| 2020 | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | Seung Wook Kim | arXiv | Text |
| 2019 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | arXiv | Text |
| 2019 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | arXiv | Text |
| 2019 | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | Michael Janner | arXiv | Text |
| 2018 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Iterative Value-Aware Model Learning](https://proceedings.neurips.cc/paper_files/paper/2018/file/7a2347d96752880e3d58d72e9813cc14-Paper.pdf) | Amir-massoud Farahmand | proceedings.neurips.cc | Further reading |
| 2018 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | arXiv | Further reading |
| 2018 | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | arXiv | Text |
| 2011 | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | Marc Peter Deisenroth | icml.cc | Further reading |
| 1990 | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) | Richard S. Sutton | doi.org | Further reading |

#### Other Evaluate papers

综述将以下工作归入本功能，未进一步指定子类。

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [A World Model framework with digital twin for scheduling demand-side resources under systemic complexity](https://doi.org/10.1016/j.egyai.2025.100660) | Xing He | Energy and AI | Further reading |
| 2026 | [Optimal microgrid operation considering accurate battery degradation–-World model-based reinforcement learning approach](https://doi.org/10.1016/j.est.2025.119151) | Jaemin Park | Journal of Energy Storage | Further reading |
| 2026 | [Reduced-Order Models: The Mother of World Models](https://arxiv.org/abs/2607.03198) | Rajat Ghosh | arXiv | Further reading |
| 2024 | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | arXiv | Further reading |
| 2021 | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | Danijar Hafner | ICLR | Text |

[↑ 返回目录 · Contents](#contents)

### Background and evaluation

这里收录提供理论基础、领域综述或诊断评测的工作。

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **Singh & Lobo** · [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) | Binay Kumar Singh | arXiv | Text |
| 2026 | **Djaffal et al.** · [Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning](https://arxiv.org/abs/2611.14419) | Souhaila Djaffal | arXiv | Text |
| 2026 | **Shi et al.** · [From Forecasting to Feedback: Evaluating Learned Dynamics for Tokamak Control](https://arxiv.org/abs/2611.03690) | Guoyang Shi | arXiv | Text |
| 2026 | [GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments](https://arxiv.org/abs/2609.00048) | Lin Fu | arXiv | Text |
| 2026 | [Imperfect World Models are Exploitable](https://arxiv.org/abs/2605.15960) | Logan Mondal Bhamidipaty | arXiv | Text |
| 2026 | [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) | Jiaming Wang | arXiv | Text |
| 2026 | **Yin et al.** · [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/abs/2611.41001) | Kaixuan Yin | arXiv | Text |
| 2026 | [Not All Errors Matter: Decision-Relevant Prediction Error Predicts Planning Quality](https://arxiv.org/abs/2609.32322) | Linhao Wang | arXiv | Text |
| 2026 | [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/abs/2608.13552) | Kaixin Ding | arXiv | Text |
| 2026 | [ScratchWorld: Evaluating If World Models Compute Executable Consequences](https://arxiv.org/abs/2606.31689) | Yufeng Lin | arXiv | Text |
| 2026 | [Towards World Models in Biomedical Research](https://arxiv.org/abs/2606.05925) | Guangyu Wang | arXiv | Further reading |
| 2026 | **Andreani** · [What do elite plans tell us? Matched controls for visual world-model planning](https://arxiv.org/abs/2612.00814) | Alexandre Cassimiro Andreani | arXiv | Text |
| 2026 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) | Bohan Hou | arXiv | Text |
| 2026 | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) | Yixiang Chen | arXiv | Text |
| 2025 | [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) | Xinqing Li | arXiv | Text |
| 2025 | [Do generative video models understand physical principles?](https://arxiv.org/abs/2501.09038) | Saman Motamed | arXiv | Text |
| 2025 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) | Jingtao Ding | ACM Computing Surveys | Text |
| 2024 | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) | Shiva Sreeram | arXiv | Further reading |
| 2016 | [The Predictron: End-To-End Learning and Planning](https://proceedings.mlr.press/v70/silver17a/silver17a.pdf) | David Silver | proceedings.mlr.press | Further reading |
| 2016 | [Value-Aware Loss Function for Model-based Reinforcement Learning](https://proceedings.mlr.press/v54/farahmand17a/farahmand17a.pdf) | Amir-massoud Farahmand | proceedings.mlr.press | Further reading |

## Applications

### Robotics and Embodied AI

**机器人与具身智能** · 139 works. From visual goal planning to manipulation and recovery after failed actions. [Browse this domain by 4E](domains/robotics.md).

#### Visual planning and goal-conditioned control

Survey §8.1.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2025 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | Gaoyue Zhou | Proceedings of the 42nd International Conference on Machine Learning | Text |
| 2025 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | Mido Assran | arXiv | Text |
| 2019 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | Danijar Hafner | Proceedings of the 36th International Conference on Machine Learning | Text |

#### Multi-task manipulation and action generation

Survey §8.1.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | Jian Zhu | arXiv | Text |
| 2026 | [Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | Tianyuan Yuan | arXiv | Text |
| 2026 | [Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models](https://arxiv.org/abs/2608.04404) | Weiheng Zhao | arXiv | Text |
| 2026 | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | Seonghyeon Ye | arXiv | Text |

#### Policy improvement through imagination

Survey §8.1.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | Jiazhi Yang | arXiv | Text |
| 2023 | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | Philipp Wu | Proceedings of The 6th Conference on Robot Learning | Text |

#### State maintenance and recovery in long tasks

Survey §8.1.4

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | Zhaopeng Gu | arXiv | Text |
| 2026 | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | Haisheng Su | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [ACT-JEPA: Novel Joint-Embedding Predictive Architecture for Efficient Policy Representation Learning](https://arxiv.org/abs/2501.14622) | Aleksandar Vujinovic | IEEE Access 2026 | Further reading |
| 2026 | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | Ying Wang | arXiv | Text |
| 2026 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | Idan Achituve | arXiv | Further reading |
| 2026 | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | Zhuoyang Liu | arXiv | Text |
| 2026 | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | Baochang Ren | arXiv | Text |
| 2026 | [Being-H0.7: A Latent World-Action Model from Egocentric Videos](https://arxiv.org/abs/2605.00078) | Hao Luo | arXiv | Further reading |
| 2026 | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | Yuhua Jiang | arXiv | Further reading |
| 2026 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | NVIDIA | arXiv | Roadmap |
| 2026 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | Moo Jin Kim | ICLR 2026 | Further reading |
| 2026 | [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | Yanjiang Guo | ICLR 2026 | Further reading |
| 2026 | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | Hongjia Liu | arXiv | Text |
| 2026 | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | Yueci Deng | arXiv | Further reading |
| 2026 | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | Kai Wang | arXiv | Further reading |
| 2026 | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | Shenyuan Gao | arXiv | Further reading |
| 2026 | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | Yinzhou Tang | arXiv | Further reading |
| 2026 | [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/abs/2608.13489) | DreamX Team | arXiv | Further reading |
| 2026 | **E2EWAM** · [Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models](https://arxiv.org/abs/2611.41351) | Junming Zhao | arXiv | Text |
| 2026 | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | Tuo An | arXiv | Further reading |
| 2026 | [FRAPPE: Infusing World Modeling into Generalist Policies via Multiple Future Representation Alignment](https://arxiv.org/abs/2602.17259) | Han Zhao | arXiv | Further reading |
| 2026 | [From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models](https://arxiv.org/abs/2501.00296) | Ashay Athalye | IEEE RA-L 2026 | Further reading |
| 2026 | [Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8e773e9e463e97b930c47621b6777159-Abstract-Conference.html) | Yue Liao | ICLR2026 | Further reading |
| 2026 | [GigaWorld-Policy: An Efficient Action-Centered World–Action Model](https://arxiv.org/abs/2603.17240) | Angen Ye | arXiv | Further reading |
| 2026 | [GWM-VLA: Geometry-Aware Latent World Modeling for Vision-Language-Action Learning](https://arxiv.org/abs/2608.07619) | Yanping Zhao | arXiv | Further reading |
| 2026 | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | Jinbang Huang | ICML 2026 | Further reading |
| 2026 | [HaWMPO: Hallucination-Aware World Model-based Policy Optimization for Generalist Robot Policy](https://arxiv.org/abs/2609.09941) | Zengjue Chen | arXiv | Further reading |
| 2026 | [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546) | Yixuan Wang | arXiv | Further reading |
| 2026 | [JEPA-WAM: Learning Vision-Language-Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381) | Yihan Lin | arXiv | Roadmap |
| 2026 | [LaWAM: Latent World Action Models for Efficient Dynamics-Aware Robot Policies](https://arxiv.org/abs/2606.15768) | Jialei Chen | arXiv | Text |
| 2026 | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](https://arxiv.org/abs/2602.12215) | Jiangran Lyu | RSS 2026 | Further reading |
| 2026 | [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | Dayou Li | arXiv | Further reading |
| 2026 | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | Xinyu Zhang | arXiv | Further reading |
| 2026 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | arXiv | Further reading |
| 2026 | [LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipulation](https://arxiv.org/abs/2608.03701) | Fan Yang | arXiv | Further reading |
| 2026 | **Yin et al.** · [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/abs/2611.41001) | Kaixuan Yin | arXiv | Text |
| 2026 | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | Zirui Zheng | CoRL 2026 | Further reading |
| 2026 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | Sizhe Yang | arXiv | Roadmap |
| 2026 | [Motubrain: An Advanced World Action Model for Robot Control](https://arxiv.org/abs/2604.27792) | Motubrain Team | arXiv | Further reading |
| 2026 | [No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models](https://arxiv.org/abs/2608.17542) | Jack Boylan | arXiv | Further reading |
| 2026 | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | Jiahui Fu | arXiv | Further reading |
| 2026 | [OA-WAM: Object-Addressable World Action Model for Robust Robot Manipulation](https://arxiv.org/abs/2605.06481) | Yushan Liu | arXiv | Further reading |
| 2026 | [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | Yuhang Zheng | arXiv | Further reading |
| 2026 | [Orca: The World is in Your Mind](https://arxiv.org/abs/2606.30534) | Yihao Wang | arXiv | Further reading |
| 2026 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | Xueyu Luan | arXiv | Further reading |
| 2026 | [PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation](https://arxiv.org/abs/2601.03782) | Wenlong Huang | CVPR 2026 | Further reading |
| 2026 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | Yifei Dong | arXiv | Text |
| 2026 | [Reconstruction or Semantics? What Makes a Latent Space Useful for Robotic World Models](https://arxiv.org/abs/2605.06388) | Nilaksh | arXiv | Further reading |
| 2026 | [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/abs/2607.06559) | Haoyu Zhao | arXiv | Further reading |
| 2026 | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | Shuzhe Zhang | arXiv | Further reading |
| 2026 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | Zihao He | IROS 2026 | Further reading |
| 2026 | [Seeing Farther and Smarter: Value-Guided Multi-Path Reflection for VLM Policy Optimization](https://arxiv.org/abs/2602.19372) | Yanting Yang | ICRA 2026 | Further reading |
| 2026 | [Semantic Role-Structured World Model for Physical Interaction Planning](https://arxiv.org/abs/2608.22294) | Juntao Cheng | arXiv | Further reading |
| 2026 | [Semigroup-JEPA: Latent Dynamics Consistency for Zero-Shot Physics Generalization](https://arxiv.org/abs/2609.10464) | Andy Zeyi Liu | arXiv | Roadmap |
| 2026 | [TacForeSight: Force-Guided Tactile World Model for Contact-Rich Manipulation](https://arxiv.org/abs/2606.11184) | Yujie Zang | arXiv | Further reading |
| 2026 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) | Fengyi Wu | arXiv | Text |
| 2026 | [TriVLA: A Triple-System-Based Unified Vision-Language-Action Model with Episodic World Modeling for General Robot Control](https://arxiv.org/abs/2507.01424) | Zhenyang Liu | ACM Multimedia 2026 | Further reading |
| 2026 | [Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots](https://arxiv.org/abs/2504.16680) | Chenhao Li | ICLR 2026 Workshop: World Models | Further reading |
| 2026 | [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | Lorenzo Mur-Labadia | arXiv | Further reading |
| 2026 | [VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model](https://arxiv.org/abs/2602.10098) | Jingwen Sun | arXiv | Roadmap |
| 2026 | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | Yanjiang Guo | ICML 2026 | Further reading |
| 2026 | **Andreani** · [What do elite plans tell us? Matched controls for visual world-model planning](https://arxiv.org/abs/2612.00814) | Alexandre Cassimiro Andreani | arXiv | Text |
| 2026 | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | Zhuo Li | arXiv | Further reading |
| 2026 | [WMPO: World Model-based Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2511.09515) | Fangqi Zhu | ICLR 2026 | Further reading |
| 2026 | [World Guidance: World Modeling in Condition Space for Action Generation](https://arxiv.org/abs/2602.22010) | Yue Su | ICML2026 | Further reading |
| 2026 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) | Bohan Hou | arXiv | Text |
| 2026 | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | Yi Yang | arXiv | Further reading |
| 2026 | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | Xiaokang Liu | arXiv | Further reading |
| 2026 | [WorldAgen: Unified State-Action Prediction with Test-Time World Model Training](https://arxiv.org/abs/2609.08162) | Chi Wan | arXiv | Text |
| 2026 | [WorldSample: Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431) | Yuquan Xue | arXiv | Further reading |
| 2026 | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | Zhennan Jiang | arXiv | Further reading |
| 2026 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | arXiv | Further reading |
| 2026 | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) | Yixiang Chen | arXiv | Text |
| 2026 | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | Physical Intelligence | arXiv | Further reading |
| 2026 | [τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | Xiaowei Cai | arXiv | Further reading |
| 2026 | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | Pengfei Zhou | arXiv | Further reading |
| 2026 | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | Zhe Li | arXiv | Further reading |
| 2025 | [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) | Xinqing Li | arXiv | Text |
| 2025 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv | Roadmap |
| 2025 | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | Qingqing Zhao | CVPR 2025 | Further reading |
| 2025 | [DiWA: Diffusion Policy Adaptation with World Models](https://arxiv.org/abs/2508.03645) | Akshay L Chandra | CoRL 2025 | Further reading |
| 2025 | [Dream to Manipulate: Compositional World Models Empowering Robot Imitation Learning with Imagination](https://arxiv.org/abs/2412.14957) | Leonardo Barcellona | ICLR 2025 | Further reading |
| 2025 | [DreamGen: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705) | Joel Jang | CoRL 2025 | Further reading |
| 2025 | [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/abs/2501.01895) | Siyuan Huang | NeurIPS 2025 | Further reading |
| 2025 | [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) | Ruijie Zheng | CoRL 2025 | Further reading |
| 2025 | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | Gemini Robotics Team | arXiv | Further reading |
| 2025 | [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | Haonan Chen | arXiv | Further reading |
| 2025 | [GWM: Towards Scalable Gaussian World Models for Robotic Manipulation](https://arxiv.org/abs/2508.17600) | Guanxing Lu | ICCV 2025 | Further reading |
| 2025 | [Hume: Introducing System-2 Thinking in Visual-Language-Action Model](https://arxiv.org/abs/2505.21432) | Haoming Song | arXiv | Further reading |
| 2025 | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | Fangqi Zhu | ICCV 2025 | Further reading |
| 2025 | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | Sibo Li | arXiv | Further reading |
| 2025 | [LUMOS: Language-Conditioned Imitation Learning with World Models](https://arxiv.org/abs/2503.10370) | Iman Nematollahi | ICRA 2025 | Further reading |
| 2025 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | Nature | Text |
| 2025 | [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | Hongzhe Bi | arXiv | Roadmap |
| 2025 | [Occupancy World Model for Robots](https://arxiv.org/abs/2505.05512) | Zhang Zhang | arXiv | Further reading |
| 2025 | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | Yunhai Feng | CoRL 2025 | Further reading |
| 2025 | [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/abs/2506.16565) | Yuxin Chen | arXiv | Further reading |
| 2025 | [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | Zixuan Chen | arXiv | Further reading |
| 2025 | [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | Yu Shang | NeurIPS 2025 | Further reading |
| 2025 | [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/abs/2501.10100) | Chenhao Li | NeurIPS 2025 Workshop: Embodied World Models | Further reading |
| 2025 | [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) | Chuning Zhu | RSS 2025 | Further reading |
| 2025 | [Vidar: Embodied Video Diffusion Model for Generalist Manipulation](https://arxiv.org/abs/2507.12898) | Yao Feng | arXiv | Further reading |
| 2025 | [Vidarc: Embodied Video Diffusion Model for Closed-loop Control](https://arxiv.org/abs/2512.17661) | Yao Feng | arXiv | Further reading |
| 2025 | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | Yichao Shen | arXiv | Roadmap |
| 2025 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | arXiv | Further reading |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | arXiv | Further reading |
| 2024 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | arXiv | Text |
| 2024 | [Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758) | Seonghyeon Ye | arXiv | Further reading |
| 2024 | [Learning to Act from Actionless Videos through Dense Correspondences](https://arxiv.org/abs/2310.08576) | Po-Chen Ko | ICLR 2024 | Further reading |
| 2024 | [MoDem-V2: Visuo-Motor World Models for Real-World Robot Manipulation](https://arxiv.org/abs/2309.14236) | Patrick Lancaster | ICRA 2024 | Further reading |
| 2024 | [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | Siyuan Zhou | ICML 2024 | Further reading |
| 2024 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | Nicklas Hansen | International Conference on Learning Representations | Text |
| 2024 | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | Hongtao Wu | ICLR | Further reading |
| 2024 | [Video Language Planning](https://arxiv.org/abs/2310.10625) | Yilun Du | ICLR 2024 | Further reading |
| 2024 | [Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | Yucheng Hu | arXiv | Further reading |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |
| 2023 | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | Sherry Yang | arXiv | Roadmap |
| 2023 | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | Yilun Du | NeurIPS 2023 | Further reading |
| 2023 | **MWM** · [Masked World Models for Visual Control](https://proceedings.mlr.press/v205/seo23a.html) | Younggyo Seo | Proceedings of The 6th Conference on Robot Learning | Text |
| 2023 | [Multi-View Masked World Models for Visual Robotic Manipulation](https://proceedings.mlr.press/v202/seo23a.html) | Younggyo Seo | Proceedings of the 40th International Conference on Machine Learning | Further reading |
| 2023 | [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | Russell Mendonca | RSS 2023 | Further reading |
| 2022 | **TD-MPC** · [Temporal Difference Learning for Model Predictive Control](https://arxiv.org/abs/2203.04955) | Nicklas Hansen | arXiv | Roadmap |
| 2021 | [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | proceedings.neurips.cc | Further reading |
| 2019 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | arXiv | Text |
| 2019 | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | Michael Janner | arXiv | Text |
| 2018 | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | Kurtland Chua | arXiv | Roadmap |
| 2018 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | arXiv | Further reading |
| 2011 | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | Marc Peter Deisenroth | icml.cc | Further reading |
| 2007 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | homes.cs.washington.edu | Further reading |

[↑ 返回目录 · Contents](#contents)

### Autonomous Driving and Transportation

**自动驾驶与交通** · 71 works. From predicting occupancy and motion to comparing maneuvers in a closed driving loop. [Browse this domain by 4E](domains/driving.md).

#### Traffic state and multi-agent motion

Survey §8.2.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **Singh & Lobo** · [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) | Binay Kumar Singh | arXiv | Text |
| 2025 | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | Xin Zhou | arXiv | Text |
| 2024 | [DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://arxiv.org/abs/2405.04390) | Chen Min | arXiv | Text |
| 2023 | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | Wenzhao Zheng | arXiv | Text |
| 2023 | [TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://arxiv.org/abs/2303.04116) | Zhejun Zhang | arXiv | Text |

#### Controllable generation and safety testing

Survey §8.2.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://arxiv.org/abs/2603.21104) | Bowen Jing | arXiv | Text |
| 2024 | [DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://arxiv.org/abs/2408.00415) | Xuemeng Yang | arXiv | Text |
| 2023 | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | Yuqi Wang | arXiv | Text |
| 2023 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | Anthony Hu | arXiv | Text |

#### Planning and driving policies

Survey §8.2.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) | Shaoyuan Xie | arXiv | Text |
| 2025 | [ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) | Jingyu Li | arXiv | Text |
| 2024 | [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](https://arxiv.org/abs/2402.16720) | Qifeng Li | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | Tianyi Yan | arXiv | Further reading |
| 2026 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | NVIDIA | arXiv | Roadmap |
| 2026 | [DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://arxiv.org/abs/2605.10564) | Lingjun Zhang | arXiv | Further reading |
| 2026 | [DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) | Xiaotao Hu | International Conference on Pattern Recognition | Further reading |
| 2026 | [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) | Fan Lu | arXiv | Further reading |
| 2026 | [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) | Jiaru Zhang | arXiv | Text |
| 2026 | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | Guoqing Wang | arXiv | Further reading |
| 2026 | [MAD: Motion Appearance Decoupling for efficient Driving World Models](https://arxiv.org/abs/2601.09452) | Ahmad Rahimi | arXiv | Further reading |
| 2026 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | Shuai Liu | arXiv | Further reading |
| 2026 | [ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2602.10884) | Jinqing Zhang | arXiv | Further reading |
| 2026 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) | Fengyi Wu | arXiv | Text |
| 2026 | [UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://arxiv.org/abs/2601.04453) | Zhexiao Xiong | arXiv | Further reading |
| 2026 | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | Ziyang Yao | arXiv | Further reading |
| 2026 | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | Stefan Englmeier | arXiv | Further reading |
| 2025 | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | Hang Wang | arXiv | Further reading |
| 2025 | [Constructing the Umwelt: Cognitive Planning through Belief-Intent Co-Evolution](https://arxiv.org/abs/2511.05540) | Shiyao Sang | arXiv | Further reading |
| 2025 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | NVIDIA | arXiv | Roadmap |
| 2025 | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | Tianze Xia | arXiv | Further reading |
| 2025 | [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://arxiv.org/abs/2505.19239) | Chen Shi | arXiv | Further reading |
| 2025 | [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://arxiv.org/abs/2504.01941) | Yingyan Li | arXiv | Further reading |
| 2025 | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | Kaiwen Zhang | arXiv | Further reading |
| 2025 | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | Shuang Zeng | arXiv | Further reading |
| 2025 | [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | Lloyd Russell | arXiv | Further reading |
| 2025 | [Gaussian-Based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | Tuo Feng | Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV) | Further reading |
| 2025 | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | Tianchen Deng | arXiv | Further reading |
| 2025 | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | Zhenya Yang | arXiv | Further reading |
| 2025 | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | Shuhan Tan | arXiv | Further reading |
| 2025 | [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077) | Mitchell Goff | arXiv | Further reading |
| 2025 | [MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction](https://arxiv.org/abs/2502.11663) | Jingcheng Ni | arXiv | Text |
| 2025 | [MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) | Haiguang Wang | arXiv | Further reading |
| 2025 | [MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://arxiv.org/abs/2311.11762) | Daniel Bogdoll | IEEE Intelligent Vehicles Symposium | Further reading |
| 2025 | [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://arxiv.org/abs/2505.16394) | Zhenjie Yang | arXiv | Further reading |
| 2025 | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | Xiang Li | arXiv | Further reading |
| 2025 | [UniFuture: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) | Dingkang Liang | arXiv | Further reading |
| 2025 | [World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://arxiv.org/abs/2507.00603) | Yupeng Zheng | arXiv | Further reading |
| 2024 | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | Yumeng Zhang | arXiv | Further reading |
| 2024 | [DINO-Foresight: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) | Efstathios Karypidis | arXiv | Further reading |
| 2024 | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | Wenzhao Zheng | arXiv | Further reading |
| 2024 | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | Songen Gu | arXiv | Further reading |
| 2024 | [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | Guosheng Zhao | arXiv | Further reading |
| 2024 | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | Guosheng Zhao | arXiv | Further reading |
| 2024 | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | Yu Yang | arXiv | Further reading |
| 2024 | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | Yuqi Wang | arXiv | Further reading |
| 2024 | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | Yuntao Chen | arXiv | Further reading |
| 2024 | [Enhance Sample Efficiency and Robustness of End-to-End Urban Autonomous Driving via Semantic Masked World Model](https://doi.org/10.1109/TITS.2024.3400227) | Zeyu Gao | IEEE Transactions on Intelligent Transportation Systems | Further reading |
| 2024 | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | Yingyan Li | arXiv | Further reading |
| 2024 | [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) | Anant Garg | arXiv | Further reading |
| 2024 | [InfinityDrive: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) | Xi Guo | arXiv | Further reading |
| 2024 | [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) | Lingyu Xiao | arXiv | Further reading |
| 2024 | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | Julong Wei | arXiv | Further reading |
| 2024 | [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) | Lening Wang | arXiv | Further reading |
| 2024 | [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) | Zhuoran Yang | arXiv | Further reading |
| 2024 | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | Arun Balajee Vasudevan | arXiv | Further reading |
| 2024 | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) | Shiva Sreeram | arXiv | Further reading |
| 2024 | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | Shenyuan Gao | arXiv | Further reading |
| 2023 | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | Xiaofeng Wang | arXiv | Roadmap |
| 2023 | [UniWorld: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) | Chen Min | arXiv | Roadmap |
| 2022 | [Model-Based Imitation Learning for Urban Driving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) | Anthony Hu | Advances in Neural Information Processing Systems | Further reading |
| 2021 | [Learning to drive from a world on rails](https://arxiv.org/abs/2105.00636) | Dian Chen | arXiv | Further reading |

[↑ 返回目录 · Contents](#contents)

### GUI, Web, and Software Agents

**GUI、网页与软件智能体** · 17 works. From predicting the interface after a click to using interaction history in a long task. [Browse this domain by 4E](domains/software-agents.md).

#### Interface prediction and functional state

Survey §8.3.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Code2World: A GUI World Model via Renderable Code Generation](https://arxiv.org/abs/2602.09856) | Yuhao Zheng | arXiv | Text |
| 2026 | [Computer-Using World Model](https://arxiv.org/abs/2602.17365) | Yiming Guan | arXiv | Text |
| 2026 | [MobileDreamer: Generative Sketch World Model for GUI Agent](https://arxiv.org/abs/2601.04035) | Yilin Cao | arXiv | Text |
| 2025 | [ViMo: A Generative Visual GUI World Model for App Agents](https://arxiv.org/abs/2504.13936) | Dezhao Luo | arXiv | Text |
| 2024 | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | arXiv | Text |

#### Action selection and risk control

Survey §8.3.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Computer-Using World Model](https://arxiv.org/abs/2602.17365) | Yiming Guan | arXiv | Text |
| 2026 | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | Weikai Xu | arXiv | Text |
| 2026 | [MKD2World: A Typed Spatial MarkDown World Model For Web Agents](https://arxiv.org/abs/2611.06544) | Zhihao Nan | arXiv | Text |
| 2026 | [SafePred: A Predictive Guardrail for Computer-Using Agents via World Models](https://arxiv.org/abs/2602.01725) | Yurun Chen | arXiv | Text |
| 2024 | **WMA** · [Web Agents with World Models: Learning and Leveraging Environment Dynamics in Web Navigation](https://arxiv.org/abs/2410.13232) | Hyungjoo Chae | arXiv | Text |

#### Long tasks and interaction experience

Survey §8.3.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [GUI-CC: Benchmarking Contextual Consistency of GUI World Models as Agent Environments](https://arxiv.org/abs/2609.00048) | Lin Fu | arXiv | Text |
| 2025 | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | Kai Mei | arXiv | Text |
| 2025 | [WebEvolver: Enhancing Web Agent Self-Improvement with Coevolving World Model](https://arxiv.org/abs/2504.21024) | Tianqing Fang | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Discriminative World Models for Web Agents](https://arxiv.org/abs/2609.02885) | Kelvin Li | arXiv | Further reading |
| 2026 | [ScratchWorld: Evaluating If World Models Compute Executable Consequences](https://arxiv.org/abs/2606.31689) | Yufeng Lin | arXiv | Text |
| 2026 | [WebWorld: A Large-Scale World Model for Web Agent Training](https://arxiv.org/abs/2602.14721) | Zikai Xiao | arXiv | Further reading |
| 2025 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | FAIR CodeGen team | arXiv | Further reading |
| 2025 | [ScreenExplorer: Training a Vision-Language Model for Diverse Exploration in Open GUI World](https://arxiv.org/abs/2505.19095) | Runliang Niu | arXiv | Further reading |
| 2024 | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | Yu Gu | arXiv | Further reading |

[↑ 返回目录 · Contents](#contents)

### Games and Virtual Environments

**游戏与虚拟环境** · 50 works. From learning an Atari policy in imagination to simulating a world that responds to a player. [Browse this domain by 4E](domains/games.md).

#### Model-assisted game learning and search

Survey §8.4.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2025 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | Danijar Hafner | Nature | Text |
| 2024 | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | Eloi Alonso | arXiv | Text |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | Hao Tang | Advances in Neural Information Processing Systems | Text |
| 2022 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | Vincent Micheli | arXiv | Text |
| 2019 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | Julian Schrittwieser | arXiv | Text |
| 2018 | [World Models](https://arxiv.org/abs/1803.10122) | David Ha | arXiv | Text |

#### Action control and continuous game simulation

Survey §8.4.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2025 | [Matrix-game 2.0: An open-source, real-time, and streaming interactive world model](https://arxiv.org/abs/2508.13009) | Xianglong He | arXiv | Text |
| 2024 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | Dani Valevski | arXiv | Text |
| 2024 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | Jake Bruce | arXiv | Text |
| 2020 | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | Seung Wook Kim | arXiv | Text |

#### Game rules and long-term state

Survey §8.4.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [AlayaWorld: Interactive Long-Horizon World Modeling – Full Technical Report](https://arxiv.org/abs/2607.18367) | AlayaWorld Team | arXiv | Text |
| 2026 | [Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614) | Xindi Yang | arXiv | Text |
| 2026 | [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/abs/2608.13552) | Kaixin Ding | arXiv | Text |
| 2026 | [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/abs/2607.26754) | Zijun Lin | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | Wolfgang Lehrach | International Conference on Learning Representations | Further reading |
| 2026 | [Identifiable Token Correspondence for World Models](https://arxiv.org/abs/2605.16457) | Youngin Kim | arXiv | Further reading |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | Zergham Ahmed | arXiv | Further reading |
| 2026 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | Lucas Maes | arXiv | Further reading |
| 2026 | [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) | Jiaming Wang | arXiv | Text |
| 2026 | [Not All Errors Matter: Decision-Relevant Prediction Error Predicts Planning Quality](https://arxiv.org/abs/2609.32322) | Linhao Wang | arXiv | Text |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | David Courtis | arXiv | Further reading |
| 2026 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | Zheng-Hui Huang | arXiv | Further reading |
| 2026 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | Yifei Dong | arXiv | Text |
| 2026 | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | Xuan Zhang | Findings of EMNLP 2026 | Further reading |
| 2026 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) | Fengyi Wu | arXiv | Text |
| 2026 | [Valdi: Value Diffusion World Models](https://arxiv.org/abs/2607.00917) | Christopher Lindenberg | arXiv | Further reading |
| 2025 | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | Aidan Scannell | arXiv | Further reading |
| 2025 | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | Chang Yang | Findings of the Association for Computational Linguistics: EMNLP 2025 | Text |
| 2025 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | Danijar Hafner | arXiv | Further reading |
| 2025 | [Value-guided action planning with JEPA world models](https://arxiv.org/abs/2601.00844) | Matthieu Destrade | arXiv | Further reading |
| 2025 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | Zhongwei Ren | arXiv | Further reading |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | Guillaume Levy | arXiv | Further reading |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | Nicola Dainese | arXiv | Further reading |
| 2024 | [Learning Discrete World Models for Heuristic Search](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) | Forest Agostinelli | Reinforcement Learning Journal | Further reading |
| 2024 | [Learning to Play Atari in a World of Tokens](https://arxiv.org/abs/2406.01361) | Pranav Agarwal | arXiv | Further reading |
| 2024 | [UniZero: Generalized and Efficient Planning with Scalable Latent World Models](https://arxiv.org/abs/2406.10667) | Yuan Pu | arXiv | Further reading |
| 2023 | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | Shibo Hao | arXiv | Text |
| 2023 | [STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning](https://arxiv.org/abs/2310.09615) | Weipu Zhang | arXiv | Further reading |
| 2021 | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | Fei Deng | arXiv | Text |
| 2021 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | Pedro A. Tsividis | arXiv | Further reading |
| 2021 | [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | Weirui Ye | proceedings.neurips.cc | Further reading |
| 2021 | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | Danijar Hafner | ICLR | Text |
| 2020 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv | Further reading |
| 2020 | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | Lukasz Kaiser | ICLR | Further reading |
| 2019 | **C-SWM** · [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | Thomas Kipf | arXiv | Text |
| 2019 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | Danijar Hafner | arXiv | Text |
| 2018 | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | arXiv | Further reading |
| 2017 | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | Junhyuk Oh | proceedings.neurips.cc | Further reading |
| 2016 | [The Predictron: End-To-End Learning and Planning](https://proceedings.mlr.press/v70/silver17a/silver17a.pdf) | David Silver | proceedings.mlr.press | Further reading |
| 2007 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | Hanna M. Pasula | homes.cs.washington.edu | Further reading |

[↑ 返回目录 · Contents](#contents)

### Scientific Discovery and Engineering

**科学发现与工程** · 57 works. From forecasting physical systems to comparing interventions and design candidates. [Browse this domain by 4E](domains/science.md).

#### Natural-system forecasting and conditional response

Survey §8.5.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Earth-o1: A Grid-free Observation-native Atmospheric World Model](https://arxiv.org/abs/2605.06337) | Junchao Gong | arXiv | Text |
| 2026 | [EO-WM: A Physically Informed World Model for Probabilistic Earth Observation Forecasting](https://arxiv.org/abs/2606.27277) | Junwei Luo | arXiv | Text |
| 2026 | [VegSim: A Geospatial World Model for Scenario-Conditioned Vegetation Simulation](https://arxiv.org/abs/2606.21961) | Irene Iele | arXiv | Text |
| 2025 | [PhysFire-WM: A Physics-Informed World Model for Emulating Fire Spread Dynamics](https://arxiv.org/abs/2512.17152) | Nan Zhou | arXiv | Text |

#### Engineering interventions and molecular design

Survey §8.5.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **Shi et al.** · [From Forecasting to Feedback: Evaluating Learned Dynamics for Tokamak Control](https://arxiv.org/abs/2611.03690) | Guoyang Shi | arXiv | Text |
| 2026 | [LithoDreamer: A Physics-Informed World Model for Multi-Stage Computational Lithography](https://arxiv.org/abs/2606.26713) | Yuqi Jiang | arXiv | Text |
| 2026 | [MolWorld: Molecule World Models for Actionable Molecular Optimization](https://arxiv.org/abs/2605.08954) | Yang Qiao | arXiv | Text |

#### Living systems and clinical trajectories

Survey §8.5.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction](https://arxiv.org/abs/2605.28111) | Mufan Qiu | arXiv | Text |
| 2026 | [ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation](https://arxiv.org/abs/2605.17580) | Zhikang Chen | arXiv | Text |
| 2025 | [medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support](https://arxiv.org/abs/2505.19785) | Qianyi Xu | arXiv | Text |

#### Knowledge state in the research process

Survey §8.5.4

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2025 | [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | Ludovico Mitchener | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model](https://arxiv.org/abs/2605.14723) | Minghao Wu | arXiv | Further reading |
| 2026 | [ARYA: A Physics-Constrained Composable & Deterministic World Model Architecture](https://arxiv.org/abs/2603.21340) | Seth Dobrin | arXiv | Further reading |
| 2026 | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | arXiv | Further reading |
| 2026 | [ChronoMedicalWorld: A Medical World Model for Learning Patient Trajectories from Longitudinal Care Data](https://arxiv.org/abs/2605.21963) | Jiangyuan Wang | arXiv | Further reading |
| 2026 | [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/abs/2607.15901) | Zherui Yang | arXiv | Further reading |
| 2026 | [EHRWorld: A Patient-Centric Medical World Model for Long-Horizon Clinical Trajectories](https://arxiv.org/abs/2602.03569) | Linjie Mu | arXiv | Further reading |
| 2026 | [FluidWorld: Reaction-Diffusion Dynamics as a Predictive Substrate for World Models](https://arxiv.org/abs/2603.21315) | Fabien Polly | arXiv | Further reading |
| 2026 | [From Surface Forecasting to Observability Forecasting: A Latent World Model for Cloud-Aware EO Monitoring](https://arxiv.org/abs/2607.13651) | Mohanad Albughdadi | arXiv | Further reading |
| 2026 | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | Doojin Baek | arXiv | Text |
| 2026 | [Learning Transient Convective Heat Transfer with Geometry Aware World Models](https://arxiv.org/abs/2601.22086) | Onur T. Doganay | arXiv | Further reading |
| 2026 | [Lingshu-Cell: A generative cellular world model for transcriptome modeling toward virtual cells](https://arxiv.org/abs/2603.25240) | Han Zhang | arXiv | Further reading |
| 2026 | [MRI Contrast Enhancement Kinetics World Model](https://arxiv.org/abs/2602.19285) | Jindi Kong | arXiv | Further reading |
| 2026 | [PD-scWorld: Pathway-Guided Disentanglement for Single-Cell Perturbation World Models](https://openreview.net/forum?id=QByQGddVPV) | Azmine Toushik Wasi | ICLR 2026 Workshop on Generative AI in Genomics (Gen2): Barriers and Frontiers | Further reading |
| 2026 | [PhiZero: A World Model Built Around Physical Language](https://arxiv.org/abs/2607.28624) | Shuyao Shang | arXiv | Further reading |
| 2026 | [Phys-JEPA: Physics-Informed Latent World Models for Multivariate Time-Series Forecasting](https://arxiv.org/abs/2606.16076) | Weizhi Nie | arXiv | Further reading |
| 2026 | [Reinforcement Learning with World Models for Optimizing Alzheimer’s Disease Treatment Timing and Dosing](https://openreview.net/forum?id=aXxYEmGBtF) | David Scott Lewis | ICLR 2026 the 2nd Workshop on World Models: Understanding, Modelling and Scaling | Further reading |
| 2026 | [RS-WorldModel: a Unified Model for Remote Sensing Understanding and Future Sense Forecasting](https://arxiv.org/abs/2603.14941) | Linrui Xu | arXiv | Further reading |
| 2026 | [Sonata: A Hybrid World Model for Inertial Kinematics under Clinical Data Scarcity](https://arxiv.org/abs/2604.18058) | Blaise Delaney | arXiv | Further reading |
| 2026 | [Toward World Modeling of Physiological Signals with Chaos-Theoretic Balancing and Latent Dynamics](https://arxiv.org/abs/2605.15465) | Yunfei Luo | arXiv | Further reading |
| 2026 | [Toward World Models for Epidemiology](https://arxiv.org/abs/2604.09519) | Zeeshan Memon | arXiv | Further reading |
| 2026 | [Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1) | Guohui Chuai | bioRxiv | Further reading |
| 2026 | [Towards World Models in Biomedical Research](https://arxiv.org/abs/2606.05925) | Guangyu Wang | arXiv | Further reading |
| 2026 | [World Model for Battery Degradation Prediction Under Non-Stationary Aging](https://arxiv.org/abs/2603.10527) | Kai Chin Lim | arXiv | Further reading |
| 2026 | [World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning](https://arxiv.org/abs/2606.03603) | Yucheng Zhou | arXiv | Further reading |
| 2026 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | Cristian López | arXiv | Further reading |
| 2025 | [4D-VQ-GAN: A World Model for Synthesizing Medical Scans at Any Time Point for Personalized Disease Progression Modeling of Idiopathic Pulmonary Fibrosis](https://openreview.net/forum?id=tU3IpPQCEc) | An Zhao | Medical Imaging with Deep Learning | Further reading |
| 2025 | [CLARITY: Medical World Model for Guiding Treatment Decisions by Simulating Context-Aware Disease Trajectories](https://arxiv.org/abs/2512.08029) | Tianxingjian Ding | arXiv | Further reading |
| 2025 | [Do generative video models understand physical principles?](https://arxiv.org/abs/2501.09038) | Saman Motamed | arXiv | Text |
| 2025 | [EchoWorld: Learning Motion-Aware World Models for Echocardiography Probe Guidance](https://arxiv.org/abs/2504.13065) | Yang Yue | arXiv | Further reading |
| 2025 | [Generative World Models to compute protein folding pathways](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1) | Alan Ianeselli | bioRxiv | Further reading |
| 2025 | [Medical World Model: Generative Simulation of Tumor Evolution for Treatment Planning](https://arxiv.org/abs/2506.02327) | Yijun Yang | arXiv | Further reading |
| 2025 | [ODesign: A World Model for Biomolecular Interaction Design](https://arxiv.org/abs/2510.22304) | Odin Zhang | arXiv | Further reading |
| 2025 | [Remote Sensing-Oriented World Model](https://arxiv.org/abs/2509.17808) | Yuxi Lu | arXiv | Further reading |
| 2025 | [VCWorld: A Biological World Model for Virtual Cell Simulation](https://arxiv.org/abs/2512.00306) | Zhijian Wei | arXiv | Further reading |
| 2024 | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | Parshin Shojaee | arXiv | Further reading |
| 2023 | [Neural General Circulation Models for Weather and Climate](https://arxiv.org/abs/2311.07222) | Dmitrii Kochkov | arXiv | Further reading |
| 2022 | [GraphCast: Learning skillful medium-range global weather forecasting](https://arxiv.org/abs/2212.12794) | Remi Lam | arXiv | Text |
| 2022 | [Mind's Eye: Grounded Language Model Reasoning through Simulation](https://arxiv.org/abs/2210.05359) | Ruibo Liu | arXiv | Further reading |
| 2021 | [Neural Operator: Learning Maps Between Function Spaces With Applications to PDEs](https://jmlr.org/papers/v24/21-1524.html) | Nikola Kovachki | jmlr.org | Further reading |
| 2020 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | Minne Li | arXiv | Further reading |
| 2020 | [Fourier Neural Operator for Parametric Partial Differential Equations](https://arxiv.org/abs/2010.08895) | Zongyi Li | arXiv | Further reading |
| 2020 | [Learning to Simulate Complex Physics with Graph Networks](https://arxiv.org/abs/2002.09405) | Alvaro Sanchez-Gonzalez | arXiv | Further reading |
| 2018 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | Yunzhu Li | arXiv | Further reading |
| 2018 | [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | arXiv | Further reading |
| 2016 | [Sparse Identification of Nonlinear Dynamics with Control (SINDYc)](https://arxiv.org/abs/1605.06682) | Steven L. Brunton | arXiv | Further reading |
| 2015 | [Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580) | Steven L. Brunton | arXiv | Further reading |

[↑ 返回目录 · Contents](#contents)

### Digital Twins, Smart Cities, and Built Environments

**数字孪生、智慧城市与建成环境** · 22 works. From modeling urban space to choosing controls for buildings and infrastructure. [Browse this domain by 4E](domains/digital-twins.md).

#### Understanding and predicting urban space

Survey §8.6.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [A 3D Isovist World Model – Revealing a City's Unseen Geometry and Its Emergent Cross-City Signature](https://arxiv.org/abs/2606.03609) | Xuhui Lin | arXiv | Text |
| 2025 | [Citygpt: Empowering urban spatial cognition of large language models](https://arxiv.org/abs/2406.13948) | Jie Feng | Proceedings of the 31st ACM SIGKDD conference on knowledge discovery and data mining v. 2 | Text |

#### Facility operation and equipment control

Survey §8.6.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **HVAC CAL** · [Improving Building Energy Efficiency with an Indoor Environmental World Model and Counterfactual Adaptive Learning](https://arxiv.org/abs/2611.33764) | Xu Yang | arXiv | Text |
| 2026 | [ThermoForce: A Physics-Structured Interventional World Model for Building HVAC Control](https://arxiv.org/abs/2607.03942) | Yifan Wang | arXiv | Text |
| 2025 | [Learning Actionable World Models for Industrial Process Control](https://arxiv.org/abs/2503.01411) | Peng Yan | arXiv | Text |

#### Communication and road-infrastructure resources

Survey §8.6.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Beyond Static Forecasting: Unleashing the Power of World Models for Mobile Traffic Extrapolation](https://arxiv.org/abs/2604.08199) | Xiaoqian Qi | arXiv | Text |
| 2026 | **Dual Mind WM** · [Dual mind world model inspired network digital twin for access scheduling](https://arxiv.org/abs/2602.04566) | Hrishikesh Dutta | 2026 IEEE International Conference on Pervasive Computing and Communications Workshops and other Affiliated Events (PerCom Workshops) | Text |
| 2026 | [Mobile Network Control with a World Model](https://arxiv.org/abs/2607.17747) | Maxime Bouton | arXiv | Text |
| 2026 | [Safe Urban Traffic Control via Uncertainty-Aware Conformal Prediction and World-Model Reinforcement Learning](https://arxiv.org/abs/2602.04821) | Joydeep Chandra | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [A World Model framework with digital twin for scheduling demand-side resources under systemic complexity](https://doi.org/10.1016/j.egyai.2025.100660) | Xing He | Energy and AI | Further reading |
| 2026 | [Autonomous Model Lifecycle Management for Digital Twin-Based Manufacturing Control](https://arxiv.org/abs/2609.22701) | Zhengyang | arXiv | Further reading |
| 2026 | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | Wenjiang Xu | IEEE Robotics and Automation Letters | Further reading |
| 2026 | [Graph Spatiotemporal World-Model-Driven Rolling MPC for Low-Carbon Economic Dispatch of Industrial-Park Integrated Electricity–Heat–Hydrogen Energy Systems](https://www.mdpi.com/2079-9292/15/11/2231) | Junling Liu | Electronics | Further reading |
| 2026 | [Learning Ad Hoc Network Dynamics via Graph-Structured World Models](https://arxiv.org/abs/2604.14811) | Can Karacelebi | arXiv | Further reading |
| 2026 | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | Zhengqing Gao | arXiv | Further reading |
| 2026 | [Optimal microgrid operation considering accurate battery degradation–-World model-based reinforcement learning approach](https://doi.org/10.1016/j.est.2025.119151) | Jaemin Park | Journal of Energy Storage | Further reading |
| 2026 | [Reduced-Order Models: The Mother of World Models](https://arxiv.org/abs/2607.03198) | Rajat Ghosh | arXiv | Further reading |
| 2026 | [WorldString: Actionable World Representation](https://arxiv.org/abs/2605.18743) | Kunqi Xu | arXiv | Further reading |
| 2025 | **CWMDT** · [Counterfactual World Models via Digital Twin-conditioned Video Diffusion](https://arxiv.org/abs/2511.17481) | Yiqing Shen | arXiv | Text |
| 2025 | [MobiWorld: World Models for Mobile Wireless Network](https://arxiv.org/abs/2507.09462) | Haoye Chai | arXiv | Further reading |
| 2025 | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | Wenxuan Li | arXiv | Further reading |
| 2025 | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | Chuanruo Ning | arXiv | Further reading |

[↑ 返回目录 · Contents](#contents)

### Social, Economic, and Multi-Agent Worlds

**社会、经济与多智能体世界** · 18 works. From inferring another agent’s state to simulating the response of a population. [Browse this domain by 4E](domains/multi-agent.md).

#### Cooperative control and partially observed games

Survey §8.7.1

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | **Djaffal et al.** · [Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning](https://arxiv.org/abs/2611.14419) | Souhaila Djaffal | arXiv | Text |
| 2025 | [GAWM: Global-Aware World Model for Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2501.10116) | Zifeng Shi | arXiv | Text |
| 2024 | [PIANIST: Learning Partially Observable World Models with LLMs for Multi-Agent Decision Making](https://arxiv.org/abs/2411.15998) | Jonathan Light | arXiv | Text |
| 2022 | [Scalable Multi-Agent Model-Based Reinforcement Learning](https://www.ifaamas.org/Proceedings/aamas2022/pdfs/p381.pdf) | Vladimir Egorov | AAMAS | Text |

#### Others’ states and social interaction

Survey §8.7.2

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [MetaMind: General and Cognitive World Models in Multi-Agent Systems by Meta-Theory of Mind](https://arxiv.org/abs/2603.00808) | Lingyi Wang | arXiv | Text |
| 2026 | [Social World Model for Lifelong Social Intelligence](https://arxiv.org/abs/2606.21315) | Yu Luo | arXiv | Text |
| 2025 | [Social World Models](https://arxiv.org/abs/2509.00559) | Xuhui Zhou | arXiv | Text |

#### Population response and social mechanisms

Survey §8.7.3

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2025 | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | Xiaoyuan Zhang | arXiv | Text |
| 2025 | [SocioVerse: A World Model for Social Simulation Powered by LLM Agents and A Pool of 10 Million Real-World Users](https://arxiv.org/abs/2504.10157) | Xinnong Zhang | arXiv | Text |

#### More papers in this domain

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | Haofei Yu | arXiv | Further reading |
| 2025 | [Revisiting Multi-Agent World Modeling from a Diffusion-Inspired Perspective](https://arxiv.org/abs/2505.20922) | Yang Zhang | arXiv | Further reading |
| 2025 | [Transformer World Model for Sample Efficient Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2506.18537) | Azad Deihim | arXiv | Further reading |
| 2024 | [Co-Learning Empirical Games & World Models](https://rlj.cs.umass.edu/2024/papers/Paper2.html) | Max Olan Smith | Reinforcement Learning Journal | Further reading |
| 2024 | [Decentralized Transformers with Centralized Aggregation are Sample-Efficient Multi-Agent World Models](https://arxiv.org/abs/2406.15836) | Yang Zhang | arXiv | Further reading |
| 2024 | [Grounded Answers for Multi-agent Decision-making Problem through Generative World Model](https://arxiv.org/abs/2410.02664) | Zeyang Liu | arXiv | Further reading |
| 2023 | [Understanding the World to Solve Social Dilemmas Using Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2305.11358) | Manuel Rios | arXiv | Further reading |
| 2018 | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | Neil C. Rabinowitz | arXiv | Further reading |
| 2018 | [Neural Relational Inference for Interacting Systems](https://arxiv.org/abs/1802.04687) | Thomas Kipf | arXiv | Further reading |

[↑ 返回目录 · Contents](#contents)

### Cross-domain reading

这些论文讨论通用原理、表征或评测，综述未指定单一应用领域。

| Year | Paper | First author | Venue / source | Collection |
|---|---|---|---|---|
| 2026 | [Imperfect World Models are Exploitable](https://arxiv.org/abs/2605.15960) | Logan Mondal Bhamidipaty | arXiv | Text |
| 2025 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) | Jingtao Ding | ACM Computing Surveys | Text |
| 2024 | **V-JEPA（表征学习先驱）** · [Revisiting Feature Prediction for Learning Visual Representations from Video](https://openreview.net/forum?id=QaCCuDfBk2) | Adrien Bardes | Transactions on Machine Learning Research | Text |
| 2023 | **I-JEPA（表征学习先驱）** · [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243) | Mahmoud Assran | arXiv | Text |
| 2020 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) | Christopher Grimm | arXiv | Further reading |
| 2018 | [Iterative Value-Aware Model Learning](https://proceedings.neurips.cc/paper_files/paper/2018/file/7a2347d96752880e3d58d72e9813cc14-Paper.pdf) | Amir-massoud Farahmand | proceedings.neurips.cc | Further reading |
| 2016 | [Value-Aware Loss Function for Model-based Reinforcement Learning](https://proceedings.mlr.press/v54/farahmand17a/farahmand17a.pdf) | Amir-massoud Farahmand | proceedings.mlr.press | Further reading |
| 2001 | [Predictive Representations of State](https://papers.neurips.cc/paper/1983-predictive-representations-of-state.pdf) | Michael L. Littman | papers.neurips.cc | Further reading |
| 1990 | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) | Richard S. Sutton | doi.org | Further reading |

## Data and maintenance

正文的比较表、专题讨论和 Figure 2 提供分类依据，调研底稿补充扩展阅读的标签。诊断研究和相关背景资料保留各自的阅读角色。逐条分类依据及章节号见 [分类数据](data/classifications.json)，题名、年份、来源及原文入口见 [论文数据](data/papers.json)。

To update the reading lists, edit the two JSON files and run `python tools/build_index.py`.

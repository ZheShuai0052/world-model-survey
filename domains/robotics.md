# Robotics and Embodied AI · 机器人与具身智能

[首页 · Home](../README.md) · [新手导读 · Reading guide](../START-HERE.md) · [全部文献 · All works](../CATALOG.md)

From visual goal planning to manipulation and recovery after failed actions.

172 distinct works. Browse by application task or 4E function.

## Visual planning and goal-conditioned control

Task from survey §8.1.1

| First public | Paper | 4E subcategory |
|---|---|---|
| 1990-06 | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 1996-02 | [Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) · Foundations and theory | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2007-07 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2018-05 | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2018-06 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2018-10 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2018-11 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2018-12 | [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2020-11 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2021-10 | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2022-03 | **TD-MPC** · [Temporal Difference Learning for Model Predictive Control](https://arxiv.org/abs/2203.04955) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2023-01 | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-09 | [MoDem-V2: Visuo-Motor World Models for Real-World Robot Manipulation](https://arxiv.org/abs/2309.14236) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-10 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-10 | [Video Language Planning](https://arxiv.org/abs/2310.10625) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-10 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-11 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models](https://arxiv.org/abs/2501.00296) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-06 | [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-06 | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/abs/2506.16565) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2025-06 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-09 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-10 | [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) · Survey or perspective · Function discussed | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-10 | [PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation](https://arxiv.org/abs/2601.03782) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-01 | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-02 | [Seeing Farther and Smarter: Value-Guided Multi-Path Reflection for VLM Policy Optimization](https://arxiv.org/abs/2602.19372) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-03 | [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-04 | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-04 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-04 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-05 | [Reconstruction or Semantics? What Makes a Latent Space Useful for Robotic World Models](https://arxiv.org/abs/2605.06388) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-06 | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-08 | [No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models](https://arxiv.org/abs/2608.17542) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-08 | [Semantic Role-Structured World Model for Physical Interaction Planning](https://arxiv.org/abs/2608.22294) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-09 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-11 | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-11 | [Learning World Models through Contrastive Identification of Actions](https://arxiv.org/abs/2611.32776) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-11 | **Yin et al.** · [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/abs/2611.41001) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-11 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-12 | **Andreani** · [What do elite plans tell us? Matched controls for visual world-model planning](https://arxiv.org/abs/2612.00814) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

## Multi-task manipulation and action generation

Task from survey §8.1.2

| First public | Paper | 4E subcategory |
|---|---|---|
| 2020-10 | [CausalWorld: A Robotic Manipulation Benchmark for Causal Structure and Transfer Learning](https://arxiv.org/abs/2010.04296v1) · Benchmark environment · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2021-12 | [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2023-01 | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-06 | [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) · Downstream task benchmark · Measured capability | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-07 | [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2023-10 | [Learning to Act from Actionless Videos through Dense Correspondences](https://arxiv.org/abs/2310.08576) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-10 | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-04 | [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-06 | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-09 | [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-10 | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-10 | [Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2024-10 | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [ACT-JEPA: Novel Joint-Embedding Predictive Architecture for Efficient Policy Representation Learning](https://arxiv.org/abs/2501.14622) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/abs/2501.01895) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-03 | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-04 | [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-05 | [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-05 | [Hume: Introducing System-2 Thinking in Visual-Language-Action Model](https://arxiv.org/abs/2505.21432) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-07 | [Vidar: Embodied Video Diffusion Model for Generalist Manipulation](https://arxiv.org/abs/2507.12898) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-08 | [Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8e773e9e463e97b930c47621b6777159-Abstract-Conference.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-09 | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-10 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-10 | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-10 | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [Vidarc: Embodied Video Diffusion Model for Closed-loop Control](https://arxiv.org/abs/2512.17661) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-01 | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | [FRAPPE: Infusing World Modeling into Generalist Policies via Multiple Future Representation Alignment](https://arxiv.org/abs/2602.17259) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](https://arxiv.org/abs/2602.12215) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | [LeRobot: An Open-Source Library for End-to-End Robot Learning](https://arxiv.org/abs/2602.22818) · Evaluation software · Supporting software |  |
| 2026-02 | [VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model](https://arxiv.org/abs/2602.10098) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-02 | [World Guidance: World Modeling in Condition Space for Action Generation](https://arxiv.org/abs/2602.22010) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-03 | [Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-03 | [GigaWorld-Policy: An Efficient Action-Centered World–Action Model](https://arxiv.org/abs/2603.17240) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-03 | [WorldAgen: Unified State-Action Prediction with Test-Time World Model Training](https://arxiv.org/abs/2609.08162) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-04 | [Being-H0.7: A Latent World-Action Model from Egocentric Videos](https://arxiv.org/abs/2605.00078) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-04 | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-04 | [Motubrain: An Advanced World Action Model for Robot Control](https://arxiv.org/abs/2604.27792) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-04 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-04 | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-05 | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-05 | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-05 | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-05 | [OA-WAM: Object-Addressable World Action Model for Robust Robot Manipulation](https://arxiv.org/abs/2605.06481) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-05 | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-06 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-06 | [LaWAM: Latent World Action Models for Efficient Dynamics-Aware Robot Policies](https://arxiv.org/abs/2606.15768) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [Orca: The World is in Your Mind](https://arxiv.org/abs/2606.30534) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-06 | [TacForeSight: Force-Guided Tactile World Model for Contact-Rich Manipulation](https://arxiv.org/abs/2606.11184) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-06 | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-07 | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-07 | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-07 | [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/abs/2607.06559) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-08 | [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/abs/2608.13489) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models](https://arxiv.org/abs/2608.04404) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-08 | [GWM-VLA: Geometry-Aware Latent World Modeling for Vision-Language-Action Learning](https://arxiv.org/abs/2608.07619) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-08 | [JEPA-WAM: Learning Vision-Language-Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-08 | [LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipulation](https://arxiv.org/abs/2608.03701) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-08 | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-09 | [Semigroup-JEPA: Latent Dynamics Consistency for Zero-Shot Physics Generalization](https://arxiv.org/abs/2609.10464) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-09 | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-10 | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-11 | **E2EWAM** · [Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models](https://arxiv.org/abs/2611.41351) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-11 | [M-WAM: Motion-Centric World Action Model](https://arxiv.org/abs/2611.37674) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-11 | [WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation](https://arxiv.org/abs/2611.41757) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics](https://arxiv.org/abs/2611.34130) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-12 | [Contact-WAM: Unifying Geometry and Touch in World Action Models](https://arxiv.org/abs/2612.01086) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |

## Policy improvement through imagination

Task from survey §8.1.3

| First public | Paper | 4E subcategory |
|---|---|---|
| 2011-06 | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-06 | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-05 | **Plan2Explore** · [Planning to Explore via Self-Supervised World Models](https://arxiv.org/abs/2005.05960) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2021-10 | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2022-06 | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2022-06 | **MWM** · [Masked World Models for Visual Control](https://proceedings.mlr.press/v205/seo23a.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-02 | [Multi-View Masked World Models for Visual Robotic Manipulation](https://proceedings.mlr.press/v202/seo23a.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2023-10 | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-10 | [Dream to Manipulate: Compositional World Models Empowering Robot Imitation Learning with Imagination](https://arxiv.org/abs/2412.14957) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2025-01 | [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/abs/2501.10100) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-03 | [LUMOS: Language-Conditioned Imitation Learning with World Models](https://arxiv.org/abs/2503.10370) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-04 | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-04 | [Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots](https://arxiv.org/abs/2504.16680) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-05 | [DreamGen: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-05 | [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · Benchmark and method · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [DiWA: Diffusion Policy Adaptation with World Models](https://arxiv.org/abs/2508.03645) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-06 | [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-08 | [GWM: Towards Scalable Gaussian World Models for Robotic Manipulation](https://arxiv.org/abs/2508.17600) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [WMPO: World Model-based Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2511.09515) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-02 | [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-02 | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-03 | [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-04 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-05 | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-05 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-06 | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-07 | [WorldSample: Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-09 | [HaWMPO: Hallucination-Aware World Model-based Policy Optimization for Generalist Robot Policy](https://arxiv.org/abs/2609.09941) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-11 | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-12 | [World Action Models Are Strong Semi-Supervised Imitation Learners](https://arxiv.org/abs/2612.02020) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |

## State maintenance and recovery in long tasks

Task from survey §8.1.4

| First public | Paper | 4E subcategory |
|---|---|---|
| 2025-01 | [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-02 | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2025-07 | [TriVLA: A Triple-System-Based Unified Vision-Language-Action Model with Episodic World Modeling for General Robot Control](https://arxiv.org/abs/2507.01424) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-10 | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-12 | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-02 | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-03 | [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-04 | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-06 | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-06 | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-06 | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-07 | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-08 | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-08 | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-08 | [τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-10 | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-12 | [ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models](https://arxiv.org/abs/2612.01530) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-12 | [From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making](https://arxiv.org/abs/2612.03548) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-12 | [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/abs/2612.01237) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

## Scene prediction and robot simulation

Additional reading topic

| First public | Paper | 4E subcategory |
|---|---|---|
| 2024-06 | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-12 | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-05 | [Occupancy World Model for Robots](https://arxiv.org/abs/2505.05512) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-09 | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-08 | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |

## Encode

| First public | Paper | 4E subcategory |
|---|---|---|
| 1996-02 | [Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) · Foundations and theory | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2018-06 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2018-11 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2021-10 | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2022-06 | **MWM** · [Masked World Models for Visual Control](https://proceedings.mlr.press/v205/seo23a.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2023-02 | [Multi-View Masked World Models for Visual Robotic Manipulation](https://proceedings.mlr.press/v202/seo23a.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2023-07 | [Structured World Models from Human Videos](https://arxiv.org/abs/2308.10901) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2023-10 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2024-10 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2024-10 | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-10 | [Latent Action Pretraining from Videos](https://arxiv.org/abs/2410.11758) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2024-12 | [From Pixels to Predicates: Learning Symbolic World Models via Pretrained Vision-Language Models](https://arxiv.org/abs/2501.00296) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-01 | [ACT-JEPA: Novel Joint-Embedding Predictive Architecture for Efficient Policy Representation Learning](https://arxiv.org/abs/2501.14622) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-01 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2025-04 | [PIN-WM: Learning Physics-INformed World Models for Non-Prehensile Manipulation](https://arxiv.org/abs/2504.16693) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-05 | [FLARE: Robot Learning with Implicit World Modeling](https://arxiv.org/abs/2505.15659) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-05 | [Occupancy World Model for Robots](https://arxiv.org/abs/2505.05512) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-06 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-07 | [TriVLA: A Triple-System-Based Unified Vision-Language-Action Model with Episodic World Modeling for General Robot Control](https://arxiv.org/abs/2507.01424) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-09 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-10 | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-01 | [Mirage2Matter: A Physically Grounded Gaussian World Model from Video](https://arxiv.org/abs/2602.00096) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | [FRAPPE: Infusing World Modeling into Generalist Policies via Multiple Future Representation Alignment](https://arxiv.org/abs/2602.17259) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | [LDA-1B: Scaling Latent Dynamics Action Model via Universal Embodied Data Ingestion](https://arxiv.org/abs/2602.12215) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | [VLA-JEPA: Enhancing Vision-Language-Action Model with Latent World Model](https://arxiv.org/abs/2602.10098) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-02 | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-03 | [Fast-WAM: Do World Action Models Need Test-time Future Imagination?](https://arxiv.org/abs/2603.16666) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-03 | [V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning](https://arxiv.org/abs/2603.14482) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-04 | [Being-H0.7: A Latent World-Action Model from Egocentric Videos](https://arxiv.org/abs/2605.00078) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-04 | [DexWorldModel: Causal Latent World Modeling towards Automated Learning of Embodied Tasks](https://arxiv.org/abs/2604.16484) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-05 | [Learning Visual Feature-Based World Models via Residual Latent Action](https://arxiv.org/abs/2605.07079) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-05 | [OA-WAM: Object-Addressable World Action Model for Robust Robot Manipulation](https://arxiv.org/abs/2605.06481) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-05 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-05 | [Reconstruction or Semantics? What Makes a Latent Space Useful for Robotic World Models](https://arxiv.org/abs/2605.06388) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-06 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-06 | [Orca: The World is in Your Mind](https://arxiv.org/abs/2606.30534) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-08 | [GWM-VLA: Geometry-Aware Latent World Modeling for Vision-Language-Action Learning](https://arxiv.org/abs/2608.07619) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-08 | [JEPA-WAM: Learning Vision-Language-Action Policies with Joint-Embedding World Modeling](https://arxiv.org/abs/2608.09381) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-08 | [LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipulation](https://arxiv.org/abs/2608.03701) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-08 | [No Gaussian Required: Contrastive Inverse Dynamics for JEPA World Models](https://arxiv.org/abs/2608.17542) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-08 | [Semantic Role-Structured World Model for Physical Interaction Planning](https://arxiv.org/abs/2608.22294) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-09 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-09 | [Semigroup-JEPA: Latent Dynamics Consistency for Zero-Shot Physics Generalization](https://arxiv.org/abs/2609.10464) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-11 | **E2EWAM** · [Elucidating the Design Space of End-to-end Latent Representation Learning in World Action Models](https://arxiv.org/abs/2611.41351) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-11 | [Learning World Models through Contrastive Identification of Actions](https://arxiv.org/abs/2611.32776) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |

## Envision

| First public | Paper | 4E subcategory |
|---|---|---|
| 1990-06 | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2007-07 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2011-06 | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-05 | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-06 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-10 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-11 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-12 | [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2019-06 | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-10 | [CausalWorld: A Robotic Manipulation Benchmark for Causal Structure and Transfer Learning](https://arxiv.org/abs/2010.04296v1) · Benchmark environment · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-11 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2021-10 | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2022-06 | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-01 | [Learning Universal Policies via Text-Guided Video Generation](https://arxiv.org/abs/2302.00111) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-10 | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-10 | [Learning to Act from Actionless Videos through Dense Correspondences](https://arxiv.org/abs/2310.08576) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-10 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-10 | [Unleashing Large-Scale Video Generative Pre-training for Visual Robot Manipulation](https://arxiv.org/abs/2312.13139) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-10 | [Video Language Planning](https://arxiv.org/abs/2310.10625) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-04 | [RoboDreamer: Learning Compositional World Models for Robot Imagination](https://arxiv.org/abs/2404.12377) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-06 | [IRASim: A Fine-Grained World Model for Robot Manipulation](https://arxiv.org/abs/2406.14540) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [Dream to Manipulate: Compositional World Models Empowering Robot Imitation Learning with Imagination](https://arxiv.org/abs/2412.14957) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2024-10 | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-11 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [Video Prediction Policy: A Generalist Robot Policy with Predictive Visual Representations](https://arxiv.org/abs/2412.14803) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [EnerVerse: Envisioning Embodied Future Space for Robotics Manipulation](https://arxiv.org/abs/2501.01895) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-04 | [Unified World Models: Coupling Video and Action Diffusion for Pretraining on Large Robotic Datasets](https://arxiv.org/abs/2504.02792) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-05 | [DreamGen: Unlocking Generalization in Robot Learning through Video World Models](https://arxiv.org/abs/2505.12705) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-05 | [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · Benchmark and method · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-06 | [Goal-VLA: Image-Generative VLMs as Object-Centric World Models Empowering Zero-shot Robot Manipulation](https://arxiv.org/abs/2506.23919) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-06 | [Reimagination with Test-time Observation Interventions: Distractor-Robust World Model Predictions for Visual Model Predictive Control](https://arxiv.org/abs/2506.16565) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2025-06 | [RoboScape: Physics-informed Embodied World Model](https://arxiv.org/abs/2506.23135) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-06 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-07 | [Vidar: Embodied Video Diffusion Model for Generalist Manipulation](https://arxiv.org/abs/2507.12898) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-08 | [Genie Envisioner: A Unified World Foundation Platform for Robotic Manipulation](https://proceedings.iclr.cc/paper_files/paper/2026/hash/8e773e9e463e97b930c47621b6777159-Abstract-Conference.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-08 | [GWM: Towards Scalable Gaussian World Models for Robotic Manipulation](https://arxiv.org/abs/2508.17600) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-09 | [KeyWorld: Key Frame Reasoning Enables Effective and Efficient World Models](https://arxiv.org/abs/2509.21027) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-09 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [A Comprehensive Survey on World Models for Embodied AI](https://arxiv.org/abs/2510.16732) · Survey or perspective · Function discussed | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [Ctrl-World: A Controllable Generative World Model for Robot Manipulation](https://arxiv.org/abs/2510.10125) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [PointWorld: Scaling 3D World Models for In-The-Wild Robotic Manipulation](https://arxiv.org/abs/2601.03782) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [VideoVLA: Video Generators Can Be Generalizable Robot Manipulators](https://arxiv.org/abs/2512.06963) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [Motus: A Unified Latent Action World Model](https://arxiv.org/abs/2512.13030) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [Vidarc: Embodied Video Diffusion Model for Closed-loop Control](https://arxiv.org/abs/2512.17661) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-02 | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-02 | **DreamZero** · [World Action Models are Zero-shot Policies](https://arxiv.org/abs/2602.15922) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-02 | [World Guidance: World Modeling in Condition Space for Action Generation](https://arxiv.org/abs/2602.22010) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-03 | [GigaWorld-Policy: An Efficient Action-Centered World–Action Model](https://arxiv.org/abs/2603.17240) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [Interactive World Simulator for Robot Policy Training and Evaluation](https://arxiv.org/abs/2603.08546) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [Learning Actionable Manipulation Recovery via Counterfactual Failure Synthesis](https://arxiv.org/abs/2603.13528) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [OmniVTA: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation](https://arxiv.org/abs/2603.19201) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-04 | [Motubrain: An Advanced World Action Model for Robot Control](https://arxiv.org/abs/2604.27792) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-04 | [World Model for Robot Learning: A Comprehensive Survey](https://arxiv.org/abs/2605.00080) · Survey or perspective · Function discussed | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-04 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-05 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-05 | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [LaWAM: Latent World Action Models for Efficient Dynamics-Aware Robot Policies](https://arxiv.org/abs/2606.15768) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [Mem-World: Memory-Augmented Action-Conditioned World Models for Persistent Robot Manipulation](https://arxiv.org/abs/2606.18960) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [TacForeSight: Force-Guided Tactile World Model for Contact-Rich Manipulation](https://arxiv.org/abs/2606.11184) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-07 | [RynnWorld-4D: 4D Embodied World Models for Robotic Manipulation](https://arxiv.org/abs/2607.06559) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-07 | [WorldSample: Closed-loop Real-robot RL with World Modelling](https://arxiv.org/abs/2607.02431) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-08 | [DreamX-Phi 1.0: Action-Conditioned Video World Model for Robotic Manipulation](https://arxiv.org/abs/2608.13489) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [Faster-WAM: Efficient Inference-Time Future Conditioning for Robust World Action Models](https://arxiv.org/abs/2608.04404) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-08 | [XEWorld: Can Action-Conditioned World Models Generalize to Unseen Robot Embodiments?](https://arxiv.org/abs/2608.05799) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [ω-0: A Latent Predictive World Action Model for Concurrent Humanoid Loco-Manipulation](https://arxiv.org/abs/2608.06375) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-09 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-09 | [WholeBodyWAM: Generalizing Pre-trained World-Action Priors to Humanoid Loco-Manipulation via WBC-Grounded Coordination](https://arxiv.org/abs/2609.16644) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-11 | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-11 | [M-WAM: Motion-Centric World Action Model](https://arxiv.org/abs/2611.37674) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-11 | [WorldPhy: Benchmarking Fine-Grained Physical Plausibility of World Models in Robotics](https://arxiv.org/abs/2611.34130) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-12 | [Contact-WAM: Unifying Geometry and Touch in World Action Models](https://arxiv.org/abs/2612.01086) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-12 | [ContextWorld: Benchmarking In-Context Dynamics Adaptation in Latent World Models](https://arxiv.org/abs/2612.01530) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-12 | [World Action Models Are Strong Semi-Supervised Imitation Learners](https://arxiv.org/abs/2612.02020) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |

## Evoke

| First public | Paper | 4E subcategory |
|---|---|---|
| 2007-07 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2025-02 | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2025-03 | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-10 | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-12 | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-01 | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-02 | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-02 | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-02 | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-04 | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-05 | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-05 | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-06 | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-06 | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-06 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-06 | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-07 | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-07 | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-08 | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-08 | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-10 | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-11 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |

## Evaluate

| First public | Paper | 4E subcategory |
|---|---|---|
| 1990-06 | [Integrated Architectures for Learning, Planning, and Reacting Based on Approximating Dynamic Programming](https://doi.org/10.1016/B978-1-55860-141-3.50030-4) · Foundations and theory | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2011-06 | [PILCO: A Model-Based and Data-Efficient Approach to Policy Search](https://icml.cc/2011/papers/323_icmlpaper.pdf) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2018-05 | **PETS** · [Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models](https://arxiv.org/abs/1805.12114) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2018-06 | [Graph networks as learnable physics engines for inference and control](https://arxiv.org/abs/1806.01242) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2018-10 | [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2018-11 | **PlaNet** · [Learning Latent Dynamics for Planning from Pixels](https://proceedings.mlr.press/v97/hafner19a.html) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2018-12 | [Visual Foresight: Model-Based Deep Reinforcement Learning for Vision-Based Robotic Control](https://arxiv.org/abs/1812.00568) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2019-06 | [When to Trust Your Model: Model-Based Policy Optimization](https://arxiv.org/abs/1906.08253) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-05 | **Plan2Explore** · [Planning to Explore via Self-Supervised World Models](https://arxiv.org/abs/2005.05960) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-11 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2021-10 | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2021-12 | [CALVIN: A Benchmark for Language-Conditioned Policy Learning for Long-Horizon Robot Manipulation Tasks](https://arxiv.org/abs/2112.03227) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2022-03 | **TD-MPC** · [Temporal Difference Learning for Model Predictive Control](https://arxiv.org/abs/2203.04955) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2022-06 | [DayDreamer: World Models for Physical Robot Learning](https://proceedings.mlr.press/v205/wu23c.html) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-06 | [LIBERO: Benchmarking Knowledge Transfer for Lifelong Robot Learning](https://arxiv.org/abs/2306.03310) · Downstream task benchmark · Measured capability | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-09 | [MoDem-V2: Visuo-Motor World Models for Real-World Robot Manipulation](https://arxiv.org/abs/2309.14236) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-10 | **UniSim** · [Learning Interactive Real-World Simulators](https://arxiv.org/abs/2310.06114) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-10 | [TD-MPC2: Scalable, Robust World Models for Continuous Control](https://arxiv.org/abs/2310.16828) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-10 | [Video Language Planning](https://arxiv.org/abs/2310.10625) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-09 | [RoboTwin: Dual-Arm Robot Benchmark with Generative Digital Twins](https://arxiv.org/abs/2504.13059) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-10 | [DINO-WM: World Models on Pre-trained Visual Features enable Zero-shot Planning](https://proceedings.mlr.press/v267/zhou25t.html) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-01 | [RoboHorizon: An LLM-Assisted Multi-View World Model for Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2501.06605) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-01 | [Robotic World Model: A Neural Network Simulator for Robust Policy Optimization in Robotics](https://arxiv.org/abs/2501.10100) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-03 | [LUMOS: Language-Conditioned Imitation Learning with World Models](https://arxiv.org/abs/2503.10370) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-04 | [Uncertainty-Aware Robotic World Model Makes Offline Model-Based Reinforcement Learning Work on Real Robots](https://arxiv.org/abs/2504.16680) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-05 | [Hume: Introducing System-2 Thinking in Visual-Language-Action Model](https://arxiv.org/abs/2505.21432) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-05 | [WorldGym: World Model as An Environment for Policy Evaluation](https://arxiv.org/abs/2506.00613) · Benchmark and method · Benchmark task interface | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [DiWA: Diffusion Policy Adaptation with World Models](https://arxiv.org/abs/2508.03645) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-06 | [Prompting with the Future: Open-World Model Predictive Control with Interactive Digital Twins](https://arxiv.org/abs/2506.13761) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://arxiv.org/abs/2506.18088) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-09 | [Scaling Cross-Embodiment World Models for Dexterous Manipulation](https://arxiv.org/abs/2511.01177) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-10 | [Cosmos Policy: Fine-Tuning Video Models for Visuomotor Control and Planning](https://arxiv.org/abs/2601.16163) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-10 | [WMPO: World Model-based Policy Optimization for Vision-Language-Action Models](https://arxiv.org/abs/2511.09515) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-02 | [DreamDojo: A Generalist Robot World Model from Large-Scale Human Videos](https://arxiv.org/abs/2602.06949) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-02 | [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-02 | [Seeing Farther and Smarter: Value-Guided Multi-Path Reflection for VLM Policy Optimization](https://arxiv.org/abs/2602.19372) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-03 | [WorldAgen: Unified State-Action Prediction with Test-Time World Model Training](https://arxiv.org/abs/2609.08162) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-04 | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-04 | [WSINDy for Model Predictive Control with Applications to Fusion, Drones, and Chaos](https://arxiv.org/abs/2604.23269) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-05 | [PH-Dreamer: A Physics-Driven World Model via Port-Hamiltonian Generative Dynamics](https://arxiv.org/abs/2605.18303) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-05 | [τ₀-WM: A Unified Video-Action World Model for Robotic Manipulation](https://arxiv.org/abs/2606.01027) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-06 | [AdaJEPA: An Adaptive Latent World Model](https://arxiv.org/abs/2606.32026) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-07 | [RoboDojo: A Unified Sim-and-Real Benchmark for Comprehensive Evaluation of Generalist Robot Manipulation Policies](https://arxiv.org/abs/2607.04434) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-08 | [τ₀-VLA: a Hierarchical Robot Foundation Model with World-Model-Guided Test-Time Computation](https://arxiv.org/abs/2608.16885) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-09 | [Adaptive Latent Capacity for World Models](https://arxiv.org/abs/2609.32921) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-09 | [HaWMPO: Hallucination-Aware World Model-based Policy Optimization for Generalist Robot Policy](https://arxiv.org/abs/2609.09941) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-11 | [DexWAC: A Unified World-Actor-Critic Model for Dexterous Robot Manipulation](https://arxiv.org/abs/2611.32654) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-11 | **Yin et al.** · [Measuring the Planner in Latent World Model Evaluation](https://arxiv.org/abs/2611.41001) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation](https://arxiv.org/abs/2611.41757) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-12 | [From World Dynamics to Task Progress: Task-State World Models for Embodied Decision-Making](https://arxiv.org/abs/2612.03548) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-12 | [ShiftWM-Bench: Planning with Frozen Latent World Models under Hidden Within-Episode Dynamics Shifts](https://arxiv.org/abs/2612.01237) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-12 | **Andreani** · [What do elite plans tell us? Matched controls for visual world-model planning](https://arxiv.org/abs/2612.00814) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

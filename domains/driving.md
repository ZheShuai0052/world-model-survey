# Autonomous Driving and Transportation · 自动驾驶与交通

[首页 · Home](../README.md) · [新手导读 · Reading guide](../START-HERE.md) · [全部文献 · All works](../CATALOG.md)

From predicting occupancy and motion to comparing maneuvers in a closed driving loop.

86 distinct works. Browse by application task or 4E function.

## Traffic state and multi-agent motion

Task from survey §8.2.1

| First public | Paper | 4E subcategory |
|---|---|---|
| 2019-05 | [PRECOG: PREdiction Conditioned on Goals in Visual Multi-Agent Settings](https://arxiv.org/html/1905.01296v1) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-03 | [PiP: Planning-informed Trajectory Prediction for Autonomous Driving](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123660596.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2021-01 | [TrafficSim: Learning to Simulate Realistic Multi-Agent Behaviors](https://arxiv.org/abs/2101.06557) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-03 | [TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://arxiv.org/abs/2303.04116) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-08 | [UniWorld: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2023-11 | [MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://arxiv.org/abs/2311.11762) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-11 | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-05 | [DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://arxiv.org/abs/2405.04390) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2024-05 | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) · Diagnostic study · Measured capability | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-06 | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-07 | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-08 | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-09 | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-10 | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [DINO-Foresight: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-01 | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2025-03 | [UniFuture: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-05 | [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://arxiv.org/abs/2505.19239) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-10 | [Gaussian-Based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-12 | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2025-12 | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-11 | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-11 | **Singh & Lobo** · [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-12 | [EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning](https://arxiv.org/abs/2612.00716) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |

## Controllable generation and safety testing

Task from survey §8.2.2

| First public | Paper | 4E subcategory |
|---|---|---|
| 2022-10 | [InterSim: Interactive Traffic Simulation via Explicit Relation Modeling](https://mers-papers.csail.mit.edu/Conference/2022/IROS_Sun/E18a_IROS_2022_InterSim.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-09 | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-09 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-11 | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-03 | [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-07 | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-08 | [DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://arxiv.org/abs/2408.00415) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2024-10 | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2024-10 | [DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-12 | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2024-12 | [InfinityDrive: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-12 | [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-12 | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-02 | [MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction](https://arxiv.org/abs/2502.11663) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-03 | [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-03 | [MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-06 | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2025-12 | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-01 | [MAD: Motion Appearance Decoupling for efficient Driving World Models](https://arxiv.org/abs/2601.09452) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://arxiv.org/abs/2603.21104) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-06 | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-06 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-06 | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-08 | [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-09 | [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) | [Envision · Simulation](../taxonomy/envision.md#simulation) |

## Planning and driving policies

Task from survey §8.2.3

| First public | Paper | 4E subcategory |
|---|---|---|
| 2017-11 | [CARLA: An Open Urban Driving Simulator](https://arxiv.org/abs/1711.03938) · Benchmark environment · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-10 | [Deep Imitative Models for Flexible Inference, Planning, and Control](https://arxiv.org/html/1810.06544v1) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2019-06 | **NMP** · [End-to-End Interpretable Neural Motion Planner](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2021-05 | [Learning to drive from a world on rails](https://arxiv.org/abs/2105.00636) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2022-10 | [Enhance Sample Efficiency and Robustness of End-to-End Urban Autonomous Driving via Semantic Masked World Model](https://doi.org/10.1109/TITS.2024.3400227) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2022-10 | [Model-Based Imitation Learning for Urban Driving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-02 | [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](https://arxiv.org/abs/2402.16720) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-03 | [Towards Learning-Based Planning: The nuPlan Benchmark for Real-World Autonomous Driving](https://arxiv.org/abs/2403.04133) · Benchmark environment · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-06 | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2024-06 | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-08 | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-09 | [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-09 | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-10 | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2024-10 | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-10 | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-11 | [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-11 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-12 | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-04 | [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://arxiv.org/abs/2504.01941) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-04 | [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-05 | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-05 | [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://arxiv.org/abs/2505.16394) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-06 | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-07 | [World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://arxiv.org/abs/2507.00603) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-08 | [ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-10 | [Constructing the Umwelt: Cognitive Planning through Belief-Intent Co-Evolution](https://arxiv.org/abs/2511.05540) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-10 | [ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2602.10884) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-12 | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-01 | [UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://arxiv.org/abs/2601.04453) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-04 | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-04 | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-05 | [DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://arxiv.org/abs/2605.10564) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-06 | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-06 | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-09 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-10 | [SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [CodeWAM: A Code World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.32483) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

## Encode

| First public | Paper | 4E subcategory |
|---|---|---|
| 2022-10 | [Enhance Sample Efficiency and Robustness of End-to-End Urban Autonomous Driving via Semantic Masked World Model](https://doi.org/10.1109/TITS.2024.3400227) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2023-08 | [UniWorld: Autonomous Driving Pre-training via World Models](https://arxiv.org/abs/2308.07234) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2023-09 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2023-11 | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2024-05 | [DriveWorld: 4D Pre-trained Scene Understanding via World Models for Autonomous Driving](https://arxiv.org/abs/2405.04390) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2024-07 | [BEVWorld: A Multimodal World Simulator for Autonomous Driving via Scene-Level BEV Latents](https://arxiv.org/abs/2407.05679) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-12 | [DINO-Foresight: Looking into the Future with DINO](https://arxiv.org/abs/2412.11673) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2024-12 | [DrivingGPT: Unifying Driving World Modeling and Planning with Multi-modal Autoregressive Transformers](https://arxiv.org/abs/2412.18607) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-05 | [DriveX: Omni Scene Modeling for Learning Generalizable World Knowledge in Autonomous Driving](https://arxiv.org/abs/2505.19239) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2025-10 | [Constructing the Umwelt: Cognitive Planning through Belief-Intent Co-Evolution](https://arxiv.org/abs/2511.05540) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2025-10 | [Gaussian-Based World Model: Gaussian Priors for Voxel-Based Occupancy Prediction and Future Motion Prediction](https://openaccess.thecvf.com/content/ICCV2025/html/Feng_Gaussian-based_World_Model_Gaussian_Priors_for_Voxel-Based_Occupancy_Prediction_and_ICCV_2025_paper.html) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-05 | [DeepSight: Long-Horizon World Modeling via Latent States Prediction for End-to-End Autonomous Driving](https://arxiv.org/abs/2605.10564) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |
| 2026-06 | [Unified Driving Tokens: Representation- and Geometry-Guided Discrete Tokenizer for Driving World Models and Planning](https://arxiv.org/abs/2606.01935) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-09 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |

## Envision

| First public | Paper | 4E subcategory |
|---|---|---|
| 2017-11 | [CARLA: An Open Urban Driving Simulator](https://arxiv.org/abs/1711.03938) · Benchmark environment · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2019-05 | [PRECOG: PREdiction Conditioned on Goals in Visual Multi-Agent Settings](https://arxiv.org/html/1905.01296v1) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-03 | [PiP: Planning-informed Trajectory Prediction for Autonomous Driving](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123660596.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2021-01 | [TrafficSim: Learning to Simulate Realistic Multi-Agent Behaviors](https://arxiv.org/abs/2101.06557) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2022-10 | [InterSim: Interactive Traffic Simulation via Explicit Relation Modeling](https://mers-papers.csail.mit.edu/Conference/2022/IROS_Sun/E18a_IROS_2022_InterSim.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-03 | [TrafficBots: Towards World Models for Autonomous Driving Simulation and Motion Prediction](https://arxiv.org/abs/2303.04116) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-09 | [DriveDreamer: Towards Real-world-driven World Models for Autonomous Driving](https://arxiv.org/abs/2309.09777) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-09 | [GAIA-1: A Generative World Model for Autonomous Driving](https://arxiv.org/abs/2309.17080) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-11 | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-11 | [MUVO: A Multimodal Generative World Model for Autonomous Driving with Geometric Representations](https://arxiv.org/abs/2311.11762) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-11 | [OccWorld: Learning a 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2311.16038) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-03 | [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://arxiv.org/abs/2403.06845) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-03 | [Towards Learning-Based Planning: The nuPlan Benchmark for Real-World Autonomous Driving](https://arxiv.org/abs/2403.04133) · Benchmark environment · Benchmark task interface | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [OccSora: 4D Occupancy Generation Models as World Simulators for Autonomous Driving](https://arxiv.org/abs/2405.20337) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [Vista: A Generalizable Driving World Model with High Fidelity and Versatile Controllability](https://arxiv.org/abs/2405.17398) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-08 | [DriveArena: A Closed-loop Generative Simulation Platform for Autonomous Driving](https://arxiv.org/abs/2408.00415) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [DOME: Taming Diffusion Model into High-Fidelity Controllable Occupancy World Model](https://arxiv.org/abs/2410.10429) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [DrivingWorld: Constructing World Model for Autonomous Driving via Video GPT](https://arxiv.org/abs/2412.19505) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-10 | [Semi-Supervised Vision-Centric 3D Occupancy World Model for Autonomous Driving](https://arxiv.org/abs/2502.07309) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-10 | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-11 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [InfinityDrive: Breaking Time Limits in Driving World Models](https://arxiv.org/abs/2412.01522) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-12 | [Physical Informed Driving World Model](https://arxiv.org/abs/2412.08410) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-12 | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-02 | [MaskGWM: A Generalizable Driving World Model with Video Mask Reconstruction](https://arxiv.org/abs/2502.11663) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-03 | [GAIA-2: A Controllable Multi-View Generative World Model for Autonomous Driving](https://arxiv.org/abs/2503.20523) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-03 | [MiLA: Multi-view Intensive-fidelity Long-term Video Generation World Model for Autonomous Driving](https://arxiv.org/abs/2503.15875) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-03 | [UniFuture: A 4D Driving World Model for Future Generation and Perception](https://arxiv.org/abs/2503.13587) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-06 | [Epona: Autoregressive Diffusion World Model for Autonomous Driving](https://arxiv.org/abs/2506.24113) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [DriveLaW:Unifying Planning and Video Generation in a Latent Driving World](https://arxiv.org/abs/2512.23421) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-12 | [GenieDrive: Towards Physics-Aware Driving World Model with 4D Occupancy Guided Video Generation](https://arxiv.org/abs/2512.12751) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-01 | [MAD: Motion Appearance Decoupling for efficient Driving World Models](https://arxiv.org/abs/2601.09452) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-01 | [UniDrive-WM: Unified Understanding, Planning and Generation World Model for Autonomous Driving](https://arxiv.org/abs/2601.04453) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [CounterScene: Counterfactual Causal Reasoning in Generative World Models for Safety-Critical Closed-Loop Evaluation](https://arxiv.org/abs/2603.21104) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-06 | [CausalDrive: Real-time Causal World Models for Autonomous Driving](https://arxiv.org/abs/2606.15341) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-06 | [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [How Can Driving World Models Do Counterfactual Prediction?](https://arxiv.org/abs/2608.11601) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-09 | [HelloWorld: Towards Practical Applications of Generative Driving World Models](https://arxiv.org/abs/2609.28931) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-09 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-11 | [Counterfactual World Models: JEPAs That Reason About "What If"](https://arxiv.org/abs/2611.24778) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2026-11 | **Singh & Lobo** · [Does the Action Matter? Probing Action-Conditioned Semantic Forecasting as a World Model for Autonomous Driving](https://arxiv.org/abs/2611.24840) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-12 | [EvoGauss: A Multimodal Structured Gaussian Evolution World Model For Occupancy Forecasting and Planning](https://arxiv.org/abs/2612.00716) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |

## Evoke

| First public | Paper | 4E subcategory |
|---|---|---|
| 2024-05 | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) · Diagnostic study · Measured capability | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-06 | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2024-09 | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-10 | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2024-10 | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2024-10 | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2024-12 | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-01 | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2025-05 | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-12 | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2025-12 | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-03 | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-04 | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |

## Evaluate

| First public | Paper | 4E subcategory |
|---|---|---|
| 2018-10 | [Deep Imitative Models for Flexible Inference, Planning, and Control](https://arxiv.org/html/1810.06544v1) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2019-06 | **NMP** · [End-to-End Interpretable Neural Motion Planner](https://openaccess.thecvf.com/content_CVPR_2019/html/Zeng_End-To-End_Interpretable_Neural_Motion_Planner_CVPR_2019_paper.html) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2021-05 | [Learning to drive from a world on rails](https://arxiv.org/abs/2105.00636) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2022-10 | [Model-Based Imitation Learning for Urban Driving](https://proceedings.neurips.cc/paper_files/paper/2022/hash/827cb489449ea216e4a257c47e407d18-Abstract-Conference.html) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-11 | [Driving into the Future: Multiview Visual Forecasting and Planning with World Model for Autonomous Driving](https://arxiv.org/abs/2311.17918) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-02 | [Think2Drive: Efficient Reinforcement Learning by Thinking in Latent World Model for Quasi-Realistic Autonomous Driving (in CARLA-v2)](https://arxiv.org/abs/2402.16720) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-06 | [Planning with Adaptive World Models for Autonomous Driving](https://arxiv.org/abs/2406.10714) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-08 | [Driving in the Occupancy World: Vision-Centric 4D Occupancy Forecasting and Planning via World Models for Autonomous Driving](https://arxiv.org/abs/2408.14197) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-09 | [Learning Multiple Probabilistic Decisions from Latent World Model in Autonomous Driving](https://arxiv.org/abs/2409.15730) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-11 | [Imagine-2-Drive: Leveraging High-Fidelity World Models via Multi-Modal Diffusion Policies](https://arxiv.org/abs/2411.10171) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-04 | [End-to-End Driving with Online Trajectory Evaluation via BEV World Model](https://arxiv.org/abs/2504.01941) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-04 | [Learning to Drive from a World Model](https://arxiv.org/abs/2504.19077) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-05 | [Raw2Drive: Reinforcement Learning with Aligned World Models for End-to-End Autonomous Driving (in CARLA v2)](https://arxiv.org/abs/2505.16394) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-07 | [World4Drive: End-to-End Autonomous Driving via Intention-aware Physical Latent World Model](https://arxiv.org/abs/2507.00603) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-08 | [ImagiDrive: A Unified Imagination-and-Planning Framework for Autonomous Driving](https://arxiv.org/abs/2508.11428) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-10 | [ResWorld: Temporal Residual World Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2602.10884) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-04 | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-09 | [MM-Future: Multi-Mode Joint World–Action Modeling for Autonomous Driving](https://arxiv.org/abs/2609.20377) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-10 | [SafeDriveVLA: Navigation-Conditioned World Model Dreaming for Conflict-Aware End-to-End Autonomous Driving](https://arxiv.org/abs/2610.20609) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [CodeWAM: A Code World Action Model for End-to-End Autonomous Driving](https://arxiv.org/abs/2611.32483) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

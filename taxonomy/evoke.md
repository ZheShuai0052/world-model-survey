# Evoke · 形成和修订任务知识

[首页 · Home](../README.md) · [新手导读 · Reading guide](../START-HERE.md) · [全部文献 · All works](../CATALOG.md)

What can the agent infer, revise or retrieve about the task?

70 distinct works. Jump to a subcategory to compare papers that share a mechanism.

[Reasoning](#reasoning) · [Reflecting](#reflecting) · [Enriching](#enriching)

## Reasoning

推理 · Derive plans, rules or explanations from information about the world.

| Year | Paper | Application task / cross-domain topic |
|---|---|---|
| 2007 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) · [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2018 | [Machine Theory of Mind](https://arxiv.org/abs/1802.07740) | [Others’ states and social interaction](../domains/multi-agent.md#others-states-and-social-interaction) |
| 2023 | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | [Others’ states and social interaction](../domains/multi-agent.md#others-states-and-social-interaction) |
| 2023 | [Mind's Eye: Grounded Language Model Reasoning through Simulation](https://arxiv.org/abs/2210.05359) | [Visual reasoning about physical systems](../domains/science.md#visual-reasoning-about-physical-systems) |
| 2023 | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) |
| 2023 | [Understanding the World to Solve Social Dilemmas Using Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2305.11358) | [Cooperative control and partially observed games](../domains/multi-agent.md#cooperative-control-and-partially-observed-games) · [Population response and social mechanisms](../domains/multi-agent.md#population-response-and-social-mechanisms) |
| 2024 | [Co-Learning Empirical Games & World Models](https://rlj.cs.umass.edu/2024/papers/Paper2.html) | [Cooperative control and partially observed games](../domains/multi-agent.md#cooperative-control-and-partially-observed-games) |
| 2024 | [Doe-1: Closed-Loop Autonomous Driving with Large World Model](https://arxiv.org/abs/2412.09627) | [Controllable generation and safety testing](../domains/driving.md#controllable-generation-and-safety-testing) · [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) · [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) · [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2024 | [Grounded Answers for Multi-agent Decision-making Problem through Generative World Model](https://arxiv.org/abs/2410.02664) | [Cooperative control and partially observed games](../domains/multi-agent.md#cooperative-control-and-partially-observed-games) |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) · [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) |
| 2025 | [CoT-VLA: Visual Chain-of-Thought Reasoning for Vision-Language-Action Models](https://arxiv.org/abs/2503.22020) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) |
| 2025 | [CWM: An Open-Weights LLM for Research on Code Generation with World Models](https://arxiv.org/abs/2510.02387) | [Interface prediction and functional state](../domains/software-agents.md#interface-prediction-and-functional-state) · [Long tasks and interaction experience](../domains/software-agents.md#long-tasks-and-interaction-experience) |
| 2025 | [FutureSightDrive: Thinking Visually with Spatio-Temporal CoT for Autonomous Driving](https://arxiv.org/abs/2505.17685) | [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2025 | [Gemini Robotics 1.5: Pushing the Frontier of Generalist Robots with Advanced Embodied Reasoning, Thinking, and Motion Transfer](https://arxiv.org/abs/2510.03342) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) · [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2025 | [LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400) | [Knowledge state in the research process](../domains/science.md#knowledge-state-in-the-research-process) |
| 2025 | [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) · Diagnostic study | [Traffic state and multi-agent motion](../domains/driving.md#traffic-state-and-multi-agent-motion) |
| 2025 | **SWM-AP** · [Social World Model-Augmented Mechanism Design Policy Learning](https://arxiv.org/abs/2510.19270) | [Population response and social mechanisms](../domains/multi-agent.md#population-response-and-social-mechanisms) |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | **AW-0** · [Agentic World Action Models](https://arxiv.org/abs/2610.30136) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) · [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [Building Social World Models with Large Language Models](https://arxiv.org/abs/2606.11482) | [Population response and social mechanisms](../domains/multi-agent.md#population-response-and-social-mechanisms) |
| 2026 | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) · [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | [Dreaming when Necessary: Advancing World Action Models with Adaptive Multi-Modal Reasoning](https://arxiv.org/abs/2606.07089) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) |
| 2026 | [DSWAM: A Dual-System World Action Foundation Model for Fine-Grained Robot Manipulation](https://arxiv.org/abs/2607.04927) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) |
| 2026 | **Djaffal et al.** · [Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning](https://arxiv.org/abs/2611.14419) · Diagnostic study | [Cooperative control and partially observed games](../domains/multi-agent.md#cooperative-control-and-partially-observed-games) |
| 2026 | [H-WM: Robotic Task and Motion Planning Guided by Hierarchical World Model](https://arxiv.org/abs/2602.11291) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) · [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | [Latent Chain-of-Thought World Modeling for End-to-End Driving](https://arxiv.org/abs/2512.10226) | [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) |
| 2026 | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | [MetaMind: General and Cognitive World Models in Multi-Agent Systems by Meta-Theory of Mind](https://arxiv.org/abs/2603.00808) | [Others’ states and social interaction](../domains/multi-agent.md#others-states-and-social-interaction) |
| 2026 | [NovaPlan: Zero-Shot Long-Horizon Manipulation via Closed-Loop Video Language Planning](https://arxiv.org/abs/2602.20119) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [OccLLaMA: An Occupancy-Language-Action Generative World Model for Autonomous Driving](https://arxiv.org/abs/2409.03272) | [Traffic state and multi-agent motion](../domains/driving.md#traffic-state-and-multi-agent-motion) · [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | [PhiZero: A World Model Built Around Physical Language](https://arxiv.org/abs/2607.28624) | [Visual reasoning about physical systems](../domains/science.md#visual-reasoning-about-physical-systems) |
| 2026 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | [S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation](https://arxiv.org/abs/2608.13103) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [Social World Models](https://arxiv.org/abs/2509.00559) | [Others’ states and social interaction](../domains/multi-agent.md#others-states-and-social-interaction) |
| 2026 | [Toward World Models for Epidemiology](https://arxiv.org/abs/2604.09519) | [Living systems and clinical trajectories](../domains/science.md#living-systems-and-clinical-trajectories) |
| 2026 | [World-Language-Action Model for Unified World Modeling, Language Reasoning, and Action Synthesis](https://arxiv.org/abs/2606.05979) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) · [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [WorldVLM: Combining World Model Forecasting and Vision-Language Reasoning](https://arxiv.org/abs/2603.14497) | [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |

## Reflecting

反思 · Revise an existing account when new feedback exposes a mismatch.

| Year | Paper | Application task / cross-domain topic |
|---|---|---|
| 2023 | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | [Others’ states and social interaction](../domains/multi-agent.md#others-states-and-social-interaction) |
| 2024 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) · [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) · [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2024 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) · [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) |
| 2025 | [AdaWM: Adaptive World Model based Planning for Autonomous Driving](https://arxiv.org/abs/2501.13072) | [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2025 | [Is Your LLM Secretly a World Model of the Internet? Model-Based Planning for Web Agents](https://arxiv.org/abs/2411.06559) | [Action selection and risk control](../domains/software-agents.md#action-selection-and-risk-control) |
| 2025 | [Reflective Planning: Vision-Language Models for Multi-Stage Long-Horizon Robotic Manipulation](https://arxiv.org/abs/2502.16707) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2025 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | **WorldMind** · [Aligning Agentic World Models via Knowledgeable Experience Learning](https://arxiv.org/abs/2601.13247) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) |
| 2026 | [DSWorld: A Data Science World Model for Efficient Autonomous Agents](https://arxiv.org/abs/2607.15901) | [Knowledge state in the research process](../domains/science.md#knowledge-state-in-the-research-process) |
| 2026 | [Embodied tree of thoughts: Deliberate manipulation planning with embodied world model](https://arxiv.org/abs/2512.08188) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) · [Interactive object and scene twins](../domains/digital-twins.md#interactive-object-and-scene-twins) |
| 2026 | [Feedback World Model Enables Precise Guidance of Diffusion Policy](https://arxiv.org/abs/2605.15705) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) |
| 2026 | [HarnessWAM: Bridging Prediction and Deliberation in World Action Models](https://arxiv.org/abs/2608.09516) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [How Mobile World Model Guides GUI Agents?](https://arxiv.org/abs/2605.10347) | [Action selection and risk control](../domains/software-agents.md#action-selection-and-risk-control) |
| 2026 | [Learning Vision-Language-Action World Models for Autonomous Driving](https://arxiv.org/abs/2604.09059) | [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2026 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2026 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | [Visual planning and goal-conditioned control](../domains/robotics.md#visual-planning-and-goal-conditioned-control) · [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) |
| 2026 | [VLAW: Iterative Co-Improvement of Vision-Language-Action Policy and World Model](https://arxiv.org/abs/2602.12063) | [Policy improvement through imagination](../domains/robotics.md#policy-improvement-through-imagination) |
| 2026 | [World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning](https://arxiv.org/abs/2606.03603) | [Visual reasoning about physical systems](../domains/science.md#visual-reasoning-about-physical-systems) |
| 2026 | [World-VLA-Loop: Closed-Loop Learning of Video World Model and VLA Policy](https://arxiv.org/abs/2602.06508) | [Policy improvement through imagination](../domains/robotics.md#policy-improvement-through-imagination) |
| 2026 | [WoVR: World Models as Reliable Simulators for Post-Training VLA Policies with RL](https://arxiv.org/abs/2602.13977) | [Policy improvement through imagination](../domains/robotics.md#policy-improvement-through-imagination) |

## Enriching

知识补充 · Retrieve experience or external knowledge relevant to the current task.

| Year | Paper | Application task / cross-domain topic |
|---|---|---|
| 2023 | [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | [Others’ states and social interaction](../domains/multi-agent.md#others-states-and-social-interaction) |
| 2024 | [DrivingDojo Dataset: Advancing Interactive and Knowledge-Enriched Driving World Model](https://arxiv.org/abs/2410.10738) | [Controllable generation and safety testing](../domains/driving.md#controllable-generation-and-safety-testing) |
| 2025 | [Citygpt: Empowering urban spatial cognition of large language models](https://arxiv.org/abs/2406.13948) | [Understanding and predicting urban space](../domains/digital-twins.md#understanding-and-predicting-urban-space) |
| 2025 | [DriveDreamer4D: World Models Are Effective Data Machines for 4D Driving Scene Representation](https://arxiv.org/abs/2410.13571) | [Controllable generation and safety testing](../domains/driving.md#controllable-generation-and-safety-testing) |
| 2025 | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | [Game rules and long-term state](../domains/games.md#game-rules-and-long-term-state) |
| 2025 | [Enhancing End-to-End Autonomous Driving with Latent World Model](https://arxiv.org/abs/2406.08481) | [Planning and driving policies](../domains/driving.md#planning-and-driving-policies) |
| 2025 | [HERMES: A Unified Self-Driving World Model for Simultaneous 3D Scene Understanding and Generation](https://arxiv.org/abs/2501.14729) | [Traffic state and multi-agent motion](../domains/driving.md#traffic-state-and-multi-agent-motion) |
| 2025 | [Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824) | [Knowledge state in the research process](../domains/science.md#knowledge-state-in-the-research-process) |
| 2026 | [CKT-WAM: Parameter-Efficient Context Knowledge Transfer Between World Action Models](https://arxiv.org/abs/2605.06247) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) |
| 2026 | [DIM-WAM: World-Action Modeling with Diverse Historical Event Memory](https://arxiv.org/abs/2606.27677) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [GaussianDWM: 3D Gaussian Driving World Model for Unified Scene Understanding and Multi-Modal Generation](https://arxiv.org/abs/2512.23180) | [Traffic state and multi-agent motion](../domains/driving.md#traffic-state-and-multi-agent-motion) · [Controllable generation and safety testing](../domains/driving.md#controllable-generation-and-safety-testing) |
| 2026 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | [Model-assisted game learning and search](../domains/games.md#model-assisted-game-learning-and-search) |
| 2026 | [MemoryWAM: Efficient World Action Modeling with Persistent Memory](https://arxiv.org/abs/2606.20562) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [R-WoM: Retrieval-augmented World Model For Computer-use Agents](https://arxiv.org/abs/2510.11892) | [Long tasks and interaction experience](../domains/software-agents.md#long-tasks-and-interaction-experience) |
| 2026 | [WorldScape Policy 2.0: Empowering Steerable World Action Modeling with Reasoning-Augmented Memory and In-Context Learning](https://arxiv.org/abs/2607.18840) | [State maintenance and recovery in long tasks](../domains/robotics.md#state-maintenance-and-recovery-in-long-tasks) |
| 2026 | [π₀.₇: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) | [Multi-task manipulation and action generation](../domains/robotics.md#multi-task-manipulation-and-action-generation) |

## Classification notes

| Paper | Subcategory | 归类依据 · Rationale |
|---|---|---|
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | [Enriching](#enriching) | Each resident retrieves memories relevant to its present social situation. [Article](https://arxiv.org/abs/2304.03442) |
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | [Reflecting](#reflecting) | Residents synthesize stored experiences into higher-level reflections about themselves and other agents. [Article](https://arxiv.org/abs/2304.03442) |
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | [Reasoning](#reasoning) | Residents use memories and reflections to construct and update plans for their activities. [Article](https://arxiv.org/abs/2304.03442) |
| [Probing Multimodal LLMs as World Models for Driving](https://arxiv.org/abs/2405.05956) | [Reasoning](#reasoning) | 诊断驾驶视频中的跨帧推理，考察模型能否推断自车动态、交通参与者之间的关系并解释场景。 [原文 · Paper](https://arxiv.org/abs/2405.05956) |
| **Djaffal et al.** · [Evaluating LLM-Generated World Models for Neuro-Symbolic Reasoning](https://arxiv.org/abs/2611.14419) | [Reasoning](#reasoning) | 基准要求语言模型从自然语言场景推导部分可观测随机博弈，再检验所推导的规则和结构是否忠实于原问题。 [原文 · Paper](https://arxiv.org/abs/2611.14419) |

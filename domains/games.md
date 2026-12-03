# Games and Virtual Environments · 游戏与虚拟环境

[首页 · Home](../README.md) · [新手导读 · Reading guide](../START-HERE.md) · [全部文献 · All works](../CATALOG.md)

From learning an Atari policy in imagination to simulating a world that responds to a player.

60 distinct works. Browse by application task or 4E function.

## Model-assisted game learning and search

Task from survey §8.4.1

| First public | Paper | 4E subcategory |
|---|---|---|
| 2016-12 | [The Predictron: End-To-End Learning and Planning](https://proceedings.mlr.press/v70/silver17a/silver17a.pdf) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2017-07 | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2018-03 | [World Models](https://arxiv.org/abs/1803.10122) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-03 | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-08 | [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2019-11 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-10 | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-11 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2020-12 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2021-07 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2021-10 | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2021-10 | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2022-09 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-05 | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2023-10 | [Learning to Play Atari in a World of Tokens](https://arxiv.org/abs/2406.01361) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-10 | [STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning](https://arxiv.org/abs/2310.09615) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-12 | [Learning Discrete World Models for Heuristic Search](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-06 | [UniZero: Generalized and Efficient Planning with Scalable Latent World Models](https://arxiv.org/abs/2406.10667) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-10 | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2025-09 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-10 | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-10 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Enriching](../taxonomy/evoke.md#enriching) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-12 | [Value-guided action planning with JEPA world models](https://arxiv.org/abs/2601.00844) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-05 | [Identifiable Token Correspondence for World Models](https://arxiv.org/abs/2605.16457) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-06 | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-07 | [Valdi: Value Diffusion World Models](https://arxiv.org/abs/2607.00917) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-09 | [Not All Errors Matter: Decision-Relevant Prediction Error Predicts Planning Quality](https://arxiv.org/abs/2609.32322) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model](https://arxiv.org/abs/2611.35702) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-11 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

## Action control and continuous game simulation

Task from survey §8.4.2

| First public | Paper | 4E subcategory |
|---|---|---|
| 2019-11 | **C-SWM** · [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2019-12 | [Leveraging Procedural Generation to Benchmark Reinforcement Learning](https://arxiv.org/abs/1912.01588) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2020-05 | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-12 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-08 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-11 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-08 | [Matrix-game 2.0: An open-source, real-time, and streaming interactive world model](https://arxiv.org/abs/2508.13009) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-04 | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-12 | [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/abs/2612.02452) | [Envision · Simulation](../taxonomy/envision.md#simulation) |

## Game rules and long-term state

Task from survey §8.4.3

| First public | Paper | 4E subcategory |
|---|---|---|
| 2007-07 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2021-07 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-01 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-06 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-10 | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-11 | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-05 | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-06 | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-07 | [AlayaWorld: Interactive Long-Horizon World Modeling – Full Technical Report](https://arxiv.org/abs/2607.18367) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-07 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) · [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-07 | [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/abs/2607.26754) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/abs/2608.13552) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-09 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) · [Envision · Simulation](../taxonomy/envision.md#simulation) · [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-10 | [Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-11 | [FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation](https://arxiv.org/abs/2611.37049) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-11 | [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |

## Encode

| First public | Paper | 4E subcategory |
|---|---|---|
| 2018-03 | [World Models](https://arxiv.org/abs/1803.10122) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2019-11 | **C-SWM** · [Contrastive Learning of Structured World Models](https://arxiv.org/abs/1911.12247) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2019-11 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2020-12 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2021-10 | [DreamerPro: Reconstruction-Free Model-Based Reinforcement Learning with Prototypical Representations](https://arxiv.org/abs/2110.14565) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2022-09 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) · [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2024-08 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2024-10 | [Discrete Codebook World Models for Continuous Control](https://arxiv.org/abs/2503.00653) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2025-01 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2025-09 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Encode · Latent Code](../taxonomy/encode.md#latent-code) |
| 2026-05 | [Identifiable Token Correspondence for World Models](https://arxiv.org/abs/2605.16457) | [Encode · Token Embedding](../taxonomy/encode.md#token-embedding) |
| 2026-09 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | [Encode · Feature Map](../taxonomy/encode.md#feature-map) |

## Envision

| First public | Paper | 4E subcategory |
|---|---|---|
| 2007-07 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2016-12 | [The Predictron: End-To-End Learning and Planning](https://proceedings.mlr.press/v70/silver17a/silver17a.pdf) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2017-07 | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2018-03 | [World Models](https://arxiv.org/abs/1803.10122) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2019-03 | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2019-11 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-05 | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-10 | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-11 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2020-12 | [Causal World Models by Unsupervised Deconfounding of Physical Dynamics](https://arxiv.org/abs/2012.14228) | [Envision · Counterfactual](../taxonomy/envision.md#counterfactual) |
| 2021-07 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2021-10 | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2022-09 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2023-10 | [Learning to Play Atari in a World of Tokens](https://arxiv.org/abs/2406.01361) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2023-10 | [STORM: Efficient Stochastic Transformer based World Models for Reinforcement Learning](https://arxiv.org/abs/2310.09615) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-02 | [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-08 | [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2024-10 | [WorldSimBench: Towards Video Generation Models as World Simulators](https://arxiv.org/abs/2410.18072) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-11 | [Understanding World or Predicting Future? A Comprehensive Survey of World Models](https://doi.org/10.1145/3746449) · Survey or perspective · Function discussed | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2024-12 | [WorldModelBench: Judging Video Generation Models As World Models](https://arxiv.org/abs/2502.20694) · Diagnostic study · Measured capability | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-01 | [VideoWorld: Exploring Knowledge Learning from Unlabeled Videos](https://arxiv.org/abs/2501.09781) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2025-06 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-08 | [Matrix-game 2.0: An open-source, real-time, and streaming interactive world model](https://arxiv.org/abs/2508.13009) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-09 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2025-10 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-07 | [AlayaWorld: Interactive Long-Horizon World Modeling – Full Technical Report](https://arxiv.org/abs/2607.18367) | [Envision · Forecasting](../taxonomy/envision.md#forecasting) |
| 2026-07 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-07 | [StatePlay: State-Aware Game World Models for Mechanics-Consistent Generation](https://arxiv.org/abs/2607.26754) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-08 | [PlayWorld: Benchmarking World Models with Agent Players over Long-Horizon Objectives](https://arxiv.org/abs/2608.13552) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-09 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-10 | [Oneira: From Open-Ended Generation to Open-World Interaction in Video World Models](https://arxiv.org/abs/2610.01614) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-11 | [FANE: Function-Aligned Neural Engine for Rule-Consistent Video Game Simulation](https://arxiv.org/abs/2611.37049) | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-11 | [LongWM-Bench: Benchmarking Persistent and Navigable Worlds over Long-Horizon Interaction](https://arxiv.org/abs/2611.36088) · Diagnostic study · Measured capability | [Envision · Simulation](../taxonomy/envision.md#simulation) |
| 2026-12 | [CohereWorld: Reinforcing Spatial and Long-Horizon Consistency in Interactive World Models](https://arxiv.org/abs/2612.02452) | [Envision · Simulation](../taxonomy/envision.md#simulation) |

## Evoke

| First public | Paper | 4E subcategory |
|---|---|---|
| 2007-07 | [Learning Symbolic Models of Stochastic Domains](https://homes.cs.washington.edu/~lsz/papers/pzk-jair07.pdf) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2021-07 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2023-05 | **RAP** · [Reasoning with Language Model is Planning with World Model](https://arxiv.org/abs/2305.14992) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2025-06 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2025-10 | [Code World Models for General Game Playing](https://proceedings.iclr.cc/paper_files/paper/2026/file/d8a12fde9e72444e1b356e8c37e53753-Paper-Conference.pdf) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2025-10 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2025-11 | **RAWM** · [Efficient Integration of External Knowledge to LLM-based World Models via Retrieval-Augmented Generation and Reinforcement Learning](https://aclanthology.org/2025.findings-emnlp.504/) | [Evoke · Enriching](../taxonomy/evoke.md#enriching) |
| 2026-05 | [Learning to Theorize the World from Observation](https://arxiv.org/abs/2605.03413) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-07 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) · [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |
| 2026-09 | [Programmable World Model](https://arxiv.org/abs/2609.10540) | [Evoke · Reasoning](../taxonomy/evoke.md#reasoning) |
| 2026-11 | **RecWM** · [Reciprocal World Models: Mutual Refinement of Planning and Imagination](https://arxiv.org/abs/2611.41827) | [Evoke · Reflecting](../taxonomy/evoke.md#reflecting) |

## Evaluate

| First public | Paper | 4E subcategory |
|---|---|---|
| 2017-07 | [Value Prediction Network](https://proceedings.neurips.cc/paper/2017/file/ffbd6cbb019a1413183c8d08f2929307-Paper.pdf) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2018-03 | [World Models](https://arxiv.org/abs/1803.10122) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-03 | [Model-Based Reinforcement Learning for Atari](https://arxiv.org/abs/1903.00374) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-08 | [PHYRE: A New Benchmark for Physical Reasoning](https://arxiv.org/abs/1908.05656) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2019-11 | **MuZero** · [Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model](https://arxiv.org/abs/1911.08265) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-12 | **Dreamer** · [Dream to Control: Learning Behaviors by Latent Imagination](https://arxiv.org/abs/1912.01603) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2019-12 | [Leveraging Procedural Generation to Benchmark Reinforcement Learning](https://arxiv.org/abs/1912.01588) · Downstream task benchmark · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2020-05 | [Learning to Simulate Dynamic Environments with GameGAN](https://arxiv.org/abs/2005.12126) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-10 | **DreamerV2** · [Mastering Atari with Discrete World Models](https://arxiv.org/abs/2010.02193) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2020-11 | [The Value Equivalence Principle for Model-Based Reinforcement Learning](https://arxiv.org/abs/2011.03506) · Foundations and theory | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2021-07 | [Human-Level Reinforcement Learning through Theory-Based Modeling, Exploration, and Planning](https://arxiv.org/abs/2107.12544) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2021-10 | **EfficientZero** · [Mastering Atari Games with Limited Data](https://proceedings.neurips.cc/paper_files/paper/2021/file/d5eca8dc3820cad9fe56a3bafda65ca1-Paper.pdf) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2022-09 | **IRIS** · [Transformers are Sample-Efficient World Models](https://arxiv.org/abs/2209.00588) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-01 | **DreamerV3** · [Mastering Diverse Control Tasks through World Models](https://www.nature.com/articles/s41586-025-08744-2) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2023-12 | [Learning Discrete World Models for Heuristic Search](https://rlj.cs.umass.edu/2024/papers/RLJ_RLC_2024_225.pdf) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-02 | [WorldCoder, a Model-Based LLM Agent: Building World Models by Writing Code and Interacting with the Environment](https://proceedings.neurips.cc/paper_files/paper/2024/hash/820c61a0cd419163ccbd2c33b268816e-Abstract-Conference.html) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | **DIAMOND** · [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2024-05 | [Generating Code World Models with Large Language Models Guided by Monte Carlo Tree Search](https://arxiv.org/abs/2405.15383) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2024-06 | [UniZero: Generalized and Efficient Planning with Scalable Latent World Models](https://arxiv.org/abs/2406.10667) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2025-06 | [WorldLLM: Improving LLMs' world modeling using curiosity-driven theory-making](https://arxiv.org/abs/2506.06725) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-09 | [Training Agents Inside of Scalable World Models](https://arxiv.org/abs/2509.24527) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-10 | [Learning Abstractions for Hierarchical Planning in Program-Synthesis Agents](https://arxiv.org/abs/2602.00929) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2025-12 | [Value-guided action planning with JEPA world models](https://arxiv.org/abs/2601.00844) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-03 | [LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels](https://arxiv.org/abs/2603.19312) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-04 | [Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond](https://arxiv.org/abs/2604.22748) · Survey or perspective · Function discussed | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-06 | [Self-Evolving World Models for LLM Agent Planning](https://arxiv.org/abs/2606.30639) | [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-07 | [OPINE-World: Programmatic World Modeling with Ontology-error-Prioritized Interactive Exploration for ARC-AGI-3](https://arxiv.org/abs/2607.01531) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) · [Evaluate · Outer-Loop Self-Improvement](../taxonomy/evaluate.md#outer-loop-self-improvement) |
| 2026-07 | [Valdi: Value Diffusion World Models](https://arxiv.org/abs/2607.00917) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-09 | [Not All Errors Matter: Decision-Relevant Prediction Error Predicts Planning Quality](https://arxiv.org/abs/2609.32322) · Diagnostic study · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [From Watching to Playing: Auto-Playing Video Games with a Self-Constructed Code World Model](https://arxiv.org/abs/2611.35702) | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |
| 2026-11 | [Tiresias: A Benchmark and Agent for Language-Guided Planning with World Models](https://arxiv.org/abs/2611.10392) · Benchmark and method · Measured capability | [Evaluate · Inner-Loop Assessment and Optimization](../taxonomy/evaluate.md#inner-loop-assessment-and-optimization) |

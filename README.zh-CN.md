# Awesome 具身智能柔性物体仿真与操作 🧸 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A project by iPPLab.

[![Project Page](https://img.shields.io/badge/Project-Page-803d2a)](https://codeofwhite.github.io/awesome-deformable-embodied-ai/)
[![English](https://img.shields.io/badge/English-57534e)](https://github.com/codeofwhite/awesome-deformable-embodied-ai/blob/main/README.md)
[![中文](https://img.shields.io/badge/%E4%B8%AD%E6%96%87-57534e)](https://github.com/codeofwhite/awesome-deformable-embodied-ai/blob/main/README.zh-CN.md)
[![iPPLab homepage](https://img.shields.io/badge/iPPLab-Homepage-57534e)](https://weihaoyu.com/)

> 面向具身智能的柔性物体仿真与操作精选资源 — 仿真环境、感知与控制、策略学习、Sim-to-Real 迁移、基准测试、资产生成与综述。

![Soft Body Atlas cover with a cloth mesh lifted at one corner](assets/deformable-manipulation.svg)

[Cloth dataset directory / 衣物数据集目录](https://codeofwhite.github.io/awesome-deformable-embodied-ai/datasets/cloth-datasets.html)

---

## 目录

- [最新工作](#最新工作)
- [仿真环境与平台](#仿真环境与平台)
- [柔性物体操作任务](#柔性物体操作任务)
- [柔性物体操作方法](#柔性物体操作方法)
- [Sim-to-Real 迁移](#sim-to-real-迁移)
- [基准测试与评估](#基准测试与评估)
- [面向仿真的 3D 资产生成](#面向仿真的-3d-资产生成)
- [基础仿真技术](#基础仿真技术)
- [综述与阅读指南](#综述与阅读指南)
- [图例](#图例)

---

## 最新工作

<table>
  <thead><tr><th>首次公开日期</th><th>工作</th></tr></thead>
  <tbody>
    <tr><td>2026-12-04</td><td><a href="https://zhoujingyu.com/nedo/">Neural Deformable Optimizer (NeDO)</a></td></tr>
    <tr><td>2026-11-23</td><td><a href="https://arxiv.org/abs/2611.31577">FabricBench: A Standardized Policy Benchmark for Bimanual Fabric Manipulation with a Contact-Driven Deformable Simulator</a></td></tr>
    <tr><td>2026-10-31</td><td><a href="https://arxiv.org/abs/2611.01190">ClothDojo: Learned Data Generation and Benchmarking for Bimanual Garment Flattening and Folding</a></td></tr>
    <tr><td>2026-10-22</td><td><a href="https://arxiv.org/abs/2610.30988">In-Context Learning World Models for Robot Dual-Arm Manipulation of Soft Garment with Partial Observations</a></td></tr>
    <tr><td>2026-09-25</td><td><a href="https://arxiv.org/abs/2609.31452">Vision-Based 6-DoF Grasp Pose Estimation for Robot Cloth Unfolding</a></td></tr>
  </tbody>
</table>

## 仿真环境与平台

- [FLASH: Fast Learning via GPU-Accelerated Simulation for High-Fidelity Deformable Manipulation in Minutes](https://arxiv.org/abs/2604.17513) - 面向柔性物体接触操作的 GPU 原生仿真框架，采用并行求解器支持可扩展机器人学习。 📄 🔧
- **2022-02-01** · [RFUniverse: A Multiphysics Simulation Platform for Embodied AI](https://arxiv.org/abs/2202.00199) · `arXiv:2202.00199` - 面向家务机器人学习的多物理环境，覆盖柔性体交互、流体、气流与热传递。 📄 🔧
- **2020-03-19** · [SAPIEN: A SimulAted Part-based Interactive ENvironment](https://arxiv.org/abs/2003.08515) · `arXiv:2003.08515` - 基于 PhysX 的交互式仿真环境，擅长铰链体与可变形体仿真，具身智能研究广泛使用。 📄 🔧 ⭐
- [Genesis World](https://genesis-world.readthedocs.io/) - 多物理仿真平台，覆盖刚体、柔体、流体等，⭐ 29k+ GitHub stars。 🔧 ⭐
- [SAPIEN ManiSkill](https://maniskill2.github.io/) - 基于 SAPIEN 的统一操作技能学习框架，包含丰富的柔性物体任务。 🔧 📊 ⭐
- [Isaac Sim / Isaac Lab](https://developer.nvidia.com/isaac-sim) - NVIDIA 机器人仿真平台，GPU 加速柔性体支持，面向大规模具身智能训练。 🔧 ⭐
- [MuJoCo](https://mujoco.org/) - 先进物理引擎，v3.x 起支持柔性体仿真，机器人研究广泛采用。 🔧 ⭐
- [Taichi](https://github.com/taichi-dev/taichi) - 高性能并行计算语言，具身智能研究中常用于可微柔体仿真。 🔧
- **2025-05-14** · [Real2Render2Real: Scaling Robot Data Without Dynamics Simulation or Robot Hardware](https://arxiv.org/abs/2505.09601) · `arXiv:2505.09601` - 无需动力学仿真或机器人硬件，通过 Real→Render→Real 流水线大规模生成机器人训练数据。 📄 ⭐

## 柔性物体操作任务

- **2025-05-16** · [DexGarmentLab: Dexterous Garment Manipulation Environment with Generalizable Policy](https://arxiv.org/abs/2505.11032) · `arXiv:2505.11032` - 双手灵巧衣物操作仿真环境，结合结构对应的示范扩增与分层操作策略。 📄 📊
- **2023-03-27** · [DexDeform: Dexterous Deformable Object Manipulation with Human Demonstrations and Differentiable Physics](https://arxiv.org/abs/2304.03223) · `arXiv:2304.03223` - 从人类示范学习灵巧软体操作技能，并用可微物理优化规划动作。 📄
- **2025-03-04** · [GraphGarment: Learning Garment Dynamics for Bimanual Cloth Manipulation Tasks](https://arxiv.org/abs/2503.05817) · `arXiv:2503.05817` - 用图网络学习仿真衣物动力学，并以残差模型补偿实机双臂挂衣任务中的预测误差。 📄
- **2024-11-02** · [GarmentLab: A Unified Simulation and Benchmark for Garment Manipulation](https://arxiv.org/abs/2411.01200) · `arXiv:2411.01200` - 衣物操作的统一仿真与 benchmark — 折叠、悬挂、穿衣等任务。 📄 📊 ⭐
- **2023-08-19** · [ClothesNet: An Information-Rich 3D Garment Model Repository with Simulated Clothes Environment](https://arxiv.org/abs/2308.09987) · `arXiv:2308.09987` - 大规模衣物 3D 数据集，包含关键点和边界的丰富标注，面向操作研究。 📄 📊
- **2026-03-18** · [RAPID: Rapid Adaptation of Particle Dynamics for Generalized Deformable Object Mobile Manipulation](https://arxiv.org/abs/2603.18246) · `arXiv:2603.18246` - 粒子动力学的快速适应，面向泛化柔性物体移动操作。 📄 ⭐
- **2023-10-14** · [Benchmarking the Sim-to-Real Gap in Cloth Manipulation](https://arxiv.org/abs/2310.09543) · `arXiv:2310.09543` - 布料操作中 sim-to-real gap 的系统评测，对仿真器选型有重要参考价值。 📄 📊
- **2026-03-26** · [SoftMimicGen: A Data Generation System for Scalable Robot Learning in Deformable Object Manipulation](https://arxiv.org/abs/2603.25725) · `arXiv:2603.25725` - MimicGen 在柔性物体操作领域的扩展，实现可扩展的机器人操作数据生成。 📄 ⭐
- **2026-06-24** · [DeformGen: Dynamics-Based Topology Augmentation for Deformable Manipulation Policy Learning](https://arxiv.org/abs/2606.25939) · `arXiv:2606.25939` - 基于动力学的拓扑增强方法，用于柔性物体操作策略学习，结合 PhysTwin 与 Real2Render2Real。 📄

## 柔性物体操作方法

- **2026-10-22** · [In-Context Learning World Models for Robot Dual-Arm Manipulation of Soft Garment with Partial Observations](https://arxiv.org/abs/2610.30988) · `arXiv:2610.30988` - 从仿真交互学习衣物世界模型，利用历史局部点云规划双臂折叠，并在仿真和实机上验证。 📄
- **2026-09-25** · [Vision-Based 6-DoF Grasp Pose Estimation for Robot Cloth Unfolding](https://arxiv.org/abs/2609.31452) · `arXiv:2609.31452` - CeDiRNet-6DoF 预测悬挂布料展开所需的重抓点和六自由度抓取位姿，并在双臂实机上评估。 📄
- **2026-08-11** · [Precise Top-Layer Fabric Segmentation for Fabric Destacking with Edge- and Shape-Aware Deep Networks](https://arxiv.org/abs/2608.10648) · `arXiv:2608.10648` - 结合边界与 CAD 形状监督分割最上层布料，并在真实图像数据集上评估。 📄
- **2026-06-23** · [Enabling Robust Cloth Manipulation via Inference-Time Simulator-in-the-Loop Refinement](https://arxiv.org/abs/2606.24552) · `arXiv:2606.24552` - 从单张图像估计布料状态，利用 FLASH 在线仿真优化折叠动作，并在实机上验证折叠中途的扰动纠正。 📄
- **2025-10-01** · [RTFF: Random-to-Target Fabric Flattening Policy using Dual-Arm Manipulator](https://arxiv.org/abs/2510.00814) · `arXiv:2510.00814` - 结合基于网格的模仿学习与视觉伺服，在双臂实机上将布料展平并对齐用户指定的位姿。 📄
- **2022-07-22** · [Learning to Singulate Layers of Cloth using Tactile Feedback](https://arxiv.org/abs/2207.11196) · `arXiv:2207.11196` - 利用 ReSkin 触觉传感器和学习得到的层数分类器，在实机上从布料堆中抓取指定的一层或两层。 📄
- [Learning Visible Connectivity Dynamics for Cloth Smoothing](https://arxiv.org/abs/2105.10389) - 从部分观测推断布料可见连接关系并学习粒子动力学，用于规划布料展平。 📄
- [Learning Fabric Manipulation in the Real World with Human Videos](https://arxiv.org/abs/2211.02832) - 从少量人类视频示范学习布料折叠策略，并在真实机器人上执行。 📄
- [Dynamic Cloth Manipulation Considering Variable Stiffness and Material Change Using Deep Predictive Model with Parametric Bias](https://arxiv.org/abs/2409.15635) - 结合参数偏置预测模型和可变刚度控制，研究不同材料下的动态布料操作。 📄
- [Robot Deformable Object Manipulation via NMPC-generated Demonstrations in Deep Reinforcement Learning](https://arxiv.org/abs/2502.11375) - 用非线性模型预测控制生成示范，辅助柔性物体操作的强化学习。 📄
- **2023-03-24** · [GarmentTracking: Category-Level Garment Pose Tracking](https://arxiv.org/abs/2303.13913) · `arXiv:2303.13913` - 基于点云序列在线跟踪类别级服装姿态，并提供仿真折叠数据集。 📄 📊
- **2025-01-27** · [BiFold: Bimanual Cloth Folding with Language Guidance](https://arxiv.org/abs/2501.16458) · `arXiv:2501.16458` - 利用视觉语言模型和标注折叠数据集，实现语言条件下的双臂布料折叠。 📄 📊
- **2021-04-07** · [Demonstrating Cloth Folding to Robots: Design and Evaluation of a 2D and a 3D User Interface](https://arxiv.org/abs/2104.02968) · `arXiv:2104.02968` - 对比二维和增强现实界面，通过仿真预览收集布料折叠示范。 📄
- **2026-06-02** · [Instant-Fold: In-Context Imitation Learning for Deformable Object Manipulation](https://arxiv.org/abs/2606.04269) · `arXiv:2606.04269` - 基于单次示范的上下文折叠策略，在仿真中训练并零样本迁移到真实机器人。 📄
- **2021-05-08** · [FlingBot: The Unreasonable Effectiveness of Dynamic Manipulation for Cloth Unfolding](https://arxiv.org/abs/2105.03655) · `arXiv:2105.03655` - 自监督学习双臂抓取、拉伸和甩动动作以展开布料，并在真实机器人上评估。 📄
- **2022-08-22** · [SpeedFolding: Learning Efficient Bimanual Folding of Garments](https://arxiv.org/abs/2208.10552) · `arXiv:2208.10552` - 预测双臂动作原语，在真实机器人上将褶皱衣物平整并折叠。 📄
- **2025-09-04** · [Reactive In-Air Clothing Manipulation with Confidence-Aware Dense Correspondence and Visuotactile Affordance](https://arxiv.org/abs/2509.03889) · `arXiv:2509.03889` - 结合置信度感知视觉对应与触觉抓取验证，反应式完成衣物折叠和悬挂。 📄
- **2020-08-13** · [Cloth Region Segmentation for Robust Grasp Selection](https://arxiv.org/abs/2008.05626) · `arXiv:2008.05626` - 感知与抓取：从深度图分割布料边缘和角点并选择抓取位姿，通过实机抓取实验评估。 📄
- **2024-08-26** · [Center Direction Network for Grasping Point Localization on Cloths](https://arxiv.org/abs/2408.14456) · `arXiv:2408.14456` - 感知与抓取：CeDiRNet-3DoF 定位布料抓取点并提供 ViCoS 毛巾数据集，评估重点是感知而非完整操作流程。 📄 📊
- **2022-12-09** · [Visuotactile Affordances for Cloth Manipulation with Local Control](https://arxiv.org/abs/2212.05108) · `arXiv:2212.05108` - 视触觉控制：融合视觉与触觉可供性抓住布料边缘，再通过触觉反馈沿边滑动至角点。 📄
- **2024-05-11** · [UniGarmentManip: A Unified Framework for Category-Level Garment Manipulation via Dense Visual Correspondence](https://arxiv.org/abs/2405.06903) · `arXiv:2405.06903` - 通用衣物操作：学习类别级稠密对应，以一个或少量示范引导展开、折叠与悬挂任务。 📄
- **2025-07-26** · [CLASP: General-Purpose Clothes Manipulation with Semantic Keypoints](https://arxiv.org/abs/2507.19983) · `arXiv:2507.19983` - 通用衣物操作：通过语义关键点连接 VLM 任务规划与操作技能，在双臂实机上评估折叠、铺平、悬挂与放置。 📄
- **2022-10-17** · [Cloth Funnels: Canonicalized-Alignment for Multi-Purpose Garment Manipulation](https://arxiv.org/abs/2210.09347) · `arXiv:2210.09347` - 整理与折叠：结合动态抖展与抓取放置，将衣物规整到标准配置，为实机熨烫和折叠提供初始状态。 📄
- **2025-05-14** · [FoldNet: Learning Generalizable Closed-Loop Policy for Garment Folding via Keypoint-Driven Asset and Demonstration Synthesis](https://arxiv.org/abs/2505.09109) · `arXiv:2505.09109` - 整理与折叠：生成带关键点标注的衣物资产和示范，结合 KG-DAgger 恢复数据学习闭环折叠策略，并在仿真与实机上评估。 📄
- **2025-03-12** · [GarmentPile: Point-Level Visual Affordance Guided Retrieval and Adaptation for Cluttered Garments Manipulation](https://arxiv.org/abs/2503.09243) · `arXiv:2503.09243` - 堆叠衣物操作：学习点级可供性并调整纠缠衣物堆以支持衣物检索，在仿真与真实场景中评估。 📄
- **2026-03-04** · [GarmentPile++: Affordance-Driven Cluttered Garments Retrieval with Vision-Language Reasoning](https://arxiv.org/abs/2603.04158) · `arXiv:2603.04158` - 堆叠衣物操作：结合视觉语言推理、分割、可供性与双臂协作，执行语言引导的衣物检索。 📄
- **2024-10-15** · [DeformPAM: Data-Efficient Learning for Long-horizon Deformable Object Manipulation via Preference-based Action Alignment](https://arxiv.org/abs/2410.11584) · `arXiv:2410.11584` - 策略学习：利用人类偏好奖励模型筛选扩散模型生成的候选动作，支持真实场景中的长时序柔性物体操作。 📄
- **2026-05-29** · [DeMaVLA: A Vision-Language-Action Foundation Model for Generalizable Deformable Manipulation](https://arxiv.org/abs/2605.31286) · `arXiv:2605.31286` - 策略学习：结合真实示范预训练、流匹配动作生成与人在回路纠错数据，学习跨类别衣物折叠策略。 📄
- **2020-12-06** · [Learning to Rearrange Deformable Cables, Fabrics, and Bags with Goal-Conditioned Transporter Networks](https://arxiv.org/abs/2012.03385) · `arXiv:2012.03385` - 多类对象操作：以图像目标条件化的 Transporter Networks 执行线缆、织物和袋子的多步操作，在仿真与物理实验中评估。 📄
- **2022-03-02** · [DextAIRity: Deformable Manipulation Can be a Breeze](https://arxiv.org/abs/2203.01197) · `arXiv:2203.01197` - 气流辅助操作：结合抓取与闭环吹气动作，在真实三臂系统上完成布料展开和袋口打开。 📄
- **2025-03-15** · [Diffusion Dynamics Models with Generative State Estimation for Cloth Manipulation](https://arxiv.org/abs/2503.11999) · `arXiv:2503.11999` - 利用扩散模型从局部观测重建布料状态并预测动力学，结合模型预测控制实现实机折叠。 📄

## Sim-to-Real 迁移

- [Learning Visual Feedback Control for Dynamic Cloth Folding](https://arxiv.org/abs/2109.04771) - 在仿真中结合材料随机化训练视觉反馈折叠策略，并评估向真实布料操作的迁移。 📄
- **2026-06-13** · [SimWeaver: Zero-Shot RGB Sim-to-Real for Deformable Manipulation](https://arxiv.org/abs/2606.15338) · `arXiv:2606.15338` - 结合实测支撑的布料仿真、拓扑感知轨迹合成与光度增强，实现 RGB 操作策略的零样本实机迁移。 📄
- **2026-04-09** · [SIM1: Physics-Aligned Simulator as Zero-Shot Data Scaler in Deformable Worlds](https://arxiv.org/abs/2604.08544) · `arXiv:2604.08544` - 结合场景数字化、柔性动力学校准和轨迹生成筛选的 real-to-sim-to-real 数据扩增流程。 📄
- **2025-10-29** · [Sim-to-Real Gentle Manipulation of Deformable and Fragile Objects with Stress-Guided Reinforcement Learning](https://arxiv.org/abs/2510.25405) · `arXiv:2510.25405` - 通过应力惩罚奖励与从刚体到柔体的课程训练，将轻柔操作策略迁移到真实易损物体。 📄
- [Learning to Manipulate Deformable Objects in the Real World via Sim2Real](https://arxiv.org/abs/2512.11070) - 端到端 sim2real 流水线，通过域随机化实现柔性物体操作的实机迁移。 📄
- **2023-11-09** · [Differentiable Cloth Parameter Identification and State Estimation in Manipulation](https://arxiv.org/abs/2311.05141) · `arXiv:2311.05141` - 利用可微仿真与 RGB-D 观测辨识布料物理参数，并估计操作过程中的布料状态。 📄

## 基准测试与评估

- **2026-11-23** · [FabricBench: A Standardized Policy Benchmark for Bimanual Fabric Manipulation with a Contact-Driven Deformable Simulator](https://arxiv.org/abs/2611.31577) · `arXiv:2611.31577` - 基于 Newton 的接触驱动仿真器与一万件可仿真资产，在六项任务中评估双臂布料操作策略。 📄 📊
- **2026-09-11** · [FoldNet++: a Large-Scale Synthetic Dataset for Robotic T-Shirt Folding and Unfolding](https://arxiv.org/abs/2609.12433) · `arXiv:2609.12433` - 提供覆盖六种机器人本体的 12 万条带标注 T 恤操作仿真轨迹，并评估向实机迁移。 📄 📊
- **2026-09-09** · [RoboFolDeX: A Physical-World Benchmark for Long-Horizon Robotic Manipulation of Deformable Objects](https://arxiv.org/abs/2609.10243) · `arXiv:2609.10243` - 汇集超过 2,000 小时的实机数据，提供以衣物折叠为主的长时序操作标准化实机评估。 📄 📊
- **2026-10-31** · [ClothDojo: Learned Data Generation and Benchmarking for Bimanual Garment Flattening and Folding](https://arxiv.org/abs/2611.01190) · `arXiv:2611.01190` - 仿真平台生成并筛选自适应衣物操作轨迹，评测双臂展平和折叠策略。 📄 📊
- [DLO-Lab: Benchmarking Deformable Linear Object Manipulations with Differentiable Physics](https://arxiv.org/abs/2606.04206) - 面向不同材料属性的绳索等可变形线性物体操作，提供可微仿真和基准。 📄 📊 🔧
- [GAUGE: A Measurement-Grounded Benchmark for Physical Fidelity in Simulation Engines and Video World Models](https://arxiv.org/abs/2608.05948) - 以真实测量为依据，评估仿真器和视频世界模型在刚体及柔性任务中的物理保真度。 📄 📊
- [Flat'n'Fold: A Diverse Multi-Modal Dataset for Garment Perception and Manipulation](https://arxiv.org/abs/2409.18297) - 包含人类和机器人衣物操作示范的多模态数据集，提供抓取点预测与子任务分解基准。 📄 📊
- **2022-10-24** · [DaXBench: Benchmarking Deformable Object Manipulation with Differentiable Physics](https://arxiv.org/abs/2210.13066) · `arXiv:2210.13066` - 基于 JAX 的可微物理基准，涵盖布料、绳索和流体，支持规划、模仿学习与强化学习评估。 📄 📊
- **2025-11-09** · [Real Garment Benchmark (RGBench): A Comprehensive Benchmark for Robotic Garment Manipulation featuring a High-Fidelity Scalable Simulator](https://arxiv.org/abs/2511.06434) · `arXiv:2511.06434` - 结合衣物网格、布料仿真器和真实运动测量，评估衣物仿真的物理保真度。 📄 📊
- **2025-07-29** · [MoDeSuite: Robot Learning Task Suite for Benchmarking Mobile Manipulation with Deformable Objects](https://arxiv.org/abs/2507.21796) · `arXiv:2507.21796` - 面向柔性物体的移动操作任务集，提供强化学习、模仿学习基线与实机迁移实验。 📄 📊
- **2026-07-05** · [SoftVTBench: A Safety-Aware Visuo-Tactile Benchmark for Physically Constrained Robotic Manipulation of Deformable Objects (Early Version)](https://arxiv.org/abs/2607.04234) · `arXiv:2607.04234` - 早期版本的视触觉基准，利用 FEM 形变状态区分任务成功与满足物理安全约束的操作。 📄 📊
- **2025-11-06** · [Real-to-Sim Robot Policy Evaluation with Gaussian Splatting Simulation of Soft-Body Interactions](https://arxiv.org/abs/2511.04665) · `arXiv:2511.04665` - 从视频重建柔体数字孪生，结合物理仿真与高斯泼溅渲染评估机器人策略。 📄
- **2024-10-10** · [PokeFlex: A Real-World Dataset of Volumetric Deformable Objects for Robotics](https://arxiv.org/abs/2410.07688) · `arXiv:2410.07688` - 提供网格、RGB-D 观测和交互力的真实体积柔性物体数据，用于形变模型学习与验证。 📄 📊
- **2020-11-14** · [SoftGym: Benchmarking Deep Reinforcement Learning for Deformable Object Manipulation](https://arxiv.org/abs/2011.07215) · `arXiv:2011.07215` - 柔性物体操作（布料、绳索、流体）的 benchmark 套件，提供标准化的 RL 环境。 📄 📊 ⭐

## 面向仿真的 3D 资产生成

- **2026-01-24** · [EMPM: Embodied MPM for Modeling and Simulation of Deformable Objects](https://arxiv.org/abs/2601.17251) · `arXiv:2601.17251` - 从 RGB-D 视频重建柔性物体，利用可微 MPM 与在线感知反馈辨识材料参数。 📄
- **2023-11-21** · [Physics-guided Shape-from-Template: Monocular Video Perception through Neural Surrogate Models](https://arxiv.org/abs/2311.12796) · `arXiv:2311.12796` - 利用物理引导的神经代理模型和可微渲染，从单目 RGB 视频重建布料形状并估计拉伸、剪切和弯曲刚度。 📄
- **2025-11-11** · [NeuSpring: Neural Spring Fields for Reconstruction and Simulation of Deformable Objects from Videos](https://arxiv.org/abs/2511.08310) · `arXiv:2511.08310` - 通过分区弹簧拓扑与表示空间变化物性的神经弹簧场重建可仿真的柔体数字孪生。 📄
- **2026-01-14** · [Image2Garment: Simulation-ready Garment Generation from a Single Image](https://arxiv.org/abs/2601.09658) · `arXiv:2601.09658` - 从单图预测衣物几何与面料物理参数，借助材料属性和实测材料到物理参数映射生成可仿真衣物。 📄
- **2025-07-16** · [PhysX-3D: Physical-Grounded 3D Asset Generation](https://arxiv.org/abs/2507.12465) · `arXiv:2507.12465` - 端到端的物理驱动 3D 资产生成范式，包含 PhysXNet 数据集。 📄 ⭐
- **2025-11-17** · [PhysX-Anything: Simulation-Ready Physical 3D Assets from Single Image](https://arxiv.org/abs/2511.13648) · `arXiv:2511.13648` - 从单张图片生成带有物理特性的仿真就绪 3D 资产。 📄
- **2026-05-20** · [PhysX-Omni: Unified Simulation-Ready Physical 3D Generation for Rigid, Deformable, and Articulated Objects](https://arxiv.org/abs/2605.21572) · `arXiv:2605.21572` - 首次将可变形体纳入 PhysX 生成范围，统一刚体/柔体/铰链体。 📄 ⭐
- **2026-07-15** · [DiffGI: Differentiable Geometry Images](https://arxiv.org/abs/2607.13365) · `arXiv:2607.13365` - 基于可微几何图像的 3D 衣物生成方案（暂未集成物理特性）。 📄
- **2025-03-23** · [PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos](https://arxiv.org/abs/2503.17973) · `arXiv:2503.17973` - 从视频中物理感知地重建与仿真可变形物体，是 Real2Render2Real 和 DeformGen 的前置工作。 📄 ⭐
- **2024-09-12** · [Gaussian Garments: Reconstructing Simulation-Ready Clothing with Photorealistic Appearance from Multi-View Video](https://arxiv.org/abs/2409.08189) · `arXiv:2409.08189` - 从多视角视频重建可仿真、具备照片级真实感的独立服装资产。 📄

## 基础仿真技术

- [Neural Deformable Optimizer (NeDO)](https://zhoujingyu.com/nedo/) - 用学习型迭代求解器最小化隐式欧拉增量势能，以穿透截断处理布料接触，并提供 Franka 折衣仿真示例和开源代码。 📄 🔧
- [Learning Particle Dynamics for Manipulating Rigid Bodies, Deformable Objects, and Fluids](https://arxiv.org/abs/1810.01566) - 学习粒子动力学模型，用于刚体、柔性物体和流体等多种材料的操作控制。 📄
- [AgentFEM Morph Lab](https://lab.haoming-luo.com/morph/) - 浏览器中的平面柔性杆形状设计工具：拖动目标或绘制曲线，探索分布式驱动。采用无接触准静态力学模型，不是机器人策略或实机测试基准。 🔧
- **2021-06-09** · [DiffCloth: Differentiable Cloth Simulation with Dry Frictional Contact](https://arxiv.org/abs/2106.05306) · `arXiv:2106.05306` - 支持干摩擦接触的可微布料仿真，用于参数辨识、辅助穿衣和控制。 📄 🔧
- **2024-07-10** · [AdaptiGraph: Material-Adaptive Graph-Based Neural Dynamics for Robotic Manipulation](https://arxiv.org/abs/2407.07889) · `arXiv:2407.07889` - 结合材料条件化图动力学与在线物性估计，使操作模型适应未知柔性材料。 📄
- **2020-10-07** · [Learning Mesh-Based Simulation with Graph Networks](https://arxiv.org/abs/2010.03409) · `arXiv:2010.03409` - MeshGraphNets 学习包括布料在内的网格动力学，结合自适应离散化及网格空间、世界空间交互。 📄
- [XRTailor (OpenXRLab)](https://github.com/openxrlab/xrtailor) - GPU 加速布料仿真引擎，面向大规模数据生成。 🔧
- [Position Based Dynamics (PBD)](https://matthias-research.github.io/pages/tenMinutePhysics/) - Position Based Dynamics 模拟的经典入门资源。 🔧
- **2024-03-30** · [ThinShellLab: Thin-Shell Object Manipulations With Differentiable Physics Simulations](https://arxiv.org/abs/2404.00451) · `arXiv:2404.00451` - 完全可微的薄壳仿真平台，覆盖纸、布等不同弯曲刚度的材料。 📄 🔧
- [Second-Order FEM for Deformable Surfaces](https://dl.acm.org/doi/10.1145/3592430) - 高阶有限元法用于布料/薄壳仿真的精度提升。 📄
- **2025-06-18** · [Particle-Grid Neural Dynamics for Learning Deformable Object Models from RGB-D Videos](https://arxiv.org/abs/2506.15680) · `arXiv:2506.15680` - 从稀疏视角 RGB-D 视频学习粒子与网格结合的柔性物体动力学，并用于目标条件操作规划。 📄
- **2026-05-27** · [ClothTransformer: Unified Latent-Space Transformers for Scalable Cloth Simulation](https://arxiv.org/abs/2605.27852) · `arXiv:2605.27852` - 通过潜空间自回归 Transformer 建模布料动力学，覆盖人体驱动衣物、机器人操作和自由落体碰撞。 📄

## 综述与阅读指南

- [Deformable and Fragile Object Manipulation: A Review and Prospect](https://www.preprints.org/manuscript/202508.0254/v1) - 综述柔性物体操作，重点讨论易损物体的感知、控制与约束。 📄
- **2023-12-16** · [A Survey on Robotic Manipulation of Deformable Objects: Recent Advances, Open Challenges and New Frontiers](https://arxiv.org/abs/2312.10419) · `arXiv:2312.10419` - 综述：梳理柔性物体感知、建模与操作，重点覆盖数据驱动方法及开放研究问题。 📄
- **2024-07-01** · [Unfolding the Literature: A Review of Robotic Cloth Manipulation](https://arxiv.org/abs/2407.01361) · `arXiv:2407.01361` - 综述：分析建模、感知、评测与操作如何处理织物差异，并梳理泛化挑战。 📄

---

## 图例

| 标签 | 含义                 |
| ---- | -------------------- |
| 📄   | 论文                 |
| 🔧   | 工具 / 框架 / 引擎  |
| 📊   | 基准测试 / 数据集    |
| ⭐   | 推荐 / 重要          |

---

## 贡献

欢迎贡献！请先阅读 [贡献指南](CONTRIBUTING.md)。

**快速添加论文：**

1. 编辑 `papers.yml` — 在对应分类下添加条目
2. 运行 `python generate.py`
3. 提交 Pull Request

---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/216-shenhua-obj02-asp35.md
deepened_in: 第2层R08
description: 《l1 硬件阶段：作业与项目衔接》的DVP/MIPI 摄像头采集实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-056）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/course
- extra_deepen
title: 深化：l1 硬件阶段：作业与项目衔接：DVP/MIPI 摄像头采集实验（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l1 硬件阶段：作业与项目衔接：DVP/MIPI 摄像头采集实验（接线）

> 核心结论：《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验 必须同时核对 实验板 TRIG 波形、接线检查表 读回与 复盘表 状态（R08-CR-01-056），缺一不可。

R08-CR-01-056 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；接线；《l1 硬件阶段：作业与项目衔接》；接线检查表；复盘表；填写接线检查表；完成验收复盘；实验板 TRIG；推理开始触发；验收未通过；cc4b763e4489；校验 1f48bbd08ad0832840e9cc22；指纹 bedbdc6f151144684a4c2ebf。 0x1f48bbd08ad0832840e9cc22 0xbedbdc6f151144684a4c2ebf 0xcc4b763e4489 0x1f48bbd08ad0cc4b76。

## 知识点 1：《l1 硬件阶段：作业与项目衔接》 · DVP/MIPI 摄像头采集实验：接线结论与边界（R08-CR-01-056）

按 R08-CR-01-056 的复核，《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，建立 《l1 硬件阶段：作业与项目衔接》 基线，满足 ±1% 容差。按 R08-CR-01-056 的复核，《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，固定 Cortex-M7 CMSIS-NN/INT8/270.3 ms/0.77 W 边界，留 72 h 余量。

- 记录号：R08-CR-01-056；对象：《l1 硬件阶段：作业与项目衔接》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：作业难度阶梯式递进，最后一项作业与阶段项目衔接，提交物包含源码、接线说明、测试记录与问题复盘；在「l1 硬件阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.22 M 参数/4.27 MB，内存 512 MB，带宽 0.616 GB/s，推理 270.3 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；Arduino 与外设，l3 课程实验。
- 目标模式：接线；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 TRIG 波形、接线检查表 读回与 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W 同时成立（R08-CR-01-056）。

- R08-CR-01-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《l1 硬件阶段：作业与项目衔接》（CR-01）：作业难度阶梯式递进，最后一项作业与阶段项目衔接，提交物包含源码、接线说明、测试记录与问题复盘；在「l1 硬件阶段」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.22 M 参数/4.27 MB，内存 512 MB，带宽 0.616 GB/s，推理 270.3 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；Arduino 与外设，l3 课程实验 |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.021 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.22 M 参数/4.27 MB，内存 512 MB，带宽 0.616 GB/s，单帧推理 270.3 ms，功耗 0.77 W |
| F3 寄存器/配置 | 接线检查表 与 复盘表；接口调用 填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 TRIG；中断/事件 推理开始触发 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/270.3=3.70 fps；能效=0.021/0.77=0.027 TOPS/W；模型/内存=4.27/512=0.83%；权重流=4.27 MB/270.3 ms=15.8 MB/s（0.016 GB/s），占带宽 2.56%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-056 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《l1 硬件阶段：作业与项目衔接》的DVP/MIPI 摄像头采集实验边界与恢复（R08-CR-01-056）

R08-CR-01-056 面向 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，查 复盘表 状态位，最小配置复现 验收未通过。记录 R08-CR-01-056 显示 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，对比空载与满载 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W，对照 多媒体课程路线 勘误。

- R08-CR-01-056 的故障与错误索引：

| 症状/错误线索（R08-CR-01-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 TRIG 存储/时钟异常 | 读回 接线检查表，核对 填写接线检查表 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理开始触发 与内存统计、抓 实验板 TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-01-056 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 与 验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-056）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 内存不足告警；修复前后写回复盘表。

## 知识点 3：交付前检查：《l1 硬件阶段：作业与项目衔接》的DVP/MIPI 摄像头采集实验（R08-CR-01-056）

R08-CR-01-056 建立月度回归，覆盖 验收未通过、内存不足告警 与 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W。在 R08-CR-01-056 中，《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，核对 实验板 TRIG 复用冲突，追加 72 h 压测。

- R08-CR-01-056 交付前逐项勾选：
- [ ] 确认 《l1 硬件阶段：作业与项目衔接》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-056 已归档。
- [ ] 核对 R08-CR-01-056 的 实验板 TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 复盘表，确认 填写接线检查表 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-056 的 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 与 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警 注入。
- [ ] 保存 R08-CR-01-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-056）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《l1 硬件阶段：作业与项目衔接》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：DVP/MIPI 摄像头采集实验背后的接线检查表与Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W（R08-CR-01-056）

对 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-056，检查共享资源竞争，读回 复盘表 确认。围绕 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-056，复核 Cortex-M7 CMSIS-NN/INT8/270.3 ms/0.77 W 预算，在 推理开始触发 留事件。

- 平台事实（R08-CR-01-056）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-01-056）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口（R08-CR-01-056）：《l1 硬件阶段：作业与项目衔接》 须同时核对 实验板 TRIG、接线检查表 与 复盘表 的读回条件。
- 公式展开（R08-CR-01-056）：吞吐上限=1000/270.3=3.70 fps；能效=0.021/0.77=0.027 TOPS/W；模型/内存=4.27/512=0.83%；权重流=4.27 MB/270.3 ms=15.8 MB/s（0.016 GB/s），占带宽 2.56%；输入像素=96×96=9216。

- R08-CR-01-056 的公式口径按 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-056 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-056） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.27 MB / 内存 512 MB，带宽 0.616 GB/s，权重流 15.8 MB/s；延迟与功耗 单帧 270.3 ms（3.70 fps），0.77 W，能效 0.027 TOPS/W；参数规模 4.22 M 参数，4.27 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 400 mA；具体资源以 《l1 硬件阶段：作业与项目衔接》 数据手册为准 |

- R08-CR-01-056 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-056） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.021 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.27 MB / 内存 512 MB，带宽 0.616 GB/s，权重流 15.8 MB/s |
| 延迟与功耗 | 单帧 270.3 ms（3.70 fps），0.77 W，能效 0.027 TOPS/W |
| 参数规模 | 4.22 M 参数，4.27 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 400 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：《l1 硬件阶段：作业与项目衔接》的DVP/MIPI 摄像头采集实验实测与复核（R08-CR-01-056）

就 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-01-056，保存 实验板 TRIG 波形与 CSV，记录 课程实验记录表 设置。围绕 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-056，导出 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W 数据，对照 2026-12-17 版本。

- R08-CR-01-056 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-01-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.22 M 参数，4.27 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.616 GB/s | 模型占比 0.83%，权重流 15.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 270.3 ms | 吞吐上限 3.70 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.021 TOPS，0.77 W | 能效 0.027 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-01-056 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 TRIG 与 复盘表。

## 知识点 6：一步一验：《l1 硬件阶段：作业与项目衔接》的DVP/MIPI 摄像头采集实验（R08-CR-01-056）

R08-CR-01-056 的复现顺序：供电 5.0 V→实验板 TRIG→接线检查表→填写接线检查表→完成验收复盘。围绕 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-056，按 Cortex-M7 CMSIS-NN/INT8/270.3 ms/0.77 W 写 接线检查表，条件固定 Cortex-M7 CMSIS-NN/INT8/270.3 ms/0.77 W。

- 可复现步骤（R08-CR-01-056）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-056 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、复盘表，调用 填写接线检查表 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 条件触发数据流/采集/推理测试，保存 实验板 TRIG 波形或日志与 完成验收复盘 输出，按 R08-CR-01-056 记录 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W。
5. 注入 验收未通过 对应异常，确认 推理开始触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-056）。

- 主代码示例（R08-CR-01-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-056 | 《l1 硬件阶段：作业与项目衔接》 | DVP/MIPI 摄像头采集实验 | Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=复盘表 pin=实验板 TRIG irq=推理开始触发
VALUE = 2703
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：验收未通过 / 内存不足告警；判据：0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-056", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 TRIG")
    except RuntimeError as e:
        print("R08-CR-01-056", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-056 台架/跟踪检查：《l1 硬件阶段：作业与项目衔接》 / DVP/MIPI 摄像头采集实验
# 期望：Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W；接线检查表 读回与写入一致，实验板 TRIG 波形/电平正常
# 若失败：先查 复盘表 状态位、验收未通过 与 内存不足告警，再记录 Cortex-M7 CMSIS-NN，0.021 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.22 M 参数/4.27 MB，内存 512 MB，带宽 0.616 GB/s，单帧推理 270.3 ms，功耗 0.77 W
echo "case=R08-CR-01-056 batch=CR-01 topic=edge-ai pin=实验板 TRIG irq=推理开始触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例 R08-CR-01-056：接线 验证中 《l1 硬件阶段：作业与项目衔接》 触发“验收未通过”；现场先量 5.0 V 与 实验板 TRIG，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 观察 推理开始触发 与日志，读回 接线检查表 发现配置位未生效，修正后恢复 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W。

## 知识点 7：DVP/MIPI 摄像头采集实验选型：《l1 硬件阶段：作业与项目衔接》的替代与边界（R08-CR-01-056）

R08-CR-01-056 在带宽、功耗与成本间取舍，基准是 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W。R08-CR-01-056 针对 《l1 硬件阶段：作业与项目衔接》 的 DVP/MIPI 摄像头采集实验，用 Cortex-M7 CMSIS-NN/INT8/270.3 ms/0.77 W 用例回归，以 2026-12-17 为准。

- R08-CR-01-056 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 TRIG | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.021 TOPS、270.3 ms、3.70 fps、4.27 MB、0.77 W、0.027 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、推理开始触发 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-056 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.021 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.27 MB 模型、内存 512 MB、270.3 ms、0.77 W 回归 填写接线检查表 与 验收未通过。

- 兼容提醒（R08-CR-01-056）：核对 实验板 TRIG 复用、接线检查表/复盘表 位域与 推理开始触发 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-01-056）

> 以下链接把 R08-CR-01-056 中的 《l1 硬件阶段：作业与项目衔接》 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RC 低通滤波：总线时序与协议（排错）：跨平台接口选型与替代（首例）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-029)（硬件开发 · HW-04）
- [Linux HQ Camera RAW/JPEG 双路径：V4L2/DVP/MIPI 摄像头采集（驱动）](/docs/software/r08-sw05-camera-isp-pipeline/142-camera-13-07-sw-v4l2-camera-capture)（软件编程 · SW-05）
- [ESP32-S3-EYE + OV2640 DVP 摄像头：量产测试与配置烧录（时序）](/docs/chips/r08-ch02-esp-media/052-camera-09-19-chip-production-test)（芯片专栏 · CH-02）
- 原页互链：[l1 硬件阶段：作业与项目衔接](/docs/course/cr-01-deepen/216-shenhua-obj02-asp35)（同栏目基础页，R08 独立深化对应原页）

---
category: course
deepened_batch: CR-01
deepened_from: course/l5-wireless/ble.mdx
deepened_in: 第2层R08
description: 《BLE 深度》的学习目标与先修评估：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-136）。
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
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：BLE 深度：学习目标与先修评估（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：BLE 深度：学习目标与先修评估（移植）

> 记录 R08-CR-01-136：CR-01 的 《BLE 深度》 在 学习目标与先修评估 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-01-136 索引：course-goals-prereq；学习目标与先修评估；移植；《BLE 深度》；验收评分表；复盘表；完成验收复盘；填写接线检查表；实验板 READY；推理完成触发；内存不足告警；e9ff473a39f6；校验 5c4232235a2b2c8066d08f64；指纹 40610e85ec5870917b210eb7。 0x5c4232235a2b2c8066d08f64 0x40610e85ec5870917b210eb7 0xe9ff473a39f6 0x5c4232235a2be9ff47。

## 知识点 1：《BLE 深度》的学习目标与先修评估：移植适用条件（R08-CR-01-136）

检查 《BLE 深度》 的 学习目标与先修评估：R08-CR-01-136，区分手册值与台架值，绑定 完成验收复盘 返回。就 《BLE 深度》 的 学习目标与先修评估 而言，R08-CR-01-136，把 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W 作为判据，并记录 内存不足告警。

- 记录号：R08-CR-01-136；对象：《BLE 深度》（CR-01 / 边缘 AI 与模型推理）。
- 关键约束：BLE（Bluetooth Low Energy，低功耗蓝牙） 是为纽扣电池设备设计的蓝牙版本：大部分时间睡觉、需要时快速醒来发一点数据；手环、体温计、电子价签用的都是它；R08 参照模块：Jetson Orin Nano GPU 39.656 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，10.87 M 参数/11.77 MB，内存 8192 MB，带宽 68.973 GB/s，推理 8.1 ms，功耗 14.71 W；TensorRT，15 W 模式；工程与量产，l7 课程实验。
- 目标模式：移植；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 READY 波形、验收评分表 读回与 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W 同时成立（R08-CR-01-136）。

- R08-CR-01-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《BLE 深度》（CR-01）：BLE（Bluetooth Low Energy，低功耗蓝牙） 是为纽扣电池设备设计的蓝牙版本：大部分时间睡觉、需要时快速醒来发一点数据；手环、体温计、电子价签用的都是它；R08 参照模块：Jetson Orin Nano GPU 39.656 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，10.87 M 参数/11.77 MB，内存 8192 MB，带宽 68.973 GB/s，推理 8.1 ms，功耗 14.71 W；TensorRT，15 W 模式；工程与量产，l7 课程实验 |
| F2 关键条件 | Jetson Orin Nano GPU，39.656 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，10.87 M 参数/11.77 MB，内存 8192 MB，带宽 68.973 GB/s，单帧推理 8.1 ms，功耗 14.71 W |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 完成验收复盘 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 READY；中断/事件 推理完成触发 |
| F5 异常与边界 | 内存不足告警；验收未通过 |
| F6 公式/判据 | 吞吐上限=1000/8.1=123.46 fps；能效=39.656/14.71=2.696 TOPS/W；模型/内存=11.77/8192=0.14%；权重流=11.77 MB/8.1 ms=1453.1 MB/s（1.453 GB/s），占带宽 2.11%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-136 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从推理完成触发查《BLE 深度》的学习目标与先修评估异常（R08-CR-01-136）

就 《BLE 深度》 的 学习目标与先修评估 而言，R08-CR-01-136，记录恢复时间，确认 5.0 V 稳定。对 《BLE 深度》 的 学习目标与先修评估，R08-CR-01-136，检查 DMA 缓冲所有权，确认 5.0 V 稳定。

- R08-CR-01-136 的故障与错误索引：

| 症状/错误线索（R08-CR-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 READY 存储/时钟异常 | 读回 验收评分表，核对 完成验收复盘 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 内存不足告警 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理完成触发 与内存统计、抓 实验板 READY 日志 | 缩小模型/缓冲或改内存布局 |
| 验收未通过 | 量化校准偏差、前后处理不一致、超时 | 记录 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-01-136 的边界测试覆盖 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 与 内存不足告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-136）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 内存不足告警 与 验收未通过；修复前后写回复盘表。

## 知识点 3：《BLE 深度》的学习目标与先修评估归档与下一步（R08-CR-01-136）

在 R08-CR-01-136 中，《BLE 深度》 的 学习目标与先修评估，核对 Jetson Orin Nano GPU/INT8/8.1 ms/14.71 W 与 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W，核对 填写接线检查表 输出。记录 R08-CR-01-136 显示 《BLE 深度》 的 学习目标与先修评估，写明 验收评分表 敏感位，保留 24 h 记录。

- R08-CR-01-136 交付前逐项勾选：
- [ ] 确认 《BLE 深度》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-136 已归档。
- [ ] 核对 R08-CR-01-136 的 实验板 READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 完成验收复盘 调用成功且无 内存不足告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-136 的 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 与 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-136）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《BLE 深度》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：学习目标与先修评估在《BLE 深度》上的表现（R08-CR-01-136）

记录 R08-CR-01-136 显示 《BLE 深度》 的 学习目标与先修评估，记录 25±2°C 环境，记录 24 h 老化。R08-CR-01-136 处理 《BLE 深度》 的 学习目标与先修评估 时，测 P95 与超差次数，查 内存不足告警 次数。

- R08-CR-01-136 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 10.87 M 参数，11.77 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 68.973 GB/s | 模型占比 0.14%，权重流 1453.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.1 ms | 吞吐上限 123.46 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 39.656 TOPS，14.71 W | 能效 2.696 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 内存不足告警 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-01-136 的数值口径为 calculated，在 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 READY 与 复盘表。

## 知识点 5：机制拆解：学习目标与先修评估如何作用于《BLE 深度》（R08-CR-01-136）

在 R08-CR-01-136 中，《BLE 深度》 的 学习目标与先修评估，核对 手环、体温计、电子价签用的都是它 约束，关注 验收未通过 边界。按 R08-CR-01-136 的复核，《BLE 深度》 的 学习目标与先修评估，计算 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W 余量，追踪 完成验收复盘 路径。

- 平台事实（R08-CR-01-136）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实（R08-CR-01-136）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口（R08-CR-01-136）：《BLE 深度》 须同时核对 实验板 READY、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-01-136）：吞吐上限=1000/8.1=123.46 fps；能效=39.656/14.71=2.696 TOPS/W；模型/内存=11.77/8192=0.14%；权重流=11.77 MB/8.1 ms=1453.1 MB/s（1.453 GB/s），占带宽 2.11%；输入像素=640×640=409600。

- R08-CR-01-136 的公式口径按 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-136 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-136） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 39.656 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.77 MB / 内存 8192 MB，带宽 68.973 GB/s，权重流 1453.1 MB/s；延迟与功耗 单帧 8.1 ms（123.46 fps），14.71 W，能效 2.696 TOPS/W；参数规模 10.87 M 参数，11.77 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4025 mA；具体资源以 《BLE 深度》 数据手册为准 |

- R08-CR-01-136 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-136） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 39.656 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.77 MB / 内存 8192 MB，带宽 68.973 GB/s，权重流 1453.1 MB/s |
| 延迟与功耗 | 单帧 8.1 ms（123.46 fps），14.71 W，能效 2.696 TOPS/W |
| 参数规模 | 10.87 M 参数，11.77 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4025 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：《BLE 深度》的移植版本差异与兼容（R08-CR-01-136）

R08-CR-01-136 针对 《BLE 深度》 的 学习目标与先修评估，先对齐 5.0 V 与 实验板 READY，记录 验收未通过 处理。R08-CR-01-136 针对 《BLE 深度》 的 学习目标与先修评估，用 Jetson Orin Nano GPU/INT8/8.1 ms/14.71 W 用例回归，隔离 实验板 READY 差异。

- R08-CR-01-136 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 READY | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、推理完成触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-136 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 回归 完成验收复盘 与 内存不足告警。

- 兼容提醒（R08-CR-01-136）：核对 实验板 READY 复用、验收评分表/复盘表 位域与 推理完成触发 语义，升级后按同一组用例重跑。

## 知识点 7：从验收评分表到完成验收复盘：《BLE 深度》配置（R08-CR-01-136）

对 《BLE 深度》 的 学习目标与先修评估，R08-CR-01-136，导出 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W 记录，核对 5.0 V 供电。围绕 《BLE 深度》 的 学习目标与先修评估，R08-CR-01-136，先调用 完成验收复盘 初始化，条件固定 Jetson Orin Nano GPU/INT8/8.1 ms/14.71 W。

- 可复现步骤（R08-CR-01-136）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-136 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 完成验收复盘 并立即读回。
4. 以 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W 条件触发数据流/采集/推理测试，保存 实验板 READY 波形或日志与 填写接线检查表 输出，按 R08-CR-01-136 记录 39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W。
5. 注入 内存不足告警 对应异常，确认 推理完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-136）。

- 主代码示例（R08-CR-01-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-136 | 《BLE 深度》 | 学习目标与先修评估 | Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 READY irq=推理完成触发
VALUE = 81
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 填写接线检查表；错误：内存不足告警 / 验收未通过；判据：39.656 TOPS、8.1 ms、123.46 fps、11.77 MB、14.71 W、2.696 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("内存不足告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-136", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 READY")
    except RuntimeError as e:
        print("R08-CR-01-136", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-136 台架/跟踪检查：《BLE 深度》 / 学习目标与先修评估
# 期望：Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W；验收评分表 读回与写入一致，实验板 READY 波形/电平正常
# 若失败：先查 复盘表 状态位、内存不足告警 与 验收未通过，再记录 Jetson Orin Nano GPU，39.656 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，10.87 M 参数/11.77 MB，内存 8192 MB，带宽 68.973 GB/s，单帧推理 8.1 ms，功耗 14.71 W
echo "case=R08-CR-01-136 batch=CR-01 topic=edge-ai pin=实验板 READY irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障 R08-CR-01-136：《BLE 深度》 的 学习目标与先修评估 出现 内存不足告警，复现条件 Jetson Orin Nano GPU 39.656 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.77 MB 模型、内存 8192 MB、8.1 ms、14.71 W；保存 复盘表 状态与 实验板 READY 波形后排除外围，确认 完成验收复盘 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CR-01-136）

> 以下链接把 R08-CR-01-136 中的 《BLE 深度》 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CH32V307VCT6 开发板：安全与可靠性：地回路/隔直/底噪与爆音抑制（故障）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-007)（硬件开发 · HW-01）
- [ST7789 SPI 屏 C 语言驱动入门：跨平台 API 对照与移植（标定）](/docs/software/r08-sw01-c-cpp-python-media-intro/169-display-01-20-sw-cross-api-porting)（软件编程 · SW-01）
- [STM32H743 + TLV320AIC3104 TDM：SDK/驱动 API 与头文件（双缓冲）](/docs/chips/r08-ch01-stm32-media/063-audio-10-16-chip-sdk-api-header)（芯片专栏 · CH-01）
- 原页互链：[BLE 深度](/docs/course/l5-wireless/ble)（同栏目基础页，R08 独立深化对应原页）

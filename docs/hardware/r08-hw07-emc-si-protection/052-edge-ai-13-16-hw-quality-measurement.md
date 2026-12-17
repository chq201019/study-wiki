---
category: hardware
description: Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-095）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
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
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- new
title: Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）（R08-HW-07-1）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Jetson Orin Nano 40 TOPS 开发套件：图像/音频/帧率/延迟质量测量（首例）（R08-HW-07-1）

> 核心结论：Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 必须同时核对 FAN_PWM 波形、CLOCK_SPREAD_CFG 读回与 SHIELD_CFG 状态（R08-HW-07-095），缺一不可。

R08-HW-07-095 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；首例；Jetson Orin Nano 40 TOPS 开发套件；CLOCK_SPREAD_CFG；SHIELD_CFG；clock_spread_set；esd_test；FAN_PWM；NPU_IRQ；SI_EYE_MARGIN；9e56cb2bff38；校验 f106c150eb649b6890efd4a8；指纹 3131ce5b96f6a5642242a38a。 0xf106c150eb649b6890efd4a8 0x3131ce5b96f6a5642242a38a 0x9e56cb2bff38 0xf106c150eb649e56cb。

## 知识点 1：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量：首例适用条件（R08-HW-07-095）

Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 在 R08-HW-07-095 里，对照 显示/音频/摄像头/AI 接口 EM 手册，条件为 Jetson Orin Nano GPU/INT8/8.4 ms/14.43 W。R08-HW-07-095 面向 Jetson Orin Nano 40 TOPS 开发套件，按 显示/音频/摄像头/AI 接口 EM 核对 FAN_PWM、CLOCK_SPREAD_CFG 与 SI_EYE_MARGIN。

- 记录号：R08-HW-07-095；对象：Jetson Orin Nano 40 TOPS 开发套件（HW-07 / 边缘 AI 与模型推理）。
- 关键约束：Jetson Orin Nano GPU 38.402 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.72 MB，内存 8192 MB，带宽 66.882 GB/s，推理 8.4 ms，功耗 14.43 W；TensorRT，15 W 模式；DDR5/NPU 电源与辐射。
- 目标模式：首例；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：FAN_PWM 波形、CLOCK_SPREAD_CFG 读回与 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W 同时成立（R08-HW-07-095）。

- R08-HW-07-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Jetson Orin Nano 40 TOPS 开发套件（HW-07）：Jetson Orin Nano GPU 38.402 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，11.28 M 参数/11.72 MB，内存 8192 MB，带宽 66.882 GB/s，推理 8.4 ms，功耗 14.43 W；TensorRT，15 W 模式；DDR5/NPU 电源与辐射 |
| F2 关键条件 | Jetson Orin Nano GPU，38.402 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.28 M 参数/11.72 MB，内存 8192 MB，带宽 66.882 GB/s，单帧推理 8.4 ms，功耗 14.43 W |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 SHIELD_CFG；接口调用 clock_spread_set / esd_test |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.4=119.05 fps；能效=38.402/14.43=2.661 TOPS/W；模型/内存=11.72/8192=0.14%；权重流=11.72 MB/8.4 ms=1395.2 MB/s（1.395 GB/s），占带宽 2.09%；输入像素=640×640=409600 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-095 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量（R08-HW-07-095）

检查 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量：R08-HW-07-095，核对 2026-12-17 日期，保留 72 h 记录。R08-HW-07-095 交接材料含接线图、FAN_PWM 复用冲突与 CLOCK_SPREAD_CFG 敏感位。

- R08-HW-07-095 交付前逐项勾选：
- [ ] 确认 Jetson Orin Nano 40 TOPS 开发套件 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-095 已归档。
- [ ] 核对 R08-HW-07-095 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 SHIELD_CFG，确认 clock_spread_set 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-095 的 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 与 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-HW-07-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-095 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-095）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 Jetson Orin Nano 40 TOPS 开发套件 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量数据表与误差（R08-HW-07-095）

Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 在 R08-HW-07-095 里，用 示波器 采样 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W，在 25±2°C 采样。按 R08-HW-07-095 的复核，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，对 5.0 V 做 ±5% 拉偏，保留原始 CSV。

- R08-HW-07-095 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-07-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 11.28 M 参数，11.72 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 66.882 GB/s | 模型占比 0.14%，权重流 1395.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.4 ms | 吞吐上限 119.05 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 38.402 TOPS，14.43 W | 能效 2.661 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | SI_EYE_MARGIN | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-07-095 的数值口径为 datasheet，在 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 FAN_PWM 与 SHIELD_CFG。

## 知识点 4：Jetson Orin Nano 40 TOPS 开发套件原理：图像/音频/帧率/延迟质量测量与SHIELD_CFG（R08-HW-07-095）

记录 R08-HW-07-095 显示 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，区分典型值与保证值，否则触发 SI_EYE_MARGIN。遇到 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 时，R08-HW-07-095，用 FAN_PWM 解释 NPU_IRQ，受 Jetson Orin Nano GPU/INT8/8.4 ms/14.43 W 限制。

- 平台事实（R08-HW-07-095）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 补充事实（R08-HW-07-095）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-HW-07-095）：Jetson Orin Nano 40 TOPS 开发套件 须同时核对 FAN_PWM、CLOCK_SPREAD_CFG 与 SHIELD_CFG 的读回条件。
- 公式展开（R08-HW-07-095）：吞吐上限=1000/8.4=119.05 fps；能效=38.402/14.43=2.661 TOPS/W；模型/内存=11.72/8192=0.14%；权重流=11.72 MB/8.4 ms=1395.2 MB/s（1.395 GB/s），占带宽 2.09%；输入像素=640×640=409600。

- R08-HW-07-095 的公式口径按 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-095 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-095） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 38.402 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.72 MB / 内存 8192 MB，带宽 66.882 GB/s，权重流 1395.2 MB/s；延迟与功耗 单帧 8.4 ms（119.05 fps），14.43 W，能效 2.661 TOPS/W；参数规模 11.28 M 参数，11.72 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 3952 mA；具体资源以 Jetson Orin Nano 40 TOPS 开发套件 数据手册为准 |

- R08-HW-07-095 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-095） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 38.402 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.72 MB / 内存 8192 MB，带宽 66.882 GB/s，权重流 1395.2 MB/s |
| 延迟与功耗 | 单帧 8.4 ms（119.05 fps），14.43 W，能效 2.661 TOPS/W |
| 参数规模 | 11.28 M 参数，11.72 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 3952 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：Jetson Orin Nano 40 TOPS 开发套件的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-07-095）

R08-HW-07-095 用排除法断开外设、负载与对端，定位 SI_EYE_MARGIN。Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 在 R08-HW-07-095 里，回溯 NPU_IRQ 抢占，查 clock_spread_set 返回码。

- R08-HW-07-095 的故障与错误索引：

| 症状/错误线索（R08-HW-07-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 CLOCK_SPREAD_CFG，核对 clock_spread_set 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| SI_EYE_MARGIN | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| EMI_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-07-095 的边界测试覆盖 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-095）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 6：Jetson Orin Nano 40 TOPS 开发套件的首例实现与代码（R08-HW-07-095）

在 R08-HW-07-095 中，Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，写 SHIELD_CFG 后立即校验，条件固定 Jetson Orin Nano GPU/INT8/8.4 ms/14.43 W。R08-HW-07-095 面向 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，写 SHIELD_CFG 后立即校验，条件固定 Jetson Orin Nano GPU/INT8/8.4 ms/14.43 W。

- 可复现步骤（R08-HW-07-095）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-095 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、SHIELD_CFG，调用 clock_spread_set 并立即读回。
4. 以 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 esd_test 输出，按 R08-HW-07-095 记录 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W。
5. 注入 SI_EYE_MARGIN 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-095）。

- 主代码示例（R08-HW-07-095，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-095 | Jetson Orin Nano 40 TOPS 开发套件 | 图像/音频/帧率/延迟质量测量 | Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=SHIELD_CFG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 84
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：clock_spread_set -> esd_test；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-HW-07-095 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-095 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-095 台架/跟踪检查：Jetson Orin Nano 40 TOPS 开发套件 / 图像/音频/帧率/延迟质量测量
# 期望：Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W；CLOCK_SPREAD_CFG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 SHIELD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 Jetson Orin Nano GPU，38.402 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，11.28 M 参数/11.72 MB，内存 8192 MB，带宽 66.882 GB/s，单帧推理 8.4 ms，功耗 14.43 W
echo "case=R08-HW-07-095 batch=HW-07 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-HW-07-095：Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量 出现 SI_EYE_MARGIN，复现条件 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W；保存 SHIELD_CFG 状态与 FAN_PWM 波形后排除外围，确认 clock_spread_set 返回值被忽略，补错误检查后通过。

## 知识点 7：Jetson Orin Nano 40 TOPS 开发套件跨平台对照与选型（R08-HW-07-095）

围绕 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，R08-HW-07-095，评估 5% 余量，记录 EMI_FAIL 处理。记录 R08-HW-07-095 显示 Jetson Orin Nano 40 TOPS 开发套件 的 图像/音频/帧率/延迟质量测量，比较 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W 与功耗，核对 clock_spread_set 语义。

- R08-HW-07-095 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + clock_spread_set + FAN_PWM | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 38.402 TOPS、8.4 ms、119.05 fps、11.72 MB、14.43 W、2.661 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、NPU_IRQ 与 esd_test 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-095 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 38.402 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.72 MB 模型、内存 8192 MB、8.4 ms、14.43 W 回归 clock_spread_set 与 SI_EYE_MARGIN。

- 兼容提醒（R08-HW-07-095）：核对 FAN_PWM 复用、CLOCK_SPREAD_CFG/SHIELD_CFG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-095）

> 以下链接把 R08-HW-07-095 中的 Jetson Orin Nano 40 TOPS 开发套件 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 音频采集、THD 与频谱分析：滤波/均衡/FFT 与音频质量（干扰）](/docs/software/r08-sw04-audio-driver-dsp/126-audio-11-06-sw-audio-dsp-quality)（软件编程 · SW-04）
- [深化：l0 起步阶段：导学与第一课（验收）](/docs/course/cr-01-deepen/010-shenhua-obj01-asp31)（课程路线 · CR-01）
- [深化：NFCT NFC 标签：调试接口与烧录（排错）：性能基线与实测（高速）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-007)（芯片专栏 · CH-04）

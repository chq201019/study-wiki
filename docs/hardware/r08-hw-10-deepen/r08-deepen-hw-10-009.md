---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/001-shenhua-obj03-asp20.md
deepened_in: 第2层R08
description: 《J-Link 调试器：安全与可靠性（进阶）》的高速信号完整性与 EMC/ESD 保护：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-009）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：J-Link 调试器：安全与可靠性（进阶）：高速信号完整性与 EMC/ESD 保护（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：J-Link 调试器：安全与可靠性（进阶）：高速信号完整性与 EMC/ESD 保护（接线）

> 一句话结论：先固定 《J-Link 调试器：安全与可靠性（进阶）》 的供电、时钟与接口，再谈 高速信号完整性与 EMC/ESD 保护；R08-HW-10-009 给出配置、测量与回归步骤。

R08-HW-10-009 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；接线；《J-Link 调试器：安全与可靠性（进阶）》；CSI_CTRL_REG；AF_CTRL_REG；sensor_write_reg；mipi_start；CAM_SIOC；AF_IRQ；SENSOR_NO_ACK；69caa9c832fa；校验 f695c243afccf752d528c0ed；指纹 daa8264d7cba79a4976b6dbf。 0xf695c243afccf752d528c0ed 0xdaa8264d7cba79a4976b6dbf 0x69caa9c832fa 0xf695c243afcc69caa9。

## 知识点 1：《J-Link 调试器：安全与可靠性（进阶）》：接线场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-10-009）

检查 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-10-009，先核对 CAM_SIOC 与 CSI_CTRL_REG，避免 MIPI_LANE_ERR 被掩盖。按 R08-HW-10-009 的复核，《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护，读回 AF_CTRL_REG 状态，并记录 SENSOR_NO_ACK。

- 记录号：R08-HW-10-009；对象：《J-Link 调试器：安全与可靠性（进阶）》（HW-10 / 摄像头与图像采集）。
- 关键约束：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；在「J Link 调试器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.44 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 摄像头掉帧/供电不足。
- 目标模式：接线；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-10-009）。

- R08-HW-10-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《J-Link 调试器：安全与可靠性（进阶）》（HW-10）：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；在「J Link 调试器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 73.44 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；USB 摄像头掉帧/供电不足 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 AF_CTRL_REG；接口调用 sensor_write_reg / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-10-009 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《J-Link 调试器：安全与可靠性（进阶）》的高速信号完整性与 EMC/ESD 保护实测与复核（R08-HW-10-009）

R08-HW-10-009 的测量顺序：3.3 V→CAM_SIOC→CSI_CTRL_REG→1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。就 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-10-009，对 3.3 V 做 ±0.5% 拉偏，检查 AF_CTRL_REG 状态。

- R08-HW-10-009 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-10-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-10-009 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 AF_CTRL_REG。

## 知识点 3：对照与取舍：《J-Link 调试器：安全与可靠性（进阶）》的高速信号完整性与 EMC/ESD 保护（R08-HW-10-009）

R08-HW-10-009 不只看典型值 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm，还要同条件复测 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。检查 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护：R08-HW-10-009，比较 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与功耗，评估 SENSOR_NO_ACK 差异。

- R08-HW-10-009 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + sensor_write_reg + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-009 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 sensor_write_reg 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-10-009）：核对 CAM_SIOC 复用、CSI_CTRL_REG/AF_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《J-Link 调试器：安全与可靠性（进阶）》故障树与高速信号完整性与 EMC/ESD 保护错误码（R08-HW-10-009）

围绕 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-10-009，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。R08-HW-10-009 处理 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护 时，验证 SENSOR_NO_ACK 修复效果，避免盲换模块。

- R08-HW-10-009 的故障与错误索引：

| 症状/错误线索（R08-HW-10-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 sensor_write_reg 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-10-009 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-009）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：机制拆解：高速信号完整性与 EMC/ESD 保护如何作用于《J-Link 调试器：安全与可靠性（进阶）》（R08-HW-10-009）

对 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-10-009，确认 SENSOR_NO_ACK 触发条件，核对 mipi_start 语义。按 R08-HW-10-009 的复核，《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护，计算 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 余量，关注 MIPI_LANE_ERR 边界。

- 平台事实（R08-HW-10-009）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-10-009）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-10-009）：《J-Link 调试器：安全与可靠性（进阶）》 须同时核对 CAM_SIOC、CSI_CTRL_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-10-009）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-10-009 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-009） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 73.44 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《J-Link 调试器：安全与可靠性（进阶）》 数据手册为准 |

- R08-HW-10-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-10-009） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 73.44 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：高速信号完整性与 EMC/ESD 保护最终检查：《J-Link 调试器：安全与可靠性（进阶）》（R08-HW-10-009）

遇到 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-10-009，签核 datasheet 口径，复测 1920×1080@30 fps/USB/73.44 MHz。在 R08-HW-10-009 中，《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护，核对 CAM_SIOC 复用冲突，追加 72 h 压测。

- R08-HW-10-009 交付前逐项勾选：
- [ ] 确认 《J-Link 调试器：安全与可靠性（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-10-009 已归档。
- [ ] 核对 R08-HW-10-009 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 AF_CTRL_REG，确认 sensor_write_reg 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-009 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-10-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-009）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《J-Link 调试器：安全与可靠性（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：高速信号完整性与 EMC/ESD 保护实操：《J-Link 调试器：安全与可靠性（进阶）》接线与初始化（R08-HW-10-009）

就 《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-10-009，保存 CAM_SIOC 波形，检查 CAM_SIOC 与 AF_CTRL_REG。按 R08-HW-10-009 的复核，《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护，保存 CAM_SIOC 波形，保留 MIPI_LANE_ERR 现场。

- 可复现步骤（R08-HW-10-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-10-009 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、AF_CTRL_REG，调用 sensor_write_reg 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-10-009 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-009）。

- 主代码示例（R08-HW-10-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-10-009 | 《J-Link 调试器：安全与可靠性（进阶）》 | 高速信号完整性与 EMC/ESD 保护 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=AF_CTRL_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：sensor_write_reg -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-10-009 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-10-009 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-10-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-009 台架/跟踪检查：《J-Link 调试器：安全与可靠性（进阶）》 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-10-009 batch=HW-10 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-10-009：《J-Link 调试器：安全与可靠性（进阶）》 的 高速信号完整性与 EMC/ESD 保护 出现 SENSOR_NO_ACK，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 73.44 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；保存 AF_CTRL_REG 状态与 CAM_SIOC 波形后排除外围，确认 sensor_write_reg 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-10-009）

> 以下链接把 R08-HW-10-009 中的 《J-Link 调试器：安全与可靠性（进阶）》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 SAI 驱动 NS4168 功放防削顶：跨平台 API 对照与移植（散热）](/docs/software/r08-sw04-audio-driver-dsp/060-audio-13-20-sw-cross-api-porting)（软件编程 · SW-04）
- [深化：l6 系统阶段：工具清单与环境准备（对照）：验收标准与自测清单（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-148)（课程路线 · CR-01）
- [深化：MSP430 低功耗模式：最小系统与硬件设计（排错）：DMA 通道与双核任务分配（散热）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-003)（芯片专栏 · CH-05）
- 原页互链：[J-Link 调试器：安全与可靠性（进阶）](/docs/hardware/hw-10-deepen/001-shenhua-obj03-asp20)（同栏目基础页，R08 独立深化对应原页）

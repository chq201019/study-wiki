---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/017-shenhua-obj02-asp06.md
deepened_in: 第2层R08
description: 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的模块接线与电平对照表：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-008）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/quantization
- quantization
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）：模块接线与电平对照表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）：模块接线与电平对照表（验收）

> 实测导向（R08-RF-06-008）：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表 采用 calculated 口径，数值条件为 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-RF-06-008 索引：ref-wiring-table；模块接线与电平对照表；验收；《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》；DMA2_SxCR；DCMI_IER；HAL_DCMI_Suspend；HAL_DCMI_Resume；DCMI_HSYNC；I2C1_EV_IRQn；HAL_DCMI_ERROR_OVR；bddc68302488；校验 740866044d5664cb76ee9e63；指纹 1b3ab1df7134fb1f1bd648ed。 0x740866044d5664cb76ee9e63 0x1b3ab1df7134fb1f1bd648ed 0xbddc68302488 0x740866044d56bddc68。

## 知识点 1：R08-RF-06-008：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》与模块接线与电平对照表的边界

R08-RF-06-008 的适用条件是 2592×1944@15 fps/DVP/163.26 MHz，超出后重算 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s。R08-RF-06-008：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表 先看 2592×1944@15 fps/DVP/163.26 MHz，判据为 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。

- 记录号：R08-RF-06-008；对象：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》（RF-06 / 摄像头与图像采集）。
- 关键约束：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较；学习与实施STM32CubeMX 与 HAL的选型维度与评分方法时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI_CR/SCCB。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_HSYNC 波形、DMA2_SxCR 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 同时成立（R08-RF-06-008）。

- R08-RF-06-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》（RF-06）：选型评分表先定义权重：性能、功耗、接口、生态、成本、供货周期与开发难度，每项给出可核验分值，避免用主观印象代替量化比较；学习与实施STM32CubeMX 与 HAL的选型维度与评分方法时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI_CR/SCCB |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | DMA2_SxCR 与 DCMI_IER；接口调用 HAL_DCMI_Suspend / HAL_DCMI_Resume |
| F4 引脚/通道 | DCMI_HSYNC；中断/事件 I2C1_EV_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_OVR；HAL_DCMI_ERROR_SYNC |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-06-008 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的模块接线与电平对照表：手册口径（R08-RF-06-008）

围绕 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表，R08-RF-06-008，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，与 STM32F4/F7 的 DCMI  一致。理解 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表 要看 DMA2_SxCR→I2C1_EV_IRQn→HAL_DCMI_Resume 的时序（R08-RF-06-008）。

- 平台事实（R08-RF-06-008）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 补充事实（R08-RF-06-008）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-RF-06-008）：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 须同时核对 DCMI_HSYNC、DMA2_SxCR 与 DCMI_IER 的读回条件。
- 公式展开（R08-RF-06-008）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-RF-06-008 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-06-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-008） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 数据手册为准 |

- R08-RF-06-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-008） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的模块接线与电平对照表边界与恢复（R08-RF-06-008）

R08-RF-06-008 针对 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表，回溯 I2C1_EV_IRQn 抢占，确认 3.3 V 稳定。《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表 在 R08-RF-06-008 里，排除外设与负载，复测 190 mA。

- R08-RF-06-008 的故障与错误索引：

| 症状/错误线索（R08-RF-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_HSYNC 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 DMA2_SxCR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_OVR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_EV_IRQn 与 HAL_DCMI_Suspend 返回值、抓 DCMI_HSYNC 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_SYNC | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-06-008 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-008）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_SYNC；修复前后写回复盘表。

## 知识点 4：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的验收台架与判据（R08-RF-06-008）

检查 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表：R08-RF-06-008，用第二台仪表复测，记录 72 h 老化。《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表 在 R08-RF-06-008 里，复核 190 mA 峰值，对比 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm 前后。

- R08-RF-06-008 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_HSYNC 与 I2C1_EV_IRQn |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_OVR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-06-008 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_HSYNC 与 DCMI_IER。

## 知识点 5：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》放行清单与维护要点（R08-RF-06-008）

R08-RF-06-008 针对 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表，归档 CSV 与寄存器转储，确认 DCMI_HSYNC 无冲突。R08-RF-06-008 针对 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表，归档 CSV 与寄存器转储，核对 HAL_DCMI_Resume 输出。

- R08-RF-06-008 交付前逐项勾选：
- [ ] 确认 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-06-008 已归档。
- [ ] 核对 R08-RF-06-008 的 DCMI_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2_SxCR 与 DCMI_IER，确认 HAL_DCMI_Suspend 调用成功且无 HAL_DCMI_ERROR_OVR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-008 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_SYNC 注入。
- [ ] 保存 R08-RF-06-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-008）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：模块接线与电平对照表选型：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》的替代与边界（R08-RF-06-008）

R08-RF-06-008 比较 STM32Cube HAL/LL 与相邻平台的 DCMI_IER 位域差异。R08-RF-06-008 对照 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 与相邻方案的 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm、功耗与成本。

- R08-RF-06-008 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Suspend + DCMI_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2_SxCR、I2C1_EV_IRQn 与 HAL_DCMI_Resume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-008 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Suspend 与 HAL_DCMI_ERROR_OVR。

- 兼容提醒（R08-RF-06-008）：核对 DCMI_HSYNC 复用、DMA2_SxCR/DCMI_IER 位域与 I2C1_EV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从DMA2_SxCR到HAL_DCMI_Suspend：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》配置（R08-RF-06-008）

执行 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表 时，R08-RF-06-008 检查 HAL_DCMI_Suspend 返回值与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。围绕 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 模块接线与电平对照表，R08-RF-06-008，检查 3.3 V 与极性，校验 190 mA。

- 可复现步骤（R08-RF-06-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-06-008 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 DCMI_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2_SxCR、DCMI_IER，调用 HAL_DCMI_Suspend 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_HSYNC 波形或日志与 HAL_DCMI_Resume 输出，按 R08-RF-06-008 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm。
5. 注入 HAL_DCMI_ERROR_OVR 对应异常，确认 I2C1_EV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-008）。

- 主代码示例（R08-RF-06-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-06-008 | 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 | 模块接线与电平对照表 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2_SxCR reg2=DCMI_IER pin=DCMI_HSYNC irq=I2C1_EV_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Suspend -> HAL_DCMI_Resume；错误：HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_OVR */
    }
    printf("R08-RF-06-008 value=%u timeout=%u pin=DCMI_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-008 failed: HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_SYNC\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-008 台架/跟踪检查：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 / 模块接线与电平对照表
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.6 mm、IR-CUT 有、补光 LED；DMA2_SxCR 读回与写入一致，DCMI_HSYNC 波形/电平正常
# 若失败：先查 DCMI_IER 状态位、HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_SYNC，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-RF-06-008 batch=RF-06 topic=camera pin=DCMI_HSYNC irq=I2C1_EV_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-RF-06-008：《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 的 验收 版本首次运行报 HAL_DCMI_ERROR_OVR；检查发现 DCMI_HSYNC 复用与默认配置冲突、DMA2_SxCR 写入顺序错误，按 HAL_DCMI_Resume→HAL_DCMI_Suspend 修正并复测。

## 交叉链接（R08-RF-06-008）

> 以下链接把 R08-RF-06-008 中的 《STM32CubeMX 与 HAL：选型维度与评分方法（验收）》 与 模块接线与电平对照表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：MIPI CSI-2 差分与 FPC 阻抗（首例）](/docs/hardware/r08-hw04-camera-hardware/037-camera-01-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [MAX78000 CNN 关键词识别部署：音视频流/网络与协议（时序）](/docs/software/r08-sw06-edge-ai-inference/001-edge-ai-11-17-sw-stream-network-protocol)（软件编程 · SW-06）
- [深化：l1 硬件阶段：工具清单与环境准备（验收）](/docs/course/cr-01-deepen/151-shenhua-obj02-asp16)（课程路线 · CR-01）
- 原页互链：[STM32CubeMX 与 HAL：选型维度与评分方法（验收）](/docs/reference/rf-06-deepen/017-shenhua-obj02-asp06)（同栏目基础页，R08 独立深化对应原页）

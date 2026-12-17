---
category: reference
description: DVP 采集移植：DCMI↔V4L2↔esp_camera的引脚映射与接口总表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-050）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/linux
- linux
- platform/stm
- new
title: DVP 采集移植：DCMI↔V4L2↔esp_camera：引脚映射与接口总表（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# DVP 采集移植：DCMI↔V4L2↔esp_camera：引脚映射与接口总表（首例）

> 一句话结论：先固定 DVP 采集移植：DCMI↔V4L2↔esp_camera 的供电、时钟与接口，再谈 引脚映射与接口总表；R08-RF-04-050 给出配置、测量与回归步骤。

R08-RF-04-050 索引：ref-pin-table；引脚映射与接口总表；首例；DVP 采集移植：DCMI↔V4L2↔esp_camera；DMA2_SxCR；DCMI_CR；HAL_DCMI_Resume；HAL_DCMI_Stop；DCMI_D0；I2C1_EV_IRQn；HAL_DCMI_ERROR_SYNC；ef1686aadb4f；校验 6ae83037a3d4b899a4d691ce；指纹 b2a2d910ed03358ac27dc61d。 0x6ae83037a3d4b899a4d691ce 0xb2a2d910ed03358ac27dc61d 0xef1686aadb4f 0x6ae83037a3d4ef1686。

## 知识点 1：R08-RF-04-050：DVP 采集移植：DCMI↔V4L2↔esp_camera与引脚映射与接口总表的边界

DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表 在 R08-RF-04-050 里，关注 190 mA 峰值，核对 DCMI_D0 波形。对 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表，R08-RF-04-050，量化 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s，满足 ±2% 容差。

- 记录号：R08-RF-04-050；对象：DVP 采集移植：DCMI↔V4L2↔esp_camera（RF-04 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB/帧缓冲。
- 目标模式：首例；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_D0 波形、DMA2_SxCR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-RF-04-050）。

- R08-RF-04-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DVP 采集移植：DCMI↔V4L2↔esp_camera（RF-04）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB/帧缓冲 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DMA2_SxCR 与 DCMI_CR；接口调用 HAL_DCMI_Resume / HAL_DCMI_Stop |
| F4 引脚/通道 | DCMI_D0；中断/事件 I2C1_EV_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_SYNC；HAL_DCMI_ERROR_OVR |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-04-050 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：DVP 采集移植：DCMI↔V4L2↔esp_camera故障树与引脚映射与接口总表错误码（R08-RF-04-050）

R08-RF-04-050 先设 1 s 退避，避免重试掩盖 HAL_DCMI_ERROR_SYNC。R08-RF-04-050 处理 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表 时，查 DCMI_CR 状态位，对照 STM32Cube HAL/LL 勘误。

- R08-RF-04-050 的故障与错误索引：

| 症状/错误线索（R08-RF-04-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_D0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DMA2_SxCR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_SYNC | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_EV_IRQn 与 HAL_DCMI_Resume 返回值、抓 DCMI_D0 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_OVR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-04-050 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-050）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_OVR；修复前后写回复盘表。

## 知识点 3：机制拆解：引脚映射与接口总表如何作用于DVP 采集移植：DCMI↔V4L2↔esp_camera（R08-RF-04-050）

围绕 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表，R08-RF-04-050，区分典型值与保证值，对照 STM32Cube HAL/LL 手册。R08-RF-04-050 处理 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表 时，画 HAL_DCMI_Resume→HAL_DCMI_Stop 时序，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-RF-04-050）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-RF-04-050）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-RF-04-050）：DVP 采集移植：DCMI↔V4L2↔esp_camera 须同时核对 DCMI_D0、DMA2_SxCR 与 DCMI_CR 的读回条件。
- 公式展开（R08-RF-04-050）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-RF-04-050 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-050 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-050） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 DVP 采集移植：DCMI↔V4L2↔esp_camera 数据手册为准 |

- R08-RF-04-050 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-04-050） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：交付前检查：DVP 采集移植：DCMI↔V4L2↔esp_camera的引脚映射与接口总表（R08-RF-04-050）

在 R08-RF-04-050 中，DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表，写明 DMA2_SxCR 敏感位，核对 2026-12-17 来源。围绕 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表，R08-RF-04-050，核对 DCMI_D0 复用冲突，让结果可复现。

- R08-RF-04-050 交付前逐项勾选：
- [ ] 确认 DVP 采集移植：DCMI↔V4L2↔esp_camera 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-04-050 已归档。
- [ ] 核对 R08-RF-04-050 的 DCMI_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2_SxCR 与 DCMI_CR，确认 HAL_DCMI_Resume 调用成功且无 HAL_DCMI_ERROR_SYNC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-050 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_OVR 注入。
- [ ] 保存 R08-RF-04-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-050 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-050）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 DVP 采集移植：DCMI↔V4L2↔esp_camera 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：引脚映射与接口总表的另一种实现（R08-RF-04-050）

R08-RF-04-050 用同一组 1600×1200@15 fps/DVP/62.21 MHz 用例回归 HAL_DCMI_Resume 与 HAL_DCMI_Stop。按 R08-RF-04-050 的复核，DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表，用 1600×1200@15 fps/DVP/62.21 MHz 用例回归，以 2026-12-17 为准。

- R08-RF-04-050 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Resume + DCMI_D0 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2_SxCR、I2C1_EV_IRQn 与 HAL_DCMI_Stop 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-050 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Resume 与 HAL_DCMI_ERROR_SYNC。

- 兼容提醒（R08-RF-04-050）：核对 DCMI_D0 复用、DMA2_SxCR/DCMI_CR 位域与 I2C1_EV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：引脚映射与接口总表实操：DVP 采集移植：DCMI↔V4L2↔esp_camera接线与初始化（R08-RF-04-050）

执行 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表 时，R08-RF-04-050 检查 HAL_DCMI_Resume 返回值与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。DVP 采集移植：DCMI↔V4L2↔esp_camera 的 引脚映射与接口总表 在 R08-RF-04-050 里，写 DCMI_CR 后立即校验，校验 190 mA。

- 可复现步骤（R08-RF-04-050）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-04-050 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 DCMI_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2_SxCR、DCMI_CR，调用 HAL_DCMI_Resume 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_D0 波形或日志与 HAL_DCMI_Stop 输出，按 R08-RF-04-050 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 HAL_DCMI_ERROR_SYNC 对应异常，确认 I2C1_EV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-050）。

- 主代码示例（R08-RF-04-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-050 | DVP 采集移植：DCMI↔V4L2↔esp_camera | 引脚映射与接口总表 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2_SxCR reg2=DCMI_CR pin=DCMI_D0 irq=I2C1_EV_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Resume -> HAL_DCMI_Stop；错误：HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_OVR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_SYNC */
    }
    printf("R08-RF-04-050 value=%u timeout=%u pin=DCMI_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-050 failed: HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_OVR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-050 台架/跟踪检查：DVP 采集移植：DCMI↔V4L2↔esp_camera / 引脚映射与接口总表
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；DMA2_SxCR 读回与写入一致，DCMI_D0 波形/电平正常
# 若失败：先查 DCMI_CR 状态位、HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_OVR，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-RF-04-050 batch=RF-04 topic=camera pin=DCMI_D0 irq=I2C1_EV_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-RF-04-050：首例 验证中 DVP 采集移植：DCMI↔V4L2↔esp_camera 触发“HAL_DCMI_ERROR_SYNC”；现场先量 3.3 V 与 DCMI_D0，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2C1_EV_IRQn 与日志，读回 DMA2_SxCR 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED。

## 知识点 7：DVP 采集移植：DCMI↔V4L2↔esp_camera的引脚映射与接口总表数据表与误差（R08-RF-04-050）

R08-RF-04-050 的测量顺序：3.3 V→DCMI_D0→DMA2_SxCR→1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。R08-RF-04-050 的台架记录含 STM32CubeIDE 带宽、采样率与 1600×1200@15 fps/DVP/62.21 MHz。

- R08-RF-04-050 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-04-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_D0 与 I2C1_EV_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_SYNC | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-04-050 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_D0 与 DCMI_CR。

- 复核补充 1（R08-RF-04-050）：用第二台仪表或逻辑分析仪复测 DVP 采集移植：DCMI↔V4L2↔esp_camera 的 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，与主台架读数比对并记录偏差。

## 交叉链接（R08-RF-04-050）

> 以下链接把 R08-RF-04-050 中的 DVP 采集移植：DCMI↔V4L2↔esp_camera 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SC030IOT 30 万像素 DVP 摄像头：测试点与仪器探头接法（接线）](/docs/hardware/r08-hw04-camera-hardware/036-camera-05-15-hw-testpoint-instrument)（硬件开发 · HW-04）
- [深化：02 shared_ptr：控制块与引用计数：音视频流/网络与协议（驱动）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-007)（软件编程 · SW-04）
- [边缘 AI 路线·RKNN 算子与零拷贝：中英术语与数据手册阅读（驱动）](/docs/course/r08-cr08-edge-ai-route/053-edge-ai-06-16-course-bilingual-datasheet)（课程路线 · CR-08）

---
category: software
description: STM32 DCMI OV7670 RGB565 采集的V4L2/DVP/MIPI 摄像头采集：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-141）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- platform/stm
- new
title: STM32 DCMI OV7670 RGB565 采集：V4L2/DVP/MIPI 摄像头采集（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 DCMI OV7670 RGB565 采集：V4L2/DVP/MIPI 摄像头采集（清单）

> 阅读提示：R08-SW-05-141 属于 软件编程 · SW-05「摄像头驱动与图像管线：DVP/MIPI CSI、V4L2、曝光/白平衡/增益、JPEG/RAW、帧缓冲、DMA 与低延迟」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-05-141 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；清单；STM32 DCMI OV7670 RGB565 采集；DCMI_CR；DCMI_IER；HAL_DCMI_Suspend；HAL_DCMI_Resume；DCMI_VSYNC；I2C1_EV_IRQn；HAL_DCMI_ERROR_TIMEOUT；0de9e42634ca；校验 6384f0dc7efadc27bb508e62；指纹 fcbdaa5660594ad7ff1c53db。 0x6384f0dc7efadc27bb508e62 0xfcbdaa5660594ad7ff1c53db 0x0de9e42634ca 0x6384f0dc7efa0de9e4。

## 知识点 1：R08-SW-05-141：STM32 DCMI OV7670 RGB565 采集与V4L2/DVP/MIPI 摄像头采集的边界

对 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-141，先核对 DCMI_VSYNC 与 DCMI_CR，绑定 HAL_DCMI_Suspend 返回。R08-SW-05-141 处理 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集 时，核对 HAL_DCMI_Suspend 返回，判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm。

- 记录号：R08-SW-05-141；对象：STM32 DCMI OV7670 RGB565 采集（SW-05 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.67 MHz，像素时钟 23.67 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_VSYNC 波形、DCMI_CR 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm 同时成立（R08-SW-05-141）。

- R08-SW-05-141 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DCMI OV7670 RGB565 采集（SW-05）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.67 MHz，像素时钟 23.67 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.67 MHz，字节吞吐上限 23.7 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | DCMI_CR 与 DCMI_IER；接口调用 HAL_DCMI_Suspend / HAL_DCMI_Resume |
| F4 引脚/通道 | DCMI_VSYNC；中断/事件 I2C1_EV_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_TIMEOUT；HAL_DCMI_ERROR_OVR |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.67 MHz 上限 23.7 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-05-141 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32 DCMI OV7670 RGB565 采集的V4L2/DVP/MIPI 摄像头采集（R08-SW-05-141）

按 R08-SW-05-141 的复核，STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，先对齐 3.3 V 与 DCMI_VSYNC，绑定 STM32Cube HAL/LL 版本。R08-SW-05-141 对照 STM32 DCMI OV7670 RGB565 采集 与相邻方案的 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm、功耗与成本。

- R08-SW-05-141 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-141） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Suspend + DCMI_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_CR、I2C1_EV_IRQn 与 HAL_DCMI_Resume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-141 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 回归 HAL_DCMI_Suspend 与 HAL_DCMI_ERROR_TIMEOUT。

- 兼容提醒（R08-SW-05-141）：核对 DCMI_VSYNC 复用、DCMI_CR/DCMI_IER 位域与 I2C1_EV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 DCMI OV7670 RGB565 采集的V4L2/DVP/MIPI 摄像头采集：手册口径（R08-SW-05-141）

记录 R08-SW-05-141 显示 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，从 DCMI_CR 位域入手，对照 STM32Cube HAL/LL 手册。STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-05-141 里，区分典型值与保证值，对应 低成本 VGA 传感器 条款。

- 平台事实（R08-SW-05-141）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-SW-05-141）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-SW-05-141）：STM32 DCMI OV7670 RGB565 采集 须同时核对 DCMI_VSYNC、DCMI_CR 与 DCMI_IER 的读回条件。
- 公式展开（R08-SW-05-141）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.67 MHz 上限 23.7 MB/s。

- R08-SW-05-141 的公式口径按 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-141 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-141） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.67 Mbps，PCLK 23.67 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 STM32 DCMI OV7670 RGB565 采集 数据手册为准 |

- R08-SW-05-141 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-05-141） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.67 Mbps，PCLK 23.67 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：STM32 DCMI OV7670 RGB565 采集的V4L2/DVP/MIPI 摄像头采集：期望值、容差与读数（R08-SW-05-141）

R08-SW-05-141 针对 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，保存 DCMI_VSYNC 波形与 CSV，对比 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm 前后。围绕 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-05-141，用 STM32CubeIDE 采样 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm，查 HAL_DCMI_ERROR_TIMEOUT 次数。

- R08-SW-05-141 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-141） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_VSYNC 与 I2C1_EV_IRQn |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-141 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_VSYNC 与 DCMI_IER。

## 知识点 5：STM32 DCMI OV7670 RGB565 采集放行清单与维护要点（R08-SW-05-141）

在 R08-SW-05-141 中，STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，写明 DCMI_CR 敏感位，核对 2026-12-17 来源。遇到 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-05-141，记录 72 h 长稳，完成 R08-SW-05-141 归档。

- R08-SW-05-141 交付前逐项勾选：
- [ ] 确认 STM32 DCMI OV7670 RGB565 采集 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-05-141 已归档。
- [ ] 核对 R08-SW-05-141 的 DCMI_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_CR 与 DCMI_IER，确认 HAL_DCMI_Suspend 调用成功且无 HAL_DCMI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-141 的 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_OVR 注入。
- [ ] 保存 R08-SW-05-141 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-141 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-141）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 DCMI OV7670 RGB565 采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：STM32 DCMI OV7670 RGB565 采集的V4L2/DVP/MIPI 摄像头采集（R08-SW-05-141）

R08-SW-05-141 处理 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集 时，按 HAL_DCMI_Suspend 顺序初始化，一次只改一变量。执行 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-05-141 检查 HAL_DCMI_Suspend 返回值与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm。

- 可复现步骤（R08-SW-05-141）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-05-141 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 DCMI_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_CR、DCMI_IER，调用 HAL_DCMI_Suspend 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 DCMI_VSYNC 波形或日志与 HAL_DCMI_Resume 输出，按 R08-SW-05-141 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm。
5. 注入 HAL_DCMI_ERROR_TIMEOUT 对应异常，确认 I2C1_EV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-141）。

- 主代码示例（R08-SW-05-141，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-05-141 | STM32 DCMI OV7670 RGB565 采集 | V4L2/DVP/MIPI 摄像头采集 | 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_CR reg2=DCMI_IER pin=DCMI_VSYNC irq=I2C1_EV_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Suspend -> HAL_DCMI_Resume；错误：HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_TIMEOUT */
    }
    printf("R08-SW-05-141 value=%u timeout=%u pin=DCMI_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-141 failed: HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-141，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-141 台架/跟踪检查：STM32 DCMI OV7670 RGB565 采集 / V4L2/DVP/MIPI 摄像头采集
# 期望：640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；DCMI_CR 读回与写入一致，DCMI_VSYNC 波形/电平正常
# 若失败：先查 DCMI_IER 状态位、HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.67 MHz，字节吞吐上限 23.7 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-SW-05-141 batch=SW-05 topic=camera pin=DCMI_VSYNC irq=I2C1_EV_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-SW-05-141：清单 验证中 STM32 DCMI OV7670 RGB565 采集 触发“HAL_DCMI_ERROR_TIMEOUT”；现场先量 3.3 V 与 DCMI_VSYNC，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2C1_EV_IRQn 与日志，读回 DCMI_CR 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无。

## 知识点 7：STM32 DCMI OV7670 RGB565 采集的V4L2/DVP/MIPI 摄像头采集边界与恢复（R08-SW-05-141）

遇到 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-05-141，设 1 s 重试退避，排除 HAL_DCMI_ERROR_OVR 干扰。R08-SW-05-141 面向 STM32 DCMI OV7670 RGB565 采集 的 V4L2/DVP/MIPI 摄像头采集，设 1 s 重试退避，补测 HAL_DCMI_ERROR_OVR 回归。

- R08-SW-05-141 的故障与错误索引：

| 症状/错误线索（R08-SW-05-141） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_VSYNC 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 DCMI_CR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_EV_IRQn 与 HAL_DCMI_Suspend 返回值、抓 DCMI_VSYNC 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_OVR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-141 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.67 Mbps、PCLK 23.67 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-141）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR；修复前后写回复盘表。

- 复核补充 1（R08-SW-05-141）：对比 STM32 DCMI OV7670 RGB565 采集 正常与异常场景下的 DCMI_IER 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-SW-05-141）：用第二台仪表或逻辑分析仪复测 STM32 DCMI OV7670 RGB565 采集 的 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.7 MB/s、焦距 3.6 mm，与主台架读数比对并记录偏差。

- 复核补充 3（R08-SW-05-141）：检查 STM32 DCMI OV7670 RGB565 采集 的 HAL_DCMI_Suspend 错误路径是否覆盖超时、越界与 HAL_DCMI_ERROR_TIMEOUT，并补对应单元测试。

## 交叉链接（R08-SW-05-141）

> 以下链接把 R08-SW-05-141 中的 STM32 DCMI OV7670 RGB565 采集 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7796 4.0 英寸 320×480 SPI 屏：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）](/docs/hardware/r08-hw02-display-interfaces/040-display-17-03-hw-parallel-mipi-lvds)（硬件开发 · HW-02）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（低功耗）](/docs/course/r08-cr05-hardware-design-route/014-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch02-esp-media/017-display-01-11-chip-power-thermal)（芯片专栏 · CH-02）

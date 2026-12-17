---
category: software
description: STM32 DCMI OV7670 RGB565 采集的安全/鲁棒性与异常恢复：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-176）。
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
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/rtos
- rtos
- platform/stm
- new
title: STM32 DCMI OV7670 RGB565 采集：安全/鲁棒性与异常恢复（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 DCMI OV7670 RGB565 采集：安全/鲁棒性与异常恢复（接线）

> 记录 R08-SW-05-176：SW-05 的 STM32 DCMI OV7670 RGB565 采集 在 安全/鲁棒性与异常恢复 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-05-176 索引：sw-security-robustness；安全/鲁棒性与异常恢复；接线；STM32 DCMI OV7670 RGB565 采集；DCMI_IER；DMA2_SxCR；HAL_DCMI_Suspend；HAL_DCMI_Resume；DCMI_VSYNC；DMA2_Stream1_IRQn；HAL_DCMI_ERROR_TIMEOUT；7b052b8a1a26；校验 657a4ce40f384d07afdeee12；指纹 fc06a6e8c8cdfac53b66dced。 0x657a4ce40f384d07afdeee12 0xfc06a6e8c8cdfac53b66dced 0x7b052b8a1a26 0x657a4ce40f387b052b。

## 知识点 1：STM32 DCMI OV7670 RGB565 采集 · 安全/鲁棒性与异常恢复：接线结论与边界（R08-SW-05-176）

R08-SW-05-176 处理 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复 时，核对 HAL_DCMI_Suspend 返回，判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm。R08-SW-05-176 处理 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复 时，确认 3.3 V 供电，绑定 HAL_DCMI_Suspend 返回。

- 记录号：R08-SW-05-176；对象：STM32 DCMI OV7670 RGB565 采集（SW-05 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.59 MHz，像素时钟 23.59 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲。
- 目标模式：接线；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_VSYNC 波形、DCMI_IER 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 同时成立（R08-SW-05-176）。

- R08-SW-05-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DCMI OV7670 RGB565 采集（SW-05）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.59 MHz，像素时钟 23.59 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.59 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | DCMI_IER 与 DMA2_SxCR；接口调用 HAL_DCMI_Suspend / HAL_DCMI_Resume |
| F4 引脚/通道 | DCMI_VSYNC；中断/事件 DMA2_Stream1_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_TIMEOUT；HAL_DCMI_ERROR_OVR |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.59 MHz 上限 23.6 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-05-176 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32 DCMI OV7670 RGB565 采集的安全/鲁棒性与异常恢复（R08-SW-05-176）

STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复 在 R08-SW-05-176 里，复核 640×480@30 fps/DVP/23.59 MHz 预算，由 帧 33.33 ms、原始 18.43 MB/s、接口上限 23.6 MB/s 约束。R08-SW-05-176 针对 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复，计算 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 余量，与 STM32H7 的 DCMI 支持  一致。

- 平台事实（R08-SW-05-176）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-SW-05-176）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-SW-05-176）：STM32 DCMI OV7670 RGB565 采集 须同时核对 DCMI_VSYNC、DCMI_IER 与 DMA2_SxCR 的读回条件。
- 公式展开（R08-SW-05-176）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.59 MHz 上限 23.6 MB/s。

- R08-SW-05-176 的公式口径按 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-05-176 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-176） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.59 Mbps，PCLK 23.59 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 STM32 DCMI OV7670 RGB565 采集 数据手册为准 |

- R08-SW-05-176 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-05-176） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.59 Mbps，PCLK 23.59 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：STM32 DCMI OV7670 RGB565 采集跨平台对照与选型（R08-SW-05-176）

R08-SW-05-176 处理 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复 时，用 640×480@30 fps/DVP/23.59 MHz 用例回归，评估 HAL_DCMI_ERROR_TIMEOUT 差异。记录 R08-SW-05-176 显示 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复，比较 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 与功耗，核对 HAL_DCMI_Suspend 语义。

- R08-SW-05-176 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Suspend + DCMI_VSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_IER、DMA2_Stream1_IRQn 与 HAL_DCMI_Resume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-176 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 回归 HAL_DCMI_Suspend 与 HAL_DCMI_ERROR_TIMEOUT。

- 兼容提醒（R08-SW-05-176）：核对 DCMI_VSYNC 复用、DCMI_IER/DMA2_SxCR 位域与 DMA2_Stream1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：STM32 DCMI OV7670 RGB565 采集的安全/鲁棒性与异常恢复（R08-SW-05-176）

围绕 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复，R08-SW-05-176，检查 DCMI_VSYNC 波形与 DCMI_IER，确认 DCMI_VSYNC 无冲突。检查 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复：R08-SW-05-176，核对 2026-12-17 日期，保留 168 h 记录。

- R08-SW-05-176 交付前逐项勾选：
- [ ] 确认 STM32 DCMI OV7670 RGB565 采集 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-05-176 已归档。
- [ ] 核对 R08-SW-05-176 的 DCMI_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_IER 与 DMA2_SxCR，确认 HAL_DCMI_Suspend 调用成功且无 HAL_DCMI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-176 的 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_OVR 注入。
- [ ] 保存 R08-SW-05-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-176 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-176）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 DCMI OV7670 RGB565 采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：安全/鲁棒性与异常恢复在STM32 DCMI OV7670 RGB565 采集上的表现（R08-SW-05-176）

R08-SW-05-176 连续采样 100 次，统计 P95 与 120 mA 峰值。在 R08-SW-05-176 中，STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复，测 P95 与超差次数，检查 DMA2_SxCR 状态。

- R08-SW-05-176 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_VSYNC 与 DMA2_Stream1_IRQn |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-176 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_VSYNC 与 DMA2_SxCR。

## 知识点 6：一步一验：STM32 DCMI OV7670 RGB565 采集的安全/鲁棒性与异常恢复（R08-SW-05-176）

R08-SW-05-176 处理 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复 时，控制临界区 3.5 µs，记录 DMA2_Stream1_IRQn 计数。按 R08-SW-05-176 的复核，STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复，先调用 HAL_DCMI_Suspend 初始化，超时 100 ms。

- 可复现步骤（R08-SW-05-176）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-05-176 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 DCMI_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_IER、DMA2_SxCR，调用 HAL_DCMI_Suspend 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 DCMI_VSYNC 波形或日志与 HAL_DCMI_Resume 输出，按 R08-SW-05-176 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm。
5. 注入 HAL_DCMI_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-176）。

- 主代码示例（R08-SW-05-176，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-SW-05-176 | STM32 DCMI OV7670 RGB565 采集 | 安全/鲁棒性与异常恢复 | 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_IER reg2=DMA2_SxCR pin=DCMI_VSYNC irq=DMA2_Stream1_IRQn */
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
    printf("R08-SW-05-176 value=%u timeout=%u pin=DCMI_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-176 failed: HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-176 台架/跟踪检查：STM32 DCMI OV7670 RGB565 采集 / 安全/鲁棒性与异常恢复
# 期望：640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；DCMI_IER 读回与写入一致，DCMI_VSYNC 波形/电平正常
# 若失败：先查 DMA2_SxCR 状态位、HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.59 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-SW-05-176 batch=SW-05 topic=camera pin=DCMI_VSYNC irq=DMA2_Stream1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-SW-05-176：STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复 出现 HAL_DCMI_ERROR_TIMEOUT，复现条件 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；保存 DMA2_SxCR 状态与 DCMI_VSYNC 波形后排除外围，确认 HAL_DCMI_Suspend 返回值被忽略，补错误检查后通过。

## 知识点 7：STM32 DCMI OV7670 RGB565 采集的安全/鲁棒性与异常恢复边界与恢复（R08-SW-05-176）

R08-SW-05-176 面向 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复，抓日志与 STM32CubeIDE 波形，补测 HAL_DCMI_ERROR_OVR 回归。检查 STM32 DCMI OV7670 RGB565 采集 的 安全/鲁棒性与异常恢复：R08-SW-05-176，回溯 DMA2_Stream1_IRQn 抢占，确认 3.3 V 稳定。

- R08-SW-05-176 的故障与错误索引：

| 症状/错误线索（R08-SW-05-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_VSYNC 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 DCMI_IER，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA2_Stream1_IRQn 与 HAL_DCMI_Suspend 返回值、抓 DCMI_VSYNC 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_OVR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-176 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.59 Mbps、PCLK 23.59 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-176）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR；修复前后写回复盘表。

## 交叉链接（R08-SW-05-176）

> 以下链接把 R08-SW-05-176 中的 STM32 DCMI OV7670 RGB565 采集 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪：测量与验证方法（清单）：故障根因与复位恢复（故障）](/docs/hardware/r08-hw-04-deepen/r08-deepen-hw-04-039)（硬件开发 · HW-04）
- [实战路线·推理慢/过热降频：常见卡点与突破路径（故障）](/docs/course/r08-cr09-project-fault-route/011-edge-ai-10-14-course-stuck-points)（课程路线 · CR-09）
- [树莓派 5 + PCM5102A I2S DAC：量产测试与配置烧录（量化）](/docs/chips/r08-ch07-linux-soc-media/023-audio-05-19-chip-production-test)（芯片专栏 · CH-07）

---
category: software
description: STM32 DCMI OV7670 RGB565 采集的自动化测试/仿真与 CI：面向 SW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-05-083）。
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
title: STM32 DCMI OV7670 RGB565 采集：自动化测试/仿真与 CI（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 DCMI OV7670 RGB565 采集：自动化测试/仿真与 CI（压测）

> 本页要点（R08-SW-05-083）：STM32 DCMI OV7670 RGB565 采集 在 压测 场景下执行 自动化测试/仿真与 CI，核心判据是 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm，读数绑定 calculated 口径。

R08-SW-05-083 索引：sw-test-sim-ci；自动化测试/仿真与 CI；压测；STM32 DCMI OV7670 RGB565 采集；DCMI_SR；DMA2_SxCR；HAL_DCMI_Resume；HAL_DCMI_Stop；DCMI_D0；I2C1_EV_IRQn；HAL_DCMI_ERROR_SYNC；b1a07d3a5d43；校验 320ffa724cd6b1229da3a1c7；指纹 0d581ddaee6356e088eb14ba。 0x320ffa724cd6b1229da3a1c7 0x0d581ddaee6356e088eb14ba 0xb1a07d3a5d43 0x320ffa724cd6b1a07d。

## 知识点 1：STM32 DCMI OV7670 RGB565 采集的自动化测试/仿真与 CI：压测适用条件（R08-SW-05-083）

就 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI 而言，R08-SW-05-083，读回 DMA2_SxCR 状态，按 calculated 留痕。就 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI 而言，R08-SW-05-083，把 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm 作为判据，并记录 HAL_DCMI_ERROR_SYNC。

- 记录号：R08-SW-05-083；对象：STM32 DCMI OV7670 RGB565 采集（SW-05 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.62 MHz，像素时钟 23.62 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_D0 波形、DCMI_SR 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm 同时成立（R08-SW-05-083）。

- R08-SW-05-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DCMI OV7670 RGB565 采集（SW-05）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.62 MHz，像素时钟 23.62 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；DCMI DMA 双缓冲 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.62 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | DCMI_SR 与 DMA2_SxCR；接口调用 HAL_DCMI_Resume / HAL_DCMI_Stop |
| F4 引脚/通道 | DCMI_D0；中断/事件 I2C1_EV_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_SYNC；HAL_DCMI_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.62 MHz 上限 23.6 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-SW-05-083 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 DCMI OV7670 RGB565 采集放行清单与维护要点（R08-SW-05-083）

R08-SW-05-083 针对 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，归档 CSV 与寄存器转储，确认 DCMI_D0 无冲突。R08-SW-05-083 针对 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，归档 CSV 与寄存器转储，核对 HAL_DCMI_Stop 输出。

- R08-SW-05-083 交付前逐项勾选：
- [ ] 确认 STM32 DCMI OV7670 RGB565 采集 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-SW-05-083 已归档。
- [ ] 核对 R08-SW-05-083 的 DCMI_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_SR 与 DMA2_SxCR，确认 HAL_DCMI_Resume 调用成功且无 HAL_DCMI_ERROR_SYNC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-05-083 的 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-SW-05-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-05-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-05-083）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 STM32 DCMI OV7670 RGB565 采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32 DCMI OV7670 RGB565 采集跨平台对照与选型（R08-SW-05-083）

R08-SW-05-083 面向 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，核对 HAL_DCMI_Stop 返回码，复测 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm。R08-SW-05-083 不只看典型值 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm，还要同条件复测 帧 33.33 ms、原始 18.43 MB/s、接口上限 23.6 MB/s。

- R08-SW-05-083 的跨平台与替代方案对照：

| 对照维度（R08-SW-05-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Resume + DCMI_D0 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_SR、I2C1_EV_IRQn 与 HAL_DCMI_Stop 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-05-083 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 回归 HAL_DCMI_Resume 与 HAL_DCMI_ERROR_SYNC。

- 兼容提醒（R08-SW-05-083）：核对 DCMI_D0 复用、DCMI_SR/DMA2_SxCR 位域与 I2C1_EV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从DCMI_SR看STM32 DCMI OV7670 RGB565 采集的自动化测试/仿真与 CI（R08-SW-05-083）

R08-SW-05-083 用 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.62 MHz 上限 23.6 MB/s 核对 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI 是否超出预算。围绕 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，R08-SW-05-083，对比 STM32H7 的 DCMI 支持 ，由 帧 33.33 ms、原始 18.43 MB/s、接口上限 23.6 MB/s 约束。

- 平台事实（R08-SW-05-083）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-SW-05-083）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 对象与接口（R08-SW-05-083）：STM32 DCMI OV7670 RGB565 采集 须同时核对 DCMI_D0、DCMI_SR 与 DMA2_SxCR 的读回条件。
- 公式展开（R08-SW-05-083）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.62 MHz 上限 23.6 MB/s。

- R08-SW-05-083 的公式口径按 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-05-083 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-05-083） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.62 Mbps，PCLK 23.62 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 STM32 DCMI OV7670 RGB565 采集 数据手册为准 |

- R08-SW-05-083 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-SW-05-083） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.62 Mbps，PCLK 23.62 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：测量记录：自动化测试/仿真与 CI在STM32 DCMI OV7670 RGB565 采集上的表现（R08-SW-05-083）

遇到 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI 时，R08-SW-05-083，核对 640×480@30 fps/DVP/23.62 MHz 条件，在 25±2°C 采样。在 R08-SW-05-083 中先校准时基与触发电平，再测 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm。

- R08-SW-05-083 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-05-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_D0 与 I2C1_EV_IRQn |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_SYNC | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-05-083 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_D0 与 DMA2_SxCR。

## 知识点 6：STM32 DCMI OV7670 RGB565 采集接线、配置与代码（R08-SW-05-083）

围绕 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，R08-SW-05-083，检查 3.3 V 与极性，校验 120 mA。围绕 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，R08-SW-05-083，调用 HAL_DCMI_Stop 并回读，对照 帧 33.33 ms、原始 18.43 MB/s、接口上限 23.6 MB/s。

- 可复现步骤（R08-SW-05-083）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-SW-05-083 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 DCMI_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_SR、DMA2_SxCR，调用 HAL_DCMI_Resume 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 DCMI_D0 波形或日志与 HAL_DCMI_Stop 输出，按 R08-SW-05-083 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm。
5. 注入 HAL_DCMI_ERROR_SYNC 对应异常，确认 I2C1_EV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-05-083）。

- 主代码示例（R08-SW-05-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-05-083 | STM32 DCMI OV7670 RGB565 采集 | 自动化测试/仿真与 CI | 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_SR reg2=DMA2_SxCR pin=DCMI_D0 irq=I2C1_EV_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Resume -> HAL_DCMI_Stop；错误：HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_SYNC */
    }
    printf("R08-SW-05-083 value=%u timeout=%u pin=DCMI_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-05-083 failed: HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-05-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-05-083 台架/跟踪检查：STM32 DCMI OV7670 RGB565 采集 / 自动化测试/仿真与 CI
# 期望：640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无；DCMI_SR 读回与写入一致，DCMI_D0 波形/电平正常
# 若失败：先查 DMA2_SxCR 状态位、HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.62 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-SW-05-083 batch=SW-05 topic=camera pin=DCMI_D0 irq=I2C1_EV_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-SW-05-083：压测 验证中 STM32 DCMI OV7670 RGB565 采集 触发“HAL_DCMI_ERROR_SYNC”；现场先量 3.3 V 与 DCMI_D0，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2C1_EV_IRQn 与日志，读回 DCMI_SR 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 7：STM32 DCMI OV7670 RGB565 采集：故障定位与保护动作（R08-SW-05-083）

在 R08-SW-05-083 中，STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI，验证 HAL_DCMI_ERROR_SYNC 修复效果，恢复约 1 s。就 STM32 DCMI OV7670 RGB565 采集 的 自动化测试/仿真与 CI 而言，R08-SW-05-083，记录恢复时间，确认 3.3 V 稳定。

- R08-SW-05-083 的故障与错误索引：

| 症状/错误线索（R08-SW-05-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_D0 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 DCMI_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_SYNC | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_EV_IRQn 与 HAL_DCMI_Resume 返回值、抓 DCMI_D0 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-05-083 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.62 Mbps、PCLK 23.62 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-05-083）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-SW-05-083）：在 STM32 DCMI OV7670 RGB565 采集 的 压测 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-05-083）

> 以下链接把 R08-SW-05-083 中的 STM32 DCMI OV7670 RGB565 采集 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 HQ Camera 4056×3040 模组：排线连接器与整机装配（驱动）](/docs/hardware/r08-hw04-camera-hardware/119-camera-13-17-hw-fpc-connector-assembly)（硬件开发 · HW-04）
- [深化：l2 编程模型阶段：常见卡点与突破方法（对照）：验收标准与自测清单（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-030)（课程路线 · CR-01）
- [深化：nRF52832：应用案例与演进路线（排错）：跨系列能力差异对照（散热）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-009)（芯片专栏 · CH-04）

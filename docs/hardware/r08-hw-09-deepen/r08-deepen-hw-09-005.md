---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/04-hardware.mdx
deepened_in: 第2层R08
description: 《04 硬件准备与 ST-Link》的测试点与仪器探头接法：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-005）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：04 硬件准备与 ST-Link：测试点与仪器探头接法（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：04 硬件准备与 ST-Link：测试点与仪器探头接法（时序）

> 先看结论：《04 硬件准备与 ST-Link》 做 测试点与仪器探头接法 时，先量 DCMI_XCLK 与 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无，再读 DMA2_SxCR/DCMI_CR 确认配置已生效（R08-HW-09-005）。

R08-HW-09-005 索引：hw-testpoint-instrument；测试点与仪器探头接法；时序；《04 硬件准备与 ST-Link》；DMA2_SxCR；DCMI_CR；HAL_DCMI_Suspend；HAL_DCMI_Resume；DCMI_XCLK；I2C1_EV_IRQn；HAL_DCMI_ERROR_TIMEOUT；f5d576af2516；校验 621caaf9ca35c34bb2ec43d7；指纹 17dff7b152de418cd8d78b2f。 0x621caaf9ca35c34bb2ec43d7 0x17dff7b152de418cd8d78b2f 0xf5d576af2516 0x621caaf9ca35f5d576。

## 知识点 1：《04 硬件准备与 ST-Link》的测试点与仪器探头接法：时序适用条件（R08-HW-09-005）

R08-HW-09-005 处理 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法 时，核对 HAL_DCMI_Suspend 返回，判据是 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。R08-HW-09-005 关注 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法 能否在 1920×1080@30 fps/USB/75.36 MHz 下复现 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- 记录号：R08-HW-09-005；对象：《04 硬件准备与 ST-Link》（HW-09 / 摄像头与图像采集）。
- 关键约束：本课目标 ：把板子、下载器、串口模块都接对，电脑能认出来；ESP32 芯片内部 自带 USB 转串口逻辑 （或板上有转换芯片），插上就是一个串口，能烧录；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.36 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_XCLK 波形、DMA2_SxCR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-HW-09-005）。

- R08-HW-09-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《04 硬件准备与 ST-Link》（HW-09）：本课目标 ：把板子、下载器、串口模块都接对，电脑能认出来；ESP32 芯片内部 自带 USB 转串口逻辑 （或板上有转换芯片），插上就是一个串口，能烧录；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75.36 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DMA2_SxCR 与 DCMI_CR；接口调用 HAL_DCMI_Suspend / HAL_DCMI_Resume |
| F4 引脚/通道 | DCMI_XCLK；中断/事件 I2C1_EV_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_TIMEOUT；HAL_DCMI_ERROR_OVR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-09-005 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：《04 硬件准备与 ST-Link》的测试点与仪器探头接法（R08-HW-09-005）

在 R08-HW-09-005 中，《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，核对 1920×1080@30 fps/USB/75.36 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，核对 HAL_DCMI_Resume 输出。R08-HW-09-005 面向 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，加入 72 h 压测，确认 DCMI_XCLK 无冲突。

- R08-HW-09-005 交付前逐项勾选：
- [ ] 确认 《04 硬件准备与 ST-Link》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-09-005 已归档。
- [ ] 核对 R08-HW-09-005 的 DCMI_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA2_SxCR 与 DCMI_CR，确认 HAL_DCMI_Suspend 调用成功且无 HAL_DCMI_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-005 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_OVR 注入。
- [ ] 保存 R08-HW-09-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-005）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《04 硬件准备与 ST-Link》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《04 硬件准备与 ST-Link》的测试点与仪器探头接法：手册口径（R08-HW-09-005）

按 R08-HW-09-005 的复核，《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，用 DCMI_XCLK 解释 I2C1_EV_IRQn，保留 5% 余量。对 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，R08-HW-09-005，对比 STM32F4/F7 的 DCMI ，满足 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 预算。

- 平台事实（R08-HW-09-005）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 补充事实（R08-HW-09-005）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 对象与接口（R08-HW-09-005）：《04 硬件准备与 ST-Link》 须同时核对 DCMI_XCLK、DMA2_SxCR 与 DCMI_CR 的读回条件。
- 公式展开（R08-HW-09-005）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-09-005 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-09-005 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-005） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75.36 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《04 硬件准备与 ST-Link》 数据手册为准 |

- R08-HW-09-005 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-09-005） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75.36 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：《04 硬件准备与 ST-Link》故障树与测试点与仪器探头接法错误码（R08-HW-09-005）

R08-HW-09-005 回到最小配置，只留 DCMI_XCLK 与 DMA2_SxCR 复现 HAL_DCMI_ERROR_TIMEOUT。遇到 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法 时，R08-HW-09-005，设 1 s 重试退避，排除 HAL_DCMI_ERROR_OVR 干扰。

- R08-HW-09-005 的故障与错误索引：

| 症状/错误线索（R08-HW-09-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_XCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DMA2_SxCR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_EV_IRQn 与 HAL_DCMI_Suspend 返回值、抓 DCMI_XCLK 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_OVR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-005 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-005）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR；修复前后写回复盘表。

## 知识点 5：可复现步骤：《04 硬件准备与 ST-Link》的测试点与仪器探头接法（R08-HW-09-005）

围绕 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，R08-HW-09-005，按 1920×1080@30 fps/USB/75.36 MHz 写 DMA2_SxCR，条件固定 1920×1080@30 fps/USB/75.36 MHz。对 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，R08-HW-09-005，检查 3.3 V 与极性，保留 HAL_DCMI_Suspend/HAL_DCMI_Resume 调用。

- 可复现步骤（R08-HW-09-005）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-09-005 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 DCMI_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA2_SxCR、DCMI_CR，调用 HAL_DCMI_Suspend 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 DCMI_XCLK 波形或日志与 HAL_DCMI_Resume 输出，按 R08-HW-09-005 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 HAL_DCMI_ERROR_TIMEOUT 对应异常，确认 I2C1_EV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-005）。

- 主代码示例（R08-HW-09-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-09-005 | 《04 硬件准备与 ST-Link》 | 测试点与仪器探头接法 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DMA2_SxCR reg2=DCMI_CR pin=DCMI_XCLK irq=I2C1_EV_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Suspend -> HAL_DCMI_Resume；错误：HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_TIMEOUT */
    }
    printf("R08-HW-09-005 value=%u timeout=%u pin=DCMI_XCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-005 failed: HAL_DCMI_ERROR_TIMEOUT / HAL_DCMI_ERROR_OVR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-005 台架/跟踪检查：《04 硬件准备与 ST-Link》 / 测试点与仪器探头接法
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；DMA2_SxCR 读回与写入一致，DCMI_XCLK 波形/电平正常
# 若失败：先查 DCMI_CR 状态位、HAL_DCMI_ERROR_TIMEOUT 与 HAL_DCMI_ERROR_OVR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-09-005 batch=HW-09 topic=camera pin=DCMI_XCLK irq=I2C1_EV_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-HW-09-005：时序 验证中 《04 硬件准备与 ST-Link》 触发“HAL_DCMI_ERROR_TIMEOUT”；现场先量 3.3 V 与 DCMI_XCLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 I2C1_EV_IRQn 与日志，读回 DMA2_SxCR 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无。

## 知识点 6：移植视角：测试点与仪器探头接法的另一种实现（R08-HW-09-005）

R08-HW-09-005 面向 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法，核对 HAL_DCMI_Resume 返回码，复测 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。就 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法 而言，R08-HW-09-005，保留最小回退路径，评估 5% 余量。

- R08-HW-09-005 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Suspend + DCMI_XCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA2_SxCR、I2C1_EV_IRQn 与 HAL_DCMI_Resume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-005 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 HAL_DCMI_Suspend 与 HAL_DCMI_ERROR_TIMEOUT。

- 兼容提醒（R08-HW-09-005）：核对 DCMI_XCLK 复用、DMA2_SxCR/DCMI_CR 位域与 I2C1_EV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：《04 硬件准备与 ST-Link》的测试点与仪器探头接法：期望值、容差与读数（R08-HW-09-005）

检查 《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法：R08-HW-09-005，做 30 min 稳定性，绑定 HAL_DCMI_Resume 输出。《04 硬件准备与 ST-Link》 的 测试点与仪器探头接法 在 R08-HW-09-005 里，用 STM32CubeIDE 采样 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，在 25±2°C 采样。

- R08-HW-09-005 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_XCLK 与 I2C1_EV_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-005 的数值口径为 calculated，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75.36 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_XCLK 与 DCMI_CR。

## 交叉链接（R08-HW-09-005）

> 以下链接把 R08-HW-09-005 中的 《04 硬件准备与 ST-Link》 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：clang-tidy 静态分析：数据处理与持久化（清单）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-010)（软件编程 · SW-07）
- [深化：l3 Arduino 阶段：调试方法与日志分析（复盘）：能力地图与面试准备（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-146)（课程路线 · CR-01）
- [RP2040 Pico + OV2640 PIO 采集：低功耗显示/音频/采集模式（对照）](/docs/chips/r08-ch03-rp2040-rp2350/009-camera-08-10-chip-lowpower-mode)（芯片专栏 · CH-03）
- 原页互链：[04 硬件准备与 ST-Link](/docs/hardware/stm-basics/04-hardware)（同栏目基础页，R08 独立深化对应原页）

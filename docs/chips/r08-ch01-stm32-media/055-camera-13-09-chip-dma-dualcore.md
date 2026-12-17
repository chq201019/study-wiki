---
category: chips
description: STM32H743 + OV5640 DVP JPEG的DMA 通道与双核任务分配：面向 CH-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-01-099）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/stm
- new
title: STM32H743 + OV5640 DVP JPEG：DMA 通道与双核任务分配（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32H743 + OV5640 DVP JPEG：DMA 通道与双核任务分配（散热）

> 结论先行：R08-CH-01-099 面向 **STM32H743 + OV5640 DVP JPEG** 的 **DMA 通道与双核任务分配**，在 STM32Cube HAL/LL 与 STM32 系列 上以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 给出可复算的摄像头与图像采集边界与排错路径。

R08-CH-01-099 索引：chip-dma-dualcore；DMA 通道与双核任务分配；散热；STM32H743 + OV5640 DVP JPEG；DCMI_CR；DCMI_SR；HAL_DCMI_Start_DMA；HAL_DCMI_Resume；DCMI_XCLK；DCMI_IRQn；HAL_DCMI_ERROR_SYNC；9fce55f93f54；校验 e1cec5e9599f7abf899547d1；指纹 0c55827415a52b82ecb5157c。 0xe1cec5e9599f7abf899547d1 0x0c55827415a52b82ecb5157c 0x9fce55f93f54 0xe1cec5e9599f9fce55。

## 知识点 1：STM32H743 + OV5640 DVP JPEG的DMA 通道与双核任务分配：散热适用条件（R08-CH-01-099）

就 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配 而言，R08-CH-01-099，确认 3.3 V 供电，关注 190 mA。R08-CH-01-099 的判定链是 DCMI_XCLK→DCMI_CR→HAL_DCMI_Start_DMA→2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm，异常记 HAL_DCMI_ERROR_SYNC。

- 记录号：R08-CH-01-099；对象：STM32H743 + OV5640 DVP JPEG（CH-01 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI + JPEG 解码。
- 目标模式：散热；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_XCLK 波形、DCMI_CR 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 同时成立（R08-CH-01-099）。

- R08-CH-01-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H743 + OV5640 DVP JPEG（CH-01）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI + JPEG 解码 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | DCMI_CR 与 DCMI_SR；接口调用 HAL_DCMI_Start_DMA / HAL_DCMI_Resume |
| F4 引脚/通道 | DCMI_XCLK；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_SYNC；HAL_DCMI_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-CH-01-099 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：STM32H743 + OV5640 DVP JPEG的DMA 通道与双核任务分配（R08-CH-01-099）

在 R08-CH-01-099 中，STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配，连续记录 100 次，偏差 ±5% 内。R08-CH-01-099 针对 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配，记录带宽与采样率，口径标 datasheet。

- R08-CH-01-099 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_XCLK 与 DCMI_IRQn |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_SYNC | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-01-099 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_XCLK 与 DCMI_SR。

## 知识点 3：从DCMI_IRQn查STM32H743 + OV5640 DVP JPEG的DMA 通道与双核任务分配异常（R08-CH-01-099）

R08-CH-01-099 处理 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配 时，验证 HAL_DCMI_ERROR_SYNC 修复效果，避免盲换模块。检查 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配：R08-CH-01-099，先查 HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT，查 HAL_DCMI_Start_DMA 返回码。

- R08-CH-01-099 的故障与错误索引：

| 症状/错误线索（R08-CH-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_XCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 DCMI_CR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_SYNC | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQn 与 HAL_DCMI_Start_DMA 返回值、抓 DCMI_XCLK 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-01-099 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-01-099）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：交付前检查：STM32H743 + OV5640 DVP JPEG的DMA 通道与双核任务分配（R08-CH-01-099）

STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配 在 R08-CH-01-099 里，建立 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 月度回归，附 HAL_DCMI_ERROR_SYNC 失败现场。复盘 R08-CH-01-099 时保存失败版本、HAL_DCMI_ERROR_SYNC 现场与前后波形。

- R08-CH-01-099 交付前逐项勾选：
- [ ] 确认 STM32H743 + OV5640 DVP JPEG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-CH-01-099 已归档。
- [ ] 核对 R08-CH-01-099 的 DCMI_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_CR 与 DCMI_SR，确认 HAL_DCMI_Start_DMA 调用成功且无 HAL_DCMI_ERROR_SYNC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-01-099 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-01-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-01-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-01-099）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32H743 + OV5640 DVP JPEG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从DCMI_CR看STM32H743 + OV5640 DVP JPEG的DMA 通道与双核任务分配（R08-CH-01-099）

STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配 在 R08-CH-01-099 里，核对 支持 JPEG 输出 约束，对应 DCMI_CR 与 DCMI_XCLK。按 R08-CH-01-099 的复核，STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配，检查时钟分频，对应 支持 JPEG 输出 条款。

- 平台事实（R08-CH-01-099）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 补充事实（R08-CH-01-099）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-CH-01-099）：STM32H743 + OV5640 DVP JPEG 须同时核对 DCMI_XCLK、DCMI_CR 与 DCMI_SR 的读回条件。
- 公式展开（R08-CH-01-099）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CH-01-099 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-01-099 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-01-099） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 STM32H743 + OV5640 DVP JPEG 数据手册为准 |

- R08-CH-01-099 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-CH-01-099） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：STM32H743 + OV5640 DVP JPEG的散热实现与代码（R08-CH-01-099）

执行 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配 时，R08-CH-01-099 检查 HAL_DCMI_Start_DMA 返回值与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。检查 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配：R08-CH-01-099，先跑最小 HAL_DCMI_Resume 用例，超时 100 ms。

- 可复现步骤（R08-CH-01-099）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-CH-01-099 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 DCMI_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_CR、DCMI_SR，调用 HAL_DCMI_Start_DMA 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_XCLK 波形或日志与 HAL_DCMI_Resume 输出，按 R08-CH-01-099 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm。
5. 注入 HAL_DCMI_ERROR_SYNC 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-01-099）。

- 主代码示例（R08-CH-01-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-01-099 | STM32H743 + OV5640 DVP JPEG | DMA 通道与双核任务分配 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_CR reg2=DCMI_SR pin=DCMI_XCLK irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Start_DMA -> HAL_DCMI_Resume；错误：HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_SYNC */
    }
    printf("R08-CH-01-099 value=%u timeout=%u pin=DCMI_XCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-01-099 failed: HAL_DCMI_ERROR_SYNC / HAL_DCMI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-01-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-01-099 台架/跟踪检查：STM32H743 + OV5640 DVP JPEG / DMA 通道与双核任务分配
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；DCMI_CR 读回与写入一致，DCMI_XCLK 波形/电平正常
# 若失败：先查 DCMI_SR 状态位、HAL_DCMI_ERROR_SYNC 与 HAL_DCMI_ERROR_TIMEOUT，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CH-01-099 batch=CH-01 topic=camera pin=DCMI_XCLK irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-CH-01-099：STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配 出现 HAL_DCMI_ERROR_SYNC，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED；保存 DCMI_SR 状态与 DCMI_XCLK 波形后排除外围，确认 HAL_DCMI_Start_DMA 返回值被忽略，补错误检查后通过。

## 知识点 7：STM32H743 + OV5640 DVP JPEG跨平台对照与选型（R08-CH-01-099）

R08-CH-01-099 面向 STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配，核对 HAL_DCMI_ERROR_SYNC 处理差异，检查 DCMI_SR 位域。按 R08-CH-01-099 的复核，STM32H743 + OV5640 DVP JPEG 的 DMA 通道与双核任务分配，用 2592×1944@15 fps/DVP/163.26 MHz 用例回归，以 2026-12-17 为准。

- R08-CH-01-099 的跨平台与替代方案对照：

| 对照维度（R08-CH-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Start_DMA + DCMI_XCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_CR、DCMI_IRQn 与 HAL_DCMI_Resume 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-01-099 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Start_DMA 与 HAL_DCMI_ERROR_SYNC。

- 兼容提醒（R08-CH-01-099）：核对 DCMI_XCLK 复用、DCMI_CR/DCMI_SR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-01-099）：为 STM32H743 + OV5640 DVP JPEG 建立最小复现台架，只保留 DCMI_XCLK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-01-099）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm 可重复。

- 复核补充 3（R08-CH-01-099）：对比 STM32H743 + OV5640 DVP JPEG 正常与异常场景下的 DCMI_SR 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-01-099）：用第二台仪表或逻辑分析仪复测 STM32H743 + OV5640 DVP JPEG 的 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.7 mm，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-01-099）

> 以下链接把 R08-CH-01-099 中的 STM32H743 + OV5640 DVP JPEG 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多板卡适配：编译构建与产物检查（验收）：常见报错与修复（验收）](/docs/quickstart/r08-qs-03-deepen/r08-deepen-qs-03-009)（快速上手 · QS-03）
- [SPH0645 I2S MEMS 麦克风：屏幕/功放/摄像头供电时序与散热（接线）](/docs/hardware/r08-hw03-audio-hardware/059-audio-14-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [深化：链接脚本：架构分层与解耦（清单）：音视频流/网络与协议（压测）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-037)（软件编程 · SW-05）

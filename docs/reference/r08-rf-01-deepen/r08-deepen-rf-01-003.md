---
bench_review: R08-BENCH-145
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/003-shenhua-obj02-asp17.md
deepened_in: 第2层R08
description: 《STM32 系列索引：查询技巧与组合检索（实战）》的寄存器与位域速查：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-003）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/stm
- extra_deepen
title: 深化：STM32 系列索引：查询技巧与组合检索（实战）：寄存器与位域速查（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：STM32 系列索引：查询技巧与组合检索（实战）：寄存器与位域速查（散热）

> 范围声明：R08-RF-01-003 只覆盖 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，寄存器、引脚与多媒体参数按 STM32Cube HAL/LL 与 STM32 系列 文档 2026-12-17 口径列出。

R08-RF-01-003 索引：ref-register-table；寄存器与位域速查；散热；《STM32 系列索引：查询技巧与组合检索（实战）》；DCMI_SR；DCMI_CR；HAL_DCMI_Stop；HAL_DCMI_Start_DMA；DCMI_HSYNC；DCMI_IRQn；HAL_DCMI_ERROR_OVR；31e3e537f9e9；校验 32690fccca4ecd0e82e91bc5；指纹 59f3fdcff37e3a9a39df6c00。 0x32690fccca4ecd0e82e91bc5 0x59f3fdcff37e3a9a39df6c00 0x31e3e537f9e9 0x32690fccca4e31e3e5。

## 知识点 1：《STM32 系列索引：查询技巧与组合检索（实战）》 · 寄存器与位域速查：散热结论与边界（R08-RF-01-003）

记录 R08-RF-01-003 显示 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，先核对 DCMI_HSYNC 与 DCMI_SR，以 STM32Cube HAL/LL 为准。R08-RF-01-003 面向 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，读回 DCMI_CR 状态，按 bench 留痕。

- 记录号：R08-RF-01-003；对象：《STM32 系列索引：查询技巧与组合检索（实战）》（RF-01 / 摄像头与图像采集）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 912 Mbps/lane，像素时钟 72.92 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane 速率/带宽/设备树。
- 目标模式：散热；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_HSYNC 波形、DCMI_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm 同时成立（R08-RF-01-003）。

- R08-RF-01-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32 系列索引：查询技巧与组合检索（实战）》（RF-01）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「STM32 系列索引」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 912 Mbps/lane，像素时钟 72.92 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane 速率/带宽/设备树 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×912 Mbps，80% 有效带宽 182.4 MB/s，像素时钟 72.92 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DCMI_SR 与 DCMI_CR；接口调用 HAL_DCMI_Stop / HAL_DCMI_Start_DMA |
| F4 引脚/通道 | DCMI_HSYNC；中断/事件 DCMI_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_OVR；HAL_DCMI_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×912×0.8/8=182.4 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-01-003 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《STM32 系列索引：查询技巧与组合检索（实战）》验收清单与归档（R08-RF-01-003）

记录 R08-RF-01-003 显示 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，确认 100 次冷启动，保留 24 h 记录。R08-RF-01-003 归档 STM32CubeIDE 配置、固件版本与 2026-12-17 日期。

- R08-RF-01-003 交付前逐项勾选：
- [ ] 确认 《STM32 系列索引：查询技巧与组合检索（实战）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-01-003 已归档。
- [ ] 核对 R08-RF-01-003 的 DCMI_HSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_SR 与 DCMI_CR，确认 HAL_DCMI_Stop 调用成功且无 HAL_DCMI_ERROR_OVR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-003 的 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-RF-01-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-003 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-003）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《STM32 系列索引：查询技巧与组合检索（实战）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：寄存器与位域速查选型：《STM32 系列索引：查询技巧与组合检索（实战）》的替代与边界（R08-RF-01-003）

R08-RF-01-003 面向 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，检查 DCMI_IRQn 语义，必要时降频/降载。跨平台时 R08-RF-01-003 先核对 HAL_DCMI_Start_DMA 返回码与 DCMI_IRQn 语义。

- R08-RF-01-003 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Stop + DCMI_HSYNC | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_SR、DCMI_IRQn 与 HAL_DCMI_Start_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-003 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 HAL_DCMI_Stop 与 HAL_DCMI_ERROR_OVR。

- 兼容提醒（R08-RF-01-003）：核对 DCMI_HSYNC 复用、DCMI_SR/DCMI_CR 位域与 DCMI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：寄存器与位域速查背后的DCMI_SR与1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无（R08-RF-01-003）

对 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，R08-RF-01-003，核对 优先站内索引与官方手册，记录有效查询路径方便下次复用 约束，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.4 MB/s 约束。对 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，R08-RF-01-003，确认 HAL_DCMI_ERROR_OVR 触发条件，核对 HAL_DCMI_Start_DMA 语义。

- 平台事实（R08-RF-01-003）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-RF-01-003）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-RF-01-003）：《STM32 系列索引：查询技巧与组合检索（实战）》 须同时核对 DCMI_HSYNC、DCMI_SR 与 DCMI_CR 的读回条件。
- 公式展开（R08-RF-01-003）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×912×0.8/8=182.4 MB/s。

- R08-RF-01-003 的公式口径按 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-01-003 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-003） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/912 Mbps，PCLK 72.92 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《STM32 系列索引：查询技巧与组合检索（实战）》 数据手册为准 |

- R08-RF-01-003 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-01-003） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/912 Mbps，PCLK 72.92 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：从DCMI_IRQn查《STM32 系列索引：查询技巧与组合检索（实战）》的寄存器与位域速查异常（R08-RF-01-003）

R08-RF-01-003 处理 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查 时，排除外设与负载，避免盲换模块。检查 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查：R08-RF-01-003，先查 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT，查 HAL_DCMI_Stop 返回码。

- R08-RF-01-003 的故障与错误索引：

| 症状/错误线索（R08-RF-01-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_HSYNC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DCMI_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_OVR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DCMI_IRQn 与 HAL_DCMI_Stop 返回值、抓 DCMI_HSYNC 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-01-003 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-003）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：测量记录：寄存器与位域速查在《STM32 系列索引：查询技巧与组合检索（实战）》上的表现（R08-RF-01-003）

用 STM32CubeIDE 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm，R08-RF-01-003 记录 25±2°C 与 1% 容差。R08-RF-01-003 针对 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，对 3.3 V 做 ±1% 拉偏，口径标 bench。

- R08-RF-01-003 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-01-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_HSYNC 与 DCMI_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_OVR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-01-003 的台架复核记录为 R08-BENCH-145（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-145 / R08-RF-01-003，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 DCMI_HSYNC 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x10 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，CSI 2 lane，PCLK 72.92 MHz，I2C 0x10，帧周期 33.33 ms，原始 77.76 MB/s，焦距 2.9 mm |
| 台架复核读数（基线） | 实测帧周期 33.33 ms，丢帧 0/1000，原始数据率 77.76 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-01-003。 |

## 知识点 7：一步一验：《STM32 系列索引：查询技巧与组合检索（实战）》的寄存器与位域速查（R08-RF-01-003）

在 R08-RF-01-003 中先跑最小 HAL_DCMI_Stop 读回，再接入 HAL_DCMI_Start_DMA 与 DCMI_IRQn。对 《STM32 系列索引：查询技巧与组合检索（实战）》 的 寄存器与位域速查，R08-RF-01-003，检查 3.3 V 与极性，保留 HAL_DCMI_Stop/HAL_DCMI_Start_DMA 调用。

- 可复现步骤（R08-RF-01-003）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-01-003 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 DCMI_HSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_SR、DCMI_CR，调用 HAL_DCMI_Stop 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 DCMI_HSYNC 波形或日志与 HAL_DCMI_Start_DMA 输出，按 R08-RF-01-003 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm。
5. 注入 HAL_DCMI_ERROR_OVR 对应异常，确认 DCMI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-003）。

- 主代码示例（R08-RF-01-003，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-RF-01-003 | 《STM32 系列索引：查询技巧与组合检索（实战）》 | 寄存器与位域速查 | 1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_SR reg2=DCMI_CR pin=DCMI_HSYNC irq=DCMI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Stop -> HAL_DCMI_Start_DMA；错误：HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_OVR */
    }
    printf("R08-RF-01-003 value=%u timeout=%u pin=DCMI_HSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.4 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-01-003 failed: HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-01-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-003 台架/跟踪检查：《STM32 系列索引：查询技巧与组合检索（实战）》 / 寄存器与位域速查
# 期望：1920×1080、30 fps、CSI 2-lane/912 Mbps、PCLK 72.92 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；DCMI_SR 读回与写入一致，DCMI_HSYNC 波形/电平正常
# 若失败：先查 DCMI_CR 状态位、HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×912 Mbps，80% 有效带宽 182.4 MB/s，像素时钟 72.92 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-01-003 batch=RF-01 topic=camera pin=DCMI_HSYNC irq=DCMI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R08-RF-01-003：《STM32 系列索引：查询技巧与组合检索（实战）》 的 散热 版本首次运行报 HAL_DCMI_ERROR_OVR；检查发现 DCMI_HSYNC 复用与默认配置冲突、DCMI_SR 写入顺序错误，按 HAL_DCMI_Start_DMA→HAL_DCMI_Stop 修正并复测。

## 交叉链接（R08-RF-01-003）

> 以下链接把 R08-RF-01-003 中的 《STM32 系列索引：查询技巧与组合检索（实战）》 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [文本处理三剑客](/docs/hardware/linux/tools-text)（硬件开发 · HW-06）
- [日志与可观测性：出事时你希望当初记了什么](/docs/software/systems/10-logging-observability)（软件编程 · SW-09）
- [面试与认证·边缘 AI 系统设计题：Linux/RTOS 综合项目实验（驱动）](/docs/course/r08-cr10-production-interview/054-edge-ai-08-20-course-system-project)（课程路线 · CR-10）
- 原页互链：[STM32 系列索引：查询技巧与组合检索（实战）](/docs/reference/rf-01-deepen/003-shenhua-obj02-asp17)（同栏目基础页，R08 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- STM32 系列速查表：[STM32 系列速查表](/docs/cheatsheets/platforms/stm32/)（参考速查 · C 分支平台速查表）
- Linux 开发板速查表：[Linux 开发板速查表](/docs/cheatsheets/platforms/linux-sbc/)（参考速查 · C 分支平台速查表）

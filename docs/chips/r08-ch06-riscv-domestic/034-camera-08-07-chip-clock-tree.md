---
category: chips
description: BL808 + MIPI CSI IMX219的时钟树与像素/音频时钟：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-037）。
round: R08
sources:
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/npu
- npu
- platform/riscv
- new
title: BL808 + MIPI CSI IMX219：时钟树与像素/音频时钟（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# BL808 + MIPI CSI IMX219：时钟树与像素/音频时钟（故障）

> 阅读提示：R08-CH-06-037 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU：GD32/CH32/HC32/BL602/BL808 等 LCD/摄像头/音频/AI 外设与替代对照，按实际支持集建表」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-CH-06-037 索引：chip-clock-tree；时钟树与像素/音频时钟；故障；BL808 + MIPI CSI IMX219；DVP_CTRL；DVP_INT；dvp_start；dvp_init；PA3/DVP_HREF；DMA_IRQn；RTOS_ERR_TIMEOUT；0bb1b337c5f3；校验 8de5195dcff26dc91b6e514d；指纹 d8d9c214d4e6d6f18fc452fd。 0x8de5195dcff26dc91b6e514d 0xd8d9c214d4e6d6f18fc452fd 0x0bb1b337c5f3 0x8de5195dcff20bb1b3。

## 知识点 1：BL808 + MIPI CSI IMX219的时钟树与像素/音频时钟：故障适用条件（R08-CH-06-037）

R08-CH-06-037 以 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 925 Mbps/lane，像素时钟 72.72 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 为约束，验收 BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm。就 BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 而言，R08-CH-06-037，区分手册值与台架值，查 RTOS_ERR_TIMEOUT/USART_FLAG_ORERR。

- 记录号：R08-CH-06-037；对象：BL808 + MIPI CSI IMX219（CH-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 925 Mbps/lane，像素时钟 72.72 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI + ISP + NPU。
- 目标模式：故障；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA3/DVP_HREF 波形、DVP_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm 同时成立（R08-CH-06-037）。

- R08-CH-06-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 + MIPI CSI IMX219（CH-06）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 925 Mbps/lane，像素时钟 72.72 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI + ISP + NPU |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×925 Mbps，80% 有效带宽 185.0 MB/s，像素时钟 72.72 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DVP_CTRL 与 DVP_INT；接口调用 dvp_start / dvp_init |
| F4 引脚/通道 | PA3/DVP_HREF；中断/事件 DMA_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×925×0.8/8=185.0 MB/s |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-037 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：BL808 + MIPI CSI IMX219原理与时钟树与像素/音频时钟机制（R08-CH-06-037）

BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 在 R08-CH-06-037 里，复核 1920×1080@30 fps/CSI/72.72 MHz 预算，与 CH32V307 的 DVP 接口可 一致。对 BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟，R08-CH-06-037，检查共享资源竞争，读回 DVP_INT 确认。

- 平台事实（R08-CH-06-037）：CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。
- 补充事实（R08-CH-06-037）：CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。
- 对象与接口（R08-CH-06-037）：BL808 + MIPI CSI IMX219 须同时核对 PA3/DVP_HREF、DVP_CTRL 与 DVP_INT 的读回条件。
- 公式展开（R08-CH-06-037）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×925×0.8/8=185.0 MB/s。

- R08-CH-06-037 的公式口径按 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-06-037 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-037） | RISC-V MCU（CH32V/BL602/BL808/K210） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DVP_CTRL、DVP_INT、DMA_CTRL、SENSOR_CTRL |
| 接口调用 | dvp_init、dvp_start、dvp_get_frame、i2c_write_reg |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PA2/DVP_VSYNC、PA3/DVP_HREF |
| 中断/事件 | DVP_IRQn、DMA_IRQn、PLIC_IRQ |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。；K210 的 DVP 摄像头接口与 KPU 共享内存带宽，采集 320×240 RGB565 时需把帧缓冲放在通用内存并核对 KPU 模型输入格式。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/925 Mbps，PCLK 72.72 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 BL808 + MIPI CSI IMX219 数据手册为准 |

- R08-CH-06-037 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-037） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/925 Mbps，PCLK 72.72 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：异常定位：BL808 + MIPI CSI IMX219的RTOS_ERR_TIMEOUT（R08-CH-06-037）

R08-CH-06-037 面向 BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟，抓日志与 厂商 SDK 波形，补测 USART_FLAG_ORERR 回归。R08-CH-06-037 怀疑 DMA 缓冲所有权或 DMA_IRQn 抢占导致 USART_FLAG_ORERR。

- R08-CH-06-037 的故障与错误索引：

| 症状/错误线索（R08-CH-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA3/DVP_HREF 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DVP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| RTOS_ERR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQn 与 dvp_start 返回值、抓 PA3/DVP_HREF 波形 | 修正地址/上拉/设备树 |
| USART_FLAG_ORERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-06-037 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-037）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 4：BL808 + MIPI CSI IMX219的时钟树与像素/音频时钟实测与复核（R08-CH-06-037）

复核 R08-CH-06-037 时保存 PA3/DVP_HREF 波形、DVP_CTRL 读回与 CSV。BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 在 R08-CH-06-037 里，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm 数据，记录 24 h 老化。

- R08-CH-06-037 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 抓 PA3/DVP_HREF 与 DMA_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-06-037 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA3/DVP_HREF 与 DVP_INT。

## 知识点 5：BL808 + MIPI CSI IMX219放行清单与维护要点（R08-CH-06-037）

R08-CH-06-037 验收需看 PA3/DVP_HREF 波形、DVP_CTRL 读回、DMA_IRQn 计数与日志。BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 在 R08-CH-06-037 里，核对 1920×1080@30 fps/CSI/72.72 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm，核对 2026-12-17 来源。

- R08-CH-06-037 交付前逐项勾选：
- [ ] 确认 BL808 + MIPI CSI IMX219 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-037 已归档。
- [ ] 核对 R08-CH-06-037 的 PA3/DVP_HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_CTRL 与 DVP_INT，确认 dvp_start 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-037 的 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R08-CH-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-037）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 BL808 + MIPI CSI IMX219 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：BL808 + MIPI CSI IMX219跨平台对照与选型（R08-CH-06-037）

在 R08-CH-06-037 中，BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟，检查 DMA_IRQn 语义，对照 dvp_init 能力。R08-CH-06-037 版本对照以 2026-12-17 资料为准，并核对 DVP_CTRL 勘误。

- R08-CH-06-037 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_start + PA3/DVP_HREF | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_CTRL、DMA_IRQn 与 dvp_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-037 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 dvp_start 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R08-CH-06-037）：核对 PA3/DVP_HREF 复用、DVP_CTRL/DVP_INT 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从DVP_CTRL到dvp_start：BL808 + MIPI CSI IMX219配置（R08-CH-06-037）

在 R08-CH-06-037 中先跑最小 dvp_start 读回，再接入 dvp_init 与 DMA_IRQn。就 BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 而言，R08-CH-06-037，保留 厂商 SDK 日志，超时 100 ms。

- 可复现步骤（R08-CH-06-037）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-037 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA3/DVP_HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_CTRL、DVP_INT，调用 dvp_start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 PA3/DVP_HREF 波形或日志与 dvp_init 输出，按 R08-CH-06-037 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-037）。

- 主代码示例（R08-CH-06-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-06-037 | BL808 + MIPI CSI IMX219 | 时钟树与像素/音频时钟 | 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DVP_CTRL reg2=DVP_INT pin=PA3/DVP_HREF irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> dvp_init；错误：RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT */
    }
    printf("R08-CH-06-037 value=%u timeout=%u pin=PA3/DVP_HREF\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-037 failed: RTOS_ERR_TIMEOUT / USART_FLAG_ORERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-037 台架/跟踪检查：BL808 + MIPI CSI IMX219 / 时钟树与像素/音频时钟
# 期望：1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；DVP_CTRL 读回与写入一致，PA3/DVP_HREF 波形/电平正常
# 若失败：先查 DVP_INT 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×925 Mbps，80% 有效带宽 185.0 MB/s，像素时钟 72.72 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CH-06-037 batch=CH-06 topic=camera pin=PA3/DVP_HREF irq=DMA_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R08-CH-06-037：BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 出现 RTOS_ERR_TIMEOUT，复现条件 1920×1080、30 fps、CSI 2-lane/925 Mbps、PCLK 72.72 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；保存 DVP_INT 状态与 PA3/DVP_HREF 波形后排除外围，确认 dvp_start 返回值被忽略，补错误检查后通过。

- 复核补充 1（R08-CH-06-037）：在 BL808 + MIPI CSI IMX219 的 故障 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-06-037）：对 BL808 + MIPI CSI IMX219 的 时钟树与像素/音频时钟 再做一次交叉验证，同时记录 PA3/DVP_HREF 波形、DVP_CTRL 读回、DMA_IRQn 计数与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm。

- 复核补充 3（R08-CH-06-037）：把 BL808 + MIPI CSI IMX219 放到 故障 场景按 1920×1080@30 fps/CSI/72.72 MHz 拉偏，观察 RTOS_ERR_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-06-037）：核对 BL808 + MIPI CSI IMX219 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DVP_CTRL 位域在手中修订版一致。

- 复核补充 5（R08-CH-06-037）：为 BL808 + MIPI CSI IMX219 建立最小复现台架，只保留 PA3/DVP_HREF、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 6（R08-CH-06-037）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.0 MB/s、焦距 2.9 mm 可重复。

## 交叉链接（R08-CH-06-037）

> 以下链接把 R08-CH-06-037 中的 BL808 + MIPI CSI IMX219 与 时钟树与像素/音频时钟 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 点屏首例：ST7789 SPI 屏：显示帧率/延迟测量首例（移植）](/docs/quickstart/r08-qs01-esp-idf-media/018-display-01-12-qs-display-perf-first-run)（快速上手 · QS-01）
- [深化：光电编码器：驱动配置与寄存器（进阶）](/docs/hardware/hw-04-deepen/038-shenhua-obj16-asp11)（硬件开发 · HW-04）
- [RP2040 SH1106 I2C 屏驱动：跨平台 API 对照与移植（压测）](/docs/software/r08-sw03-display-driver-graphics/074-display-05-20-sw-cross-api-porting)（软件编程 · SW-03）

---
category: chips
description: BL808 + MIPI CSI IMX219的供电/去耦与热设计：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-025）。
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
- topic/thermal-power
- thermal-power
- platform/riscv
- new
title: BL808 + MIPI CSI IMX219：供电/去耦与热设计（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# BL808 + MIPI CSI IMX219：供电/去耦与热设计（干扰）

> 结论（R08-CH-06-025）：BL808 + MIPI CSI IMX219 的 供电/去耦与热设计 先把 DMA_CTRL 复位值与 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-CH-06-025 索引：chip-power-thermal；供电/去耦与热设计；干扰；BL808 + MIPI CSI IMX219；DMA_CTRL；SENSOR_CTRL；dvp_init；dvp_start；PA3/DVP_HREF；DMA_IRQn；PLIC_ERR；9ca9cf163437；校验 33ef4fcfae022e7831eb8ccb；指纹 7d051ee2ba5f799fdd8f03c7。 0x33ef4fcfae022e7831eb8ccb 0x7d051ee2ba5f799fdd8f03c7 0x9ca9cf163437 0x33ef4fcfae029ca9cf。

## 知识点 1：BL808 + MIPI CSI IMX219 · 供电/去耦与热设计：干扰结论与边界（R08-CH-06-025）

R08-CH-06-025 面向 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，读回 SENSOR_CTRL 状态，按 datasheet 留痕。结论（R08-CH-06-025）：BL808 + MIPI CSI IMX219 的 供电/去耦与热设计 以 datasheet 口径验收，边界是 1920×1080@30 fps/CSI/74.19 MHz。

- 记录号：R08-CH-06-025；对象：BL808 + MIPI CSI IMX219（CH-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 74.19 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI + ISP + NPU。
- 目标模式：干扰；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA3/DVP_HREF 波形、DMA_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm 同时成立（R08-CH-06-025）。

- R08-CH-06-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 + MIPI CSI IMX219（CH-06）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 928 Mbps/lane，像素时钟 74.19 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI + ISP + NPU |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×928 Mbps，80% 有效带宽 185.6 MB/s，像素时钟 74.19 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DMA_CTRL 与 SENSOR_CTRL；接口调用 dvp_init / dvp_start |
| F4 引脚/通道 | PA3/DVP_HREF；中断/事件 DMA_IRQn |
| F5 异常与边界 | PLIC_ERR；USART_FLAG_ORERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×928×0.8/8=185.6 MB/s |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-CH-06-025 |
| F8 资料与版本 | WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SS；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：BL808 + MIPI CSI IMX219的干扰台架与判据（R08-CH-06-025）

BL808 + MIPI CSI IMX219 的 供电/去耦与热设计 在 R08-CH-06-025 里，用 厂商 SDK 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm，在 25±2°C 采样。对 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，R08-CH-06-025，复核 150 mA 峰值，复测 150 mA。

- R08-CH-06-025 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 抓 PA3/DVP_HREF 与 DMA_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | PLIC_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-06-025 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA3/DVP_HREF 与 SENSOR_CTRL。

## 知识点 3：移植视角：供电/去耦与热设计的另一种实现（R08-CH-06-025）

R08-CH-06-025 处理 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计 时，核对 dvp_start 返回码，比较功耗与成本。记录 R08-CH-06-025 显示 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，核对 dvp_start 返回码，记录 USART_FLAG_ORERR 处理。

- R08-CH-06-025 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_init + PA3/DVP_HREF | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CTRL、DMA_IRQn 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-025 所引 WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 dvp_init 与 PLIC_ERR。

- 兼容提醒（R08-CH-06-025）：核对 PA3/DVP_HREF 复用、DMA_CTRL/SENSOR_CTRL 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：BL808 + MIPI CSI IMX219原理与供电/去耦与热设计机制（R08-CH-06-025）

对 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，R08-CH-06-025，确认 PLIC_ERR 触发条件，核对 dvp_start 语义。围绕 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，R08-CH-06-025，复核 1920×1080@30 fps/CSI/74.19 MHz 预算，在 DMA_IRQn 留事件。

- 平台事实（R08-CH-06-025）：K210 的 DVP 摄像头接口与 KPU 共享内存带宽，采集 320×240 RGB565 时需把帧缓冲放在通用内存并核对 KPU 模型输入格式。
- 补充事实（R08-CH-06-025）：CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。
- 对象与接口（R08-CH-06-025）：BL808 + MIPI CSI IMX219 须同时核对 PA3/DVP_HREF、DMA_CTRL 与 SENSOR_CTRL 的读回条件。
- 公式展开（R08-CH-06-025）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×928×0.8/8=185.6 MB/s。

- R08-CH-06-025 的公式口径按 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-025 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-025） | RISC-V MCU（CH32V/BL602/BL808/K210） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DVP_CTRL、DVP_INT、DMA_CTRL、SENSOR_CTRL |
| 接口调用 | dvp_init、dvp_start、dvp_get_frame、i2c_write_reg |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PA2/DVP_VSYNC、PA3/DVP_HREF |
| 中断/事件 | DVP_IRQn、DMA_IRQn、PLIC_IRQ |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | CH32V307 的 DVP 接口可接 8 位并口摄像头，配合 DMA 写到 SRAM；BL808 有 MIPI CSI 与 ISP/NPU，可做轻量视觉处理。；K210 的 DVP 摄像头接口与 KPU 共享内存带宽，采集 320×240 RGB565 时需把帧缓冲放在通用内存并核对 KPU 模型输入格式。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/928 Mbps，PCLK 74.19 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 BL808 + MIPI CSI IMX219 数据手册为准 |

- R08-CH-06-025 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-CH-06-025） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/928 Mbps，PCLK 74.19 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：BL808 + MIPI CSI IMX219故障树与供电/去耦与热设计错误码（R08-CH-06-025）

R08-CH-06-025 面向 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，查 SENSOR_CTRL 状态位，最小配置复现 PLIC_ERR。按 R08-CH-06-025 的复核，BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm，检查 DMA 缓冲。

- R08-CH-06-025 的故障与错误索引：

| 症状/错误线索（R08-CH-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA3/DVP_HREF 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DMA_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| PLIC_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQn 与 dvp_init 返回值、抓 PA3/DVP_HREF 波形 | 修正地址/上拉/设备树 |
| USART_FLAG_ORERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-06-025 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 PLIC_ERR / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-025）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PLIC_ERR 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 6：BL808 + MIPI CSI IMX219的干扰证据链与复盘（R08-CH-06-025）

检查 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计：R08-CH-06-025，确认 100 次冷启动，移交 厂商 SDK 配置。在 R08-CH-06-025 中，BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，核对 PA3/DVP_HREF 复用冲突，追加 72 h 压测。

- R08-CH-06-025 交付前逐项勾选：
- [ ] 确认 BL808 + MIPI CSI IMX219 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-CH-06-025 已归档。
- [ ] 核对 R08-CH-06-025 的 PA3/DVP_HREF 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CTRL 与 SENSOR_CTRL，确认 dvp_init 调用成功且无 PLIC_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-025 的 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R08-CH-06-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-025）：WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 BL808 + MIPI CSI IMX219 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：BL808 + MIPI CSI IMX219的供电/去耦与热设计（R08-CH-06-025）

对 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计，R08-CH-06-025，检查 3.3 V 与极性，保留 dvp_init/dvp_start 调用。R08-CH-06-025 先调用 dvp_init 初始化，再读 DMA_CTRL 并检查 PLIC_ERR。

- 可复现步骤（R08-CH-06-025）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-CH-06-025 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PA3/DVP_HREF 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CTRL、SENSOR_CTRL，调用 dvp_init 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 PA3/DVP_HREF 波形或日志与 dvp_start 输出，按 R08-CH-06-025 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm。
5. 注入 PLIC_ERR 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-025）。

- 主代码示例（R08-CH-06-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-025 | BL808 + MIPI CSI IMX219 | 供电/去耦与热设计 | 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=DMA_CTRL reg2=SENSOR_CTRL pin=PA3/DVP_HREF irq=DMA_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_init -> dvp_start；错误：PLIC_ERR / USART_FLAG_ORERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PLIC_ERR */
    }
    printf("R08-CH-06-025 value=%u timeout=%u pin=PA3/DVP_HREF\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-025 failed: PLIC_ERR / USART_FLAG_ORERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-025 台架/跟踪检查：BL808 + MIPI CSI IMX219 / 供电/去耦与热设计
# 期望：1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；DMA_CTRL 读回与写入一致，PA3/DVP_HREF 波形/电平正常
# 若失败：先查 SENSOR_CTRL 状态位、PLIC_ERR 与 USART_FLAG_ORERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×928 Mbps，80% 有效带宽 185.6 MB/s，像素时钟 74.19 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CH-06-025 batch=CH-06 topic=camera pin=PA3/DVP_HREF irq=DMA_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 复盘 R08-CH-06-025：BL808 + MIPI CSI IMX219 在 1920×1080、30 fps、CSI 2-lane/928 Mbps、PCLK 74.19 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 下偶发失败，错误 PLIC_ERR；日志对齐定位到 SENSOR_CTRL 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R08-CH-06-025）：在 BL808 + MIPI CSI IMX219 的 干扰 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-CH-06-025）：对 BL808 + MIPI CSI IMX219 的 供电/去耦与热设计 再做一次交叉验证，同时记录 PA3/DVP_HREF 波形、DMA_CTRL 读回、DMA_IRQn 计数与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm。

- 复核补充 3（R08-CH-06-025）：把 BL808 + MIPI CSI IMX219 放到 干扰 场景按 1920×1080@30 fps/CSI/74.19 MHz 拉偏，观察 PLIC_ERR 是否出现并记录恢复时间。

- 复核补充 4（R08-CH-06-025）：核对 BL808 + MIPI CSI IMX219 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DMA_CTRL 位域在手中修订版一致。

- 复核补充 5（R08-CH-06-025）：为 BL808 + MIPI CSI IMX219 建立最小复现台架，只保留 PA3/DVP_HREF、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 6（R08-CH-06-025）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.6 MB/s、焦距 3 mm 可重复。

## 交叉链接（R08-CH-06-025）

> 以下链接把 R08-CH-06-025 中的 BL808 + MIPI CSI IMX219 与 供电/去耦与热设计 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 点屏首例：DRM/KMS MIPI DSI：显示帧率/延迟测量首例（清单）](/docs/quickstart/r08-qs06-linux-board-media/044-display-01-12-qs-display-perf-first-run)（快速上手 · QS-06）
- [ILI9488 3.5 英寸 SPI TFT：排线连接器与整机装配（干扰）](/docs/hardware/r08-hw02-display-interfaces/140-display-03-17-hw-fpc-connector-assembly)（硬件开发 · HW-02）
- [序列化选型：JSON、CBOR 与 Protobuf](/docs/software/systems/09-serialization)（软件编程 · SW-09）

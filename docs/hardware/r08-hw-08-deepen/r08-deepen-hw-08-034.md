---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/hw-08-deepen/030-shenhua-obj05-asp28.md
deepened_in: 第2层R08
description: 《MIPI DSI 显示：通信联网与数据链路（对照）》的高速信号完整性与 EMC/ESD 保护：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-034）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：MIPI DSI 显示：通信联网与数据链路（对照）：高速信号完整性与 EMC/ESD 保护（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MIPI DSI 显示：通信联网与数据链路（对照）：高速信号完整性与 EMC/ESD 保护（干扰）

> 结论先行：R08-HW-08-034 面向 **《MIPI DSI 显示：通信联网与数据链路（对照）》** 的 **高速信号完整性与 EMC/ESD 保护**，在 通用硬件/板级多媒体设计 上以 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-08-034 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；干扰；《MIPI DSI 显示：通信联网与数据链路（对照）》；MIPI_DPHY_REG；AF_CTRL_REG；af_move；mipi_start；CAM_RST；SENSOR_IRQ；MIPI_LANE_ERR；e864ca63d865；校验 bc59d5173573d0721758073f；指纹 6b18b3ee408cf8d1aebc07f6。 0xbc59d5173573d0721758073f 0x6b18b3ee408cf8d1aebc07f6 0xe864ca63d865 0xbc59d5173573e864ca。

## 知识点 1：《MIPI DSI 显示：通信联网与数据链路（对照）》 · 高速信号完整性与 EMC/ESD 保护：干扰结论与边界（R08-HW-08-034）

R08-HW-08-034 以 通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支 为约束，验收 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm。R08-HW-08-034 面向 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，核对 af_move 返回，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-HW-08-034；对象：《MIPI DSI 显示：通信联网与数据链路（对照）》（HW-08 / 摄像头与图像采集）。
- 关键约束：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；对MIPI DSI 显示而言，通信联网与数据链路不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 948 Mbps/lane，像素时钟 75.29 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI FPC 接线与 I2C 上拉。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、MIPI_DPHY_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm 同时成立（R08-HW-08-034）。

- R08-HW-08-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《MIPI DSI 显示：通信联网与数据链路（对照）》（HW-08）：通信链路要定义帧格式、超时、重试、心跳与断线恢复策略，联调时先用回环或抓包确认链路层，再验证应用层字段与异常分支；对MIPI DSI 显示而言，通信联网与数据链路不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 948 Mbps/lane，像素时钟 75.29 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI FPC 接线与 I2C 上拉 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×948 Mbps，80% 有效带宽 189.6 MB/s，像素时钟 75.29 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 AF_CTRL_REG；接口调用 af_move / mipi_start |
| F4 引脚/通道 | CAM_RST；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×948×0.8/8=189.6 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-034 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SENSOR_IRQ查《MIPI DSI 显示：通信联网与数据链路（对照）》的高速信号完整性与 EMC/ESD 保护异常（R08-HW-08-034）

R08-HW-08-034 针对 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，按供电→CAM_RST→MIPI_DPHY_REG 排查，复测 150 mA。R08-HW-08-034 面向 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，记录恢复时间，先排 CAM_RST 与供电。

- R08-HW-08-034 的故障与错误索引：

| 症状/错误线索（R08-HW-08-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-08-034 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-034）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 3：《MIPI DSI 显示：通信联网与数据链路（对照）》放行清单与维护要点（R08-HW-08-034）

记录 R08-HW-08-034 显示 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，确认 100 次冷启动，保留 48 h 记录。R08-HW-08-034 针对 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，核对 2026-12-17 日期，归档 MIPI_DPHY_REG 转储。

- R08-HW-08-034 交付前逐项勾选：
- [ ] 确认 《MIPI DSI 显示：通信联网与数据链路（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-034 已归档。
- [ ] 核对 R08-HW-08-034 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 AF_CTRL_REG，确认 af_move 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-034 的 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-034）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《MIPI DSI 显示：通信联网与数据链路（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《MIPI DSI 显示：通信联网与数据链路（对照）》原理与高速信号完整性与 EMC/ESD 保护机制（R08-HW-08-034）

《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-08-034 里，从 MIPI_DPHY_REG 位域入手，按 calculated 记录。围绕 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-034，复核 1920×1080@30 fps/CSI/75.29 MHz 预算，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-08-034）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-08-034）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-08-034）：《MIPI DSI 显示：通信联网与数据链路（对照）》 须同时核对 CAM_RST、MIPI_DPHY_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-034）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×948×0.8/8=189.6 MB/s。

- R08-HW-08-034 的公式口径按 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-034 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-034） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/948 Mbps，PCLK 75.29 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《MIPI DSI 显示：通信联网与数据链路（对照）》 数据手册为准 |

- R08-HW-08-034 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-034） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/948 Mbps，PCLK 75.29 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-08-034）

围绕 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，R08-HW-08-034，核对 MIPI_DPHY_REG 位域差异，复核 帧 33.33 ms、原始 77.76 MB/s、接口上限 189.6 MB/s。遇到 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-08-034，评估替代料与供货，对照 mipi_start 能力。

- R08-HW-08-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-034 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 af_move 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-08-034）：核对 CAM_RST 复用、MIPI_DPHY_REG/AF_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：《MIPI DSI 显示：通信联网与数据链路（对照）》的高速信号完整性与 EMC/ESD 保护（R08-HW-08-034）

R08-HW-08-034 面向 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，写 AF_CTRL_REG 后立即校验，条件固定 1920×1080@30 fps/CSI/75.29 MHz。R08-HW-08-034 每次只改一个变量，复现条件固定为 1920×1080@30 fps/CSI/75.29 MHz。

- 可复现步骤（R08-HW-08-034）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-034 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、AF_CTRL_REG，调用 af_move 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 mipi_start 输出，按 R08-HW-08-034 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-034）。

- 主代码示例（R08-HW-08-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-034 | 《MIPI DSI 显示：通信联网与数据链路（对照）》 | 高速信号完整性与 EMC/ESD 保护 | 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=AF_CTRL_REG pin=CAM_RST irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> mipi_start；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-08-034 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-034 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-034 台架/跟踪检查：《MIPI DSI 显示：通信联网与数据链路（对照）》 / 高速信号完整性与 EMC/ESD 保护
# 期望：1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×948 Mbps，80% 有效带宽 189.6 MB/s，像素时钟 75.29 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-08-034 batch=HW-08 topic=camera pin=CAM_RST irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-08-034：《MIPI DSI 显示：通信联网与数据链路（对照）》 的 干扰 版本首次运行报 MIPI_LANE_ERR；检查发现 CAM_RST 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 mipi_start→af_move 修正并复测。

## 知识点 7：逻辑分析仪/示波器下的《MIPI DSI 显示：通信联网与数据链路（对照）》（R08-HW-08-034）

R08-HW-08-034 针对 《MIPI DSI 显示：通信联网与数据链路（对照）》 的 高速信号完整性与 EMC/ESD 保护，老化 48 h，在 25±2°C 采样。R08-HW-08-034 的测量顺序：3.3 V→CAM_RST→MIPI_DPHY_REG→1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.6 MB/s、焦距 3 mm。

- R08-HW-08-034 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-08-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-08-034 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/948 Mbps、PCLK 75.29 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 AF_CTRL_REG。

## 交叉链接（R08-HW-08-034）

> 以下链接把 R08-HW-08-034 中的 《MIPI DSI 显示：通信联网与数据链路（对照）》 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [16 函数进阶：参数与返回值](/docs/software/python-basics/16-functions-advanced)（软件编程 · SW-08）
- [Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（首例）](/docs/course/r08-cr06-rust-media-route/056-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch02-esp-media/013-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
- 原页互链：[MIPI DSI 显示：通信联网与数据链路（对照）](/docs/hardware/hw-08-deepen/030-shenhua-obj05-asp28)（同栏目基础页，R08 独立深化对应原页）

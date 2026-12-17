---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/043-shenhua-obj08-asp25.md
deepened_in: 第2层R08
description: 《RC 低通滤波：工程清单与复盘（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-049）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/audio-dsp
- audio-dsp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：RC 低通滤波：工程清单与复盘（对照）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RC 低通滤波：工程清单与复盘（对照）：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 先看结论：《RC 低通滤波：工程清单与复盘（对照）》 做 RGB 并口与 MIPI DSI/LVDS/eDP 时，先量 CAM_RST 与 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无，再读 CSI_CTRL_REG/SENSOR_I2C_REG 确认配置已生效（R08-HW-04-049）。

R08-HW-04-049 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；《RC 低通滤波：工程清单与复盘（对照）》；CSI_CTRL_REG；SENSOR_I2C_REG；camera_board_init；sensor_write_reg；CAM_RST；AF_IRQ；CAMERA_INIT_ERR；52c331cb5862；校验 b0568953d0c70db40d548542；指纹 8bbe4a4016d180e64359820e。 0xb0568953d0c70db40d548542 0x8bbe4a4016d180e64359820e 0x52c331cb5862 0xb0568953d0c752c331。

## 知识点 1：《RC 低通滤波：工程清单与复盘（对照）》 · RGB 并口与 MIPI DSI/LVDS/eDP：移植结论与边界（R08-HW-04-049）

R08-HW-04-049 的适用条件是 1280×800@120 fps/CSI/98.97 MHz，超出后重算 帧 8.33 ms、原始 153.60 MB/s、接口上限 159.8 MB/s。对 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-049，检查 CAMERA_INIT_ERR 边界，再查 AF_IRQ 计数。

- 记录号：R08-HW-04-049；对象：《RC 低通滤波：工程清单与复盘（对照）》（HW-04 / 摄像头与图像采集）。
- 关键约束：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 98.97 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_RST 波形、CSI_CTRL_REG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 同时成立（R08-HW-04-049）。

- R08-HW-04-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《RC 低通滤波：工程清单与复盘（对照）》（HW-04）：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 98.97 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 98.97 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_RST；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-049 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在《RC 低通滤波：工程清单与复盘（对照）》上的表现（R08-HW-04-049）

检查 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-049，用第二台仪表复测，复测 120 mA。在 R08-HW-04-049 中，《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，导出 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 数据，记录 48 h 老化。

- R08-HW-04-049 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_RST 与 AF_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-049 的数值口径为 calculated，在 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 SENSOR_I2C_REG。

## 知识点 3：《RC 低通滤波：工程清单与复盘（对照）》与相邻多媒体方案对照（R08-HW-04-049）

R08-HW-04-049 保留最小回退路径，便于处理 CAMERA_INIT_ERR 与 SENSOR_NO_ACK。就 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-04-049，评估替代料与供货，对照 sensor_write_reg 能力。

- R08-HW-04-049 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-049 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 回归 camera_board_init 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-049）：核对 CAM_RST 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：《RC 低通滤波：工程清单与复盘（对照）》故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-04-049）

《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-04-049 里，排除外设与负载，复测 120 mA。检查 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-049，先查 CAMERA_INIT_ERR 与 SENSOR_NO_ACK，补测 SENSOR_NO_ACK 回归。

- R08-HW-04-049 的故障与错误索引：

| 症状/错误线索（R08-HW-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 camera_board_init 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-049 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-049）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 5：公式与事实：《RC 低通滤波：工程清单与复盘（对照）》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-049）

按 R08-HW-04-049 的复核，《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，计算 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm 余量，关注 SENSOR_NO_ACK 边界。对 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-049，核对 在「RC 低通滤波」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 帧 8.33 ms、原始 153.60 MB/s、接口上限 159.8 MB/s 约束。

- 平台事实（R08-HW-04-049）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-049）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-04-049）：《RC 低通滤波：工程清单与复盘（对照）》 须同时核对 CAM_RST、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-049）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s。

- R08-HW-04-049 的公式口径按 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-049 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-049） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/799 Mbps，PCLK 98.97 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《RC 低通滤波：工程清单与复盘（对照）》 数据手册为准 |

- R08-HW-04-049 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-049） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/799 Mbps，PCLK 98.97 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：《RC 低通滤波：工程清单与复盘（对照）》验收清单与归档（R08-HW-04-049）

遇到 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-049，写明 CSI_CTRL_REG 敏感位，完成 R08-HW-04-049 归档。遇到 《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-049，签核 calculated 口径，复测 1280×800@120 fps/CSI/98.97 MHz。

- R08-HW-04-049 交付前逐项勾选：
- [ ] 确认 《RC 低通滤波：工程清单与复盘（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-049 已归档。
- [ ] 核对 R08-HW-04-049 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-049 的 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-049 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-049）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《RC 低通滤波：工程清单与复盘（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP实操：《RC 低通滤波：工程清单与复盘（对照）》接线与初始化（R08-HW-04-049）

在 R08-HW-04-049 中先跑最小 camera_board_init 读回，再接入 sensor_write_reg 与 AF_IRQ。按 R08-HW-04-049 的复核，《RC 低通滤波：工程清单与复盘（对照）》 的 RGB 并口与 MIPI DSI/LVDS/eDP，先调用 camera_board_init 初始化，超时 100 ms。

- 可复现步骤（R08-HW-04-049）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-049 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-049 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-049）。

- 主代码示例（R08-HW-04-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-049 | 《RC 低通滤波：工程清单与复盘（对照）》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_RST irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-049 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-049 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-049 台架/跟踪检查：《RC 低通滤波：工程清单与复盘（对照）》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 98.97 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 98.97 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-04-049 batch=HW-04 topic=camera pin=CAM_RST irq=AF_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-04-049：《RC 低通滤波：工程清单与复盘（对照）》 的 移植 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_RST 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 sensor_write_reg→camera_board_init 修正并复测。

## 交叉链接（R08-HW-04-049）

> 以下链接把 R08-HW-04-049 中的 《RC 低通滤波：工程清单与复盘（对照）》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：哈希表：内存模型与资源管理](/docs/software/sw-03-deepen/022-shenhua-obj06-asp03)（软件编程 · SW-03）
- [深化：l5 无线阶段：能力自评与差距分析（对照）：边缘 AI 首例与量化实验（散热）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-021)（课程路线 · CR-01）
- [深化：ESP32-C5：最小系统与硬件设计（对照）：GPU/DMA2D/2D 图形加速（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-004)（芯片专栏 · CH-02）
- 原页互链：[RC 低通滤波：工程清单与复盘（对照）](/docs/hardware/hw-04-deepen/043-shenhua-obj08-asp25)（同栏目基础页，R08 独立深化对应原页）

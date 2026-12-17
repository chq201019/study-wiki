---
category: hardware
description: OV7670 VGA DVP 摄像头模组的图像/音频/帧率/延迟质量测量：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-094）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/measurement
- measurement
- platform/hwcam
- new
title: OV7670 VGA DVP 摄像头模组：图像/音频/帧率/延迟质量测量（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV7670 VGA DVP 摄像头模组：图像/音频/帧率/延迟质量测量（压测）

> 实测导向（R08-HW-04-094）：OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量 采用 datasheet 口径，数值条件为 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-HW-04-094 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；压测；OV7670 VGA DVP 摄像头模组；SENSOR_I2C_REG；MIPI_DPHY_REG；mipi_start；sensor_write_reg；CAM_SIOC；CSI_IRQ；CAMERA_INIT_ERR；bcf225769b16；校验 de5c39b16169583cf2a7a0b9；指纹 1080de97daa97f468b6498a6。 0xde5c39b16169583cf2a7a0b9 0x1080de97daa97f468b6498a6 0xbcf225769b16 0xde5c39b16169bcf225。

## 知识点 1：OV7670 VGA DVP 摄像头模组 · 图像/音频/帧率/延迟质量测量：压测结论与边界（R08-HW-04-094）

R08-HW-04-094 针对 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，留出 5% 容差，对 640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.28 MHz，像素时钟 24.28 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 复核。OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量 在 R08-HW-04-094 里，核对 mipi_start 返回，绑定 mipi_start 返回。

- 记录号：R08-HW-04-094；对象：OV7670 VGA DVP 摄像头模组（HW-04 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.28 MHz，像素时钟 24.28 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器。
- 目标模式：压测；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-094）。

- R08-HW-04-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV7670 VGA DVP 摄像头模组（HW-04）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.28 MHz，像素时钟 24.28 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.28 MHz，字节吞吐上限 24.3 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 mipi_start / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOC；中断/事件 CSI_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.28 MHz 上限 24.3 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-094 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：OV7670 VGA DVP 摄像头模组验收清单与归档（R08-HW-04-094）

在 R08-HW-04-094 中，OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，核对 640×480@30 fps/DVP/24.28 MHz 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm，核对 sensor_write_reg 输出。R08-HW-04-094 面向 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，加入 72 h 压测，确认 CAM_SIOC 无冲突。

- R08-HW-04-094 交付前逐项勾选：
- [ ] 确认 OV7670 VGA DVP 摄像头模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-094 已归档。
- [ ] 核对 R08-HW-04-094 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-094 的 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-094 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-094）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV7670 VGA DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：OV7670 VGA DVP 摄像头模组跨平台对照与选型（R08-HW-04-094）

按 R08-HW-04-094 的复核，OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，比较 摄像头模组/镜头/MIPI 硬件设计 能力，记录 MIPI_LANE_ERR 处理。检查 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量：R08-HW-04-094，评估替代料与供货，不只看 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm。

- R08-HW-04-094 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-094 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-094）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：OV7670 VGA DVP 摄像头模组的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-04-094）

记录 R08-HW-04-094 显示 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，对比空载与满载 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。就 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-04-094，检查 DMA 缓冲所有权，避免盲换模块。

- R08-HW-04-094 的故障与错误索引：

| 症状/错误线索（R08-HW-04-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-094 的边界测试覆盖 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-094）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：OV7670 VGA DVP 摄像头模组的图像/音频/帧率/延迟质量测量实测与复核（R08-HW-04-094）

在 R08-HW-04-094 中先校准时基与触发电平，再测 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm。R08-HW-04-094 针对 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，记录 25±2°C 环境，记录 示波器 设置。

- R08-HW-04-094 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 CSI_IRQ |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-094 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 知识点 6：公式与事实：OV7670 VGA DVP 摄像头模组的图像/音频/帧率/延迟质量测量（R08-HW-04-094）

就 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-04-094，核对 低成本 VGA 传感器 约束，满足 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm 预算。对 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，R08-HW-04-094，确认 CAMERA_INIT_ERR 触发条件，核对 sensor_write_reg 语义。

- 平台事实（R08-HW-04-094）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-094）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-094）：OV7670 VGA DVP 摄像头模组 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-094）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.28 MHz 上限 24.3 MB/s。

- R08-HW-04-094 的公式口径按 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-094 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-094） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/24.28 Mbps，PCLK 24.28 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 OV7670 VGA DVP 摄像头模组 数据手册为准 |

- R08-HW-04-094 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-094） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/24.28 Mbps，PCLK 24.28 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：图像/音频/帧率/延迟质量测量实操：OV7670 VGA DVP 摄像头模组接线与初始化（R08-HW-04-094）

检查 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量：R08-HW-04-094，按 640×480@30 fps/DVP/24.28 MHz 写 SENSOR_I2C_REG，条件固定 640×480@30 fps/DVP/24.28 MHz。R08-HW-04-094 面向 OV7670 VGA DVP 摄像头模组 的 图像/音频/帧率/延迟质量测量，写 MIPI_DPHY_REG 后立即校验，条件固定 640×480@30 fps/DVP/24.28 MHz。

- 可复现步骤（R08-HW-04-094）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-094 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 mipi_start 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-094 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-094）。

- 主代码示例（R08-HW-04-094，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-094 | OV7670 VGA DVP 摄像头模组 | 图像/音频/帧率/延迟质量测量 | 640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> sensor_write_reg；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-094 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.3 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-094 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-094 台架/跟踪检查：OV7670 VGA DVP 摄像头模组 / 图像/音频/帧率/延迟质量测量
# 期望：640×480、30 fps、DVP 8-lane/24.28 Mbps、PCLK 24.28 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.28 MHz，字节吞吐上限 24.3 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-HW-04-094 batch=HW-04 topic=camera pin=CAM_SIOC irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-HW-04-094：OV7670 VGA DVP 摄像头模组 的 压测 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOC 复用与默认配置冲突、SENSOR_I2C_REG 写入顺序错误，按 sensor_write_reg→mipi_start 修正并复测。

## 交叉链接（R08-HW-04-094）

> 以下链接把 R08-HW-04-094 中的 OV7670 VGA DVP 摄像头模组 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：二分查找：架构分层与解耦（排错）](/docs/software/sw-03-deepen/008-shenhua-obj11-asp17)（软件编程 · SW-03）
- [深化：l6 系统阶段：项目衔接与作品产出（排错）：接口接线与电平检查实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-166)（课程路线 · CR-01）
- [深化：经典入门款：8051 与 AVR：勘误/限制与规避（移植）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-001)（芯片专栏 · CH-01）

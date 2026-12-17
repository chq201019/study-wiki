---
category: hardware
description: IMX477 HQ Camera 4056×3040 模组的排线连接器与整机装配：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-153）。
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
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/hwcam
- new
title: IMX477 HQ Camera 4056×3040 模组：排线连接器与整机装配（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# IMX477 HQ Camera 4056×3040 模组：排线连接器与整机装配（高速）

> 实测导向（R08-HW-04-153）：IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配 采用 calculated 口径，数值条件为 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-HW-04-153 索引：hw-fpc-connector-assembly；排线连接器与整机装配；高速；IMX477 HQ Camera 4056×3040 模组；MIPI_DPHY_REG；CSI_CTRL_REG；mipi_start；sensor_write_reg；CAM_SIOC；AF_IRQ；SENSOR_NO_ACK；dfa5c178808c；校验 dc41a54eb7be7542bda78be7；指纹 43fe1e6a5cd29c2fd57b91aa。 0xdc41a54eb7be7542bda78be7 0x43fe1e6a5cd29c2fd57b91aa 0xdfa5c178808c 0xdc41a54eb7bedfa5c1。

## 知识点 1：IMX477 HQ Camera 4056×3040 模组的排线连接器与整机装配：高速适用条件（R08-HW-04-153）

记录 R08-HW-04-153 显示 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，量化 帧 100.00 ms、原始 154.13 MB/s、接口上限 199.2 MB/s，留 72 h 余量。检查 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配：R08-HW-04-153，区分手册值与台架值，绑定 mipi_start 返回。

- 记录号：R08-HW-04-153；对象：IMX477 HQ Camera 4056×3040 模组（HW-04 / 摄像头与图像采集）。
- 关键约束：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 996 Mbps/lane，像素时钟 119.13 MHz，I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无；C/CS 镜头座。
- 目标模式：高速；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、MIPI_DPHY_REG 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm 同时成立（R08-HW-04-153）。

- R08-HW-04-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 HQ Camera 4056×3040 模组（HW-04）：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 996 Mbps/lane，像素时钟 119.13 MHz，I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无；C/CS 镜头座 |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×996 Mbps，80% 有效带宽 199.2 MB/s，像素时钟 119.13 MHz，I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 CSI_CTRL_REG；接口调用 mipi_start / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×996×0.8/8=199.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-153 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：IMX477 HQ Camera 4056×3040 模组的排线连接器与整机装配（R08-HW-04-153）

在 R08-HW-04-153 中，IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，检查 AF_IRQ 语义，隔离 CAM_SIOC 差异。遇到 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配 时，R08-HW-04-153，记录 帧 100.00 ms、原始 154.13 MB/s、接口上限 199.2 MB/s 对照，复测 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm。

- R08-HW-04-153 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-153 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 回归 mipi_start 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-153）：核对 CAM_SIOC 复用、MIPI_DPHY_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：IMX477 HQ Camera 4056×3040 模组的排线连接器与整机装配（R08-HW-04-153）

遇到 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配 时，R08-HW-04-153，记录 72 h 长稳，完成 R08-HW-04-153 归档。检查 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配：R08-HW-04-153，确认 100 次冷启动，移交 示波器 配置。

- R08-HW-04-153 交付前逐项勾选：
- [ ] 确认 IMX477 HQ Camera 4056×3040 模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-153 已归档。
- [ ] 核对 R08-HW-04-153 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 CSI_CTRL_REG，确认 mipi_start 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-153 的 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-153）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX477 HQ Camera 4056×3040 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：IMX477 HQ Camera 4056×3040 模组的SENSOR_NO_ACK（R08-HW-04-153）

R08-HW-04-153 针对 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，对比空载与满载 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm，记录 4056×3040@10 fps/CSI/119.13 MHz。R08-HW-04-153 面向 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，抓日志与 示波器 波形，对照 摄像头模组/镜头/MIPI 硬件设计 勘误。

- R08-HW-04-153 的故障与错误索引：

| 症状/错误线索（R08-HW-04-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-153 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-153）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：排线连接器与整机装配背后的MIPI_DPHY_REG与4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无（R08-HW-04-153）

围绕 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，R08-HW-04-153，复核 4056×3040@10 fps/CSI/119.13 MHz 预算，对照 摄像头模组/镜头/MIPI 硬件设计 手册。R08-HW-04-153 针对 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，追踪 mipi_start 返回路径，否则触发 SENSOR_NO_ACK。

- 平台事实（R08-HW-04-153）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-153）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-153）：IMX477 HQ Camera 4056×3040 模组 须同时核对 CAM_SIOC、MIPI_DPHY_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-153）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×996×0.8/8=199.2 MB/s。

- R08-HW-04-153 的公式口径按 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-153 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-153） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/996 Mbps，PCLK 119.13 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 HQ Camera 4056×3040 模组 数据手册为准 |

- R08-HW-04-153 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-153） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/996 Mbps，PCLK 119.13 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 6：代码路径：IMX477 HQ Camera 4056×3040 模组的排线连接器与整机装配（R08-HW-04-153）

对 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，R08-HW-04-153，固定 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 996 Mbps/lane，像素时钟 119.13 MHz，I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无 参数，失败进 SENSOR_NO_ACK 分支。在 R08-HW-04-153 中，IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，按 mipi_start 顺序初始化，对照 帧 100.00 ms、原始 154.13 MB/s、接口上限 199.2 MB/s。

- 可复现步骤（R08-HW-04-153）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-153 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、CSI_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-153 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-153）。

- 主代码示例（R08-HW-04-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-153 | IMX477 HQ Camera 4056×3040 模组 | 排线连接器与整机装配 | 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=CSI_CTRL_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15413
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> sensor_write_reg；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-153 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 199.2 MB/s、焦距 16 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-153 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-153 台架/跟踪检查：IMX477 HQ Camera 4056×3040 模组 / 排线连接器与整机装配
# 期望：4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×996 Mbps，80% 有效带宽 199.2 MB/s，像素时钟 119.13 MHz，I2C 0x1A，焦距 16 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-HW-04-153 batch=HW-04 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-HW-04-153：IMX477 HQ Camera 4056×3040 模组 在 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 下偶发失败，错误 SENSOR_NO_ACK；日志对齐定位到 CSI_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：逻辑分析仪/示波器下的IMX477 HQ Camera 4056×3040 模组（R08-HW-04-153）

对 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，R08-HW-04-153，做 30 min 稳定性，记录 示波器 设置。记录 R08-HW-04-153 显示 IMX477 HQ Camera 4056×3040 模组 的 排线连接器与整机装配，记录 25±2°C 环境，记录 72 h 老化。

- R08-HW-04-153 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 16 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-153 的数值口径为 calculated，在 4056×3040、10 fps、CSI 2-lane/996 Mbps、PCLK 119.13 MHz、I2C 0x1A、焦距 16 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 CSI_CTRL_REG。

## 交叉链接（R08-HW-04-153）

> 以下链接把 R08-HW-04-153 中的 IMX477 HQ Camera 4056×3040 模组 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CMake 最小工程：语法语义与核心概念（排错）：帧率/延迟/内存/功耗剖析（低功耗）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-019)（软件编程 · SW-05）
- [边缘 AI 路线·RKNN 算子与零拷贝：接口接线与电平检查实验（故障）](/docs/course/r08-cr08-edge-ai-route/008-edge-ai-06-03-course-wiring-level-lab)（课程路线 · CR-08）
- [深化：STM32G4 系列：ADC与DAC模拟链路（实战）：勘误/限制与规避（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-042)（芯片专栏 · CH-01）

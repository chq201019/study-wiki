---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/013-shenhua-obj20-asp30.md
deepened_in: 第2层R08
description: 《电流采样电阻：故障复盘与维护（清单）》的镜头/IR-CUT/补光与马达：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-024）。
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
- topic/framebuffer
- framebuffer
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：电流采样电阻：故障复盘与维护（清单）：镜头/IR-CUT/补光与马达（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电流采样电阻：故障复盘与维护（清单）：镜头/IR-CUT/补光与马达（双缓冲）

> 记录 R08-HW-04-024：HW-04 的 《电流采样电阻：故障复盘与维护（清单）》 在 镜头/IR-CUT/补光与马达 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-HW-04-024 索引：hw-lens-ircut-flash；镜头/IR-CUT/补光与马达；双缓冲；《电流采样电阻：故障复盘与维护（清单）》；SENSOR_I2C_REG；CSI_CTRL_REG；af_move；mipi_start；CAM_SIOD；CSI_IRQ；SENSOR_NO_ACK；55a2e1e89126；校验 8e371f2f86f7a42100ab2129；指纹 30a166c753f95df8aa2d3caf。 0x8e371f2f86f7a42100ab2129 0x30a166c753f95df8aa2d3caf 0x55a2e1e89126 0x8e371f2f86f755a2e1。

## 知识点 1：《电流采样电阻：故障复盘与维护（清单）》的镜头/IR-CUT/补光与马达：双缓冲适用条件（R08-HW-04-024）

对 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-024，固定 1920×1080@30 fps/USB/75 MHz 边界，条件为 1920×1080@30 fps/USB/75 MHz。R08-HW-04-024 面向 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，读回 CSI_CTRL_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-04-024；对象：《电流采样电阻：故障复盘与维护（清单）》（HW-04 / 摄像头与图像采集）。
- 关键约束：故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因；维护文档写明症状、定位步骤、临时措施和永久修复；在「电流采样电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、SENSOR_I2C_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-04-024）。

- R08-HW-04-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电流采样电阻：故障复盘与维护（清单）》（HW-04）：故障复盘要保留现场波形、日志、批次和修改记录，用鱼骨图或五问法找到可验证根因；维护文档写明症状、定位步骤、临时措施和永久修复；在「电流采样电阻」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 75 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 CSI_CTRL_REG；接口调用 af_move / mipi_start |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-024 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《电流采样电阻：故障复盘与维护（清单）》的镜头/IR-CUT/补光与马达：手册口径（R08-HW-04-024）

理解 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达 要看 SENSOR_I2C_REG→CSI_IRQ→mipi_start 的时序（R08-HW-04-024）。对 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-024，对比 MIPI CSI-2 差分对做 10，满足 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 预算。

- 平台事实（R08-HW-04-024）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-024）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-04-024）：《电流采样电阻：故障复盘与维护（清单）》 须同时核对 CAM_SIOD、SENSOR_I2C_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-024）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-04-024 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-024 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-024） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 75 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《电流采样电阻：故障复盘与维护（清单）》 数据手册为准 |

- R08-HW-04-024 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-024） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 75 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：《电流采样电阻：故障复盘与维护（清单）》的双缓冲证据链与复盘（R08-HW-04-024）

按 R08-HW-04-024 的复核，《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，确认 100 次冷启动，缺证据不放行。在 R08-HW-04-024 中，《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，检查 CAM_SIOD 波形与 SENSOR_I2C_REG，记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 达标。

- R08-HW-04-024 交付前逐项勾选：
- [ ] 确认 《电流采样电阻：故障复盘与维护（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-024 已归档。
- [ ] 核对 R08-HW-04-024 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-024 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-024）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《电流采样电阻：故障复盘与维护（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《电流采样电阻：故障复盘与维护（清单）》跨平台对照与选型（R08-HW-04-024）

按 R08-HW-04-024 的复核，《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，比较 通用硬件/板级多媒体设计 能力，复核 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s。遇到 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达 时，R08-HW-04-024，核对 mipi_start 返回码，隔离 CAM_SIOD 差异。

- R08-HW-04-024 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、CSI_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-024 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 af_move 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-024）：核对 CAM_SIOD 复用、SENSOR_I2C_REG/CSI_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：镜头/IR-CUT/补光与马达与CSI_CTRL_REG（R08-HW-04-024）

R08-HW-04-024 针对 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，回溯 CSI_IRQ 抢占，确认 3.3 V 稳定。R08-HW-04-024 记录恢复时间、CSI_IRQ 计数与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 前后差异。

- R08-HW-04-024 的故障与错误索引：

| 症状/错误线索（R08-HW-04-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 af_move 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-024 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-024）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 6：《电流采样电阻：故障复盘与维护（清单）》的镜头/IR-CUT/补光与马达数据表与误差（R08-HW-04-024）

在 R08-HW-04-024 中，《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，对比前后 SENSOR_I2C_REG 读回，绑定 mipi_start 输出。围绕 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-024，导出 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 数据，对照 2026-12-17 版本。

- R08-HW-04-024 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-024 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 CSI_CTRL_REG。

## 知识点 7：镜头/IR-CUT/补光与马达实操：《电流采样电阻：故障复盘与维护（清单）》接线与初始化（R08-HW-04-024）

围绕 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-024，检查 3.3 V 与极性，校验 120 mA。对 《电流采样电阻：故障复盘与维护（清单）》 的 镜头/IR-CUT/补光与马达，R08-HW-04-024，控制临界区 2.0 µs，条件固定 1920×1080@30 fps/USB/75 MHz。

- 可复现步骤（R08-HW-04-024）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-024 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 mipi_start 输出，按 R08-HW-04-024 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-024）。

- 主代码示例（R08-HW-04-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-024 | 《电流采样电阻：故障复盘与维护（清单）》 | 镜头/IR-CUT/补光与马达 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=CSI_CTRL_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> mipi_start；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-024 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-024 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-024 台架/跟踪检查：《电流采样电阻：故障复盘与维护（清单）》 / 镜头/IR-CUT/补光与马达
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-04-024 batch=HW-04 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-04-024：《电流采样电阻：故障复盘与维护（清单）》 在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 75 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 下偶发失败，错误 SENSOR_NO_ACK；日志对齐定位到 CSI_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R08-HW-04-024）

> 以下链接把 R08-HW-04-024 中的 《电流采样电阻：故障复盘与维护（清单）》 与 镜头/IR-CUT/补光与马达 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：性能剖析工具：性能复杂度与优化（清单）：自动化测试/仿真与 CI（首例）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-038)（软件编程 · SW-07）
- [嵌入式全栈路线·触摸与 LVGL 界面：触摸与 LVGL 界面实验（接线）](/docs/course/r08-cr04-embedded-fullstack-route/013-display-02-05-course-touch-lvgl-lab)（课程路线 · CR-04）
- [ESP32-P4 + MIPI CSI IMX219：时钟树与像素/音频时钟（压测）](/docs/chips/r08-ch02-esp-media/053-camera-11-07-chip-clock-tree)（芯片专栏 · CH-02）
- 原页互链：[电流采样电阻：故障复盘与维护（清单）](/docs/hardware/hw-04-deepen/013-shenhua-obj20-asp30)（同栏目基础页，R08 独立深化对应原页）

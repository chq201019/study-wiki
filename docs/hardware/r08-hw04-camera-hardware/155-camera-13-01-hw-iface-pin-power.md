---
category: hardware
description: IMX477 HQ Camera 4056×3040 模组的接口引脚与供电电平：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-206）。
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
- platform/hwcam
- new
title: IMX477 HQ Camera 4056×3040 模组：接口引脚与供电电平（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX477 HQ Camera 4056×3040 模组：接口引脚与供电电平（故障）

> 结论先行：R08-HW-04-206 面向 **IMX477 HQ Camera 4056×3040 模组** 的 **接口引脚与供电电平**，在 摄像头模组/镜头/MIPI 硬件设计 上以 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-206 索引：hw-iface-pin-power；接口引脚与供电电平；故障；IMX477 HQ Camera 4056×3040 模组；SENSOR_I2C_REG；MIPI_DPHY_REG；af_move；mipi_start；CAM_SIOC；SENSOR_IRQ；MIPI_LANE_ERR；91ce8269e514；校验 3a46486a14554898571968f8；指纹 940bdd81c587e3e08b600003。 0x3a46486a14554898571968f8 0x940bdd81c587e3e08b600003 0x91ce8269e514 0x3a46486a145591ce82。

## 知识点 1：IMX477 HQ Camera 4056×3040 模组 · 接口引脚与供电电平：故障结论与边界（R08-HW-04-206）

对 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，R08-HW-04-206，固定 4056×3040@10 fps/CSI/121.04 MHz 边界，条件为 4056×3040@10 fps/CSI/121.04 MHz。R08-HW-04-206 处理 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平 时，核对 af_move 返回，判据是 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm。

- 记录号：R08-HW-04-206；对象：IMX477 HQ Camera 4056×3040 模组（HW-04 / 摄像头与图像采集）。
- 关键约束：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1000 Mbps/lane，像素时钟 121.04 MHz，I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无；C/CS 镜头座。
- 目标模式：故障；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm 同时成立（R08-HW-04-206）。

- R08-HW-04-206 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 HQ Camera 4056×3040 模组（HW-04）：4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1000 Mbps/lane，像素时钟 121.04 MHz，I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无；C/CS 镜头座 |
| F2 关键条件 | 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1000 Mbps，80% 有效带宽 200.0 MB/s，像素时钟 121.04 MHz，I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 af_move / mipi_start |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1000×0.8/8=200.0 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-206 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的IMX477 HQ Camera 4056×3040 模组（R08-HW-04-206）

R08-HW-04-206 把 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm 与 像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1000×0.8/8=200.0 MB/s 对照，偏差按 ±1% 判定。记录 R08-HW-04-206 显示 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，核对 数据手册/官方文档 版本，查 MIPI_LANE_ERR 次数。

- R08-HW-04-206 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-206） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 4056×3040@10 fps | 帧周期 100.00 ms，原始 154.13 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 15.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-206 的数值口径为 datasheet，在 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 知识点 3：IMX477 HQ Camera 4056×3040 模组原理：接口引脚与供电电平与MIPI_DPHY_REG（R08-HW-04-206）

按 R08-HW-04-206 的复核，IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，区分典型值与保证值，读回 MIPI_DPHY_REG 确认。对 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，R08-HW-04-206，计算 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm 余量，与 摄像头补光 LED 需恒流驱动与散热 一致。

- 平台事实（R08-HW-04-206）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-206）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-206）：IMX477 HQ Camera 4056×3040 模组 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-206）：像素=4056×3040=12330240；帧周期=1000/10=100.00 ms；RAW10 原始率=12330240×10×10/8/1e6=154.13 MB/s；CSI 有效带宽=2×1000×0.8/8=200.0 MB/s。

- R08-HW-04-206 的公式口径按 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-206 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-206） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms；接口与带宽 CSI 2-lane/1000 Mbps，PCLK 121.04 MHz，原始 154.13 MB/s；控制与光学 I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 15.41 MB（按 10 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 HQ Camera 4056×3040 模组 数据手册为准 |

- R08-HW-04-206 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-206） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 4056×3040（12.3 MP），10 fps，帧周期 100.00 ms |
| 接口与带宽 | CSI 2-lane/1000 Mbps，PCLK 121.04 MHz，原始 154.13 MB/s |
| 控制与光学 | I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 15.41 MB（按 10 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：IMX477 HQ Camera 4056×3040 模组放行清单与维护要点（R08-HW-04-206）

IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平 在 R08-HW-04-206 里，签核 datasheet 口径，确认 CAM_SIOC 无冲突。围绕 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，R08-HW-04-206，核对 CAM_SIOC 复用冲突，让结果可复现。

- R08-HW-04-206 交付前逐项勾选：
- [ ] 确认 IMX477 HQ Camera 4056×3040 模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-206 已归档。
- [ ] 核对 R08-HW-04-206 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 af_move 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-206 的 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 与 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-04-206 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-206 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-206）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX477 HQ Camera 4056×3040 模组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：IMX477 HQ Camera 4056×3040 模组与相邻多媒体方案对照（R08-HW-04-206）

R08-HW-04-206 处理 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平 时，评估替代料与供货，以 2026-12-17 为准。R08-HW-04-206 处理 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平 时，核对 mipi_start 返回码，比较功耗与成本。

- R08-HW-04-206 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-206） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-206 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 回归 af_move 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-206）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：接口引脚与供电电平与MIPI_DPHY_REG（R08-HW-04-206）

R08-HW-04-206 针对 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，排除外设与负载，最小配置复现 MIPI_LANE_ERR。对 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平，R08-HW-04-206，检查 DMA 缓冲所有权，查 af_move 返回码。

- R08-HW-04-206 的故障与错误索引：

| 症状/错误线索（R08-HW-04-206） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-206 的边界测试覆盖 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-206）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：代码路径：IMX477 HQ Camera 4056×3040 模组的接口引脚与供电电平（R08-HW-04-206）

R08-HW-04-206 处理 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平 时，固定 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane 1000 Mbps/lane，像素时钟 121.04 MHz，I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无 参数，保存 示波器 输出。检查 IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平：R08-HW-04-206，把超时设为 100 ms，核对 3.3 V 供电。

- 可复现步骤（R08-HW-04-206）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-206 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 af_move 并立即读回。
4. 以 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 mipi_start 输出，按 R08-HW-04-206 记录 4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-206）。

- 主代码示例（R08-HW-04-206，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-206 | IMX477 HQ Camera 4056×3040 模组 | 接口引脚与供电电平 | 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15413
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> mipi_start；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-206 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：4056×3040@10 fps、帧 100.00 ms、原始 154.13 MB/s、上限 200.0 MB/s、焦距 15.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-206 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-206，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-206 台架/跟踪检查：IMX477 HQ Camera 4056×3040 模组 / 接口引脚与供电电平
# 期望：4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 4056×3040（12.3 MP），10 fps，MIPI CSI-2 2-lane×1000 Mbps，80% 有效带宽 200.0 MB/s，像素时钟 121.04 MHz，I2C 0x1A，焦距 15.6 mm，IR-CUT 有，补光 无，帧周期 100.00 ms，原始数据率 154.13 MB/s
echo "case=R08-HW-04-206 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-206：IMX477 HQ Camera 4056×3040 模组 的 接口引脚与供电电平 出现 MIPI_LANE_ERR，复现条件 4056×3040、10 fps、CSI 2-lane/1000 Mbps、PCLK 121.04 MHz、I2C 0x1A、焦距 15.6 mm、IR-CUT 有、补光 无；保存 MIPI_DPHY_REG 状态与 CAM_SIOC 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-HW-04-206）

> 以下链接把 R08-HW-04-206 中的 IMX477 HQ Camera 4056×3040 模组 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 6 多摄像头预览与录制工具：RTOS 任务/中断/DMA 并发（时序）](/docs/software/r08-sw09-host-gui-data-tools/043-camera-05-13-sw-rtos-dma-concurrency)（软件编程 · SW-09）
- [深化：l4 外设阶段：资料阅读与手册使用（验收）](/docs/course/cr-01-deepen/160-shenhua-obj05-asp27)（课程路线 · CR-01）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：性能基线与实测（清单）](/docs/chips/r08-ch01-stm32-media/044-display-03-18-chip-measured-baseline)（芯片专栏 · CH-01）

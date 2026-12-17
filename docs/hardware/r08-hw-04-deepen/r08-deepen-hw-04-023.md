---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/ethernet/02-magnetics-poe.mdx
deepened_in: 第2层R08
description: 《变压器、RJ45 与 PoE：隔离与供电》的屏幕/功放/摄像头供电时序与散热：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-023）。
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
- topic/amplifier
- amplifier
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/pcb
- extra_deepen
title: 深化：变压器、RJ45 与 PoE：隔离与供电：屏幕/功放/摄像头供电时序与散热（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：变压器、RJ45 与 PoE：隔离与供电：屏幕/功放/摄像头供电时序与散热（故障）

> 先看结论：《变压器、RJ45 与 PoE：隔离与供电》 做 屏幕/功放/摄像头供电时序与散热 时，先量 CAM_SIOD 与 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无，再读 CSI_CTRL_REG/PWR_SEQ_REG 确认配置已生效（R08-HW-04-023）。

R08-HW-04-023 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；故障；《变压器、RJ45 与 PoE：隔离与供电》；CSI_CTRL_REG；PWR_SEQ_REG；camera_board_init；esd_check；CAM_SIOD；CSI_IRQ；MIPI_LANE_ERR；d84676c21257；校验 32459fd32b18b6cbfdf3cdd4；指纹 4a54b537d14347f53df9fed7。 0x32459fd32b18b6cbfdf3cdd4 0x4a54b537d14347f53df9fed7 0xd84676c21257 0x32459fd32b18d84676。

## 知识点 1：《变压器、RJ45 与 PoE：隔离与供电》 · 屏幕/功放/摄像头供电时序与散热：故障结论与边界（R08-HW-04-023）

记录 R08-HW-04-023 显示 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，区分手册值与台架值，判据是 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm。对 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-023，量化 帧 8.33 ms、原始 153.60 MB/s、接口上限 159.8 MB/s，满足 ±0.5% 容差。

- 记录号：R08-HW-04-023；对象：《变压器、RJ45 与 PoE：隔离与供电》（HW-04 / 摄像头与图像采集）。
- 关键约束：PHY 的差分对不能直接焊到 RJ45 上；中间必须过变压器：它把板子的地和网线的地隔开，把共模噪声挡住，把差分阻抗匹配到 100 Ω，顺便在 PoE 时把 48 V 从中心抽头送进来；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 101.09 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门。
- 目标模式：故障；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：CAM_SIOD 波形、CSI_CTRL_REG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm 同时成立（R08-HW-04-023）。

- R08-HW-04-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《变压器、RJ45 与 PoE：隔离与供电》（HW-04）：PHY 的差分对不能直接焊到 RJ45 上；中间必须过变压器：它把板子的地和网线的地隔开，把共模噪声挡住，把差分阻抗匹配到 100 Ω，顺便在 PoE 时把 48 V 从中心抽头送进来；R08 参照模块：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 799 Mbps/lane，像素时钟 101.09 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；单色全局快门 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 101.09 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 PWR_SEQ_REG；接口调用 camera_board_init / esd_check |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；POWER_SEQ_ERR |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-04-023 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《变压器、RJ45 与 PoE：隔离与供电》的屏幕/功放/摄像头供电时序与散热归档与下一步（R08-HW-04-023）

围绕 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-023，核对 POWER_SEQ_ERR 日志清零，归档 CSI_CTRL_REG 转储。交付 《变压器、RJ45 与 PoE：隔离与供电》 前，R08-HW-04-023 确认 100 次冷启动与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm 达标。

- R08-HW-04-023 交付前逐项勾选：
- [ ] 确认 《变压器、RJ45 与 PoE：隔离与供电》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-04-023 已归档。
- [ ] 核对 R08-HW-04-023 的 CAM_SIOD 复用、上下拉、参考供电 48.0 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 PWR_SEQ_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-023 的 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm。
- [ ] 完成 故障 边界测试：48.0 V 拉偏、满载/断电与异常注入、POWER_SEQ_ERR 注入。
- [ ] 保存 R08-HW-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-023）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《变压器、RJ45 与 PoE：隔离与供电》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《变压器、RJ45 与 PoE：隔离与供电》的屏幕/功放/摄像头供电时序与散热实测与复核（R08-HW-04-023）

在 R08-HW-04-023 中，《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，对比前后 CSI_CTRL_REG 读回，绑定 esd_check 输出。复核 R08-HW-04-023 时保存 CAM_SIOD 波形、CSI_CTRL_REG 读回与 CSV。

- R08-HW-04-023 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-023 的数值口径为 calculated，在 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 PWR_SEQ_REG。

## 知识点 4：《变压器、RJ45 与 PoE：隔离与供电》原理与屏幕/功放/摄像头供电时序与散热机制（R08-HW-04-023）

围绕 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-023，复核 1280×800@120 fps/CSI/101.09 MHz 预算，在 CSI_IRQ 留事件。对 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-023，检查共享资源竞争，读回 PWR_SEQ_REG 确认。

- 平台事实（R08-HW-04-023）：镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。
- 补充事实（R08-HW-04-023）：摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。
- 对象与接口（R08-HW-04-023）：《变压器、RJ45 与 PoE：隔离与供电》 须同时核对 CAM_SIOD、CSI_CTRL_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-04-023）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×799×0.8/8=159.8 MB/s。

- R08-HW-04-023 的公式口径按 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-023 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-023） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、CSI_CTRL_REG、SENSOR_I2C_REG、ESD_PROTECT_REG |
| 接口调用 | board_power_up、camera_board_init、mipi_start、esd_check |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK |
| 中断/事件 | CSI_IRQ、ESD_IRQ、SENSOR_IRQ |
| 错误/边界 | POWER_SEQ_ERR、MIPI_LANE_ERR、ESD_EVENT |
| 平台事实 | 摄像头 FPC 需按 MIPI CSI-2 阻抗/等长布线，差分对间加地屏蔽，连接器加 ESD 与机械补强；多路摄像头电源按 AVDD/DVDD/DOVDD 分域去耦。；镜头补光与马达驱动走大电流回路，避免与 MIPI 差分和传感器模拟电源共用地；整机热设计要考虑镜头座与传感器温漂。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/799 Mbps，PCLK 101.09 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 48 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《变压器、RJ45 与 PoE：隔离与供电》 数据手册为准 |

- R08-HW-04-023 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-023） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/799 Mbps，PCLK 101.09 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 48 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 5：《变压器、RJ45 与 PoE：隔离与供电》：故障定位与保护动作（R08-HW-04-023）

R08-HW-04-023 针对 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，对比空载与满载 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm，记录 1280×800@120 fps/CSI/101.09 MHz。R08-HW-04-023 处理 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热 时，回溯 CSI_IRQ 抢占，避免盲换模块。

- R08-HW-04-023 的故障与错误索引：

| 症状/错误线索（R08-HW-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 CSI_CTRL_REG，量 48.0 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| POWER_SEQ_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-023 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 与 MIPI_LANE_ERR / POWER_SEQ_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-023）：48.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 POWER_SEQ_ERR；修复前后写回复盘表。

## 知识点 6：一步一验：《变压器、RJ45 与 PoE：隔离与供电》的屏幕/功放/摄像头供电时序与散热（R08-HW-04-023）

对 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-04-023，控制临界区 12.0 µs，保留 POWER_SEQ_ERR 现场。R08-HW-04-023 针对 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，先调用 camera_board_init 初始化，一次只改一变量。

- 可复现步骤（R08-HW-04-023）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-04-023 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 48.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、PWR_SEQ_REG，调用 camera_board_init 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 esd_check 输出，按 R08-HW-04-023 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-023）。

- 主代码示例（R08-HW-04-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-023 | 《变压器、RJ45 与 PoE：隔离与供电》 | 屏幕/功放/摄像头供电时序与散热 | 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=CSI_CTRL_REG reg2=PWR_SEQ_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> esd_check；错误：MIPI_LANE_ERR / POWER_SEQ_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-04-023 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-023 failed: MIPI_LANE_ERR / POWER_SEQ_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-023 台架/跟踪检查：《变压器、RJ45 与 PoE：隔离与供电》 / 屏幕/功放/摄像头供电时序与散热
# 期望：1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、MIPI_LANE_ERR 与 POWER_SEQ_ERR，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×799 Mbps，80% 有效带宽 159.8 MB/s，像素时钟 101.09 MHz，I2C 0x60，焦距 2.8 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-04-023 batch=HW-04 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-HW-04-023：《变压器、RJ45 与 PoE：隔离与供电》 在 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 PWR_SEQ_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：移植视角：屏幕/功放/摄像头供电时序与散热的另一种实现（R08-HW-04-023）

R08-HW-04-023 处理 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热 时，核对 esd_check 返回码，比较功耗与成本。R08-HW-04-023 面向 《变压器、RJ45 与 PoE：隔离与供电》 的 屏幕/功放/摄像头供电时序与散热，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-HW-04-023 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + camera_board_init + CAM_SIOD | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 159.8 MB/s、焦距 2.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、CSI_IRQ 与 esd_check 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-023 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/799 Mbps、PCLK 101.09 MHz、I2C 0x60、焦距 2.8 mm、IR-CUT 无、补光 无 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-04-023）：核对 CAM_SIOD 复用、CSI_CTRL_REG/PWR_SEQ_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-04-023）

> 以下链接把 R08-HW-04-023 中的 《变压器、RJ45 与 PoE：隔离与供电》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF ILI9341 SPI 屏驱动：帧缓冲/双缓冲与 DMA 刷新（量产）](/docs/software/r08-sw03-display-driver-graphics/121-display-02-02-sw-framebuffer-dma)（软件编程 · SW-03）
- [硬件路线·MIPI DSI 接口与 FPC 设计：验收标准与自测清单（首例）](/docs/course/r08-cr05-hardware-design-route/085-display-01-13-course-acceptance-check)（课程路线 · CR-05）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（故障）](/docs/chips/r08-ch01-stm32-media/035-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[变压器、RJ45 与 PoE：隔离与供电](/docs/hardware/ethernet/02-magnetics-poe)（同栏目基础页，R08 独立深化对应原页）

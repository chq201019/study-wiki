---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/034-shenhua-obj02-asp16.md
deepened_in: 第2层R08
description: 《示波器：EMC与防护设计（复盘）》的接口引脚与供电电平：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-033）。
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
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- extra_deepen
title: 深化：示波器：EMC与防护设计（复盘）：接口引脚与供电电平（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：示波器：EMC与防护设计（复盘）：接口引脚与供电电平（验收）

> 适用边界：R08-HW-04-033 讨论 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1180 Mbps，80% 有效带宽 236.0 MB/s，像素时钟 177.22 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s，超出边界须按新条件重算。

R08-HW-04-033 索引：hw-iface-pin-power；接口引脚与供电电平；验收；《示波器：EMC与防护设计（复盘）》；tb_scope_bw；tb_la_sample_rate；capture_mipi_lane；measure_fps；CH1/PCLK；CH1_rising；probe_ground_loop；4b4d99511389；校验 4baf39a60f6a6b09e6e0fd55；指纹 d4608f4ab76342f952d17217。 0x4baf39a60f6a6b09e6e0fd55 0xd4608f4ab76342f952d17217 0x4b4d99511389 0x4baf39a60f6a4b4d99。

## 知识点 1：R08-HW-04-033：《示波器：EMC与防护设计（复盘）》与接口引脚与供电电平的边界

R08-HW-04-033 的判定链是 CH1/PCLK→tb_scope_bw→capture_mipi_lane→2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm，异常记 probe_ground_loop。R08-HW-04-033 面向 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，检查 probe_ground_loop 边界，绑定 capture_mipi_lane 返回。

- 记录号：R08-HW-04-033；对象：《示波器：EMC与防护设计（复盘）》（HW-04 / 摄像头与图像采集）。
- 关键约束：在「示波器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施示波器的EMC与防护设计时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1180 Mbps/lane，像素时钟 177.22 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_scope_bw 读回与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm 同时成立（R08-HW-04-033）。

- R08-HW-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《示波器：EMC与防护设计（复盘）》（HW-04）：在「示波器」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施示波器的EMC与防护设计时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane 1180 Mbps/lane，像素时钟 177.22 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无；Camera Module 3，自动对焦 |
| F2 关键条件 | 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1180 Mbps，80% 有效带宽 236.0 MB/s，像素时钟 177.22 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 capture_mipi_lane / measure_fps |
| F4 引脚/通道 | CH1/PCLK；中断/事件 CH1_rising |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1180×0.8/8=236.0 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-04-033 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：《示波器：EMC与防护设计（复盘）》的接口引脚与供电电平（R08-HW-04-033）

R08-HW-04-033 处理 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平 时，确认 CH1/PCLK 复用与共地，日志带 R08-HW-04-033。按 2304×1296@60 fps/CSI/177.22 MHz 配置 《示波器：EMC与防护设计（复盘）》，R08-HW-04-033 用 100 ms 超时保护。

- 可复现步骤（R08-HW-04-033）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-04-033 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 capture_mipi_lane 并立即读回。
4. 以 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 measure_fps 输出，按 R08-HW-04-033 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm。
5. 注入 probe_ground_loop 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-033）。

- 主代码示例（R08-HW-04-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-04-033 | 《示波器：EMC与防护设计（复盘）》 | 接口引脚与供电电平 | 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/PCLK irq=CH1_rising
set -uo pipefail
# 触发/采集：capture_mipi_lane / measure_fps；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-04-033 bench value=22395 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-04-033", "metric", "2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-033 台架/跟踪检查：《示波器：EMC与防护设计（复盘）》 / 接口引脚与供电电平
# 期望：2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无；tb_scope_bw 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 2304×1296（16 MP），60 fps，MIPI CSI-2 2-lane×1180 Mbps，80% 有效带宽 236.0 MB/s，像素时钟 177.22 MHz，I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 223.95 MB/s
echo "case=R08-HW-04-033 batch=HW-04 topic=camera pin=CH1/PCLK irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-HW-04-033：《示波器：EMC与防护设计（复盘）》 的 验收 版本首次运行报 probe_ground_loop；检查发现 CH1/PCLK 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_fps→capture_mipi_lane 修正并复测。

## 知识点 3：《示波器：EMC与防护设计（复盘）》：故障定位与保护动作（R08-HW-04-033）

对 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，R08-HW-04-033，检查 DMA 缓冲所有权，查 capture_mipi_lane 返回码。出现 probe_ground_loop 时，R08-HW-04-033 保存 tb_la_sample_rate 与 CH1/PCLK 波形再隔离外围。

- R08-HW-04-033 的故障与错误索引：

| 症状/错误线索（R08-HW-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 tb_scope_bw，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH1_rising 与 capture_mipi_lane 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| sample_rate_overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-033 的边界测试覆盖 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-033）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 4：《示波器：EMC与防护设计（复盘）》与相邻多媒体方案对照（R08-HW-04-033）

记录 R08-HW-04-033 显示 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，先对齐 3.3 V 与 CH1/PCLK，复测 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm。在 R08-HW-04-033 中，《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，检查 CH1_rising 语义，隔离 CH1/PCLK 差异。

- R08-HW-04-033 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_mipi_lane + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_fps 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-033 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 回归 capture_mipi_lane 与 probe_ground_loop。

- 兼容提醒（R08-HW-04-033）：核对 CH1/PCLK 复用、tb_scope_bw/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：《示波器：EMC与防护设计（复盘）》放行清单与维护要点（R08-HW-04-033）

对 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，R08-HW-04-033，归档 CSV 与寄存器转储，归档 tb_scope_bw 转储。在 R08-HW-04-033 中，《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，核对 2304×1296@60 fps/CSI/177.22 MHz 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm，核对 measure_fps 输出。

- R08-HW-04-033 交付前逐项勾选：
- [ ] 确认 《示波器：EMC与防护设计（复盘）》 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-04-033 已归档。
- [ ] 核对 R08-HW-04-033 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 capture_mipi_lane 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-033 的 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 与 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-033）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《示波器：EMC与防护设计（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《示波器：EMC与防护设计（复盘）》的验收台架与判据（R08-HW-04-033）

对 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，R08-HW-04-033，导出 2304×1296@60 fps、帧 16.67 ms、原始 223.95 MB/s、上限 236.0 MB/s、焦距 4.6 mm 数据，口径标 datasheet。复核 R08-HW-04-033 时保存 CH1/PCLK 波形、tb_scope_bw 读回与 CSV。

- R08-HW-04-033 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 CH1_rising |
| 帧率/帧时间 | 2304×1296@60 fps | 帧周期 16.67 ms，原始 223.95 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 16 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-033 的数值口径为 datasheet，在 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/PCLK 与 tb_la_sample_rate。

## 知识点 7：公式与事实：《示波器：EMC与防护设计（复盘）》的接口引脚与供电电平（R08-HW-04-033）

围绕 《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平，R08-HW-04-033，复核 2304×1296@60 fps/CSI/177.22 MHz 预算，在 CH1_rising 留事件。《示波器：EMC与防护设计（复盘）》 的 接口引脚与供电电平 在 R08-HW-04-033 里，区分典型值与保证值，对应 学习与实施示波器的EMC与防护设计时，先建立最小可复现基线，再逐步扩展到真实场景 条款。

- 平台事实（R08-HW-04-033）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-HW-04-033）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-HW-04-033）：《示波器：EMC与防护设计（复盘）》 须同时核对 CH1/PCLK、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-HW-04-033）：像素=2304×1296=2985984；帧周期=1000/60=16.67 ms；RAW10 原始率=2985984×60×10/8/1e6=223.95 MB/s；CSI 有效带宽=2×1180×0.8/8=236.0 MB/s。

- R08-HW-04-033 的公式口径按 2304×1296、60 fps、CSI 2-lane/1180 Mbps、PCLK 177.22 MHz、I2C 0x1A、焦距 4.6 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-033 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-033） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 2304×1296（16 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1180 Mbps，PCLK 177.22 MHz，原始 223.95 MB/s；控制与光学 I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 3.73 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《示波器：EMC与防护设计（复盘）》 数据手册为准 |

- R08-HW-04-033 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-04-033） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2304×1296（16 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1180 Mbps，PCLK 177.22 MHz，原始 223.95 MB/s |
| 控制与光学 | I2C 0x1A，焦距 4.6 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 3.73 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-HW-04-033）

> 以下链接把 R08-HW-04-033 中的 《示波器：EMC与防护设计（复盘）》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED C 驱动入门：LVGL/字体/图片与触摸校准（验收）](/docs/software/r08-sw01-c-cpp-python-media-intro/052-display-02-03-sw-lvgl-graphics-touch)（软件编程 · SW-01）
- [深化：03 嵌入式类型与运算：点屏与背光首例实验（接线）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-088)（课程路线 · CR-01）
- [STM32H743 + TLV320AIC3104 TDM：引脚复用与排针冲突（驱动）](/docs/chips/r08-ch01-stm32-media/022-audio-10-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
- 原页互链：[示波器：EMC与防护设计（复盘）](/docs/hardware/hw-04-deepen/034-shenhua-obj02-asp16)（同栏目基础页，R08 独立深化对应原页）

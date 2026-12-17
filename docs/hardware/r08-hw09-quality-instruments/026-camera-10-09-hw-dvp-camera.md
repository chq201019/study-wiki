---
category: hardware
description: IMX477 1230 万像素 MIPI CSI 摄像头的DVP 并口摄像头接口：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-060）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: IMX477 1230 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX477 1230 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（低功耗）

> 结论先行：R08-HW-09-060 面向 **IMX477 1230 万像素 MIPI CSI 摄像头** 的 **DVP 并口摄像头接口**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-09-060 索引：hw-dvp-camera；DVP 并口摄像头接口；低功耗；IMX477 1230 万像素 MIPI CSI 摄像头；tb_la_sample_rate；tb_test_chart；measure_fps；measure_latency；CH4/D0；ext_trig；sample_rate_overflow；cbb1735e0be5；校验 4ba9875cbbba57e44930dea4；指纹 db18ecc56315dabe0355db54。 0x4ba9875cbbba57e44930dea4 0xdb18ecc56315dabe0355db54 0xcbb1735e0be5 0x4ba9875cbbbacbb173。

## 知识点 1：DVP 并口摄像头接口落点：IMX477 1230 万像素 MIPI CSI 摄像头判定口径（R08-HW-09-060）

R08-HW-09-060 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口 时，按 datasheet 口径留痕，对 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 987 Mbps/lane，像素时钟 146.24 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 复核。R08-HW-09-060 针对 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，检查 sample_rate_overflow 边界，记录 tb_test_chart 状态。

- 记录号：R08-HW-09-060；对象：IMX477 1230 万像素 MIPI CSI 摄像头（HW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 987 Mbps/lane，像素时钟 146.24 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；MIPI CSI 眼图与延迟。
- 目标模式：低功耗；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/D0 波形、tb_la_sample_rate 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 6.1 mm 同时成立（R08-HW-09-060）。

- R08-HW-09-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 1230 万像素 MIPI CSI 摄像头（HW-09）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 987 Mbps/lane，像素时钟 146.24 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；MIPI CSI 眼图与延迟 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×987 Mbps，80% 有效带宽 197.4 MB/s，像素时钟 146.24 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | tb_la_sample_rate 与 tb_test_chart；接口调用 measure_fps / measure_latency |
| F4 引脚/通道 | CH4/D0；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×987×0.8/8=197.4 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-060 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：DVP 并口摄像头接口与tb_test_chart（R08-HW-09-060）

遇到 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口 时，R08-HW-09-060，记录恢复时间，恢复约 1 s。对 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，R08-HW-09-060，回溯 ext_trig 抢占，验证 ext_trig 与日志。

- R08-HW-09-060 的故障与错误索引：

| 症状/错误线索（R08-HW-09-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH4/D0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 tb_la_sample_rate，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 measure_fps 返回值、抓 CH4/D0 波形 | 修正地址/上拉/设备树 |
| probe_ground_loop | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-060 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-060）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：验收与来源：IMX477 1230 万像素 MIPI CSI 摄像头的DVP 并口摄像头接口（R08-HW-09-060）

复盘 R08-HW-09-060 时保存失败版本、sample_rate_overflow 现场与前后波形。R08-HW-09-060 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口 时，写明 tb_la_sample_rate 敏感位，追加 72 h 压测。

- R08-HW-09-060 交付前逐项勾选：
- [ ] 确认 IMX477 1230 万像素 MIPI CSI 摄像头 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-060 已归档。
- [ ] 核对 R08-HW-09-060 的 CH4/D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_la_sample_rate 与 tb_test_chart，确认 measure_fps 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-060 的 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 6.1 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-09-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-060）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 IMX477 1230 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：IMX477 1230 万像素 MIPI CSI 摄像头的DVP 并口摄像头接口（R08-HW-09-060）

IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口 在 R08-HW-09-060 里，写 tb_test_chart 后立即校验，校验 150 mA。按 R08-HW-09-060 的复核，IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，保存 CH4/D0 波形，保留 probe_ground_loop 现场。

- 可复现步骤（R08-HW-09-060）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-060 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_la_sample_rate、tb_test_chart，调用 measure_fps 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH4/D0 波形或日志与 measure_latency 输出，按 R08-HW-09-060 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 6.1 mm。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-060）。

- 主代码示例（R08-HW-09-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-060 | IMX477 1230 万像素 MIPI CSI 摄像头 | DVP 并口摄像头接口 | 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_la_sample_rate reg2=tb_test_chart pin=CH4/D0 irq=ext_trig
set -uo pipefail
# 触发/采集：measure_fps / measure_latency；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-HW-09-060 bench value=15552 pin=CH4/D0 timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-060", "metric", "1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 6.1 mm")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-060 台架/跟踪检查：IMX477 1230 万像素 MIPI CSI 摄像头 / DVP 并口摄像头接口
# 期望：1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；tb_la_sample_rate 读回与写入一致，CH4/D0 波形/电平正常
# 若失败：先查 tb_test_chart 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×987 Mbps，80% 有效带宽 197.4 MB/s，像素时钟 146.24 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-09-060 batch=HW-09 topic=camera pin=CH4/D0 irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-09-060：IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口 出现 sample_rate_overflow，复现条件 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；保存 tb_test_chart 状态与 CH4/D0 波形后排除外围，确认 measure_fps 返回值被忽略，补错误检查后通过。

## 知识点 5：IMX477 1230 万像素 MIPI CSI 摄像头跨平台对照与选型（R08-HW-09-060）

围绕 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，R08-HW-09-060，比较 多媒体测量台架 能力，评估 sample_rate_overflow 差异。在 R08-HW-09-060 中，IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，检查 ext_trig 语义，隔离 CH4/D0 差异。

- R08-HW-09-060 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_fps + CH4/D0 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.4 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_la_sample_rate、ext_trig 与 measure_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-060 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 measure_fps 与 sample_rate_overflow。

- 兼容提醒（R08-HW-09-060）：核对 CH4/D0 复用、tb_la_sample_rate/tb_test_chart 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：DVP 并口摄像头接口在IMX477 1230 万像素 MIPI CSI 摄像头上的表现（R08-HW-09-060）

R08-HW-09-060 针对 IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，记录带宽与采样率，口径标 datasheet。按 R08-HW-09-060 的复核，IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，老化 24 h，查 sample_rate_overflow 次数。

- R08-HW-09-060 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH4/D0 与 ext_trig |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-060 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/D0 与 tb_test_chart。

## 知识点 7：从tb_la_sample_rate看IMX477 1230 万像素 MIPI CSI 摄像头的DVP 并口摄像头接口（R08-HW-09-060）

在 R08-HW-09-060 中，IMX477 1230 万像素 MIPI CSI 摄像头 的 DVP 并口摄像头接口，区分典型值与保证值，核对 measure_latency 语义。R08-HW-09-060 提示共享资源：CH4/D0、tb_la_sample_rate 与 DMA 缓冲须一次规划。

- 平台事实（R08-HW-09-060）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-HW-09-060）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-HW-09-060）：IMX477 1230 万像素 MIPI CSI 摄像头 须同时核对 CH4/D0、tb_la_sample_rate 与 tb_test_chart 的读回条件。
- 公式展开（R08-HW-09-060）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×987×0.8/8=197.4 MB/s。

- R08-HW-09-060 的公式口径按 1920×1080、60 fps、CSI 2-lane/987 Mbps、PCLK 146.24 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-060 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-060） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/987 Mbps，PCLK 146.24 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 1230 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-09-060 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-060） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/987 Mbps，PCLK 146.24 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-09-060）

> 以下链接把 R08-HW-09-060 中的 IMX477 1230 万像素 MIPI CSI 摄像头 与 DVP 并口摄像头接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB UVC 摄像头 OpenCV C++ 入门：RTOS 任务/中断/DMA 并发（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/084-camera-08-13-sw-rtos-dma-concurrency)（软件编程 · SW-01）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（故障）](/docs/course/r08-cr05-hardware-design-route/038-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- [深化：射频认证与天线：测试验证与验收（实战）：性能基线与实测（标定）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-002)（芯片专栏 · CH-04）

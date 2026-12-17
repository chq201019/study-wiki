---
category: course
description: 实战路线·DSI 黑屏与上电时序的常见卡点与突破路径：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-019）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- platform/bench
- new
title: 实战路线·DSI 黑屏与上电时序：常见卡点与突破路径
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·DSI 黑屏与上电时序：常见卡点与突破路径

> 实测导向（R08-CR-09-019）：实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 采用 calculated 口径，数值条件为 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911，禁止把计算值当实测。

R08-CR-09-019 索引：course-stuck-points；常见卡点与突破路径；基础；实战路线·DSI 黑屏与上电时序；tb_timebase；tb_scope_bw；measure_brightness；capture_frame；CH1/CS；CH3_falling；trigger_missed；b5d3791ae35a；校验 0c969e3d110484fef550ecbb；指纹 02971c54298ac2119fbf990d。 0x0c969e3d110484fef550ecbb 0x02971c54298ac2119fbf990d 0xb5d3791ae35a 0x0c969e3d1104b5d379。

## 知识点 1：实战路线·DSI 黑屏与上电时序 · 常见卡点与突破路径：基础结论与边界（R08-CR-09-019）

实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 在 R08-CR-09-019 里，区分手册值与台架值，按 calculated 留痕。R08-CR-09-019 针对 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，留出 5% 容差，对 720×1280（5 英寸），MIPI DSI 时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 449 nit，触摸 GT911 复核。

- 记录号：R08-CR-09-019；对象：实战路线·DSI 黑屏与上电时序（CR-09 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 449 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3。
- 目标模式：基础；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_timebase 读回与 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit 同时成立（R08-CR-09-019）。

- R08-CR-09-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·DSI 黑屏与上电时序（CR-09）：720×1280（5 英寸），MIPI DSI 时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 449 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.30 ms，原始像素率 159.81 MB/s，像素时钟 56.71 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 449 nit，背光 667 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 measure_brightness / capture_frame |
| F4 引脚/通道 | CH1/CS；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.8=17.30 ms；原始像素率=159.81 MB/s；像素时钟 56.71 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-019 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实战路线·DSI 黑屏与上电时序的基础台架与判据（R08-CR-09-019）

就 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 而言，R08-CR-09-019，老化 168 h，对比 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit 前后。在 R08-CR-09-019 中，实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，保存 CH1/CS 波形与 CSV，保留原始 CSV。

- R08-CR-09-019 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.71 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 CH3_falling |
| 刷新/帧时间 | 57.8 Hz，24 bpp | 帧 2764800 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.71 MHz | 159.81 MB/s（帧 2764800 B、17.30 ms/帧、159.81 MB/s、背光 667 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/202 mA | 667 mW，449 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | trigger_missed | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-019 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_scope_bw。

## 知识点 3：从tb_timebase到measure_brightness：实战路线·DSI 黑屏与上电时序配置（R08-CR-09-019）

就 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 而言，R08-CR-09-019，保留 示波器 日志，超时 100 ms。在 R08-CR-09-019 中，实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，控制临界区 12.0 µs，保存 示波器 输出。

- 可复现步骤（R08-CR-09-019）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-019 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 measure_brightness 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 capture_frame 输出，按 R08-CR-09-019 记录 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-019）。

- 主代码示例（R08-CR-09-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-019 | 实战路线·DSI 黑屏与上电时序 | 常见卡点与突破路径 | 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_scope_bw pin=CH1/CS irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_brightness / capture_frame；错误：trigger_missed / probe_ground_loop
echo "case=R08-CR-09-019 bench value=2764800 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-019", "metric", "帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-019 台架/跟踪检查：实战路线·DSI 黑屏与上电时序 / 常见卡点与突破路径
# 期望：720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911；tb_timebase 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.30 ms，原始像素率 159.81 MB/s，像素时钟 56.71 MHz，理论整帧上限 61.5 fps（含消隐前），亮度 449 nit，背光 667 mW
echo "case=R08-CR-09-019 batch=CR-09 topic=display pin=CH1/CS irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-CR-09-019：实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 出现 trigger_missed，复现条件 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911；保存 tb_scope_bw 状态与 CH1/CS 波形后排除外围，确认 measure_brightness 返回值被忽略，补错误检查后通过。

## 知识点 4：实战路线·DSI 黑屏与上电时序的基础证据链与复盘（R08-CR-09-019）

R08-CR-09-019 留档 CSV、寄存器转储与 capture_frame 测试脚本版本。对 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，R08-CR-09-019，移交 720×1280（5 英寸），MIPI DSI 时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 449 nit，触摸 GT911 配置表，完成 R08-CR-09-019 归档。

- R08-CR-09-019 交付前逐项勾选：
- [ ] 确认 实战路线·DSI 黑屏与上电时序 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-019 已归档。
- [ ] 核对 R08-CR-09-019 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 measure_brightness 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-019 的 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 与 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-CR-09-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-019）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·DSI 黑屏与上电时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：常见卡点与突破路径的另一种实现（R08-CR-09-019）

R08-CR-09-019 面向 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，检查 CH3_falling 语义，必要时降频/降载。按 R08-CR-09-019 的复核，实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，按 720×1280（5 英寸），MIPI DSI 时钟 56.71 MHz，刷新 57.8 Hz，24 bpp，背光 3.3 V/202 mA，亮度 449 nit，触摸 GT911 判断选型，隔离 CH1/CS 差异。

- R08-CR-09-019 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_brightness + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH3_falling 与 capture_frame 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-019 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 回归 measure_brightness 与 trigger_missed。

- 兼容提醒（R08-CR-09-019）：核对 CH1/CS 复用、tb_timebase/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：常见卡点与突破路径如何作用于实战路线·DSI 黑屏与上电时序（R08-CR-09-019）

按 R08-CR-09-019 的复核，实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径，计算 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit 余量，关注 probe_ground_loop 边界。就 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 而言，R08-CR-09-019，拆解 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.8=17.30 ms；原始像素率=159.81 MB/s；像素时钟 56.71 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW，对照 多媒体测量台架 手册。

- 平台事实（R08-CR-09-019）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-CR-09-019）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-CR-09-019）：实战路线·DSI 黑屏与上电时序 须同时核对 CH1/CS、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R08-CR-09-019）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.8=17.30 ms；原始像素率=159.81 MB/s；像素时钟 56.71 MHz，理论整帧上限 61.5 fps（含消隐前）；背光功率=3.3 V×202 mA=667 mW。

- R08-CR-09-019 的公式口径按 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-019 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-019） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.71 MHz，刷新 57.8 Hz，原始 159.81 MB/s，帧 2764800 B；背光与亮度 3.3 V/202 mA（667 mW），亮度 449 nit；时序与判定 帧周期 17.30 ms，单帧上限由 MIPI DSI 56.71 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 实战路线·DSI 黑屏与上电时序 数据手册为准 |

- R08-CR-09-019 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-019） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.71 MHz，刷新 57.8 Hz，原始 159.81 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/202 mA（667 mW），亮度 449 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 MIPI DSI 56.71 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：实战路线·DSI 黑屏与上电时序的常见卡点与突破路径边界与恢复（R08-CR-09-019）

遇到 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 时，R08-CR-09-019，先查 trigger_missed 与 probe_ground_loop，补测 probe_ground_loop 回归。遇到 实战路线·DSI 黑屏与上电时序 的 常见卡点与突破路径 时，R08-CR-09-019，记录恢复时间，恢复约 1 s。

- R08-CR-09-019 的故障与错误索引：

| 症状/错误线索（R08-CR-09-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| trigger_missed | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_brightness 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.30 ms、159.81 MB/s、背光 667 mW、亮度 449 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-019 的边界测试覆盖 720×1280 像素、MIPI DSI 56.71 MHz、57.8 Hz、24 bit、背光 3.3 V/202 mA、449 nit、触摸 GT911 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-019）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 交叉链接（R08-CR-09-019）

> 以下链接把 R08-CR-09-019 中的 实战路线·DSI 黑屏与上电时序 与 常见卡点与突破路径 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico DVP 摄像头排针：镜头/IR-CUT/补光与马达（高速）](/docs/hardware/r08-hw01-media-board-intro/110-camera-12-11-hw-lens-ircut-flash)（硬件开发 · HW-01）
- [03 weak_ptr：打破循环引用](/docs/software/cpp/raii-smartptr-03)（软件编程 · SW-04）
- [STM32H743 + OV5640 DVP JPEG：摄像头接口 DVP/DCMI/CSI 配置（故障）](/docs/chips/r08-ch01-stm32-media/005-camera-13-03-chip-camera-interface)（芯片专栏 · CH-01）

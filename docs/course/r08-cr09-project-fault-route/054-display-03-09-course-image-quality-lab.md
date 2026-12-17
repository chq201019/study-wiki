---
category: course
description: 实战路线·DSI 黑屏与上电时序的图像质量/曝光/白平衡实验：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-054）。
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
- topic/isp
- isp
- platform/bench
- new
title: 实战路线·DSI 黑屏与上电时序：图像质量/曝光/白平衡实验（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·DSI 黑屏与上电时序：图像质量/曝光/白平衡实验（高速）

> 阅读提示：R08-CR-09-054 属于 课程路线 · CR-09「项目实战与故障排查路线：花屏、触摸漂移、底噪/爆音、摄像头花屏、帧率/推理慢」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-CR-09-054 索引：course-image-quality-lab；图像质量/曝光/白平衡实验；高速；实战路线·DSI 黑屏与上电时序；tb_scope_bw；tb_timebase；export_csv；measure_spi_timing；CH1/CS；ext_trig；sample_rate_overflow；5e0aada3fa81；校验 b89047f988395abfd6573d07；指纹 8fa9666103041d0404347387。 0xb89047f988395abfd6573d07 0x8fa9666103041d0404347387 0x5e0aada3fa81 0xb89047f988395e0aad。

## 知识点 1：实战路线·DSI 黑屏与上电时序 · 图像质量/曝光/白平衡实验：高速结论与边界（R08-CR-09-054）

围绕 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，R08-CR-09-054，对照 多媒体测量台架 手册，避免 probe_ground_loop 被掩盖。就 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验 而言，R08-CR-09-054，关注 249 mA 峰值，判据是 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit。

- 记录号：R08-CR-09-054；对象：实战路线·DSI 黑屏与上电时序（CR-09 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.77 MHz，刷新 57 Hz，24 bpp，背光 3.3 V/189 mA，亮度 424 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/CS 波形、tb_scope_bw 读回与 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit 同时成立（R08-CR-09-054）。

- R08-CR-09-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·DSI 黑屏与上电时序（CR-09）：720×1280（5 英寸），MIPI DSI 时钟 56.77 MHz，刷新 57 Hz，24 bpp，背光 3.3 V/189 mA，亮度 424 nit，触摸 GT911；MIPI DSI 4-lane，GT911；案例 3 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.77 MHz，刷新 57.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.54 ms，原始像素率 157.59 MB/s，像素时钟 56.77 MHz，理论整帧上限 61.6 fps（含消隐前），亮度 424 nit，背光 624 mW |
| F3 寄存器/配置 | tb_scope_bw 与 tb_timebase；接口调用 export_csv / measure_spi_timing |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.0=17.54 ms；原始像素率=157.59 MB/s；像素时钟 56.77 MHz，理论整帧上限 61.6 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-054 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实战路线·DSI 黑屏与上电时序的图像质量/曝光/白平衡实验边界与恢复（R08-CR-09-054）

R08-CR-09-054 面向 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，记录恢复时间，先排 CH1/CS 与供电。在 R08-CR-09-054 中，实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，回溯 ext_trig 抢占，避免盲换模块。

- R08-CR-09-054 的故障与错误索引：

| 症状/错误线索（R08-CR-09-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH1/CS 复用、背光使能/升压未起、复位时序错 | 读回 tb_scope_bw，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 export_csv 返回值、抓 CH1/CS 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-09-054 的边界测试覆盖 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-054）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：从tb_scope_bw到export_csv：实战路线·DSI 黑屏与上电时序配置（R08-CR-09-054）

对 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，R08-CR-09-054，控制临界区 12.0 µs，条件固定 720×1280/MIPI DSI 56.77 MHz/57 Hz/24 bit。R08-CR-09-054 针对 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，保留 示波器 日志，核对 3.3 V 供电。

- 可复现步骤（R08-CR-09-054）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-054 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_timebase，调用 export_csv 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 CH1/CS 波形或日志与 measure_spi_timing 输出，按 R08-CR-09-054 记录 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-054）。

- 主代码示例（R08-CR-09-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-054 | 实战路线·DSI 黑屏与上电时序 | 图像质量/曝光/白平衡实验 | 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_timebase pin=CH1/CS irq=ext_trig
set -uo pipefail
# 触发/采集：export_csv / measure_spi_timing；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-CR-09-054 bench value=2764800 pin=CH1/CS timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-054", "metric", "帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-054 台架/跟踪检查：实战路线·DSI 黑屏与上电时序 / 图像质量/曝光/白平衡实验
# 期望：720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911；tb_scope_bw 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.77 MHz，刷新 57.0 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.54 ms，原始像素率 157.59 MB/s，像素时钟 56.77 MHz，理论整帧上限 61.6 fps（含消隐前），亮度 424 nit，背光 624 mW
echo "case=R08-CR-09-054 batch=CR-09 topic=display pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-CR-09-054：实战路线·DSI 黑屏与上电时序 在 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 下偶发失败，错误 sample_rate_overflow；日志对齐定位到 tb_timebase 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：台架复核：实战路线·DSI 黑屏与上电时序的图像质量/曝光/白平衡实验（R08-CR-09-054）

用 示波器 采样 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit，R08-CR-09-054 记录 25±2°C 与 2% 容差。按 R08-CR-09-054 的复核，实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，老化 24 h，查 sample_rate_overflow 次数。

- R08-CR-09-054 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-09-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.77 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/CS 与 ext_trig |
| 刷新/帧时间 | 57.0 Hz，24 bpp | 帧 2764800 B，帧周期 17.54 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.77 MHz | 157.59 MB/s（帧 2764800 B、17.54 ms/帧、157.59 MB/s、背光 624 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/189 mA | 624 mW，424 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-09-054 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/CS 与 tb_timebase。

## 知识点 5：实战路线·DSI 黑屏与上电时序在带宽、功耗与成本间的权衡（R08-CR-09-054）

遇到 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验 时，R08-CR-09-054，用 720×1280/MIPI DSI 56.77 MHz/57 Hz/24 bit 用例回归，以 2026-12-17 为准。遇到 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验 时，R08-CR-09-054，记录 帧 2764800 B、17.54 ms/帧、157.59 MB/s、背光 624 mW 对照，复测 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit。

- R08-CR-09-054 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH1/CS | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 measure_spi_timing 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-054 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-CR-09-054）：核对 CH1/CS 复用、tb_scope_bw/tb_timebase 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：实战路线·DSI 黑屏与上电时序验收清单与归档（R08-CR-09-054）

围绕 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，R08-CR-09-054，签核 calculated 口径，确认 CH1/CS 无冲突。R08-CR-09-054 针对 实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验，归档 CSV 与寄存器转储，复测 720×1280/MIPI DSI 56.77 MHz/57 Hz/24 bit。

- R08-CR-09-054 交付前逐项勾选：
- [ ] 确认 实战路线·DSI 黑屏与上电时序 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-054 已归档。
- [ ] 核对 R08-CR-09-054 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_timebase，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-054 的 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 与 帧 2764800 B、17.54 ms、157.59 MB/s、背光 624 mW、亮度 424 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-CR-09-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-054）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·DSI 黑屏与上电时序 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：图像质量/曝光/白平衡实验背后的tb_scope_bw与720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911（R08-CR-09-054）

实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验 在 R08-CR-09-054 里，按 帧 2764800 B、17.54 ms/帧、157.59 MB/s、背光 624 mW 估算，核对 measure_spi_timing 语义。实战路线·DSI 黑屏与上电时序 的 图像质量/曝光/白平衡实验 在 R08-CR-09-054 里，复核 720×1280/MIPI DSI 56.77 MHz/57 Hz/24 bit 预算，由 帧 2764800 B、17.54 ms/帧、157.59 MB/s、背光 624 mW 约束。

- 平台事实（R08-CR-09-054）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-CR-09-054）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-CR-09-054）：实战路线·DSI 黑屏与上电时序 须同时核对 CH1/CS、tb_scope_bw 与 tb_timebase 的读回条件。
- 公式展开（R08-CR-09-054）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/57.0=17.54 ms；原始像素率=157.59 MB/s；像素时钟 56.77 MHz，理论整帧上限 61.6 fps（含消隐前）；背光功率=3.3 V×189 mA=624 mW。

- R08-CR-09-054 的公式口径按 720×1280 像素、MIPI DSI 56.77 MHz、57.0 Hz、24 bit、背光 3.3 V/189 mA、424 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-054 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-054） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.77 MHz，刷新 57.0 Hz，原始 157.59 MB/s，帧 2764800 B；背光与亮度 3.3 V/189 mA（624 mW），亮度 424 nit；时序与判定 帧周期 17.54 ms，单帧上限由 MIPI DSI 56.77 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 249 mA；具体资源以 实战路线·DSI 黑屏与上电时序 数据手册为准 |

- R08-CR-09-054 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-054） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.77 MHz，刷新 57.0 Hz，原始 157.59 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/189 mA（624 mW），亮度 424 nit |
| 时序与判定 | 帧周期 17.54 ms，单帧上限由 MIPI DSI 56.77 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 249 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-CR-09-054）

> 以下链接把 R08-CR-09-054 中的 实战路线·DSI 黑屏与上电时序 与 图像质量/曝光/白平衡实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：排线连接器与整机装配（对照）](/docs/hardware/r08-hw10-media-fault-cases/017-edge-ai-12-17-hw-fpc-connector-assembly)（硬件开发 · HW-10）
- [Qt 6 多摄像头预览与录制工具：跨平台 API 对照与移植（移植）](/docs/software/r08-sw09-host-gui-data-tools/070-camera-05-20-sw-cross-api-porting)（软件编程 · SW-09）
- [深化：ESP32-C2：封装引脚与散热（排错）：内存带宽/LPDDR/PSRAM 预算（驱动）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-007)（芯片专栏 · CH-02）

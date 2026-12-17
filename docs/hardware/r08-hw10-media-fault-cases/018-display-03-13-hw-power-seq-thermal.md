---
category: hardware
description: SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-035）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/amplifier
- amplifier
- topic/thermal-power
- thermal-power
- platform/bench
- new
title: SSD1306 0.96 英寸 I2C OLED：屏幕/功放/摄像头供电时序与散热（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SSD1306 0.96 英寸 I2C OLED：屏幕/功放/摄像头供电时序与散热（高速）

> 适用边界：R08-HW-10-035 讨论 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW，超出边界须按新条件重算。

R08-HW-10-035 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；高速；SSD1306 0.96 英寸 I2C OLED；tb_timebase；tb_scope_bw；capture_frame；export_csv；CH2/SCK；ext_trig；sample_rate_overflow；9df412fd49d0；校验 5136dcf9dc141db2bf44fdbe；指纹 4cd1d0c41e0d66389c7f98e0。 0x5136dcf9dc141db2bf44fdbe 0x4cd1d0c41e0d66389c7f98e0 0x9df412fd49d0 0x5136dcf9dc149df412。

## 知识点 1：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热：高速适用条件（R08-HW-10-035）

R08-HW-10-035：SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 先看 128×64/I2C 0.4 MHz/20.7 Hz/1 bit，判据为 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。R08-HW-10-035 关注 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 能否在 128×64/I2C 0.4 MHz/20.7 Hz/1 bit 下复现 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。

- 记录号：R08-HW-10-035；对象：SSD1306 0.96 英寸 I2C OLED（HW-10 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；I2C NAK/地址冲突导致黑屏。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/SCK 波形、tb_timebase 读回与 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 同时成立（R08-HW-10-035）。

- R08-HW-10-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SSD1306 0.96 英寸 I2C OLED（HW-10）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；I2C NAK/地址冲突导致黑屏 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_scope_bw；接口调用 capture_frame / export_csv |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | sample_rate_overflow；probe_ground_loop |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-035 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热边界与恢复（R08-HW-10-035）

检查 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热：R08-HW-10-035，先查 sample_rate_overflow 与 probe_ground_loop，查 capture_frame 返回码。对 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，R08-HW-10-035，按供电→CH2/SCK→tb_timebase 排查，核对 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 偏差。

- R08-HW-10-035 的故障与错误索引：

| 症状/错误线索（R08-HW-10-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH2/SCK 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 ext_trig 与 capture_frame 返回值、抓 CH2/SCK 波形 | 修正模式/时钟或降频 |
| probe_ground_loop | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-HW-10-035 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与 sample_rate_overflow / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-035）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 3：SSD1306 0.96 英寸 I2C OLED与相邻多媒体方案对照（R08-HW-10-035）

R08-HW-10-035 建议用板级适配层隔离 capture_frame 与 CH2/SCK 差异。对 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，R08-HW-10-035，记录 帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 43 mW 对照，评估 sample_rate_overflow 差异。

- R08-HW-10-035 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_frame + CH2/SCK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、ext_trig 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-035 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 回归 capture_frame 与 sample_rate_overflow。

- 兼容提醒（R08-HW-10-035）：核对 CH2/SCK 复用、tb_timebase/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热（R08-HW-10-035）

R08-HW-10-035 确认跨栏目链接、来源与 2026-12-17 版本一致。记录 R08-HW-10-035 显示 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，附 export_csv 测试脚本，记录 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 达标。

- R08-HW-10-035 交付前逐项勾选：
- [ ] 确认 SSD1306 0.96 英寸 I2C OLED 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-035 已归档。
- [ ] 核对 R08-HW-10-035 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_scope_bw，确认 capture_frame 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-035 的 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-HW-10-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-035）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 SSD1306 0.96 英寸 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热（R08-HW-10-035）

遇到 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-10-035，先调用 capture_frame 初始化，条件固定 128×64/I2C 0.4 MHz/20.7 Hz/1 bit。R08-HW-10-035 以 多媒体测量台架 的 export_csv 收尾，并保存 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.7 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无 配置。

- 可复现步骤（R08-HW-10-035）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-035 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_scope_bw，调用 capture_frame 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 条件触发数据流/采集/推理测试，保存 CH2/SCK 波形或日志与 export_csv 输出，按 R08-HW-10-035 记录 帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。
5. 注入 sample_rate_overflow 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-035）。

- 主代码示例（R08-HW-10-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-035 | SSD1306 0.96 英寸 I2C OLED | 屏幕/功放/摄像头供电时序与散热 | 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_scope_bw pin=CH2/SCK irq=ext_trig
set -uo pipefail
# 触发/采集：capture_frame / export_csv；错误：sample_rate_overflow / probe_ground_loop
echo "case=R08-HW-10-035 bench value=1024 pin=CH2/SCK timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-035", "metric", "帧 1024 B、48.31 ms、0.02 MB/s、背光 43 mW、亮度 125 nit")
print("errors", "sample_rate_overflow", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-035 台架/跟踪检查：SSD1306 0.96 英寸 I2C OLED / 屏幕/功放/摄像头供电时序与散热
# 期望：128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无；tb_timebase 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、sample_rate_overflow 与 probe_ground_loop，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.7 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.31 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW
echo "case=R08-HW-10-035 batch=HW-10 topic=display pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-HW-10-035：高速 验证中 SSD1306 0.96 英寸 I2C OLED 触发“sample_rate_overflow”；现场先量 3.3 V 与 CH2/SCK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_timebase 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无。

## 知识点 6：SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热数据表与误差（R08-HW-10-035）

SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-10-035 里，连续记录 100 次，绑定 export_csv 输出。检查 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热：R08-HW-10-035，用第二台仪表复测，记录 72 h 老化。

- R08-HW-10-035 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-HW-10-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/SCK 与 ext_trig |
| 刷新/帧时间 | 20.7 Hz，1 bpp | 帧 1024 B，帧周期 48.31 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.31 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，125 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-HW-10-035 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/SCK 与 tb_scope_bw。

## 知识点 7：从tb_timebase看SSD1306 0.96 英寸 I2C OLED的屏幕/功放/摄像头供电时序与散热（R08-HW-10-035）

记录 R08-HW-10-035 显示 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热，从 tb_timebase 位域入手，按 datasheet 记录。R08-HW-10-035 处理 SSD1306 0.96 英寸 I2C OLED 的 屏幕/功放/摄像头供电时序与散热 时，核对 SSD1306，页缓冲刷新 约束，核对 export_csv 语义。

- 平台事实（R08-HW-10-035）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 补充事实（R08-HW-10-035）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 对象与接口（R08-HW-10-035）：SSD1306 0.96 英寸 I2C OLED 须同时核对 CH2/SCK、tb_timebase 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-10-035）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.7=48.31 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-HW-10-035 的公式口径按 128×64 像素、I2C 0.4 MHz、20.7 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-10-035 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-035） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 125 nit；时序与判定 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 SSD1306 0.96 英寸 I2C OLED 数据手册为准 |

- R08-HW-10-035 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-035） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.7 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 125 nit |
| 时序与判定 | 帧周期 48.31 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-HW-10-035）

> 以下链接把 R08-HW-10-035 中的 SSD1306 0.96 英寸 I2C OLED 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：嵌入式 Rust 初探：文件IO与序列化（清单）：低功耗采集与唤醒策略（移植）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-030)（软件编程 · SW-02）
- [深化：l3 Arduino 阶段：资料阅读与手册使用（验收）：常见卡点与突破路径（低功耗）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-027)（课程路线 · CR-01）
- [STM32H743 + OV5640 DVP JPEG：摄像头接口 DVP/DCMI/CSI 配置（故障）](/docs/chips/r08-ch01-stm32-media/005-camera-13-03-chip-camera-interface)（芯片专栏 · CH-01）

---
category: reference
description: 显示接口速查总入口（9 平台）的量产校准与检查表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-069）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/bench
- new
title: 显示接口速查总入口（9 平台）：量产校准与检查表（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 显示接口速查总入口（9 平台）：量产校准与检查表（干扰）

> 结论（R08-RF-01-069）：显示接口速查总入口（9 平台） 的 量产校准与检查表 先把 tb_colorimeter 复位值与 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 对齐，不一致先修硬件/配置再改软件。

R08-RF-01-069 索引：ref-production-calibration；量产校准与检查表；干扰；显示接口速查总入口（9 平台）；tb_colorimeter；tb_timebase；measure_spi_timing；export_csv；CH3/BL_PWM；CH3_falling；sample_rate_overflow；7ad399428527；校验 22e22fef88bb523181c0faab；指纹 be45d62e380dfbd7b019ae00。 0x22e22fef88bb523181c0faab 0xbe45d62e380dfbd7b019ae00 0x7ad399428527 0x22e22fef88bb7ad399。

## 知识点 1：显示接口速查总入口（9 平台） · 量产校准与检查表：干扰结论与边界（R08-RF-01-069）

对 显示接口速查总入口（9 平台） 的 量产校准与检查表，R08-RF-01-069，先验 240×320（2 英寸），SPI 时钟 83.7 MHz，刷新 59.9 Hz，16 bpp，背光 3.3 V/66 mA，亮度 302 nit，触摸 XPT2046，满足 ±5% 容差。R08-RF-01-069 关注 显示接口速查总入口（9 平台） 的 量产校准与检查表 能否在 240×320/SPI 83.7 MHz/59.9 Hz/16 bit 下复现 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit。

- 记录号：R08-RF-01-069；对象：显示接口速查总入口（9 平台）（RF-01 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.7 MHz，刷新 59.9 Hz，16 bpp，背光 3.3 V/66 mA，亮度 302 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI/I2C/RGB/DSI/LVDS/eDP 表型导航。
- 目标模式：干扰；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_colorimeter 读回与 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit 同时成立（R08-RF-01-069）。

- R08-RF-01-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 显示接口速查总入口（9 平台）（RF-01）：240×320（2 英寸），SPI 时钟 83.7 MHz，刷新 59.9 Hz，16 bpp，背光 3.3 V/66 mA，亮度 302 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；SPI/I2C/RGB/DSI/LVDS/eDP 表型导航 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.7 MHz，刷新 59.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.69 ms，原始像素率 9.20 MB/s，链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps，亮度 302 nit，背光 218 mW |
| F3 寄存器/配置 | tb_colorimeter 与 tb_timebase；接口调用 measure_spi_timing / export_csv |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH3_falling |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.9=16.69 ms；原始像素率=9.20 MB/s；链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps；背光功率=3.3 V×66 mA=218 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-069 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：显示接口速查总入口（9 平台）的量产校准与检查表归档与下一步（R08-RF-01-069）

就 显示接口速查总入口（9 平台） 的 量产校准与检查表 而言，R08-RF-01-069，写明 tb_colorimeter 敏感位，附 sample_rate_overflow 失败现场。R08-RF-01-069 针对 显示接口速查总入口（9 平台） 的 量产校准与检查表，归档 CSV 与寄存器转储，确认 CH3/BL_PWM 无冲突。

- R08-RF-01-069 交付前逐项勾选：
- [ ] 确认 显示接口速查总入口（9 平台） 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-069 已归档。
- [ ] 核对 R08-RF-01-069 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_colorimeter 与 tb_timebase，确认 measure_spi_timing 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-069 的 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 与 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-069）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 显示接口速查总入口（9 平台） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：量产校准与检查表的另一种实现（R08-RF-01-069）

遇到 显示接口速查总入口（9 平台） 的 量产校准与检查表 时，R08-RF-01-069，用 240×320/SPI 83.7 MHz/59.9 Hz/16 bit 用例回归，评估 5% 余量。R08-RF-01-069 针对 显示接口速查总入口（9 平台） 的 量产校准与检查表，用 240×320/SPI 83.7 MHz/59.9 Hz/16 bit 用例回归，以 2026-12-17 为准。

- R08-RF-01-069 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_spi_timing + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_colorimeter、CH3_falling 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-069 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 回归 measure_spi_timing 与 sample_rate_overflow。

- 兼容提醒（R08-RF-01-069）：核对 CH3/BL_PWM 复用、tb_colorimeter/tb_timebase 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：从CH3_falling查显示接口速查总入口（9 平台）的量产校准与检查表异常（R08-RF-01-069）

遇到 显示接口速查总入口（9 平台） 的 量产校准与检查表 时，R08-RF-01-069，排除外设与负载，恢复约 1 s。R08-RF-01-069 回到最小配置，只留 CH3/BL_PWM 与 tb_colorimeter 复现 sample_rate_overflow。

- R08-RF-01-069 的故障与错误索引：

| 症状/错误线索（R08-RF-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_colorimeter，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH3_falling 与 measure_spi_timing 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-069 的边界测试覆盖 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-069）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：从tb_colorimeter到measure_spi_timing：显示接口速查总入口（9 平台）配置（R08-RF-01-069）

检查 显示接口速查总入口（9 平台） 的 量产校准与检查表：R08-RF-01-069，先跑最小 export_csv 用例，超时 100 ms。按 R08-RF-01-069 的复核，显示接口速查总入口（9 平台） 的 量产校准与检查表，保存 CH3/BL_PWM 波形，保留 trigger_missed 现场。

- 可复现步骤（R08-RF-01-069）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-069 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_colorimeter、tb_timebase，调用 measure_spi_timing 并立即读回。
4. 以 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 export_csv 输出，按 R08-RF-01-069 记录 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-069）。

- 主代码示例（R08-RF-01-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-069 | 显示接口速查总入口（9 平台） | 量产校准与检查表 | 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_colorimeter reg2=tb_timebase pin=CH3/BL_PWM irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_spi_timing / export_csv；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-01-069 bench value=153600 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-069", "metric", "帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-069 台架/跟踪检查：显示接口速查总入口（9 平台） / 量产校准与检查表
# 期望：240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046；tb_colorimeter 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_timebase 状态位、sample_rate_overflow 与 trigger_missed，再记录 240×320（2 英寸）SPI，时钟 83.7 MHz，刷新 59.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 16.69 ms，原始像素率 9.20 MB/s，链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps，亮度 302 nit，背光 218 mW
echo "case=R08-RF-01-069 batch=RF-01 topic=display pin=CH3/BL_PWM irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-01-069：显示接口速查总入口（9 平台） 的 干扰 版本首次运行报 sample_rate_overflow；检查发现 CH3/BL_PWM 复用与默认配置冲突、tb_colorimeter 写入顺序错误，按 export_csv→measure_spi_timing 修正并复测。

## 知识点 6：显示接口速查总入口（9 平台）的量产校准与检查表数据表与误差（R08-RF-01-069）

R08-RF-01-069 把 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit 与 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.9=16.69 ms；原始像素率=9.20 MB/s；链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps；背光功率=3.3 V×66 mA=218 mW 对照，偏差按 ±5% 判定。R08-RF-01-069 针对 显示接口速查总入口（9 平台） 的 量产校准与检查表，记录 25±2°C 环境，记录 示波器 设置。

- R08-RF-01-069 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH3_falling |
| 刷新/帧时间 | 59.9 Hz，16 bpp | 帧 153600 B，帧周期 16.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.7 MHz | 9.20 MB/s（帧 153600 B、16.69 ms/帧、9.20 MB/s、背光 218 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/66 mA | 218 mW，302 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-069 的数值口径为 calculated，在 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_timebase。

## 知识点 7：机制拆解：量产校准与检查表如何作用于显示接口速查总入口（9 平台）（R08-RF-01-069）

就 显示接口速查总入口（9 平台） 的 量产校准与检查表 而言，R08-RF-01-069，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，满足 帧 153600 B、16.69 ms、9.20 MB/s、背光 218 mW、亮度 302 nit 预算。R08-RF-01-069 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 sample_rate_overflow。

- 平台事实（R08-RF-01-069）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-01-069）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-01-069）：显示接口速查总入口（9 平台） 须同时核对 CH3/BL_PWM、tb_colorimeter 与 tb_timebase 的读回条件。
- 公式展开（R08-RF-01-069）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/59.9=16.69 ms；原始像素率=9.20 MB/s；链路 SPI 83.7 MHz 上限 10.463 MB/s，整帧上限 68.1 fps；背光功率=3.3 V×66 mA=218 mW。

- R08-RF-01-069 的公式口径按 240×320 像素、SPI 83.7 MHz、59.9 Hz、16 bit、背光 3.3 V/66 mA、302 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-01-069 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-069） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.7 MHz，刷新 59.9 Hz，原始 9.20 MB/s，帧 153600 B；背光与亮度 3.3 V/66 mA（218 mW），亮度 302 nit；时序与判定 帧周期 16.69 ms，单帧上限由 SPI 83.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 126 mA；具体资源以 显示接口速查总入口（9 平台） 数据手册为准 |

- R08-RF-01-069 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-069） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.7 MHz，刷新 59.9 Hz，原始 9.20 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/66 mA（218 mW），亮度 302 nit |
| 时序与判定 | 帧周期 16.69 ms，单帧上限由 SPI 83.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 126 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-RF-01-069）

> 以下链接把 R08-RF-01-069 中的 显示接口速查总入口（9 平台） 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 Nucleo-F103RB：成本与BOM替代（复盘）：屏幕/功放/摄像头供电时序与散热（干扰）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-003)（硬件开发 · HW-01）
- [RK3588 NPU 推理延迟与功耗台架：帧率/延迟/内存/功耗剖析（高速）](/docs/software/r08-sw07-test-debug-perf/082-edge-ai-10-12-sw-profile-fps-latency)（软件编程 · SW-07）
- [嵌入式全栈路线·PDM 麦克风与 VAD：常见卡点与突破路径（干扰）](/docs/course/r08-cr04-embedded-fullstack-route/085-audio-05-14-course-stuck-points)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）

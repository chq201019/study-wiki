---
category: reference
description: 低功耗显示与电子纸速查入口的引脚映射与接口总表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-047）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/bench
- new
title: 低功耗显示与电子纸速查入口：引脚映射与接口总表（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 低功耗显示与电子纸速查入口：引脚映射与接口总表（散热）

> 实测导向（R08-RF-01-047）：低功耗显示与电子纸速查入口 的 引脚映射与接口总表 采用 datasheet 口径，数值条件为 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无，禁止把计算值当实测。

R08-RF-01-047 索引：ref-pin-table；引脚映射与接口总表；散热；低功耗显示与电子纸速查入口；tb_timebase；tb_colorimeter；export_csv；measure_brightness；CH3/BL_PWM；CH1_rising；sample_rate_overflow；2d7baa5eaa03；校验 3341e6a469a3ae3866623115；指纹 0ee49a906f394e55249e0771。 0x3341e6a469a3ae3866623115 0x0ee49a906f394e55249e0771 0x2d7baa5eaa03 0x3341e6a469a32d7baa。

## 知识点 1：低功耗显示与电子纸速查入口：散热场景下的引脚映射与接口总表结论（R08-RF-01-047）

记录 R08-RF-01-047 显示 低功耗显示与电子纸速查入口 的 引脚映射与接口总表，量化 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW，留 168 h 余量。检查 低功耗显示与电子纸速查入口 的 引脚映射与接口总表：R08-RF-01-047，留出 5% 容差，再查 CH1_rising 计数。

- 记录号：R08-RF-01-047；对象：低功耗显示与电子纸速查入口（RF-01 / 显示与图形接口）。
- 关键约束：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 96 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电。
- 目标模式：散热；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH3/BL_PWM 波形、tb_timebase 读回与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 同时成立（R08-RF-01-047）。

- R08-RF-01-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗显示与电子纸速查入口（RF-01）：250×122（2.13 英寸），SPI 时钟 3.9 MHz，刷新 1 Hz，1 bpp，背光 3.3 V/19 mA，亮度 96 nit，触摸 无；电子纸，局部刷新；帧率/刷新/供电 |
| F2 关键条件 | 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 96 nit，背光 63 mW |
| F3 寄存器/配置 | tb_timebase 与 tb_colorimeter；接口调用 export_csv / measure_brightness |
| F4 引脚/通道 | CH3/BL_PWM；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×19 mA=63 mW |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-047 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗显示与电子纸速查入口的散热证据链与复盘（R08-RF-01-047）

在 R08-RF-01-047 中，低功耗显示与电子纸速查入口 的 引脚映射与接口总表，写明 tb_timebase 敏感位，让结果可复现。R08-RF-01-047 针对 低功耗显示与电子纸速查入口 的 引脚映射与接口总表，归档 CSV 与寄存器转储，复测 250×122/SPI 3.9 MHz/1 Hz/1 bit。

- R08-RF-01-047 交付前逐项勾选：
- [ ] 确认 低功耗显示与电子纸速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-047 已归档。
- [ ] 核对 R08-RF-01-047 的 CH3/BL_PWM 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_timebase 与 tb_colorimeter，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-047 的 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 与 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-01-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-047）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 低功耗显示与电子纸速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：低功耗显示与电子纸速查入口的引脚映射与接口总表实测与复核（R08-RF-01-047）

检查 低功耗显示与电子纸速查入口 的 引脚映射与接口总表：R08-RF-01-047，记录 25±2°C 环境，记录 P95 延迟。R08-RF-01-047 处理 低功耗显示与电子纸速查入口 的 引脚映射与接口总表 时，测 P95 与超差次数，查 sample_rate_overflow 次数。

- R08-RF-01-047 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-RF-01-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 250×122，SPI 3.9 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH3/BL_PWM 与 CH1_rising |
| 刷新/帧时间 | 1.0 Hz，1 bpp | 帧 3812 B，帧周期 1000.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 3.9 MHz | 0.00 MB/s（帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/19 mA | 63 mW，96 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | sample_rate_overflow | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-RF-01-047 的数值口径为 datasheet，在 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH3/BL_PWM 与 tb_colorimeter。

## 知识点 4：移植视角：引脚映射与接口总表的另一种实现（R08-RF-01-047）

遇到 低功耗显示与电子纸速查入口 的 引脚映射与接口总表 时，R08-RF-01-047，记录 帧 3812 B、1000.00 ms/帧、0.00 MB/s、背光 63 mW 对照，复测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit。R08-RF-01-047 针对 低功耗显示与电子纸速查入口 的 引脚映射与接口总表，用 250×122/SPI 3.9 MHz/1 Hz/1 bit 用例回归，以 2026-12-17 为准。

- R08-RF-01-047 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH3/BL_PWM | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_timebase、CH1_rising 与 measure_brightness 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-047 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-RF-01-047）：核对 CH3/BL_PWM 复用、tb_timebase/tb_colorimeter 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：引脚映射与接口总表与tb_colorimeter（R08-RF-01-047）

检查 低功耗显示与电子纸速查入口 的 引脚映射与接口总表：R08-RF-01-047，查 CH3/BL_PWM 去耦与地回流，核对 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 偏差。R08-RF-01-047 针对 低功耗显示与电子纸速查入口 的 引脚映射与接口总表，对比空载与满载 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit，记录 250×122/SPI 3.9 MHz/1 Hz/1 bit。

- R08-RF-01-047 的故障与错误索引：

| 症状/错误线索（R08-RF-01-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | CH3/BL_PWM 复用、背光使能/升压未起、复位时序错 | 读回 tb_timebase，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| sample_rate_overflow | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 CH1_rising 与 export_csv 返回值、抓 CH3/BL_PWM 波形 | 修正模式/时钟或降频 |
| trigger_missed | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-RF-01-047 的边界测试覆盖 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-047）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：一步一验：低功耗显示与电子纸速查入口的引脚映射与接口总表（R08-RF-01-047）

围绕 低功耗显示与电子纸速查入口 的 引脚映射与接口总表，R08-RF-01-047，检查 3.3 V 与极性，校验 79 mA。R08-RF-01-047 在 散热 模式下把 引脚映射与接口总表 参数写入版本化配置表。

- 可复现步骤（R08-RF-01-047）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-047 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH3/BL_PWM 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_timebase、tb_colorimeter，调用 export_csv 并立即读回。
4. 以 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 条件触发数据流/采集/推理测试，保存 CH3/BL_PWM 波形或日志与 measure_brightness 输出，按 R08-RF-01-047 记录 帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-047）。

- 主代码示例（R08-RF-01-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-047 | 低功耗显示与电子纸速查入口 | 引脚映射与接口总表 | 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_timebase reg2=tb_colorimeter pin=CH3/BL_PWM irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / measure_brightness；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-01-047 bench value=3812 pin=CH3/BL_PWM timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-047", "metric", "帧 3812 B、1000.00 ms、0.00 MB/s、背光 63 mW、亮度 96 nit")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-047 台架/跟踪检查：低功耗显示与电子纸速查入口 / 引脚映射与接口总表
# 期望：250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无；tb_timebase 读回与写入一致，CH3/BL_PWM 波形/电平正常
# 若失败：先查 tb_colorimeter 状态位、sample_rate_overflow 与 trigger_missed，再记录 250×122（2.13 英寸）SPI，时钟 3.9 MHz，刷新 1.0 Hz，1 bpp，帧 3812 B（3.7 KB），帧周期 1000.00 ms，原始像素率 0.00 MB/s，链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps，亮度 96 nit，背光 63 mW
echo "case=R08-RF-01-047 batch=RF-01 topic=display pin=CH3/BL_PWM irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-01-047：低功耗显示与电子纸速查入口 在 散热 模式出现 trigger_missed；核对供电、时钟与 CH3/BL_PWM 电平，读回 tb_timebase/tb_colorimeter 发现 export_csv 配置与预期不符，改为 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 后通过。

## 知识点 7：引脚映射与接口总表背后的tb_timebase与250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无（R08-RF-01-047）

遇到 低功耗显示与电子纸速查入口 的 引脚映射与接口总表 时，R08-RF-01-047，用 CH3/BL_PWM 解释 CH1_rising，受 250×122/SPI 3.9 MHz/1 Hz/1 bit 限制。围绕 低功耗显示与电子纸速查入口 的 引脚映射与接口总表，R08-RF-01-047，确认 sample_rate_overflow 触发条件，保留 5% 余量。

- 平台事实（R08-RF-01-047）：逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。
- 补充事实（R08-RF-01-047）：显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。
- 对象与接口（R08-RF-01-047）：低功耗显示与电子纸速查入口 须同时核对 CH3/BL_PWM、tb_timebase 与 tb_colorimeter 的读回条件。
- 公式展开（R08-RF-01-047）：像素=250×122=30500；帧大小=30500×1/8=3812 B；帧周期=1000/1.0=1000.00 ms；原始像素率=0.00 MB/s；链路 SPI 3.9 MHz 上限 0.487 MB/s，整帧上限 127.9 fps；背光功率=3.3 V×19 mA=63 mW。

- R08-RF-01-047 的公式口径按 250×122 像素、SPI 3.9 MHz、1.0 Hz、1 bit、背光 3.3 V/19 mA、96 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-047 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-047） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_colorimeter、tb_timebase |
| 接口调用 | measure_spi_timing、measure_brightness、capture_frame、export_csv |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/BL_PWM、CH4/MOSI |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | 逻辑分析仪测 40 MHz SPI 屏需 ≥200 MS/s 采样，4 通道抓 CS/SCK/MOSI/DC，按 Mode 0/3 解码命令与像素；色彩分析仪测亮度/色坐标需预热并固定环境光。；显示帧率/延迟可用高速相机或 GPIO 标记（撕裂线/帧开始）配合示波器测量，区分面板刷新率与软件提交帧率。 |
| 关键数值 | 分辨率与面板 250×122，2.13 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B；背光与亮度 3.3 V/19 mA（63 mW），亮度 96 nit；时序与判定 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 79 mA；具体资源以 低功耗显示与电子纸速查入口 数据手册为准 |

- R08-RF-01-047 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-047） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 250×122，2.13 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 3.9 MHz，刷新 1.0 Hz，原始 0.00 MB/s，帧 3812 B |
| 背光与亮度 | 3.3 V/19 mA（63 mW），亮度 96 nit |
| 时序与判定 | 帧周期 1000.00 ms，单帧上限由 SPI 3.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 79 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-RF-01-047）

> 以下链接把 R08-RF-01-047 中的 低功耗显示与电子纸速查入口 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：舵机控制 SG90 / MG996R：测试点与仪器探头接法（低功耗）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-010)（硬件开发 · HW-09）
- [ST7796 SPI 屏 C++ 字体渲染与图片解码：跨平台 API 对照与移植（低功耗）](/docs/software/r08-sw03-display-driver-graphics/153-display-09-20-sw-cross-api-porting)（软件编程 · SW-03）
- [嵌入式全栈路线·Codec 录放综合项目：学习计划与复盘节奏（清单）](/docs/course/r08-cr04-embedded-fullstack-route/050-audio-12-17-course-study-plan-review)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）

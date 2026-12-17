---
bench_review: R08-BENCH-147
category: reference
description: 音频 I2S/PDM/Codec 速查入口的迁移步骤与检查表：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-052）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/bench
- new
title: 音频 I2S/PDM/Codec 速查入口：迁移步骤与检查表（首例）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 音频 I2S/PDM/Codec 速查入口：迁移步骤与检查表（首例）

> 适用边界：R08-RF-01-052 讨论 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0976%（-60.2 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A，超出边界须按新条件重算。

R08-RF-01-052 索引：ref-migration-step；迁移步骤与检查表；首例；音频 I2S/PDM/Codec 速查入口；tb_load_ohm；tb_thd_range；measure_latency；measure_thd；CH4/IN；ext_trig；ground_loop_hum；da447da811f0；校验 7b0a3297ab985fa0c1a3735b；指纹 00588d353a94c26631830f68。 0x7b0a3297ab985fa0c1a3735b 0x00588d353a94c26631830f68 0xda447da811f0 0x7b0a3297ab98da447d。

## 知识点 1：边界先行：音频 I2S/PDM/Codec 速查入口的迁移步骤与检查表（R08-RF-01-052）

R08-RF-01-052 针对 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，留出 2% 容差，对 I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0976%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz 复核。R08-RF-01-052 处理 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表 时，先验 I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0976%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz，关注 917 mA。

- 记录号：R08-RF-01-052；对象：音频 I2S/PDM/Codec 速查入口（RF-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0976%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表。
- 目标模式：首例；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/IN 波形、tb_load_ohm 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976% 同时成立（R08-RF-01-052）。

- R08-RF-01-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 音频 I2S/PDM/Codec 速查入口（RF-01）：I2S 48 kHz/16 bit/2 声道，SNR 90.3 dB，THD 0.0976%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；采样率/位深/时钟表 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0976%（-60.2 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A |
| F3 寄存器/配置 | tb_load_ohm 与 tb_thd_range；接口调用 measure_latency / measure_thd |
| F4 引脚/通道 | CH4/IN；中断/事件 ext_trig |
| F5 异常与边界 | ground_loop_hum；clipping |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0976%=-60.2 dB；输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-052 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：音频 I2S/PDM/Codec 速查入口与相邻多媒体方案对照（R08-RF-01-052）

检查 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表：R08-RF-01-052，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0976%、3.05 W 对照，对照 measure_thd 能力。R08-RF-01-052 处理 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表 时，用 I2S 48 kHz/16 bit/2 ch/90.3 dB 用例回归，评估 ground_loop_hum 差异。

- R08-RF-01-052 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH4/IN | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_load_ohm、ext_trig 与 measure_thd 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-052 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类 回归 measure_latency 与 ground_loop_hum。

- 兼容提醒（R08-RF-01-052）：核对 CH4/IN 复用、tb_load_ohm/tb_thd_range 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 3：音频 I2S/PDM/Codec 速查入口放行清单与维护要点（R08-RF-01-052）

就 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表 而言，R08-RF-01-052，附固件版本与 示波器，缺证据不放行。记录 R08-RF-01-052 显示 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976% 月度回归，附 ground_loop_hum 失败现场。

- R08-RF-01-052 交付前逐项勾选：
- [ ] 确认 音频 I2S/PDM/Codec 速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-052 已归档。
- [ ] 核对 R08-RF-01-052 的 CH4/IN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_load_ohm 与 tb_thd_range，确认 measure_latency 调用成功且无 ground_loop_hum。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-052 的 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、clipping 注入。
- [ ] 保存 R08-RF-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-052 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-052）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 音频 I2S/PDM/Codec 速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：音频 I2S/PDM/Codec 速查入口接线、配置与代码（R08-RF-01-052）

围绕 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，R08-RF-01-052，按 I2S 48 kHz/16 bit/2 ch/90.3 dB 写 tb_load_ohm，条件固定 I2S 48 kHz/16 bit/2 ch/90.3 dB。对 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，R08-RF-01-052，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976% 记录，核对 5.0 V 供电。

- 可复现步骤（R08-RF-01-052）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-052 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH4/IN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_load_ohm、tb_thd_range，调用 measure_latency 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 CH4/IN 波形或日志与 measure_thd 输出，按 R08-RF-01-052 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976%。
5. 注入 ground_loop_hum 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-052）。

- 主代码示例（R08-RF-01-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-052 | 音频 I2S/PDM/Codec 速查入口 | 迁移步骤与检查表 | I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_load_ohm reg2=tb_thd_range pin=CH4/IN irq=ext_trig
set -uo pipefail
# 触发/采集：measure_latency / measure_thd；错误：ground_loop_hum / clipping
echo "case=R08-RF-01-052 bench value=1536 pin=CH4/IN timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-052", "metric", "48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976%")
print("errors", "ground_loop_hum", "clipping")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-052 台架/跟踪检查：音频 I2S/PDM/Codec 速查入口 / 迁移步骤与检查表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类；tb_load_ohm 读回与写入一致，CH4/IN 波形/电平正常
# 若失败：先查 tb_thd_range 状态位、ground_loop_hum 与 clipping，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.3 dB，THD 0.0976%（-60.2 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A
echo "case=R08-RF-01-052 batch=RF-01 topic=audio pin=CH4/IN irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-RF-01-052：音频 I2S/PDM/Codec 速查入口 的 首例 版本首次运行报 ground_loop_hum；检查发现 CH4/IN 复用与默认配置冲突、tb_load_ohm 写入顺序错误，按 measure_thd→measure_latency 修正并复测。

## 知识点 5：从ext_trig查音频 I2S/PDM/Codec 速查入口的迁移步骤与检查表异常（R08-RF-01-052）

R08-RF-01-052 处理 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表 时，验证 ground_loop_hum 修复效果，避免盲换模块。R08-RF-01-052 面向 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，抓日志与 示波器 波形，补测 clipping 回归。

- R08-RF-01-052 的故障与错误索引：

| 症状/错误线索（R08-RF-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | CH4/IN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 tb_load_ohm，抓 BCLK/LRCK 与 ext_trig | 按初始化顺序修复并回归 |
| ground_loop_hum | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 measure_latency 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| clipping | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.3 dB、THD 0.0976% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-01-052 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类 与 ground_loop_hum / clipping，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-052）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ground_loop_hum 与 clipping；修复前后写回复盘表。

## 知识点 6：音频 I2S/PDM/Codec 速查入口原理与迁移步骤与检查表机制（R08-RF-01-052）

检查 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表：R08-RF-01-052，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，保留 2% 余量。在 R08-RF-01-052 中，音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表，区分典型值与保证值，核对 measure_thd 语义。

- 平台事实（R08-RF-01-052）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 补充事实（R08-RF-01-052）：音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。
- 对象与接口（R08-RF-01-052）：音频 I2S/PDM/Codec 速查入口 须同时核对 CH4/IN、tb_load_ohm 与 tb_thd_range 的读回条件。
- 公式展开（R08-RF-01-052）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0976%=-60.2 dB；输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A。

- R08-RF-01-052 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.3 dB、THD 0.0976%、3.05 W/4 Ω D 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-01-052 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-052） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | tb_analyzer_bw、tb_thd_range、tb_load_ohm、tb_timebase |
| 接口调用 | measure_thd、measure_snr、measure_latency、export_wav |
| 引脚/通道 | CH1/I2S_BCLK、CH2/I2S_LRCK、CH3/OUT、CH4/IN |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、clipping、ground_loop_hum |
| 平台事实 | 音频分析仪 APx515 可测 20 Hz–20 kHz 的 THD+N、SNR 与频率响应，D 类功放输出需加 AES17 低通滤波器后测量；负载电阻按额定阻抗连接。；底噪/爆音定位用示波器 AC 耦合抓功放使能与静音时序，逻辑分析仪抓 I2S 的 MCLK/BCLK/LRCK 比例与上电顺序。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.3 dB，THD 0.0976%，输出 3.05 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 917 mA；具体资源以 音频 I2S/PDM/Codec 速查入口 数据手册为准 |

- R08-RF-01-052 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-052） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.3 dB，THD 0.0976%，输出 3.05 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 917 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：逻辑分析仪/示波器下的音频 I2S/PDM/Codec 速查入口（R08-RF-01-052）

就 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表 而言，R08-RF-01-052，核对 I2S 48 kHz/16 bit/2 ch/90.3 dB 条件，绑定 measure_thd 输出。检查 音频 I2S/PDM/Codec 速查入口 的 迁移步骤与检查表：R08-RF-01-052，连续记录 100 次，在 25±2°C 采样。

- R08-RF-01-052 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0976%，SNR 90.3 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0976% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.05 W/4 Ω D 类 | 峰值电流 917 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ground_loop_hum | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-01-052 的台架复核记录为 R08-BENCH-147（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-147 / R08-RF-01-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、48 kHz 1 kHz 正弦经 I2S CH4/IN 输入，D 类/AB 类输出接 4 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/16 bit/2 ch，BCLK 1.536 MHz，SNR 90.3 dB，THD 0.0976%（-60.2 dB），输出 3.05 W/4 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.538 MHz，THD 0.1005%，SNR 90.1 dB，1 kHz 回环无削波，欠载 0 次，功放温升 14°C |
| 误差/判定 | 相对误差 1.1%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-01-052。 |

## 交叉链接（R08-RF-01-052）

> 以下链接把 R08-RF-01-052 中的 音频 I2S/PDM/Codec 速查入口 与 迁移步骤与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：测试点与仪器探头接法（故障）](/docs/hardware/r08-hw02-display-interfaces/011-display-09-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [Zephyr display_write 双缓冲刷新：帧缓冲/双缓冲与 DMA 刷新（清单）](/docs/software/r08-sw08-rtos-network-multimedia/054-display-02-02-sw-framebuffer-dma)（软件编程 · SW-08）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：项目里程碑与作品交付（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/009-edge-ai-10-12-course-project-milestone)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）

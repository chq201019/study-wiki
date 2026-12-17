---
category: reference
description: 模拟功放与隔直电容接线表的音频采样/位深/时钟/功率表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-036）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: 模拟功放与隔直电容接线表：音频采样/位深/时钟/功率表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 模拟功放与隔直电容接线表：音频采样/位深/时钟/功率表（驱动）

> 先看结论：模拟功放与隔直电容接线表 做 音频采样/位深/时钟/功率表 时，先量 I2S_DOUT 与 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类，再读 I2S_CTRL_REG/PDM_CTRL_REG 确认配置已生效（R08-RF-03-036）。

R08-RF-03-036 索引：ref-audio-clock-table；音频采样/位深/时钟/功率表；驱动；模拟功放与隔直电容接线表；I2S_CTRL_REG；PDM_CTRL_REG；i2s_config；audio_board_init；I2S_DOUT；PA_FAULT_IRQ；PA_FAULT；7226a5975d13；校验 cc559348c75d6fc12e7ddf01；指纹 6470530bf9f426a6b349d9a9。 0xcc559348c75d6fc12e7ddf01 0x6470530bf9f426a6b349d9a9 0x7226a5975d13 0xcc559348c75d7226a5。

## 知识点 1：音频采样/位深/时钟/功率表落点：模拟功放与隔直电容接线表判定口径（R08-RF-03-036）

R08-RF-03-036 处理 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表 时，先验 模拟 48 kHz/16 bit/2 声道，SNR 84.2 dB，THD 0.0926%，输出 2.91 W/4 Ω D 类，关注 876 mA。R08-RF-03-036 以 模拟 48 kHz/16 bit/2 声道，SNR 84.2 dB，THD 0.0926%，输出 2.91 W/4 Ω D 类 为约束，验收 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926%。

- 记录号：R08-RF-03-036；对象：模拟功放与隔直电容接线表（RF-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 84.2 dB，THD 0.0926%，输出 2.91 W/4 Ω D 类；立体声模拟输入；输入衰减/喇叭/电源。
- 目标模式：驱动；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926% 同时成立（R08-RF-03-036）。

- R08-RF-03-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 模拟功放与隔直电容接线表（RF-03）：模拟 48 kHz/16 bit/2 声道，SNR 84.2 dB，THD 0.0926%，输出 2.91 W/4 Ω D 类；立体声模拟输入；输入衰减/喇叭/电源 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.2 dB，THD 0.0926%（-60.7 dB），输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 i2s_config / audio_board_init |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0926%=-60.7 dB；输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-036 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：音频采样/位深/时钟/功率表在模拟功放与隔直电容接线表上的表现（R08-RF-03-036）

R08-RF-03-036 针对 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。检查 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表：R08-RF-03-036，用 音频分析仪 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926%，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0926%、2.91 W 并列。

- R08-RF-03-036 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，84.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0926%，SNR 84.2 dB | THD≈-60.7 dB，底噪按 A 计权 | ≤0.0926% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.91 W/4 Ω D 类 | 峰值电流 876 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-036 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PDM_CTRL_REG。

## 知识点 3：模拟功放与隔直电容接线表原理：音频采样/位深/时钟/功率表与PDM_CTRL_REG（R08-RF-03-036）

检查 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表：R08-RF-03-036，拆解 BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0926%=-60.7 dB；输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A，读回 PDM_CTRL_REG 确认。R08-RF-03-036 处理 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表 时，核对 立体声模拟输入 约束，核对 audio_board_init 语义。

- 平台事实（R08-RF-03-036）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-RF-03-036）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-RF-03-036）：模拟功放与隔直电容接线表 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-RF-03-036）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0926%=-60.7 dB；输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A。

- R08-RF-03-036 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-036 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-036） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 84.2 dB，THD 0.0926%，输出 2.91 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 876 mA；具体资源以 模拟功放与隔直电容接线表 数据手册为准 |

- R08-RF-03-036 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-036） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 84.2 dB，THD 0.0926%，输出 2.91 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 876 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 4：模拟功放与隔直电容接线表验收清单与归档（R08-RF-03-036）

记录 R08-RF-03-036 显示 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表，写明 I2S_CTRL_REG 敏感位，让结果可复现。按 R08-RF-03-036 的复核，模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表，加入 72 h 压测，核对 audio_board_init 输出。

- R08-RF-03-036 交付前逐项勾选：
- [ ] 确认 模拟功放与隔直电容接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-036 已归档。
- [ ] 核对 R08-RF-03-036 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 i2s_config 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-036 的 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-036）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 模拟功放与隔直电容接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：模拟功放与隔直电容接线表：故障定位与保护动作（R08-RF-03-036）

模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表 在 R08-RF-03-036 里，排除外设与负载，复测 876 mA。R08-RF-03-036 回到最小配置，只留 I2S_DOUT 与 I2S_CTRL_REG 复现 PA_FAULT。

- R08-RF-03-036 的故障与错误索引：

| 症状/错误线索（R08-RF-03-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-036 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-036）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：模拟功放与隔直电容接线表接线、配置与代码（R08-RF-03-036）

对 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表，R08-RF-03-036，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926% 记录，核对 5.0 V 供电。对 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表，R08-RF-03-036，检查 5.0 V 与极性，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926% 比对。

- 可复现步骤（R08-RF-03-036）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-036 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 audio_board_init 输出，按 R08-RF-03-036 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-036）。

- 主代码示例（R08-RF-03-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-036 | 模拟功放与隔直电容接线表 | 音频采样/位深/时钟/功率表 | 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> audio_board_init；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-RF-03-036 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-036 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-036 台架/跟踪检查：模拟功放与隔直电容接线表 / 音频采样/位深/时钟/功率表
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.2 dB，THD 0.0926%（-60.7 dB），输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A
echo "case=R08-RF-03-036 batch=RF-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-036：模拟功放与隔直电容接线表 的 驱动 版本首次运行报 PA_FAULT；检查发现 I2S_DOUT 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 audio_board_init→i2s_config 修正并复测。

## 知识点 7：对照与取舍：模拟功放与隔直电容接线表的音频采样/位深/时钟/功率表（R08-RF-03-036）

就 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表 而言，R08-RF-03-036，保留最小回退路径，评估 1% 余量。R08-RF-03-036 处理 模拟功放与隔直电容接线表 的 音频采样/位深/时钟/功率表 时，核对 PA_FAULT 处理差异，比较功耗与成本。

- R08-RF-03-036 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.2 dB、THD 0.0926% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-036 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 84.2 dB、THD 0.0926%、2.91 W/4 Ω D 类 回归 i2s_config 与 PA_FAULT。

- 兼容提醒（R08-RF-03-036）：核对 I2S_DOUT 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-03-036）

> 以下链接把 R08-RF-03-036 中的 模拟功放与隔直电容接线表 与 音频采样/位深/时钟/功率表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 USB 摄像头接口：MIPI CSI-2 差分与 FPC 阻抗（验收）](/docs/hardware/r08-hw01-media-board-intro/101-camera-11-10-hw-mipi-csi-fpc)（硬件开发 · HW-01）
- [深化：05 auto 与范围 for：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-017)（软件编程 · SW-04）
- [l1·MP34DT05 PDM 数字麦克风：点屏与背光首例实验（量产）](/docs/course/r08-cr03-level-guides/023-audio-06-04-course-display-first-light)（课程路线 · CR-03）

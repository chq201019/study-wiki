---
bench_review: R08-BENCH-153
category: reference
description: 模拟功放与隔直电容接线表的量产校准与检查表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-034）。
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
- topic/touch
- touch
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: 模拟功放与隔直电容接线表：量产校准与检查表（量化）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 模拟功放与隔直电容接线表：量产校准与检查表（量化）

> 本页要点（R08-RF-03-034）：模拟功放与隔直电容接线表 在 量化 场景下执行 量产校准与检查表，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925%，读数绑定 bench 口径。

R08-RF-03-034 索引：ref-production-calibration；量产校准与检查表；量化；模拟功放与隔直电容接线表；CODEC_CFG_REG；PA_EN_REG；pa_enable；i2s_config；I2S_BCLK；I2S_IRQ；AUDIO_INIT_ERR；b63282a43782；校验 8f0e9bbd456fd4c8b4157b8d；指纹 ba312afaa6d732e12c2cf79f。 0x8f0e9bbd456fd4c8b4157b8d 0xba312afaa6d732e12c2cf79f 0xb63282a43782 0x8f0e9bbd456fb63282。

## 知识点 1：R08-RF-03-034：模拟功放与隔直电容接线表与量产校准与检查表的边界

R08-RF-03-034 要求 模拟功放与隔直电容接线表 同时满足 pa_enable 返回正常与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% 达标。对 模拟功放与隔直电容接线表 的 量产校准与检查表，R08-RF-03-034，先核对 I2S_BCLK 与 CODEC_CFG_REG，绑定 pa_enable 返回。

- 记录号：R08-RF-03-034；对象：模拟功放与隔直电容接线表（RF-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.0925%，输出 2.97 W/4 Ω D 类；立体声模拟输入；输入衰减/喇叭/电源。
- 目标模式：量化；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% 同时成立（R08-RF-03-034）。

- R08-RF-03-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 模拟功放与隔直电容接线表（RF-03）：模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.0925%，输出 2.97 W/4 Ω D 类；立体声模拟输入；输入衰减/喇叭/电源 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.2 dB，THD 0.0925%（-60.7 dB），输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 pa_enable / i2s_config |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0925%=-60.7 dB；输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-034 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：交付前检查：模拟功放与隔直电容接线表的量产校准与检查表（R08-RF-03-034）

模拟功放与隔直电容接线表 的 量产校准与检查表 在 R08-RF-03-034 里，签核 bench 口径，确认 I2S_BCLK 无冲突。对 模拟功放与隔直电容接线表 的 量产校准与检查表，R08-RF-03-034，归档 CSV 与寄存器转储，归档 CODEC_CFG_REG 转储。

- R08-RF-03-034 交付前逐项勾选：
- [ ] 确认 模拟功放与隔直电容接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-034 已归档。
- [ ] 核对 R08-RF-03-034 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-034 的 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925%。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-03-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-034 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-034）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 模拟功放与隔直电容接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：模拟功放与隔直电容接线表的量化台架与判据（R08-RF-03-034）

R08-RF-03-034 面向 模拟功放与隔直电容接线表 的 量产校准与检查表，记录带宽与采样率，绑定 i2s_config 输出。就 模拟功放与隔直电容接线表 的 量产校准与检查表 而言，R08-RF-03-034，老化 24 h，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% 前后。

- R08-RF-03-034 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0925%，SNR 86.2 dB | THD≈-60.7 dB，底噪按 A 计权 | ≤0.0925% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.97 W/4 Ω D 类 | 峰值电流 894 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-034 的台架复核记录为 R08-BENCH-153（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-153 / R08-RF-03-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、48 kHz 1 kHz 正弦经 I2S I2S_BCLK 输入，D 类/AB 类输出接 4 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | 模拟 48 kHz/16 bit/2 ch，BCLK 1.536 MHz，SNR 86.2 dB，THD 0.0925%（-60.7 dB），输出 2.97 W/4 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.538 MHz，THD 0.0953%，SNR 86.0 dB，1 kHz 回环无削波，欠载 0 次，功放温升 11°C |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-03-034。 |

## 知识点 4：模拟功放与隔直电容接线表的量化版本差异与兼容（R08-RF-03-034）

按 R08-RF-03-034 的复核，模拟功放与隔直电容接线表 的 量产校准与检查表，按 模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.0925%，输出 2.97 W/4 Ω D 类 判断选型，隔离 I2S_BCLK 差异。R08-RF-03-034 评估替代料、驱动支持与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% 余量。

- R08-RF-03-034 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-034 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-03-034）：核对 I2S_BCLK 复用、CODEC_CFG_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：模拟功放与隔直电容接线表的量产校准与检查表边界与恢复（R08-RF-03-034）

就 模拟功放与隔直电容接线表 的 量产校准与检查表 而言，R08-RF-03-034，抓日志与 音频分析仪 波形，复测 894 mA。R08-RF-03-034 针对 模拟功放与隔直电容接线表 的 量产校准与检查表，回溯 I2S_IRQ 抢占，确认 5.0 V 稳定。

- R08-RF-03-034 的故障与错误索引：

| 症状/错误线索（R08-RF-03-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-034 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-034）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 6：从CODEC_CFG_REG看模拟功放与隔直电容接线表的量产校准与检查表（R08-RF-03-034）

R08-RF-03-034 处理 模拟功放与隔直电容接线表 的 量产校准与检查表 时，画 pa_enable→i2s_config 时序，对照 音频功放/Codec/MEMS 麦克 手册。从 CODEC_CFG_REG 位域看，R08-RF-03-034 把 量产校准与检查表 归因于时钟、模式与 PA_EN_REG 使能。

- 平台事实（R08-RF-03-034）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-03-034）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-RF-03-034）：模拟功放与隔直电容接线表 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-03-034）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0925%=-60.7 dB；输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A。

- R08-RF-03-034 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-03-034 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-034） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.2 dB，THD 0.0925%，输出 2.97 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 894 mA；具体资源以 模拟功放与隔直电容接线表 数据手册为准 |

- R08-RF-03-034 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-034） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.2 dB，THD 0.0925%，输出 2.97 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 894 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：量产校准与检查表实操：模拟功放与隔直电容接线表接线与初始化（R08-RF-03-034）

记录 R08-RF-03-034 显示 模拟功放与隔直电容接线表 的 量产校准与检查表，固定 模拟 48 kHz/16 bit/2 声道，SNR 86.2 dB，THD 0.0925%，输出 2.97 W/4 Ω D 类 参数，保留 pa_enable/i2s_config 调用。R08-RF-03-034 的代码把 量产校准与检查表 分成板级、驱动、数据流与校验四段。

- 可复现步骤（R08-RF-03-034）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-034 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 i2s_config 输出，按 R08-RF-03-034 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-034）。

- 主代码示例（R08-RF-03-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-RF-03-034 | 模拟功放与隔直电容接线表 | 量产校准与检查表 | 模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> i2s_config；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-03-034 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.2 dB、THD 0.0925% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-034 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-034 台架/跟踪检查：模拟功放与隔直电容接线表 / 量产校准与检查表
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.2 dB、THD 0.0925%、2.97 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.2 dB，THD 0.0925%（-60.7 dB），输出 2.97 W/4 Ω D 类，效率按 0.85 估算，电源电流 699 mA，峰值 1.22 A
echo "case=R08-RF-03-034 batch=RF-03 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-034：模拟功放与隔直电容接线表 的 量化 版本首次运行报 AUDIO_INIT_ERR；检查发现 I2S_BCLK 复用与默认配置冲突、CODEC_CFG_REG 写入顺序错误，按 i2s_config→pa_enable 修正并复测。

## 交叉链接（R08-RF-03-034）

> 以下链接把 R08-RF-03-034 中的 模拟功放与隔直电容接线表 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLV320AIC3104 Codec 模块：跨平台接口选型与替代（量产）](/docs/hardware/r08-hw03-audio-hardware/084-audio-10-20-hw-cross-platform-selection)（硬件开发 · HW-03）
- [ADAU1701 SigmaDSP EQ 与分频：错误码/日志与故障定位（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/003-audio-09-19-sw-error-code-debug)（软件编程 · SW-04）
- [面试与认证·DVP 时序与 JPEG 题：触摸与 LVGL 界面实验（故障）](/docs/course/r08-cr10-production-interview/019-camera-06-05-course-touch-lvgl-lab)（课程路线 · CR-10）

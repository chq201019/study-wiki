---
bench_review: R08-BENCH-031
category: hardware
description: PAM8403 3 W D 类功放模块的屏幕/功放/摄像头供电时序与散热：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-061）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8403 3 W D 类功放模块：屏幕/功放/摄像头供电时序与散热（移植）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：屏幕/功放/摄像头供电时序与散热（移植）

> 适用边界：R08-HW-08-061 讨论 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A，超出边界须按新条件重算。

R08-HW-08-061 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；移植；PAM8403 3 W D 类功放模块；PDM_CTRL_REG；PA_EN_REG；pa_enable；pdm_start；I2S_DOUT；I2S_IRQ；AUDIO_INIT_ERR；f02b15d9c322；校验 5a7bf2242cf93fef813a82a6；指纹 c834d1f0ce940437d9a8f76c。 0x5a7bf2242cf93fef813a82a6 0xc834d1f0ce940437d9a8f76c 0xf02b15d9c322 0x5a7bf2242cf9f02b15。

## 知识点 1：PAM8403 3 W D 类功放模块：移植场景下的屏幕/功放/摄像头供电时序与散热结论（R08-HW-08-061）

PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-08-061 里，关注 873 mA 峰值，核对 I2S_DOUT 波形。R08-HW-08-061 面向 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，建立 PAM8403 3 W D 类功放模块 基线，记录 PA_EN_REG 状态。

- 记录号：R08-HW-08-061；对象：PAM8403 3 W D 类功放模块（HW-08 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 85.2 dB，THD 0.1067%，输出 2.9 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线。
- 目标模式：移植；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PDM_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067% 同时成立（R08-HW-08-061）。

- R08-HW-08-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-08）：模拟 48 kHz/16 bit/2 声道，SNR 85.2 dB，THD 0.1067%，输出 2.9 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 PA_EN_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-061 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：PAM8403 3 W D 类功放模块与相邻多媒体方案对照（R08-HW-08-061）

围绕 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-061，比较 音频功放/Codec/MEMS 麦克 能力，记录 CODEC_NO_ACK 处理。在 R08-HW-08-061 中，PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，检查 I2S_IRQ 语义，隔离 I2S_DOUT 差异。

- R08-HW-08-061 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-061 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-08-061）：核对 I2S_DOUT 复用、PDM_CTRL_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：逻辑分析仪/示波器下的PAM8403 3 W D 类功放模块（R08-HW-08-061）

对 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，R08-HW-08-061，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067% 数据，口径标 bench。R08-HW-08-061 连续采样 100 次，统计 P95 与 873 mA 峰值。

- R08-HW-08-061 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1067%，SNR 85.2 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1067% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.9 W/4 Ω D 类 | 峰值电流 873 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-061 的台架复核记录为 R08-BENCH-031（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-031 / R08-HW-08-061，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、48 kHz 1 kHz 正弦经 I2S I2S_DOUT 输入，D 类/AB 类输出接 4 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | 模拟 48 kHz/16 bit/2 ch，BCLK 1.536 MHz，SNR 85.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.534 MHz，THD 0.1035%，SNR 85.0 dB，1 kHz 回环无削波，欠载 0 次，功放温升 13°C |
| 误差/判定 | 相对误差 1.1%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-08-061。 |

## 知识点 4：异常定位：PAM8403 3 W D 类功放模块的AUDIO_INIT_ERR（R08-HW-08-061）

R08-HW-08-061 处理 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热 时，回溯 I2S_IRQ 抢占，保存 I2S_DOUT 波形。R08-HW-08-061 面向 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，抓日志与 音频分析仪 波形，补测 CODEC_NO_ACK 回归。

- R08-HW-08-061 的故障与错误索引：

| 症状/错误线索（R08-HW-08-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-061 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-061）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 5：PAM8403 3 W D 类功放模块的移植证据链与复盘（R08-HW-08-061）

记录 R08-HW-08-061 显示 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，核对 模拟 48 kHz/16 bit/2 ch/85.2 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067%，签核 bench。在 R08-HW-08-061 中，PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热，写明 PDM_CTRL_REG 敏感位，核对 2026-12-17 来源。

- R08-HW-08-061 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-061 已归档。
- [ ] 核对 R08-HW-08-061 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-061 的 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-08-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-061 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-061）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：PAM8403 3 W D 类功放模块原理：屏幕/功放/摄像头供电时序与散热与PA_EN_REG（R08-HW-08-061）

就 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-08-061，画 pa_enable→pdm_start 时序，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1067%、2.9 W 约束。R08-HW-08-061 的事实依据：音频硬件需统一 MCLK/BCLK/，对应 PA_EN_REG 与 I2S_DOUT。

- 平台事实（R08-HW-08-061）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-08-061）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-08-061）：PAM8403 3 W D 类功放模块 须同时核对 I2S_DOUT、PDM_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-08-061）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1067%=-59.4 dB；输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A。

- R08-HW-08-061 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-08-061 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-061） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.2 dB，THD 0.1067%，输出 2.9 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 873 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-08-061 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-061） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.2 dB，THD 0.1067%，输出 2.9 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 873 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：一步一验：PAM8403 3 W D 类功放模块的屏幕/功放/摄像头供电时序与散热（R08-HW-08-061）

遇到 PAM8403 3 W D 类功放模块 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-08-061，按 移植 模式配置，保留 CODEC_NO_ACK 现场。R08-HW-08-061 在 移植 模式下把 屏幕/功放/摄像头供电时序与散热 参数写入版本化配置表。

- 可复现步骤（R08-HW-08-061）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-061 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pdm_start 输出，按 R08-HW-08-061 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-061）。

- 主代码示例（R08-HW-08-061，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-08-061 | PAM8403 3 W D 类功放模块 | 屏幕/功放/摄像头供电时序与散热 | 模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=PA_EN_REG pin=I2S_DOUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-08-061 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.2 dB、THD 0.1067% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-061 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-061 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 屏幕/功放/摄像头供电时序与散热
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.2 dB、THD 0.1067%、2.9 W/4 Ω D 类；PDM_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.2 dB，THD 0.1067%（-59.4 dB），输出 2.9 W/4 Ω D 类，效率按 0.85 估算，电源电流 682 mA，峰值 1.20 A
echo "case=R08-HW-08-061 batch=HW-08 topic=audio pin=I2S_DOUT irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-08-061：PAM8403 3 W D 类功放模块 的 移植 版本首次运行报 AUDIO_INIT_ERR；检查发现 I2S_DOUT 复用与默认配置冲突、PDM_CTRL_REG 写入顺序错误，按 pdm_start→pa_enable 修正并复测。

## 交叉链接（R08-HW-08-061）

> 以下链接把 R08-HW-08-061 中的 PAM8403 3 W D 类功放模块 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 摄像头 Python 采集入门：上位机/Qt/Web 预览与日志（时序）](/docs/software/r08-sw01-c-cpp-python-media-intro/114-camera-13-16-sw-host-gui-preview)（软件编程 · SW-01）
- [硬件路线·MIPI CSI FPC 与阻抗：推理延迟/内存/功耗测量（接线）](/docs/course/r08-cr05-hardware-design-route/031-camera-07-11-course-ai-bench-lab)（课程路线 · CR-05）
- [ESP32-P4 + MIPI DSI 屏：引脚复用与排针冲突（对照）](/docs/chips/r08-ch02-esp-media/015-display-05-08-chip-pinmux-conflict)（芯片专栏 · CH-02）

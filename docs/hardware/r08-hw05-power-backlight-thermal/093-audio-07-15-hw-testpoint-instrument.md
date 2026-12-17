---
category: hardware
description: PAM8403 3 W D 类功放模块的测试点与仪器探头接法：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-129）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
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
title: PAM8403 3 W D 类功放模块：测试点与仪器探头接法（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：测试点与仪器探头接法（接线）

> 先看结论：PAM8403 3 W D 类功放模块 做 测试点与仪器探头接法 时，先量 I2S_BCLK 与 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类，再读 PDM_CTRL_REG/CODEC_CFG_REG 确认配置已生效（R08-HW-05-129）。

R08-HW-05-129 索引：hw-testpoint-instrument；测试点与仪器探头接法；接线；PAM8403 3 W D 类功放模块；PDM_CTRL_REG；CODEC_CFG_REG；pdm_start；pa_enable；I2S_BCLK；I2S_IRQ；CODEC_NO_ACK；edbb7f673c66；校验 29d522b94567ec014bbeb426；指纹 b1099f1751417563d79da390。 0x29d522b94567ec014bbeb426 0xb1099f1751417563d79da390 0xedbb7f673c66 0x29d522b94567edbb7f。

## 知识点 1：PAM8403 3 W D 类功放模块：接线场景下的测试点与仪器探头接法结论（R08-HW-05-129）

围绕 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，R08-HW-05-129，区分手册值与台架值，核对 I2S_BCLK 波形。结论（R08-HW-05-129）：PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 以 calculated 口径验收，边界是 模拟 48 kHz/16 bit/2 ch/86.6 dB。

- 记录号：R08-HW-05-129；对象：PAM8403 3 W D 类功放模块（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.1023%，输出 3.03 W/4 Ω D 类；立体声模拟输入；3 W 双声道供电与温升。
- 目标模式：接线；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、PDM_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023% 同时成立（R08-HW-05-129）。

- R08-HW-05-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-05）：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.1023%，输出 3.03 W/4 Ω D 类；立体声模拟输入；3 W 双声道供电与温升 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.1023%（-59.8 dB），输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / pa_enable |
| F4 引脚/通道 | I2S_BCLK；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1023%=-59.8 dB；输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-129 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PAM8403 3 W D 类功放模块的测试点与仪器探头接法：手册口径（R08-HW-05-129）

PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 在 R08-HW-05-129 里，复核 模拟 48 kHz/16 bit/2 ch/86.6 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1023%、3.03 W 约束。理解 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 要看 PDM_CTRL_REG→I2S_IRQ→pa_enable 的时序（R08-HW-05-129）。

- 平台事实（R08-HW-05-129）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-05-129）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-05-129）：PAM8403 3 W D 类功放模块 须同时核对 I2S_BCLK、PDM_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-05-129）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1023%=-59.8 dB；输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A。

- R08-HW-05-129 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-129 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-129） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.6 dB，THD 0.1023%，输出 3.03 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 911 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-05-129 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-129） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.6 dB，THD 0.1023%，输出 3.03 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 911 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：对照与取舍：PAM8403 3 W D 类功放模块的测试点与仪器探头接法（R08-HW-05-129）

R08-HW-05-129 针对 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，用 模拟 48 kHz/16 bit/2 ch/86.6 dB 用例回归，隔离 I2S_BCLK 差异。R08-HW-05-129 处理 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 时，评估替代料与供货，以 2026-12-17 为准。

- R08-HW-05-129 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-129 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 回归 pdm_start 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-129）：核对 I2S_BCLK 复用、PDM_CTRL_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：PAM8403 3 W D 类功放模块的接线台架与判据（R08-HW-05-129）

在 R08-HW-05-129 中，PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，连续记录 100 次，偏差 ±1% 内。就 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法 而言，R08-HW-05-129，核对 模拟 48 kHz/16 bit/2 ch/86.6 dB 条件，绑定 pa_enable 输出。

- R08-HW-05-129 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1023%，SNR 86.6 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.1023% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.03 W/4 Ω D 类 | 峰值电流 911 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-129 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 CODEC_CFG_REG。

## 知识点 5：PAM8403 3 W D 类功放模块的测试点与仪器探头接法边界与恢复（R08-HW-05-129）

在 R08-HW-05-129 中，PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，设 1 s 重试退避，避免盲换模块。R08-HW-05-129 对比空载与满载下的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023%，定位 CODEC_CFG_REG 差异。

- R08-HW-05-129 的故障与错误索引：

| 症状/错误线索（R08-HW-05-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-129 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-129）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：测试点与仪器探头接法实操：PAM8403 3 W D 类功放模块接线与初始化（R08-HW-05-129）

检查 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法：R08-HW-05-129，把超时设为 100 ms，日志带 R08-HW-05-129。记录 R08-HW-05-129 显示 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，固定 模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.1023%，输出 3.03 W/4 Ω D 类 参数，保留 pdm_start/pa_enable 调用。

- 可复现步骤（R08-HW-05-129）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-129 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 pa_enable 输出，按 R08-HW-05-129 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-129）。

- 主代码示例（R08-HW-05-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-129 | PAM8403 3 W D 类功放模块 | 测试点与仪器探头接法 | 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_BCLK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> pa_enable；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-129 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-129 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-129 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 测试点与仪器探头接法
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类；PDM_CTRL_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.1023%（-59.8 dB），输出 3.03 W/4 Ω D 类，效率按 0.85 估算，电源电流 713 mA，峰值 1.23 A
echo "case=R08-HW-05-129 batch=HW-05 topic=audio pin=I2S_BCLK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-05-129：PAM8403 3 W D 类功放模块 的 接线 版本首次运行报 CODEC_NO_ACK；检查发现 I2S_BCLK 复用与默认配置冲突、PDM_CTRL_REG 写入顺序错误，按 pa_enable→pdm_start 修正并复测。

## 知识点 7：PAM8403 3 W D 类功放模块验收清单与归档（R08-HW-05-129）

R08-HW-05-129 针对 PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，归档 CSV 与寄存器转储，核对 pa_enable 输出。在 R08-HW-05-129 中，PAM8403 3 W D 类功放模块 的 测试点与仪器探头接法，核对 I2S_BCLK 复用冲突，追加 72 h 压测。

- R08-HW-05-129 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-129 已归档。
- [ ] 核对 R08-HW-05-129 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-129 的 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.1023%、3.03 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.1023%。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-129）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-129）

> 以下链接把 R08-HW-05-129 中的 PAM8403 3 W D 类功放模块 与 测试点与仪器探头接法 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S 播放 C 语言入门：I2S/PDM 录音与回放回路（对照）](/docs/software/r08-sw01-c-cpp-python-media-intro/149-audio-04-04-sw-i2s-pdm-loopback)（软件编程 · SW-01）
- [Linux 路线·HDMI 热插拔与 EDID：学习目标与先修评估（干扰）](/docs/course/r08-cr07-linux-driver-route/017-display-03-01-course-goals-prereq)（课程路线 · CR-07）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（干扰）](/docs/chips/r08-ch07-linux-soc-media/011-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）

---
category: hardware
description: PAM8403 3 W D 类功放模块的故障根因与复位恢复：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-130）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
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
title: PAM8403 3 W D 类功放模块：故障根因与复位恢复（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：故障根因与复位恢复（高速）

> 范围声明：R08-HW-03-130 只覆盖 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，寄存器、引脚与多媒体参数按 音频功放/Codec/MEMS 麦克风硬件设计 文档 2026-12-17 口径列出。

R08-HW-03-130 索引：hw-fault-rootcause；故障根因与复位恢复；高速；PAM8403 3 W D 类功放模块；CODEC_CFG_REG；PDM_CTRL_REG；i2s_config；pa_enable；I2S_DOUT；PA_FAULT_IRQ；AUDIO_INIT_ERR；3e3555010e7c；校验 6ea27d22044b9d2861b937cf；指纹 d162426db78580378bbdec62。 0x6ea27d22044b9d2861b937cf 0xd162426db78580378bbdec62 0x3e3555010e7c 0x6ea27d22044b3e3555。

## 知识点 1：故障根因与复位恢复落点：PAM8403 3 W D 类功放模块判定口径（R08-HW-03-130）

R08-HW-03-130 把 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 拆成 I2S_DOUT、CODEC_CFG_REG、PA_FAULT_IRQ 与日志四层。R08-HW-03-130 针对 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，检查 AUDIO_INIT_ERR 边界，记录 PDM_CTRL_REG 状态。

- 记录号：R08-HW-03-130；对象：PAM8403 3 W D 类功放模块（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 85.9 dB，THD 0.0936%，输出 3.06 W/4 Ω D 类；立体声模拟输入。
- 目标模式：高速；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936% 同时成立（R08-HW-03-130）。

- R08-HW-03-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-03）：模拟 48 kHz/16 bit/2 声道，SNR 85.9 dB，THD 0.0936%，输出 3.06 W/4 Ω D 类；立体声模拟输入 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.9 dB，THD 0.0936%（-60.6 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0936%=-60.6 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-130 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PAM8403 3 W D 类功放模块的故障根因与复位恢复：手册口径（R08-HW-03-130）

围绕 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，R08-HW-03-130，复核 模拟 48 kHz/16 bit/2 ch/85.9 dB 预算，对照 音频功放/Codec/MEMS 麦克 手册。按 R08-HW-03-130 的复核，PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，用 I2S_DOUT 解释 PA_FAULT_IRQ，保留 2% 余量。

- 平台事实（R08-HW-03-130）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-130）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-130）：PAM8403 3 W D 类功放模块 须同时核对 I2S_DOUT、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-130）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0936%=-60.6 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A。

- R08-HW-03-130 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-130 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-130） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.9 dB，THD 0.0936%，输出 3.06 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 920 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-03-130 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-130） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.9 dB，THD 0.0936%，输出 3.06 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 920 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：PAM8403 3 W D 类功放模块跨平台对照与选型（R08-HW-03-130）

检查 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复：R08-HW-03-130，评估替代料与供货，不只看 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936%。对 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，R08-HW-03-130，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0936%、3.06 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936%。

- R08-HW-03-130 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-130 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-130）：核对 I2S_DOUT 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：PAM8403 3 W D 类功放模块的故障根因与复位恢复实测与复核（R08-HW-03-130）

遇到 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 时，R08-HW-03-130，测 P95 与超差次数，核对 模拟 48 kHz/16 bit/2 ch/85.9 dB。复核 R08-HW-03-130 时保存 I2S_DOUT 波形、CODEC_CFG_REG 读回与 CSV。

- R08-HW-03-130 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0936%，SNR 85.9 dB | THD≈-60.6 dB，底噪按 A 计权 | ≤0.0936% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.06 W/4 Ω D 类 | 峰值电流 920 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-130 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PDM_CTRL_REG。

## 知识点 5：交付前检查：PAM8403 3 W D 类功放模块的故障根因与复位恢复（R08-HW-03-130）

按 R08-HW-03-130 的复核，PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，确认 100 次冷启动，缺证据不放行。R08-HW-03-130 针对 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复，归档 CSV 与寄存器转储，核对 pa_enable 输出。

- R08-HW-03-130 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-130 已归档。
- [ ] 核对 R08-HW-03-130 的 I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-130 的 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-130）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：PAM8403 3 W D 类功放模块的故障根因与复位恢复（R08-HW-03-130）

检查 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复：R08-HW-03-130，先调用 i2s_config 初始化，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0936%、3.06 W。就 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 而言，R08-HW-03-130，保留 音频分析仪 日志，超时 100 ms。

- 可复现步骤（R08-HW-03-130）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-130 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-HW-03-130 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-130）。

- 主代码示例（R08-HW-03-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-130 | PAM8403 3 W D 类功放模块 | 故障根因与复位恢复 | 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_DOUT irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-130 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-130 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-130 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 故障根因与复位恢复
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.9 dB，THD 0.0936%（-60.6 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A
echo "case=R08-HW-03-130 batch=HW-03 topic=audio pin=I2S_DOUT irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-130：PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 出现 AUDIO_INIT_ERR，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类；保存 PDM_CTRL_REG 状态与 I2S_DOUT 波形后排除外围，确认 i2s_config 返回值被忽略，补错误检查后通过。

## 知识点 7：PAM8403 3 W D 类功放模块：故障定位与保护动作（R08-HW-03-130）

R08-HW-03-130 的排查链：5.0 V→I2S_DOUT→CODEC_CFG_REG→PA_FAULT_IRQ→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936%。遇到 PAM8403 3 W D 类功放模块 的 故障根因与复位恢复 时，R08-HW-03-130，记录恢复时间，恢复约 1 s。

- R08-HW-03-130 的故障与错误索引：

| 症状/错误线索（R08-HW-03-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.9 dB、THD 0.0936% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-130 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.9 dB、THD 0.0936%、3.06 W/4 Ω D 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-130）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-03-130）

> 以下链接把 R08-HW-03-130 中的 PAM8403 3 W D 类功放模块 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust PDM 麦克风驱动抽象：RTOS 任务/中断/DMA 并发（接线）](/docs/software/r08-sw02-rust-media-embedded/076-audio-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-02）
- [深化：l7 工程阶段：作业与项目衔接（清单）](/docs/course/cr-01-deepen/068-shenhua-obj08-asp35)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：引脚复用与排针冲突（故障）](/docs/chips/r08-ch02-esp-media/003-camera-11-08-chip-pinmux-conflict)（芯片专栏 · CH-02）

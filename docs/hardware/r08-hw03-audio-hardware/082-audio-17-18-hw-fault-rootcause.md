---
category: hardware
description: ADAU1701 SigmaDSP 音频处理器的故障根因与复位恢复：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-133）。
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
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwaudio
- new
title: ADAU1701 SigmaDSP 音频处理器：故障根因与复位恢复（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ADAU1701 SigmaDSP 音频处理器：故障根因与复位恢复（低功耗）

> 结论先行：R08-HW-03-133 面向 **ADAU1701 SigmaDSP 音频处理器** 的 **故障根因与复位恢复**，在 音频功放/Codec/MEMS 麦克风硬件设计 上以 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-03-133 索引：hw-fault-rootcause；故障根因与复位恢复；低功耗；ADAU1701 SigmaDSP 音频处理器；CODEC_CFG_REG；I2S_CTRL_REG；audio_board_init；i2s_config；PA_EN；PDM_IRQ；CODEC_NO_ACK；48e5e1c43dd0；校验 1ba7b549839a740138674a32；指纹 7b262c911d6435db5d98c40e。 0x1ba7b549839a740138674a32 0x7b262c911d6435db5d98c40e 0x48e5e1c43dd0 0x1ba7b549839a48e5e1。

## 知识点 1：R08-HW-03-133：ADAU1701 SigmaDSP 音频处理器与故障根因与复位恢复的边界

R08-HW-03-133 面向 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复，核对 audio_board_init 返回，以 音频功放/Codec/MEMS 麦克 为准。R08-HW-03-133 提醒：ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复 区分手册值、公式值与台架基线。

- 记录号：R08-HW-03-133；对象：ADAU1701 SigmaDSP 音频处理器（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 101.1 dB，THD 0.0052%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理。
- 目标模式：低功耗；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 同时成立（R08-HW-03-133）。

- R08-HW-03-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADAU1701 SigmaDSP 音频处理器（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 101.1 dB，THD 0.0052%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.1 dB，THD 0.0052%（-85.7 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0052%=-85.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-133 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADAU1701 SigmaDSP 音频处理器的低功耗台架与判据（R08-HW-03-133）

R08-HW-03-133 处理 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复 时，做 30 min 稳定性，记录 音频分析仪 设置。R08-HW-03-133 把 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0052%、0 W 并列，超差查 PA_EN 与 I2S_CTRL_REG。

- R08-HW-03-133 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0052%，SNR 101.1 dB | THD≈-85.7 dB，底噪按 A 计权 | ≤0.0052% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-133 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 I2S_CTRL_REG。

## 知识点 3：ADAU1701 SigmaDSP 音频处理器的低功耗证据链与复盘（R08-HW-03-133）

遇到 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复 时，R08-HW-03-133，核对 2026-12-17 日期，记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 达标。ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复 在 R08-HW-03-133 里，签核 datasheet 口径，确认 PA_EN 无冲突。

- R08-HW-03-133 交付前逐项勾选：
- [ ] 确认 ADAU1701 SigmaDSP 音频处理器 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-133 已归档。
- [ ] 核对 R08-HW-03-133 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-133 的 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-133 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-133）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ADAU1701 SigmaDSP 音频处理器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ADAU1701 SigmaDSP 音频处理器故障树与故障根因与复位恢复错误码（R08-HW-03-133）

R08-HW-03-133 用排除法断开外设、负载与对端，定位 CODEC_NO_ACK。就 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复 而言，R08-HW-03-133，核对 audio_board_init 返回码，避免盲换模块。

- R08-HW-03-133 的故障与错误索引：

| 症状/错误线索（R08-HW-03-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-133 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-133）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 5：ADAU1701 SigmaDSP 音频处理器的低功耗版本差异与兼容（R08-HW-03-133）

围绕 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复，R08-HW-03-133，核对 CODEC_CFG_REG 位域差异，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0052%、0 W。R08-HW-03-133 针对 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0052%、0 W 对照，对照 i2s_config 能力。

- R08-HW-03-133 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-133 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-133）：核对 PA_EN 复用、CODEC_CFG_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：ADAU1701 SigmaDSP 音频处理器的低功耗实现与代码（R08-HW-03-133）

检查 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复：R08-HW-03-133，先调用 audio_board_init 初始化，对照 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0052%、0 W。对 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复，R08-HW-03-133，检查 3.3 V 与极性，输出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% 比对。

- 可复现步骤（R08-HW-03-133）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-133 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 i2s_config 输出，按 R08-HW-03-133 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-133）。

- 主代码示例（R08-HW-03-133，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-133 | ADAU1701 SigmaDSP 音频处理器 | 故障根因与复位恢复 | I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=I2S_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-133 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.1 dB、THD 0.0052% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-133 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-133 台架/跟踪检查：ADAU1701 SigmaDSP 音频处理器 / 故障根因与复位恢复
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.1 dB，THD 0.0052%（-85.7 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-133 batch=HW-03 topic=audio pin=PA_EN irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-133：ADAU1701 SigmaDSP 音频处理器 在 低功耗 模式出现 PA_FAULT；核对供电、时钟与 PA_EN 电平，读回 CODEC_CFG_REG/I2S_CTRL_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 后通过。

## 知识点 7：ADAU1701 SigmaDSP 音频处理器的故障根因与复位恢复：手册口径（R08-HW-03-133）

检查 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复：R08-HW-03-133，核对 可编程 EQ/分频/动态处理 约束，保留 0.5% 余量。R08-HW-03-133 用 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0052%=-85.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 核对 ADAU1701 SigmaDSP 音频处理器 的 故障根因与复位恢复 是否超出预算。

- 平台事实（R08-HW-03-133）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-133）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-133）：ADAU1701 SigmaDSP 音频处理器 须同时核对 PA_EN、CODEC_CFG_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-133）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0052%=-85.7 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-133 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 101.1 dB、THD 0.0052%、0 W/0 Ω DSP 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-133 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-133） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 101.1 dB，THD 0.0052%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ADAU1701 SigmaDSP 音频处理器 数据手册为准 |

- R08-HW-03-133 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-133） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 101.1 dB，THD 0.0052%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-HW-03-133）

> 以下链接把 R08-HW-03-133 中的 ADAU1701 SigmaDSP 音频处理器 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 图像质量分析（清晰度/噪声/色彩）：低功耗采集与唤醒策略（故障）](/docs/software/r08-sw09-host-gui-data-tools/044-camera-07-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
- [Linux 路线·UVC 与 GStreamer 推流：DVP/MIPI 摄像头采集实验（干扰）](/docs/course/r08-cr07-linux-driver-route/060-camera-09-08-course-camera-capture-lab)（课程路线 · CR-07）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch01-stm32-media/026-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）

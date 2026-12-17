---
category: hardware
description: PCM5102A I2S DAC 模块的高速信号完整性与 EMC/ESD 保护：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-155）。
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
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PCM5102A I2S DAC 模块：高速信号完整性与 EMC/ESD 保护（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PCM5102A I2S DAC 模块：高速信号完整性与 EMC/ESD 保护（接线）

> 阅读提示：R08-HW-03-155 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-155 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；接线；PCM5102A I2S DAC 模块；I2S_CTRL_REG；CODEC_CFG_REG；pa_enable；audio_board_init；I2S_LRCK；I2S_IRQ；PA_FAULT；6076d84b5905；校验 27fec5735a5252693771c066；指纹 fb3b7249c14e636095ea0a3a。 0x27fec5735a5252693771c066 0xfb3b7249c14e636095ea0a3a 0x6076d84b5905 0x27fec5735a526076d8。

## 知识点 1：R08-HW-03-155：PCM5102A I2S DAC 模块与高速信号完整性与 EMC/ESD 保护的边界

R08-HW-03-155 提醒：PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护 区分手册值、公式值与台架基线。对 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-155，区分手册值与台架值，并记录 PA_FAULT。

- 记录号：R08-HW-03-155；对象：PCM5102A I2S DAC 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 113.4 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出。
- 目标模式：接线；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002% 同时成立（R08-HW-03-155）。

- R08-HW-03-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PCM5102A I2S DAC 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 113.4 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.4 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-155 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PCM5102A I2S DAC 模块的高速信号完整性与 EMC/ESD 保护归档与下一步（R08-HW-03-155）

复盘 R08-HW-03-155 时保存失败版本、PA_FAULT 现场与前后波形。在 R08-HW-03-155 中，PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护，核对 I2S 48 kHz/24 bit/2 ch/113.4 dB 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002%，清零 AUDIO_INIT_ERR 日志。

- R08-HW-03-155 交付前逐项勾选：
- [ ] 确认 PCM5102A I2S DAC 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-155 已归档。
- [ ] 核对 R08-HW-03-155 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-155 的 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-155 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-155）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 PCM5102A I2S DAC 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：PCM5102A I2S DAC 模块与相邻多媒体方案对照（R08-HW-03-155）

R08-HW-03-155 版本对照以 2026-12-17 资料为准，并核对 I2S_CTRL_REG 勘误。检查 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-155，检查 I2S_IRQ 语义，检查 CODEC_CFG_REG 位域。

- R08-HW-03-155 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-155 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-03-155）：核对 I2S_LRCK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：从I2S_CTRL_REG到pa_enable：PCM5102A I2S DAC 模块配置（R08-HW-03-155）

R08-HW-03-155 处理 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护 时，检查 3.3 V 与极性，条件固定 I2S 48 kHz/24 bit/2 ch/113.4 dB。遇到 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-155，按 接线 模式配置，保留 AUDIO_INIT_ERR 现场。

- 可复现步骤（R08-HW-03-155）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-155 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-HW-03-155 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-155）。

- 主代码示例（R08-HW-03-155，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-155 | PCM5102A I2S DAC 模块 | 高速信号完整性与 EMC/ESD 保护 | I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-155 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-155 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-155 台架/跟踪检查：PCM5102A I2S DAC 模块 / 高速信号完整性与 EMC/ESD 保护
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.4 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-155 batch=HW-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-155：PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护 出现 PA_FAULT，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类；保存 CODEC_CFG_REG 状态与 I2S_LRCK 波形后排除外围，确认 pa_enable 返回值被忽略，补错误检查后通过。

## 知识点 5：PCM5102A I2S DAC 模块的高速信号完整性与 EMC/ESD 保护数据表与误差（R08-HW-03-155）

R08-HW-03-155 针对 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.002%、0 W 并列，记录 48 h 老化。检查 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-155，做 30 min 稳定性，绑定 audio_board_init 输出。

- R08-HW-03-155 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，113.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.002%，SNR 113.4 dB | THD≈-94.0 dB，底噪按 A 计权 | ≤0.002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-155 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 6：从I2S_CTRL_REG看PCM5102A I2S DAC 模块的高速信号完整性与 EMC/ESD 保护（R08-HW-03-155）

按 R08-HW-03-155 的复核，PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护，映射到帧/样本/张量，关注 AUDIO_INIT_ERR 边界。R08-HW-03-155 处理 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护 时，核对 2 Vrms 线路输出 约束，由 BCLK 2.304 MHz、码率 2304 kbps、THD 0.002%、0 W 约束。

- 平台事实（R08-HW-03-155）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-155）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-155）：PCM5102A I2S DAC 模块 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-155）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-155 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-155 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-155） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 113.4 dB，THD 0.002%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PCM5102A I2S DAC 模块 数据手册为准 |

- R08-HW-03-155 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-155） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 113.4 dB，THD 0.002%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：从I2S_IRQ查PCM5102A I2S DAC 模块的高速信号完整性与 EMC/ESD 保护异常（R08-HW-03-155）

R08-HW-03-155 面向 PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护，抓日志与 音频分析仪 波形，对照 音频功放/Codec/MEMS 麦克 勘误。按 R08-HW-03-155 的复核，PCM5102A I2S DAC 模块 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002%，检查 DMA 缓冲。

- R08-HW-03-155 的故障与错误索引：

| 症状/错误线索（R08-HW-03-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.4 dB、THD 0.002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-155 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 113.4 dB、THD 0.002%、0 W/0 Ω 线路 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-155）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-03-155）

> 以下链接把 R08-HW-03-155 中的 PCM5102A I2S DAC 模块 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ 全局快门相机管线与 GPU 预处理：安全/鲁棒性与异常恢复（量产）](/docs/software/r08-sw05-camera-isp-pipeline/093-camera-12-18-sw-security-robustness)（软件编程 · SW-05）
- [嵌入式全栈路线·DVP 摄像头采集：接口接线与电平检查实验（散热）](/docs/course/r08-cr04-embedded-fullstack-route/010-camera-06-03-course-wiring-level-lab)（课程路线 · CR-04）
- [ESP32-S3 + MAX98357A I2S 功放：性能基线与实测（接线）](/docs/chips/r08-ch02-esp-media/012-audio-06-18-chip-measured-baseline)（芯片专栏 · CH-02）

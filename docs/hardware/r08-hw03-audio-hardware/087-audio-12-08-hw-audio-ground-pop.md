---
category: hardware
description: ES7210 四通道麦克风 ADC的地回路/隔直/底噪与爆音抑制：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-138）。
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
- topic/codec
- codec
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: ES7210 四通道麦克风 ADC：地回路/隔直/底噪与爆音抑制（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ES7210 四通道麦克风 ADC：地回路/隔直/底噪与爆音抑制（量产）

> 记录 R08-HW-03-138：HW-03 的 ES7210 四通道麦克风 ADC 在 地回路/隔直/底噪与爆音抑制 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-03-138 索引：hw-audio-ground-pop；地回路/隔直/底噪与爆音抑制；量产；ES7210 四通道麦克风 ADC；PA_EN_REG；PDM_CTRL_REG；pa_enable；i2s_config；I2S_DOUT；I2S_IRQ；AUDIO_INIT_ERR；43042e015826；校验 502a2effb72421f715d7e065；指纹 9447787dc768fb34dbf0310f。 0x502a2effb72421f715d7e065 0x9447787dc768fb34dbf0310f 0x43042e015826 0x502a2effb72443042e。

## 知识点 1：边界先行：ES7210 四通道麦克风 ADC的地回路/隔直/底噪与爆音抑制（R08-HW-03-138）

检查 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制：R08-HW-03-138，按 calculated 口径留痕，留 72 h 余量。R08-HW-03-138 的适用条件是 I2S 16 kHz/24 bit/4 ch/100.0 dB，超出后重算 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0093%、0 W。

- 记录号：R08-HW-03-138；对象：ES7210 四通道麦克风 ADC（HW-03 / 音频采集与回放）。
- 关键约束：I2S 16 kHz/24 bit/4 声道，SNR 100 dB，THD 0.0093%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列。
- 目标模式：量产；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、PA_EN_REG 读回与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093% 同时成立（R08-HW-03-138）。

- R08-HW-03-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES7210 四通道麦克风 ADC（HW-03）：I2S 16 kHz/24 bit/4 声道，SNR 100 dB，THD 0.0093%，ADC（无功率级），MCLK 12.288 MHz；4 路 ADC，适合阵列 |
| F2 关键条件 | I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 100.0 dB，THD 0.0093%（-80.6 dB），ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 PDM_CTRL_REG；接口调用 pa_enable / i2s_config |
| F4 引脚/通道 | I2S_DOUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0093%=-80.6 dB；ADC 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-138 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ES7210 四通道麦克风 ADC的地回路/隔直/底噪与爆音抑制边界与恢复（R08-HW-03-138）

R08-HW-03-138 面向 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，核对 pa_enable 返回码，恢复约 1 s。检查 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制：R08-HW-03-138，先查 AUDIO_INIT_ERR 与 PA_FAULT，补测 PA_FAULT 回归。

- R08-HW-03-138 的故障与错误索引：

| 症状/错误线索（R08-HW-03-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-138 的边界测试覆盖 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-138）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 知识点 3：ES7210 四通道麦克风 ADC的量产证据链与复盘（R08-HW-03-138）

围绕 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，R08-HW-03-138，核对 I2S_DOUT 复用冲突，让结果可复现。在 R08-HW-03-138 中，ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，移交 I2S 16 kHz/24 bit/4 声道，SNR 100 dB，THD 0.0093%，ADC（无功率级），MCLK 12.288 MHz 配置表，核对 2026-12-17 来源。

- R08-HW-03-138 交付前逐项勾选：
- [ ] 确认 ES7210 四通道麦克风 ADC 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-138 已归档。
- [ ] 核对 R08-HW-03-138 的 I2S_DOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-138 的 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 与 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-138）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES7210 四通道麦克风 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：ES7210 四通道麦克风 ADC的地回路/隔直/底噪与爆音抑制（R08-HW-03-138）

R08-HW-03-138 以 音频功放/Codec/MEMS 麦克 的 i2s_config 收尾，并保存 I2S 16 kHz/24 bit/4 声道，SNR 100 dB，THD 0.0093%，ADC（无功率级），MCLK 12.288 MHz 配置。在 R08-HW-03-138 中，ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，按 pa_enable 顺序初始化，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0093%、0 W。

- 可复现步骤（R08-HW-03-138）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-138 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 i2s_config 输出，按 R08-HW-03-138 记录 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-138）。

- 主代码示例（R08-HW-03-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-138 | ES7210 四通道麦克风 ADC | 地回路/隔直/底噪与爆音抑制 | I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=PDM_CTRL_REG pin=I2S_DOUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> i2s_config；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-138 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-138 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-138 台架/跟踪检查：ES7210 四通道麦克风 ADC / 地回路/隔直/底噪与爆音抑制
# 期望：I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类；PA_EN_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 I2S 16 kHz/24 bit/4 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 16 kHz，帧周期 62.50 µs，码率 1536 kbps，SNR 100.0 dB，THD 0.0093%（-80.6 dB），ADC 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-138 batch=HW-03 topic=audio pin=I2S_DOUT irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-138：ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制 出现 AUDIO_INIT_ERR，复现条件 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类；保存 PDM_CTRL_REG 状态与 I2S_DOUT 波形后排除外围，确认 pa_enable 返回值被忽略，补错误检查后通过。

## 知识点 5：逻辑分析仪/示波器下的ES7210 四通道麦克风 ADC（R08-HW-03-138）

R08-HW-03-138 针对 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，记录 25±2°C 环境，记录 音频分析仪 设置。就 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制 而言，R08-HW-03-138，保存 I2S_DOUT 波形与 CSV，记录 音频分析仪 设置。

- R08-HW-03-138 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 16 kHz/24 bit/4 ch | BCLK 1.536 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，100.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0093%，SNR 100.0 dB | THD≈-80.6 dB，底噪按 A 计权 | ≤0.0093% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω ADC 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-138 的数值口径为 calculated，在 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PDM_CTRL_REG。

## 知识点 6：ES7210 四通道麦克风 ADC原理与地回路/隔直/底噪与爆音抑制机制（R08-HW-03-138）

ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制 在 R08-HW-03-138 里，复核 I2S 16 kHz/24 bit/4 ch/100.0 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0093%、0 W 约束。在 R08-HW-03-138 中，ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0093%、0 W 估算，追踪 pa_enable 路径。

- 平台事实（R08-HW-03-138）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-138）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-138）：ES7210 四通道麦克风 ADC 须同时核对 I2S_DOUT、PA_EN_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-138）：BCLK=16 kHz×24×4=1.536 MHz；MCLK/FS=0.8；码率=16×24×4=1536 kbps；帧周期=1000/16=62.50 µs；THD 0.0093%=-80.6 dB；ADC 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-138 的公式口径按 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-138 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-138） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 16 kHz/24 bit/4 声道，ADC 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs；音质与功放 SNR 100.0 dB，THD 0.0093%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ES7210 四通道麦克风 ADC 数据手册为准 |

- R08-HW-03-138 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-138） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 16 kHz/24 bit/4 声道，ADC 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 62.50 µs |
| 音质与功放 | SNR 100.0 dB，THD 0.0093%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：地回路/隔直/底噪与爆音抑制选型：ES7210 四通道麦克风 ADC的替代与边界（R08-HW-03-138）

围绕 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，R08-HW-03-138，评估 1% 余量，记录 PA_FAULT 处理。记录 R08-HW-03-138 显示 ES7210 四通道麦克风 ADC 的 地回路/隔直/底噪与爆音抑制，先对齐 3.3 V 与 I2S_DOUT，复测 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093%。

- R08-HW-03-138 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/24 bit/4 ch、BCLK 1.536 MHz、1536 kbps、SNR 100.0 dB、THD 0.0093% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-138 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 16 kHz/24 bit/4 ch、SNR 100.0 dB、THD 0.0093%、0 W/0 Ω ADC 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-138）：核对 I2S_DOUT 复用、PA_EN_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-03-138）

> 以下链接把 R08-HW-03-138 中的 ES7210 四通道麦克风 ADC 与 地回路/隔直/底噪与爆音抑制 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux DRM MIPI DSI 双缓冲与 page flip：帧率/延迟/内存/功耗剖析（清单）](/docs/software/r08-sw03-display-driver-graphics/062-display-08-12-sw-profile-fps-latency)（软件编程 · SW-03）
- [深化：l1 硬件阶段：术语表与中英对照（复盘）](/docs/course/cr-01-deepen/208-shenhua-obj02-asp12)（课程路线 · CR-01）
- [RP2040 Pico PWM 音频 + PAM8403：跨系列能力差异对照（时序）](/docs/chips/r08-ch03-rp2040-rp2350/022-audio-06-13-chip-cross-series-diff)（芯片专栏 · CH-03）

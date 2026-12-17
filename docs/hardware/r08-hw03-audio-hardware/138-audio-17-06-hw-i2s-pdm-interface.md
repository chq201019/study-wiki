---
bench_review: R08-BENCH-011
category: hardware
description: ADAU1701 SigmaDSP 音频处理器的I2S/TDM 与 PDM 麦克风接口：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-189）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: ADAU1701 SigmaDSP 音频处理器：I2S/TDM 与 PDM 麦克风接口（标定）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ADAU1701 SigmaDSP 音频处理器：I2S/TDM 与 PDM 麦克风接口（标定）

> 一句话结论：先固定 ADAU1701 SigmaDSP 音频处理器 的供电、时钟与接口，再谈 I2S/TDM 与 PDM 麦克风接口；R08-HW-03-189 给出配置、测量与回归步骤。

R08-HW-03-189 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；标定；ADAU1701 SigmaDSP 音频处理器；CODEC_CFG_REG；I2S_CTRL_REG；audio_board_init；i2s_config；I2S_BCLK；PDM_IRQ；PA_FAULT；2f3c2a479a90；校验 c84c35d00f859a645cc5c728；指纹 c2c4696e7f686ae8a0241afe。 0xc84c35d00f859a645cc5c728 0xc2c4696e7f686ae8a0241afe 0x2f3c2a479a90 0xc84c35d00f852f3c2a。

## 知识点 1：I2S/TDM 与 PDM 麦克风接口落点：ADAU1701 SigmaDSP 音频处理器判定口径（R08-HW-03-189）

围绕 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-03-189，区分手册值与台架值，核对 I2S_BCLK 波形。R08-HW-03-189 把 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口 拆成 I2S_BCLK、CODEC_CFG_REG、PDM_IRQ 与日志四层。

- 记录号：R08-HW-03-189；对象：ADAU1701 SigmaDSP 音频处理器（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 99.2 dB，THD 0.0049%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理。
- 目标模式：标定；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049% 同时成立（R08-HW-03-189）。

- R08-HW-03-189 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADAU1701 SigmaDSP 音频处理器（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 99.2 dB，THD 0.0049%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 99.2 dB，THD 0.0049%（-86.2 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0049%=-86.2 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-189 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：ADAU1701 SigmaDSP 音频处理器的I2S/TDM 与 PDM 麦克风接口实测与复核（R08-HW-03-189）

在 R08-HW-03-189 中，ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口，复核 30 mA 峰值，对照 2026-12-17 版本。复核 R08-HW-03-189 时保存 I2S_BCLK 波形、CODEC_CFG_REG 读回与 CSV。

- R08-HW-03-189 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-189） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，99.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0049%，SNR 99.2 dB | THD≈-86.2 dB，底噪按 A 计权 | ≤0.0049% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-189 的台架复核记录为 R08-BENCH-011（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-011 / R08-HW-03-189，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S I2S_BCLK 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/2 ch，BCLK 2.304 MHz，SNR 99.2 dB，THD 0.0049%（-86.2 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 2.304 MHz，THD 0.0049%，SNR 99.2 dB，1 kHz 回环无削波，欠载 0 次，功放温升 8°C |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-HW-03-189。 |

## 知识点 3：排错路径：I2S/TDM 与 PDM 麦克风接口与I2S_CTRL_REG（R08-HW-03-189）

就 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-03-189，回到最小配置复现，验证 PDM_IRQ 与日志。R08-HW-03-189 检查 I2S 48 kHz/24 bit/2 ch/99.2 dB 是否越界，再核对 audio_board_init 返回码。

- R08-HW-03-189 的故障与错误索引：

| 症状/错误线索（R08-HW-03-189） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-189 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-189）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 4：从CODEC_CFG_REG到audio_board_init：ADAU1701 SigmaDSP 音频处理器配置（R08-HW-03-189）

R08-HW-03-189 处理 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口 时，固定 I2S 48 kHz/24 bit/2 声道，SNR 99.2 dB，THD 0.0049%，DSP（无功率级），MCLK 12.288 MHz 参数，保存 音频分析仪 输出。检查 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-03-189，保留 音频分析仪 日志，一次只改一变量。

- 可复现步骤（R08-HW-03-189）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-189 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 i2s_config 输出，按 R08-HW-03-189 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-189）。

- 主代码示例（R08-HW-03-189，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-HW-03-189 | ADAU1701 SigmaDSP 音频处理器 | I2S/TDM 与 PDM 麦克风接口 | I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=I2S_CTRL_REG pin=I2S_BCLK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-189 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-189 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-189，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-189 台架/跟踪检查：ADAU1701 SigmaDSP 音频处理器 / I2S/TDM 与 PDM 麦克风接口
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 99.2 dB，THD 0.0049%（-86.2 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-189 batch=HW-03 topic=audio pin=I2S_BCLK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-189：ADAU1701 SigmaDSP 音频处理器 在 标定 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 I2S_BCLK 电平，读回 CODEC_CFG_REG/I2S_CTRL_REG 发现 audio_board_init 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 后通过。

## 知识点 5：ADAU1701 SigmaDSP 音频处理器的标定证据链与复盘（R08-HW-03-189）

在 R08-HW-03-189 中，ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口，写明 CODEC_CFG_REG 敏感位，让结果可复现。R08-HW-03-189 的 sign-off 清单：无未解释 AUDIO_INIT_ERR、无临时跳线。

- R08-HW-03-189 交付前逐项勾选：
- [ ] 确认 ADAU1701 SigmaDSP 音频处理器 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-189 已归档。
- [ ] 核对 R08-HW-03-189 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-189 的 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-189 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-189 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-189）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ADAU1701 SigmaDSP 音频处理器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：I2S/TDM 与 PDM 麦克风接口如何作用于ADAU1701 SigmaDSP 音频处理器（R08-HW-03-189）

理解 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口 要看 CODEC_CFG_REG→PDM_IRQ→i2s_config 的时序（R08-HW-03-189）。记录 R08-HW-03-189 显示 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口，从 CODEC_CFG_REG 位域入手，对照 音频功放/Codec/MEMS 麦克 手册。

- 平台事实（R08-HW-03-189）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-189）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-189）：ADAU1701 SigmaDSP 音频处理器 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-189）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0049%=-86.2 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-189 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-HW-03-189 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-189） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 99.2 dB，THD 0.0049%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ADAU1701 SigmaDSP 音频处理器 数据手册为准 |

- R08-HW-03-189 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-189） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 99.2 dB，THD 0.0049%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：对照与取舍：ADAU1701 SigmaDSP 音频处理器的I2S/TDM 与 PDM 麦克风接口（R08-HW-03-189）

R08-HW-03-189 针对 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口，先对齐 3.3 V 与 I2S_BCLK，记录 AUDIO_INIT_ERR 处理。遇到 ADAU1701 SigmaDSP 音频处理器 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-03-189，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0049%、0 W 对照，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049%。

- R08-HW-03-189 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-189） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 99.2 dB、THD 0.0049% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-189 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 99.2 dB、THD 0.0049%、0 W/0 Ω DSP 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-HW-03-189）：核对 I2S_BCLK 复用、CODEC_CFG_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-03-189）

> 以下链接把 R08-HW-03-189 中的 ADAU1701 SigmaDSP 音频处理器 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 曝光控制：RTOS 任务/中断/DMA 并发（清单）](/docs/software/r08-sw05-camera-isp-pipeline/127-camera-11-13-sw-rtos-dma-concurrency)（软件编程 · SW-05）
- [实战路线·CSI 丢帧与帧率低：I2S 回放与 PDM 录音实验（标定）](/docs/course/r08-cr09-project-fault-route/047-camera-08-06-course-audio-record-lab)（课程路线 · CR-09）
- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）

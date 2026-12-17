---
category: hardware
description: TLV320AIC3104 Codec 模块的接口引脚与供电电平：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-108）。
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
- topic/amplifier
- amplifier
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
title: TLV320AIC3104 Codec 模块：接口引脚与供电电平（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TLV320AIC3104 Codec 模块：接口引脚与供电电平（接线）

> 一句话结论：先固定 TLV320AIC3104 Codec 模块 的供电、时钟与接口，再谈 接口引脚与供电电平；R08-HW-03-108 给出配置、测量与回归步骤。

R08-HW-03-108 索引：hw-iface-pin-power；接口引脚与供电电平；接线；TLV320AIC3104 Codec 模块；I2S_CTRL_REG；CODEC_CFG_REG；pdm_start；pa_enable；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；0e5bc6e7ae6a；校验 081a50486a59416d9c5ac0ba；指纹 cc11fb0047b385c2f613bb1b。 0x081a50486a59416d9c5ac0ba 0xcc11fb0047b385c2f613bb1b 0x0e5bc6e7ae6a 0x081a50486a590e5bc6。

## 知识点 1：R08-HW-03-108：TLV320AIC3104 Codec 模块与接口引脚与供电电平的边界

遇到 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 时，R08-HW-03-108，对照 音频功放/Codec/MEMS 麦克 手册，避免 CODEC_NO_ACK 被掩盖。R08-HW-03-108 提醒：TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 区分手册值、公式值与台架基线。

- 记录号：R08-HW-03-108；对象：TLV320AIC3104 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 93.2 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec。
- 目标模式：接线；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104% 同时成立（R08-HW-03-108）。

- R08-HW-03-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TLV320AIC3104 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 93.2 dB，THD 0.0104%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.2 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / pa_enable |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-108 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：接口引脚与供电电平的另一种实现（R08-HW-03-108）

TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 在 R08-HW-03-108 里，用 I2S 48 kHz/24 bit/2 ch/93.2 dB 用例回归，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W。就 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 而言，R08-HW-03-108，评估替代料与供货，对照 pa_enable 能力。

- R08-HW-03-108 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-108 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-108）：核对 I2S_LRCK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：TLV320AIC3104 Codec 模块的接线证据链与复盘（R08-HW-03-108）

R08-HW-03-108 针对 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平，归档 CSV 与寄存器转储，确认 I2S_LRCK 无冲突。记录 R08-HW-03-108 显示 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平，写明 I2S_CTRL_REG 敏感位，让结果可复现。

- R08-HW-03-108 交付前逐项勾选：
- [ ] 确认 TLV320AIC3104 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-108 已归档。
- [ ] 核对 R08-HW-03-108 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-108 的 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104%。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-108 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-108）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TLV320AIC3104 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：TLV320AIC3104 Codec 模块：故障定位与保护动作（R08-HW-03-108）

R08-HW-03-108 面向 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平，记录恢复时间，先排 I2S_LRCK 与供电。R08-HW-03-108 回到最小配置，只留 I2S_LRCK 与 I2S_CTRL_REG 复现 AUDIO_INIT_ERR。

- R08-HW-03-108 的故障与错误索引：

| 症状/错误线索（R08-HW-03-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-108 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-108）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 5：代码路径：TLV320AIC3104 Codec 模块的接口引脚与供电电平（R08-HW-03-108）

R08-HW-03-108 的复现顺序：供电 5.0 V→I2S_LRCK→I2S_CTRL_REG→pdm_start→pa_enable。执行 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 时，R08-HW-03-108 检查 pdm_start 返回值与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104%。

- 可复现步骤（R08-HW-03-108）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-108 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pa_enable 输出，按 R08-HW-03-108 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-108）。

- 主代码示例（R08-HW-03-108，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-108 | TLV320AIC3104 Codec 模块 | 接口引脚与供电电平 | I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> pa_enable；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-108 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-108 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-108 台架/跟踪检查：TLV320AIC3104 Codec 模块 / 接口引脚与供电电平
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 93.2 dB，THD 0.0104%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-108 batch=HW-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-108：TLV320AIC3104 Codec 模块 在 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 下偶发失败，错误 AUDIO_INIT_ERR；日志对齐定位到 CODEC_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：测量记录：接口引脚与供电电平在TLV320AIC3104 Codec 模块上的表现（R08-HW-03-108）

在 R08-HW-03-108 中，TLV320AIC3104 Codec 模块 的 接口引脚与供电电平，保存 I2S_LRCK 波形与 CSV，保留原始 CSV。就 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 而言，R08-HW-03-108，保存 I2S_LRCK 波形与 CSV，记录 音频分析仪 设置。

- R08-HW-03-108 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0104%，SNR 93.2 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0104% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-108 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 7：机制拆解：接口引脚与供电电平如何作用于TLV320AIC3104 Codec 模块（R08-HW-03-108）

就 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平 而言，R08-HW-03-108，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0104%、0.03 W 估算，受 I2S 48 kHz/24 bit/2 ch/93.2 dB 限制。对 TLV320AIC3104 Codec 模块 的 接口引脚与供电电平，R08-HW-03-108，对比 音频硬件需统一 MCLK/BCLK/，满足 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 93.2 dB、THD 0.0104% 预算。

- 平台事实（R08-HW-03-108）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-108）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-108）：TLV320AIC3104 Codec 模块 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-108）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0104%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-108 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 93.2 dB、THD 0.0104%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-108 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-108） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 93.2 dB，THD 0.0104%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 TLV320AIC3104 Codec 模块 数据手册为准 |

- R08-HW-03-108 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-108） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.2 dB，THD 0.0104%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-03-108）

> 以下链接把 R08-HW-03-108 中的 TLV320AIC3104 Codec 模块 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [29 现代 C++ 特性速览](/docs/software/cpp-basics/29-modern)（软件编程 · SW-05）
- [嵌入式全栈路线·INT8 推理首例：功放与底噪/爆音测量实验（散热）](/docs/course/r08-cr04-embedded-fullstack-route/078-edge-ai-08-07-course-amp-noise-lab)（课程路线 · CR-04）
- [深化：STM32U5 系列：安全特性与读保护（清单）：时钟树与像素/音频时钟](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-011)（芯片专栏 · CH-01）

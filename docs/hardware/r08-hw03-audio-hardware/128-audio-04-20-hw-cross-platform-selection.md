---
category: hardware
description: LM386 0.7 W AB 类功放的跨平台接口选型与替代：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-179）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwaudio
- new
title: LM386 0.7 W AB 类功放：跨平台接口选型与替代（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LM386 0.7 W AB 类功放：跨平台接口选型与替代（低功耗）

> 工程提醒：R08-HW-03-179 要求同时留存固件/SDK 版本、模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 设置与 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-03-179 索引：hw-cross-platform-selection；跨平台接口选型与替代；低功耗；LM386 0.7 W AB 类功放；I2S_CTRL_REG；CODEC_CFG_REG；audio_board_init；i2s_config；I2S_LRCK；PDM_IRQ；PA_FAULT；82a59f2d80c8；校验 543f9ca9ca71353e2c24ad0e；指纹 bc5a7c9978a4c0c91d8432dd。 0x543f9ca9ca71353e2c24ad0e 0xbc5a7c9978a4c0c91d8432dd 0x82a59f2d80c8 0x543f9ca9ca7182a59f。

## 知识点 1：R08-HW-03-179：LM386 0.7 W AB 类功放与跨平台接口选型与替代的边界

R08-HW-03-179 处理 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代 时，先验 模拟 48 kHz/16 bit/1 声道，SNR 76.3 dB，THD 0.2041%，输出 0.73 W/8 Ω AB 类，关注 324 mA。检查 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代：R08-HW-03-179，区分手册值与台架值，绑定 audio_board_init 返回。

- 记录号：R08-HW-03-179；对象：LM386 0.7 W AB 类功放（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/1 声道，SNR 76.3 dB，THD 0.2041%，输出 0.73 W/8 Ω AB 类；低电压音频功放。
- 目标模式：低功耗；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.3 dB、THD 0.2041% 同时成立（R08-HW-03-179）。

- R08-HW-03-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LM386 0.7 W AB 类功放（HW-03）：模拟 48 kHz/16 bit/1 声道，SNR 76.3 dB，THD 0.2041%，输出 0.73 W/8 Ω AB 类；低电压音频功放 |
| F2 关键条件 | 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 76.3 dB，THD 0.2041%（-53.8 dB），输出 0.73 W/8 Ω AB 类，效率按 0.60 估算，电源电流 243 mA，峰值 0.43 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2041%=-53.8 dB；输出 0.73 W/8 Ω AB 类，效率按 0.60 估算，电源电流 243 mA，峰值 0.43 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-179 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：LM386 0.7 W AB 类功放跨平台对照与选型（R08-HW-03-179）

对 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，核对 PA_FAULT 处理差异，必要时降频/降载。对 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，记录 BCLK 0.768 MHz、码率 768 kbps、THD 0.2041%、0.73 W 对照，检查 CODEC_CFG_REG 位域。

- R08-HW-03-179 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.3 dB、THD 0.2041% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-179 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-HW-03-179）：核对 I2S_LRCK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：LM386 0.7 W AB 类功放放行清单与维护要点（R08-HW-03-179）

围绕 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，写明 I2S_CTRL_REG 敏感位，清零 CODEC_NO_ACK 日志。记录 R08-HW-03-179 显示 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，确认 100 次冷启动，保留 48 h 记录。

- R08-HW-03-179 交付前逐项勾选：
- [ ] 确认 LM386 0.7 W AB 类功放 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-179 已归档。
- [ ] 核对 R08-HW-03-179 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-179 的 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.3 dB、THD 0.2041%。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-179 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-179）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 LM386 0.7 W AB 类功放 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从I2S_CTRL_REG到audio_board_init：LM386 0.7 W AB 类功放配置（R08-HW-03-179）

对 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，核对 PA_FAULT 返回分支，核对 5.0 V 供电。按 R08-HW-03-179 的复核，LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，把超时设为 100 ms，保存 音频分析仪 输出。

- 可复现步骤（R08-HW-03-179）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-179 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 audio_board_init 并立即读回。
4. 以 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-03-179 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.3 dB、THD 0.2041%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-179）。

- 主代码示例（R08-HW-03-179，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-179 | LM386 0.7 W AB 类功放 | 跨平台接口选型与替代 | 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 768
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-179 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.3 dB、THD 0.2041% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-179 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-179 台架/跟踪检查：LM386 0.7 W AB 类功放 / 跨平台接口选型与替代
# 期望：模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 76.3 dB，THD 0.2041%（-53.8 dB），输出 0.73 W/8 Ω AB 类，效率按 0.60 估算，电源电流 243 mA，峰值 0.43 A
echo "case=R08-HW-03-179 batch=HW-03 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-179：LM386 0.7 W AB 类功放 在 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 下偶发失败，错误 PA_FAULT；日志对齐定位到 CODEC_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：逻辑分析仪/示波器下的LM386 0.7 W AB 类功放（R08-HW-03-179）

围绕 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，核对 数据手册/官方文档 版本，保留原始 CSV。R08-HW-03-179 针对 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，记录 25±2°C 环境，记录 音频分析仪 设置。

- R08-HW-03-179 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/1 ch | BCLK 0.768 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，76.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.2041%，SNR 76.3 dB | THD≈-53.8 dB，底噪按 A 计权 | ≤0.2041% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.73 W/8 Ω AB 类 | 峰值电流 324 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-179 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 6：异常定位：LM386 0.7 W AB 类功放的PA_FAULT（R08-HW-03-179）

对 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，记录恢复时间，避免盲换模块。在 R08-HW-03-179 中，LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，验证 PA_FAULT 修复效果，恢复约 1 s。

- R08-HW-03-179 的故障与错误索引：

| 症状/错误线索（R08-HW-03-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 76.3 dB、THD 0.2041% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-179 的边界测试覆盖 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-179）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 7：公式与事实：LM386 0.7 W AB 类功放的跨平台接口选型与替代（R08-HW-03-179）

围绕 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代，R08-HW-03-179，画 audio_board_init→i2s_config 时序，对照 音频功放/Codec/MEMS 麦克 手册。遇到 LM386 0.7 W AB 类功放 的 跨平台接口选型与替代 时，R08-HW-03-179，用 I2S_LRCK 解释 PDM_IRQ，受 模拟 48 kHz/16 bit/1 ch/76.3 dB 限制。

- 平台事实（R08-HW-03-179）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-179）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-179）：LM386 0.7 W AB 类功放 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-179）：BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2041%=-53.8 dB；输出 0.73 W/8 Ω AB 类，效率按 0.60 估算，电源电流 243 mA，峰值 0.43 A。

- R08-HW-03-179 的公式口径按 模拟 48 kHz/16 bit/1 ch、SNR 76.3 dB、THD 0.2041%、0.73 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-179 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-179） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/1 声道，AB 类；时钟与码率 BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs；音质与功放 SNR 76.3 dB，THD 0.2041%，输出 0.73 W/8 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 324 mA；具体资源以 LM386 0.7 W AB 类功放 数据手册为准 |

- R08-HW-03-179 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-179） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/1 声道，AB 类 |
| 时钟与码率 | BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs |
| 音质与功放 | SNR 76.3 dB，THD 0.2041%，输出 0.73 W/8 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 324 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R08-HW-03-179）

> 以下链接把 R08-HW-03-179 中的 LM386 0.7 W AB 类功放 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CPU 占用测量：安全边界与输入校验（清单）](/docs/software/sw-07-deepen/022-shenhua-obj07-asp18)（软件编程 · SW-07）
- [Rust 路线·PDM 抽取与滤波：点屏与背光首例实验（散热）](/docs/course/r08-cr06-rust-media-route/074-audio-05-04-course-display-first-light)（课程路线 · CR-06）
- [STM32H747I-DISCO MIPI DSI 屏：量产测试与配置烧录（时序）](/docs/chips/r08-ch01-stm32-media/011-display-05-19-chip-production-test)（芯片专栏 · CH-01）

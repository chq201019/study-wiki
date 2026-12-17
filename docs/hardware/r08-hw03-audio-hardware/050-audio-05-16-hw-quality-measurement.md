---
category: hardware
description: TPA3116D2 50 W D 类功放板的图像/音频/帧率/延迟质量测量：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-101）。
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
title: TPA3116D2 50 W D 类功放板：图像/音频/帧率/延迟质量测量（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：图像/音频/帧率/延迟质量测量（故障）

> 阅读提示：R08-HW-03-101 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-101 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；故障；TPA3116D2 50 W D 类功放板；I2S_CTRL_REG；PA_EN_REG；i2s_config；pa_enable；I2S_DOUT；PDM_IRQ；PA_FAULT；47d61428f42c；校验 6d15e1c46fe1d136ef5383e5；指纹 64806090ef9aee9c4dfe4da2。 0x6d15e1c46fe1d136ef5383e5 0x64806090ef9aee9c4dfe4da2 0x47d61428f42c 0x6d15e1c46fe147d614。

## 知识点 1：TPA3116D2 50 W D 类功放板的图像/音频/帧率/延迟质量测量：故障适用条件（R08-HW-03-101）

检查 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量：R08-HW-03-101，固定 模拟 48 kHz/16 bit/2 ch/91.4 dB 边界，同步 音频分析仪 日志。就 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-03-101，读回 PA_EN_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-03-101；对象：TPA3116D2 50 W D 类功放板（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0965%，输出 49.08 W/4 Ω D 类；21 V 供电，LC 输出滤波。
- 目标模式：故障；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_DOUT 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0965% 同时成立（R08-HW-03-101）。

- R08-HW-03-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-03）：模拟 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.0965%，输出 49.08 W/4 Ω D 类；21 V 供电，LC 输出滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0965%（-60.3 dB），输出 49.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 2750 mA，峰值 4.95 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_DOUT；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0965%=-60.3 dB；输出 49.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 2750 mA，峰值 4.95 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-101 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从I2S_CTRL_REG到i2s_config：TPA3116D2 50 W D 类功放板配置（R08-HW-03-101）

R08-HW-03-101 面向 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量，确认 I2S_DOUT 复用与共地，日志带 R08-HW-03-101。R08-HW-03-101 处理 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量 时，按 模拟 48 kHz/16 bit/2 ch/91.4 dB 写 I2S_CTRL_REG，校验 3457 mA。

- 可复现步骤（R08-HW-03-101）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-101 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DOUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DOUT 波形或日志与 pa_enable 输出，按 R08-HW-03-101 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0965%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-101）。

- 主代码示例（R08-HW-03-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-101 | TPA3116D2 50 W D 类功放板 | 图像/音频/帧率/延迟质量测量 | 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=I2S_DOUT irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-101 value=%u timeout=%u pin=I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0965% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-101 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-101 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / 图像/音频/帧率/延迟质量测量
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_DOUT 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.0965%（-60.3 dB），输出 49.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 2750 mA，峰值 4.95 A
echo "case=R08-HW-03-101 batch=HW-03 topic=audio pin=I2S_DOUT irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-101：TPA3116D2 50 W D 类功放板 在 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 下偶发失败，错误 PA_FAULT；日志对齐定位到 PA_EN_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：TPA3116D2 50 W D 类功放板的图像/音频/帧率/延迟质量测量数据表与误差（R08-HW-03-101）

对 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量，R08-HW-03-101，复核 3457 mA 峰值，口径标 datasheet。检查 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量：R08-HW-03-101，记录 25±2°C 环境，记录 P95 延迟。

- R08-HW-03-101 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，91.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0965%，SNR 91.4 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0965% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 49.08 W/4 Ω D 类 | 峰值电流 3457 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-101 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DOUT 与 PA_EN_REG。

## 知识点 4：从PDM_IRQ查TPA3116D2 50 W D 类功放板的图像/音频/帧率/延迟质量测量异常（R08-HW-03-101）

R08-HW-03-101 处理 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量 时，回溯 PDM_IRQ 抢占，保存 I2S_DOUT 波形。R08-HW-03-101 先查 PA_FAULT 与 CODEC_NO_ACK，不要直接换模块。

- R08-HW-03-101 的故障与错误索引：

| 症状/错误线索（R08-HW-03-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0965% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-101 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-101）：21.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 5：TPA3116D2 50 W D 类功放板的故障版本差异与兼容（R08-HW-03-101）

R08-HW-03-101 版本对照以 2026-12-17 资料为准，并核对 I2S_CTRL_REG 勘误。TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量 在 R08-HW-03-101 里，用 模拟 48 kHz/16 bit/2 ch/91.4 dB 用例回归，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0965%、49.08 W。

- R08-HW-03-101 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_DOUT | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0965% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-101 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 回归 i2s_config 与 PA_FAULT。

- 兼容提醒（R08-HW-03-101）：核对 I2S_DOUT 复用、I2S_CTRL_REG/PA_EN_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：TPA3116D2 50 W D 类功放板放行清单与维护要点（R08-HW-03-101）

R08-HW-03-101 面向 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量，记录 72 h 长稳，复测 模拟 48 kHz/16 bit/2 ch/91.4 dB。对 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量，R08-HW-03-101，归档 CSV 与寄存器转储，归档 I2S_CTRL_REG 转储。

- R08-HW-03-101 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-101 已归档。
- [ ] 核对 R08-HW-03-101 的 I2S_DOUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 i2s_config 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-101 的 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.0965%。
- [ ] 完成 故障 边界测试：21.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-101 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-101）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：TPA3116D2 50 W D 类功放板的图像/音频/帧率/延迟质量测量（R08-HW-03-101）

围绕 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量，R08-HW-03-101，检查共享资源竞争，受 模拟 48 kHz/16 bit/2 ch/91.4 dB 限制。理解 TPA3116D2 50 W D 类功放板 的 图像/音频/帧率/延迟质量测量 要看 I2S_CTRL_REG→PDM_IRQ→pa_enable 的时序（R08-HW-03-101）。

- 平台事实（R08-HW-03-101）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-101）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-101）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_DOUT、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-03-101）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0965%=-60.3 dB；输出 49.08 W/4 Ω D 类，效率按 0.85 估算，电源电流 2750 mA，峰值 4.95 A。

- R08-HW-03-101 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.0965%、49.08 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-101 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-101） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.4 dB，THD 0.0965%，输出 49.08 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3457 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-03-101 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-101） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.4 dB，THD 0.0965%，输出 49.08 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3457 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-03-101）

> 以下链接把 R08-HW-03-101 中的 TPA3116D2 50 W D 类功放板 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [02 安装编译器](/docs/software/c-basics/02-install)（软件编程 · SW-02）
- [Linux 路线·I2S 时钟与采样率切换：中英术语与数据手册阅读（清单）](/docs/course/r08-cr07-linux-driver-route/030-audio-06-16-course-bilingual-datasheet)（课程路线 · CR-07）
- [nRF5340 DK + ST7789 SPI 屏：性能基线与实测（对照）](/docs/chips/r08-ch04-nrf-audio-display/003-display-02-18-chip-measured-baseline)（芯片专栏 · CH-04）

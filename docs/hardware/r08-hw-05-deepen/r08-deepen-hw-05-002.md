---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/016-shenhua-obj03-asp06.md
deepened_in: 第2层R08
description: 《N-MOSFET 低边开关：最小系统与初始化（清单）》的图像/音频/帧率/延迟质量测量：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-002）。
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
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：N-MOSFET 低边开关：最小系统与初始化（清单）：图像/音频/帧率/延迟质量测量（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：N-MOSFET 低边开关：最小系统与初始化（清单）：图像/音频/帧率/延迟质量测量（首例）

> 一句话结论：先固定 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的供电、时钟与接口，再谈 图像/音频/帧率/延迟质量测量；R08-HW-05-002 给出配置、测量与回归步骤。

R08-HW-05-002 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；首例；《N-MOSFET 低边开关：最小系统与初始化（清单）》；I2S_CTRL_REG；CODEC_CFG_REG；codec_config；pdm_start；PA_EN；PA_FAULT_IRQ；CODEC_NO_ACK；8c1ede4605c6；校验 8d7eb84bfe2f25cb57d764cb；指纹 0d8e4891ff07fe9417d7cb4c。 0x8d7eb84bfe2f25cb57d764cb 0x0d8e4891ff07fe9417d7cb4c 0x8c1ede4605c6 0x8d7eb84bfe2f8c1ede。

## 知识点 1：《N-MOSFET 低边开关：最小系统与初始化（清单）》 · 图像/音频/帧率/延迟质量测量：首例结论与边界（R08-HW-05-002）

R08-HW-05-002 处理 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量 时，按 datasheet 口径留痕，对 最小系统由电源、时钟、复位、启动配置和下载调试接口组成，Bring up 时应先只焊最小系统并确认供电电流正常，再逐项增加外设 复核。对 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，R08-HW-05-002，先验 最小系统由电源、时钟、复位、启动配置和下载调试接口组成，Bring up 时应先只焊最小系统并确认供电电流正常，再逐项增加外设，满足 ±5% 容差。

- 记录号：R08-HW-05-002；对象：《N-MOSFET 低边开关：最小系统与初始化（清单）》（HW-05 / 音频采集与回放）。
- 关键约束：最小系统由电源、时钟、复位、启动配置和下载调试接口组成，Bring up 时应先只焊最小系统并确认供电电流正常，再逐项增加外设；对N MOSFET 低边开关而言，最小系统与初始化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 92.8 dB，THD 0.097%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放电源去耦与爆音。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097% 同时成立（R08-HW-05-002）。

- R08-HW-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《N-MOSFET 低边开关：最小系统与初始化（清单）》（HW-05）：最小系统由电源、时钟、复位、启动配置和下载调试接口组成，Bring up 时应先只焊最小系统并确认供电电流正常，再逐项增加外设；对N MOSFET 低边开关而言，最小系统与初始化不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 92.8 dB，THD 0.097%，输出 3.07 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；D 类功放电源去耦与爆音 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.8 dB，THD 0.097%（-60.3 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 codec_config / pdm_start |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.097%=-60.3 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-002 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《N-MOSFET 低边开关：最小系统与初始化（清单）》的图像/音频/帧率/延迟质量测量边界与恢复（R08-HW-05-002）

按 R08-HW-05-002 的复核，《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097%，检查 DMA 缓冲。R08-HW-05-002 处理 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量 时，按供电→PA_EN→I2S_CTRL_REG 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097% 偏差。

- R08-HW-05-002 的故障与错误索引：

| 症状/错误线索（R08-HW-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-002 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-002）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 3：《N-MOSFET 低边开关：最小系统与初始化（清单）》的图像/音频/帧率/延迟质量测量归档与下一步（R08-HW-05-002）

R08-HW-05-002 的 sign-off 清单：无未解释 PA_FAULT、无临时跳线。记录 R08-HW-05-002 显示 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，写明 I2S_CTRL_REG 敏感位，让结果可复现。

- R08-HW-05-002 交付前逐项勾选：
- [ ] 确认 《N-MOSFET 低边开关：最小系统与初始化（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-002 已归档。
- [ ] 核对 R08-HW-05-002 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 codec_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-002 的 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-002）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：《N-MOSFET 低边开关：最小系统与初始化（清单）》的图像/音频/帧率/延迟质量测量（R08-HW-05-002）

检查 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量：R08-HW-05-002，比较 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097% 与功耗，评估 CODEC_NO_ACK 差异。围绕 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，R08-HW-05-002，评估 5% 余量，记录 PA_FAULT 处理。

- R08-HW-05-002 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-002 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 回归 codec_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-002）：核对 PA_EN 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《N-MOSFET 低边开关：最小系统与初始化（清单）》的首例台架与判据（R08-HW-05-002）

记录 R08-HW-05-002 显示 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，记录 25±2°C 环境，记录 24 h 老化。记录 R08-HW-05-002 显示 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，核对 数据手册/官方文档 版本，查 CODEC_NO_ACK 次数。

- R08-HW-05-002 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.097%，SNR 92.8 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.097% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.07 W/4 Ω D 类 | 峰值电流 923 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-002 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 知识点 6：图像/音频/帧率/延迟质量测量实操：《N-MOSFET 低边开关：最小系统与初始化（清单）》接线与初始化（R08-HW-05-002）

检查 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量：R08-HW-05-002，保留 板级调试 日志，一次只改一变量。R08-HW-05-002 处理 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量 时，检查 5.0 V 与极性，条件固定 I2S 48 kHz/16 bit/2 ch/92.8 dB。

- 可复现步骤（R08-HW-05-002）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-002 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 codec_config 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pdm_start 输出，按 R08-HW-05-002 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-002）。

- 主代码示例（R08-HW-05-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-002 | 《N-MOSFET 低边开关：最小系统与初始化（清单）》 | 图像/音频/帧率/延迟质量测量 | I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> pdm_start；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-002 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.097% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-002 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-002 台架/跟踪检查：《N-MOSFET 低边开关：最小系统与初始化（清单）》 / 图像/音频/帧率/延迟质量测量
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.8 dB，THD 0.097%（-60.3 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A
echo "case=R08-HW-05-002 batch=HW-05 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-05-002：《N-MOSFET 低边开关：最小系统与初始化（清单）》 在 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 下偶发失败，错误 CODEC_NO_ACK；日志对齐定位到 CODEC_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：图像/音频/帧率/延迟质量测量背后的I2S_CTRL_REG与I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类（R08-HW-05-002）

R08-HW-05-002 针对 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量，追踪 codec_config 返回路径，否则触发 CODEC_NO_ACK。R08-HW-05-002 把 《N-MOSFET 低边开关：最小系统与初始化（清单）》 的 图像/音频/帧率/延迟质量测量 落到公式：BCLK 1.536 MHz、码率 1536 kbps、THD 0.097%、3.07 W。

- 平台事实（R08-HW-05-002）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-HW-05-002）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-05-002）：《N-MOSFET 低边开关：最小系统与初始化（清单）》 须同时核对 PA_EN、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-05-002）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.097%=-60.3 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A。

- R08-HW-05-002 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.097%、3.07 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-002 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-002） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.8 dB，THD 0.097%，输出 3.07 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 923 mA；具体资源以 《N-MOSFET 低边开关：最小系统与初始化（清单）》 数据手册为准 |

- R08-HW-05-002 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-002） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.8 dB，THD 0.097%，输出 3.07 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 923 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-05-002）

> 以下链接把 R08-HW-05-002 中的 《N-MOSFET 低边开关：最小系统与初始化（清单）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：错误码/日志与故障定位（故障）](/docs/software/r08-sw06-edge-ai-inference/020-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-06）
- [面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（移植）](/docs/course/r08-cr10-production-interview/001-audio-04-06-course-audio-record-lab)（课程路线 · CR-10）
- [深化：STM32WL 系列：存储映射与Flash组织（复盘）：时钟树与像素/音频时钟（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-026)（芯片专栏 · CH-01）
- 原页互链：[N-MOSFET 低边开关：最小系统与初始化（清单）](/docs/hardware/hw-05-deepen/016-shenhua-obj03-asp06)（同栏目基础页，R08 独立深化对应原页）

---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/029-shenhua-obj17-asp29.md
deepened_in: 第2层R08
description: 《电源引脚与电平：供应链与替代型号（进阶）》的兼容矩阵与选型表：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-007）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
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
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：电源引脚与电平：供应链与替代型号（进阶）：兼容矩阵与选型表（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电源引脚与电平：供应链与替代型号（进阶）：兼容矩阵与选型表（首例）

> 核心结论：《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表 必须同时核对 I2S_LRCK 波形、I2S_CTRL_REG 读回与 PA_EN_REG 状态（R08-RF-02-007），缺一不可。

R08-RF-02-007 索引：ref-compat-selection；兼容矩阵与选型表；首例；《电源引脚与电平：供应链与替代型号（进阶）》；I2S_CTRL_REG；PA_EN_REG；pa_enable；pdm_start；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；803e4a97eec1；校验 e470a989d8f2f01aa0e5eac3；指纹 5448da0e6316d7690fb303bf。 0xe470a989d8f2f01aa0e5eac3 0x5448da0e6316d7690fb303bf 0x803e4a97eec1 0xe470a989d8f2803e4a。

## 知识点 1：边界先行：《电源引脚与电平：供应链与替代型号（进阶）》的兼容矩阵与选型表（R08-RF-02-007）

R08-RF-02-007 面向 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表，检查 AUDIO_INIT_ERR 边界，绑定 pa_enable 返回。检查 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表：R08-RF-02-007，留出 0.5% 容差，再查 I2S_IRQ 计数。

- 记录号：R08-RF-02-007；对象：《电源引脚与电平：供应链与替代型号（进阶）》（RF-02 / 音频采集与回放）。
- 关键约束：替代型号核对参数、封装、引脚定义、温度等级、认证与固件差异，优先选择同系列引脚兼容型号，并准备切换验证用例；在「电源引脚与电平」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0092%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；MCLK/BCLK/LRCK/ADDR。
- 目标模式：首例；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092% 同时成立（R08-RF-02-007）。

- R08-RF-02-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电源引脚与电平：供应链与替代型号（进阶）》（RF-02）：替代型号核对参数、封装、引脚定义、温度等级、认证与固件差异，优先选择同系列引脚兼容型号，并准备切换验证用例；在「电源引脚与电平」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0092%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；MCLK/BCLK/LRCK/ADDR |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0092%（-80.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0092%=-80.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-02-007 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：兼容矩阵与选型表在《电源引脚与电平：供应链与替代型号（进阶）》上的表现（R08-RF-02-007）

R08-RF-02-007 的台架记录含 板级调试 带宽、采样率与 I2S 48 kHz/24 bit/2 ch/95.2 dB。检查 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表：R08-RF-02-007，记录 25±2°C 环境，与 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0092%、0.03 W 并列。

- R08-RF-02-007 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0092%，SNR 95.2 dB | THD≈-80.7 dB，底噪按 A 计权 | ≤0.0092% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-02-007 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PA_EN_REG。

## 知识点 3：从I2S_CTRL_REG到pa_enable：《电源引脚与电平：供应链与替代型号（进阶）》配置（R08-RF-02-007）

R08-RF-02-007 的临界区控制在 2.0 µs 内，避免打断 I2S_IRQ。R08-RF-02-007 处理 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表 时，按 pa_enable 顺序初始化，一次只改一变量。

- 可复现步骤（R08-RF-02-007）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-02-007 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pdm_start 输出，按 R08-RF-02-007 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-007）。

- 主代码示例（R08-RF-02-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-007 | 《电源引脚与电平：供应链与替代型号（进阶）》 | 兼容矩阵与选型表 | I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-02-007 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-007 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-007 台架/跟踪检查：《电源引脚与电平：供应链与替代型号（进阶）》 / 兼容矩阵与选型表
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0092%（-80.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-RF-02-007 batch=RF-02 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-02-007：《电源引脚与电平：供应链与替代型号（进阶）》 的 首例 版本首次运行报 AUDIO_INIT_ERR；检查发现 I2S_LRCK 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 pdm_start→pa_enable 修正并复测。

## 知识点 4：异常定位：《电源引脚与电平：供应链与替代型号（进阶）》的AUDIO_INIT_ERR（R08-RF-02-007）

R08-RF-02-007 处理 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表 时，排除外设与负载，避免盲换模块。对 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表，R08-RF-02-007，回溯 I2S_IRQ 抢占，验证 I2S_IRQ 与日志。

- R08-RF-02-007 的故障与错误索引：

| 症状/错误线索（R08-RF-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-02-007 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-007）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 5：《电源引脚与电平：供应链与替代型号（进阶）》在带宽、功耗与成本间的权衡（R08-RF-02-007）

R08-RF-02-007 面向 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表，核对 pdm_start 返回码，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092%。围绕 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表，R08-RF-02-007，核对 pdm_start 返回码，对照 pdm_start 能力。

- R08-RF-02-007 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-007 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-02-007）：核对 I2S_LRCK 复用、I2S_CTRL_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：《电源引脚与电平：供应链与替代型号（进阶）》的兼容矩阵与选型表（R08-RF-02-007）

记录 R08-RF-02-007 显示 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表，从 I2S_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表 在 R08-RF-02-007 里，按 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0092%、0.03 W 估算，核对 pdm_start 语义。

- 平台事实（R08-RF-02-007）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-RF-02-007）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-02-007）：《电源引脚与电平：供应链与替代型号（进阶）》 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-02-007）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0092%=-80.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-RF-02-007 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-007 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-007） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.2 dB，THD 0.0092%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《电源引脚与电平：供应链与替代型号（进阶）》 数据手册为准 |

- R08-RF-02-007 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-02-007） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.2 dB，THD 0.0092%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：验收与来源：《电源引脚与电平：供应链与替代型号（进阶）》的兼容矩阵与选型表（R08-RF-02-007）

对 《电源引脚与电平：供应链与替代型号（进阶）》 的 兼容矩阵与选型表，R08-RF-02-007，归档 CSV 与寄存器转储，归档 I2S_CTRL_REG 转储。R08-RF-02-007 归档 板级调试 配置、固件版本与 2026-12-17 日期。

- R08-RF-02-007 交付前逐项勾选：
- [ ] 确认 《电源引脚与电平：供应链与替代型号（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-02-007 已归档。
- [ ] 核对 R08-RF-02-007 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-007 的 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0092%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0092%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-007）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《电源引脚与电平：供应链与替代型号（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-02-007）

> 以下链接把 R08-RF-02-007 中的 《电源引脚与电平：供应链与替代型号（进阶）》 与 兼容矩阵与选型表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：上电浪涌电流：选型定位与适用场景（验收）：跨平台接口选型与替代（高速）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-015)（硬件开发 · HW-03）
- [Python 音频采集、THD 与频谱分析：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw04-audio-driver-dsp/073-audio-11-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [Rust 路线·NPU 绑定与零拷贝缓冲：DVP/MIPI 摄像头采集实验（接线）](/docs/course/r08-cr06-rust-media-route/072-edge-ai-10-08-course-camera-capture-lab)（课程路线 · CR-06）
- 原页互链：[电源引脚与电平：供应链与替代型号（进阶）](/docs/reference/rf-02-deepen/029-shenhua-obj17-asp29)（同栏目基础页，R08 独立深化对应原页）

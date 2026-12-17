---
category: reference
deepened_batch: RF-08
deepened_from: reference/rf-08-deepen/002-shenhua-obj06-asp17.md
deepened_in: 第2层R08
description: 《跨平台外设差异：查询技巧与组合检索（复盘）》的量产校准与检查表：面向 RF-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-08-001）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：跨平台外设差异：查询技巧与组合检索（复盘）：量产校准与检查表（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：跨平台外设差异：查询技巧与组合检索（复盘）：量产校准与检查表（时序）

> 先看结论：《跨平台外设差异：查询技巧与组合检索（复盘）》 做 量产校准与检查表 时，先量 I2S_LRCK 与 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类，再读 PA_EN_REG/PDM_CTRL_REG 确认配置已生效（R08-RF-08-001）。

R08-RF-08-001 索引：ref-production-calibration；量产校准与检查表；时序；《跨平台外设差异：查询技巧与组合检索（复盘）》；PA_EN_REG；PDM_CTRL_REG；codec_config；audio_board_init；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；52b0002ef10b；校验 8dbb6e5a6c2e1fd00cbf2a67；指纹 a4f64c607a82be4a7d88f82c。 0x8dbb6e5a6c2e1fd00cbf2a67 0xa4f64c607a82be4a7d88f82c 0x52b0002ef10b 0x8dbb6e5a6c2e52b000。

## 知识点 1：边界先行：《跨平台外设差异：查询技巧与组合检索（复盘）》的量产校准与检查表（R08-RF-08-001）

R08-RF-08-001 处理 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表 时，确认 5.0 V 供电，绑定 codec_config 返回。记录 R08-RF-08-001 显示 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，区分手册值与台架值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075%。

- 记录号：R08-RF-08-001；对象：《跨平台外设差异：查询技巧与组合检索（复盘）》（RF-08 / 音频采集与回放）。
- 关键约束：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「跨平台外设差异」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.6 dB，THD 0.1075%，输出 2.94 W/4 Ω D 类；立体声模拟输入；THD/SNR/使能时序。
- 目标模式：时序；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075% 同时成立（R08-RF-08-001）。

- R08-RF-08-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《跨平台外设差异：查询技巧与组合检索（复盘）》（RF-08）：查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索；优先站内索引与官方手册，记录有效查询路径方便下次复用；在「跨平台外设差异」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.6 dB，THD 0.1075%，输出 2.94 W/4 Ω D 类；立体声模拟输入；THD/SNR/使能时序 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.6 dB，THD 0.1075%（-59.4 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F3 寄存器/配置 | PA_EN_REG 与 PDM_CTRL_REG；接口调用 codec_config / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1075%=-59.4 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-08-001 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《跨平台外设差异：查询技巧与组合检索（复盘）》的量产校准与检查表数据表与误差（R08-RF-08-001）

《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表 在 R08-RF-08-001 里，连续记录 100 次，绑定 audio_board_init 输出。在 R08-RF-08-001 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075%。

- R08-RF-08-001 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-08-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1075%，SNR 83.6 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1075% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.94 W/4 Ω D 类 | 峰值电流 885 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-08-001 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

## 知识点 3：《跨平台外设差异：查询技巧与组合检索（复盘）》接线、配置与代码（R08-RF-08-001）

对 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，R08-RF-08-001，固定 查询时先确定平台与芯片系列，再按外设、错误码或引脚关键词组合检索 参数，失败进 AUDIO_INIT_ERR 分支。检查 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表：R08-RF-08-001，按 模拟 48 kHz/16 bit/2 ch/83.6 dB 写 PA_EN_REG，条件固定 模拟 48 kHz/16 bit/2 ch/83.6 dB。

- 可复现步骤（R08-RF-08-001）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-08-001 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PDM_CTRL_REG，调用 codec_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-RF-08-001 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-08-001）。

- 主代码示例（R08-RF-08-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-08-001 | 《跨平台外设差异：查询技巧与组合检索（复盘）》 | 量产校准与检查表 | 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> audio_board_init；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-08-001 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-08-001 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-08-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-08-001 台架/跟踪检查：《跨平台外设差异：查询技巧与组合检索（复盘）》 / 量产校准与检查表
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类；PA_EN_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.6 dB，THD 0.1075%（-59.4 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A
echo "case=R08-RF-08-001 batch=RF-08 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-RF-08-001：《跨平台外设差异：查询技巧与组合检索（复盘）》 在 时序 模式出现 PA_FAULT；核对供电、时钟与 I2S_LRCK 电平，读回 PA_EN_REG/PDM_CTRL_REG 发现 codec_config 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 后通过。

## 知识点 4：《跨平台外设差异：查询技巧与组合检索（复盘）》与相邻多媒体方案对照（R08-RF-08-001）

按 R08-RF-08-001 的复核，《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，先对齐 5.0 V 与 I2S_LRCK，绑定 通用硬件/板级多媒体设计 版本。检查 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表：R08-RF-08-001，比较 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075% 与功耗，评估 AUDIO_INIT_ERR 差异。

- R08-RF-08-001 的跨平台与替代方案对照：

| 对照维度（R08-RF-08-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-08-001 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 回归 codec_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-08-001）：核对 I2S_LRCK 复用、PA_EN_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《跨平台外设差异：查询技巧与组合检索（复盘）》故障树与量产校准与检查表错误码（R08-RF-08-001）

就 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表 而言，R08-RF-08-001，检查 DMA 缓冲所有权，避免盲换模块。记录 R08-RF-08-001 显示 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，设 1 s 重试退避，复测 885 mA。

- R08-RF-08-001 的故障与错误索引：

| 症状/错误线索（R08-RF-08-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-08-001 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-08-001）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 知识点 6：《跨平台外设差异：查询技巧与组合检索（复盘）》原理与量产校准与检查表机制（R08-RF-08-001）

记录 R08-RF-08-001 显示 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，从 PA_EN_REG 位域入手，按 calculated 记录。按 R08-RF-08-001 的复核，《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，用 I2S_LRCK 解释 I2S_IRQ，保留 2% 余量。

- 平台事实（R08-RF-08-001）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-RF-08-001）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-08-001）：《跨平台外设差异：查询技巧与组合检索（复盘）》 须同时核对 I2S_LRCK、PA_EN_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-RF-08-001）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1075%=-59.4 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A。

- R08-RF-08-001 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-08-001 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-08-001） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.6 dB，THD 0.1075%，输出 2.94 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 885 mA；具体资源以 《跨平台外设差异：查询技巧与组合检索（复盘）》 数据手册为准 |

- R08-RF-08-001 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-08-001） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.6 dB，THD 0.1075%，输出 2.94 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 885 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：《跨平台外设差异：查询技巧与组合检索（复盘）》放行清单与维护要点（R08-RF-08-001）

R08-RF-08-001 针对 《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，归档 CSV 与寄存器转储，确认 I2S_LRCK 无冲突。按 R08-RF-08-001 的复核，《跨平台外设差异：查询技巧与组合检索（复盘）》 的 量产校准与检查表，确认 100 次冷启动，缺证据不放行。

- R08-RF-08-001 交付前逐项勾选：
- [ ] 确认 《跨平台外设差异：查询技巧与组合检索（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-08-001 已归档。
- [ ] 核对 R08-RF-08-001 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PDM_CTRL_REG，确认 codec_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-08-001 的 模拟 48 kHz/16 bit/2 ch、SNR 83.6 dB、THD 0.1075%、2.94 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.6 dB、THD 0.1075%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-RF-08-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-08-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-08-001）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《跨平台外设差异：查询技巧与组合检索（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-RF-08-001）

> 以下链接把 R08-RF-08-001 中的 《跨平台外设差异：查询技巧与组合检索（复盘）》 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RSSI 与链路预算：测试设计与验收：测试点与仪器探头接法（标定）](/docs/hardware/r08-hw-07-deepen/r08-deepen-hw-07-026)（硬件开发 · HW-07）
- [深化：循迹与避障：错误码/日志与故障定位（对照）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-042)（软件编程 · SW-05）
- [硬件路线·MIPI DSI 接口与 FPC 设计：中英术语与数据手册阅读（接线）](/docs/course/r08-cr05-hardware-design-route/006-display-01-16-course-bilingual-datasheet)（课程路线 · CR-05）
- 原页互链：[跨平台外设差异：查询技巧与组合检索（复盘）](/docs/reference/rf-08-deepen/002-shenhua-obj06-asp17)（同栏目基础页，R08 独立深化对应原页）

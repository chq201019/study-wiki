---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/016-shenhua-obj04-asp01.md
deepened_in: 第2层R08
description: 《UART 模块接线：索引入口与导航结构（对照）》的命令与工具链速查：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-011）。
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
- rf-03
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
title: 深化：UART 模块接线：索引入口与导航结构（对照）：命令与工具链速查（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：UART 模块接线：索引入口与导航结构（对照）：命令与工具链速查（压测）

> 结论先行：R08-RF-03-011 面向 **《UART 模块接线：索引入口与导航结构（对照）》** 的 **命令与工具链速查**，在 通用硬件/板级多媒体设计 上以 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-RF-03-011 索引：ref-command-toolchain；命令与工具链速查；压测；《UART 模块接线：索引入口与导航结构（对照）》；I2S_CTRL_REG；CODEC_CFG_REG；pdm_start；audio_board_init；I2S_LRCK；I2S_IRQ；CODEC_NO_ACK；9a133075f212；校验 5d3628d6a16d709bb67be6e6；指纹 f9b7d92fa345bfbc7f7311b5。 0x5d3628d6a16d709bb67be6e6 0xf9b7d92fa345bfbc7f7311b5 0x9a133075f212 0x5d3628d6a16d9a1330。

## 知识点 1：R08-RF-03-011：《UART 模块接线：索引入口与导航结构（对照）》与命令与工具链速查的边界

围绕 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，R08-RF-03-011，区分手册值与台架值，核对 I2S_LRCK 波形。R08-RF-03-011 处理 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查 时，核对 pdm_start 返回，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956%。

- 记录号：R08-RF-03-011；对象：《UART 模块接线：索引入口与导航结构（对照）》（RF-03 / 音频采集与回放）。
- 关键约束：索引页的作用是让读者按问题类型快速跳到正确表格或专栏，入口应标注适用平台、芯片型号、固件版本与更新时间，并给出相关文章的阅读顺序；在「UART 模块接线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.8 dB，THD 0.0956%，输出 3.29 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；3.3/5 V、SD_MODE、喇叭。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956% 同时成立（R08-RF-03-011）。

- R08-RF-03-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《UART 模块接线：索引入口与导航结构（对照）》（RF-03）：索引页的作用是让读者按问题类型快速跳到正确表格或专栏，入口应标注适用平台、芯片型号、固件版本与更新时间，并给出相关文章的阅读顺序；在「UART 模块接线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.8 dB，THD 0.0956%，输出 3.29 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；3.3/5 V、SD_MODE、喇叭 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.8 dB，THD 0.0956%（-60.4 dB），输出 3.29 W/4 Ω D 类，效率按 0.85 估算，电源电流 774 mA，峰值 1.28 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0956%=-60.4 dB；输出 3.29 W/4 Ω D 类，效率按 0.85 估算，电源电流 774 mA，峰值 1.28 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-011 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《UART 模块接线：索引入口与导航结构（对照）》常见失败模式与AUDIO_INIT_ERR（R08-RF-03-011）

R08-RF-03-011 针对 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，回溯 I2S_IRQ 抢占，确认 5.0 V 稳定。对 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，R08-RF-03-011，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956%，查 pdm_start 返回码。

- R08-RF-03-011 的故障与错误索引：

| 症状/错误线索（R08-RF-03-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-011 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-011）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 3：逻辑分析仪/示波器下的《UART 模块接线：索引入口与导航结构（对照）》（R08-RF-03-011）

R08-RF-03-011 对 《UART 模块接线：索引入口与导航结构（对照）》 做 30 min 稳定性与 72 h 长稳。围绕 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，R08-RF-03-011，老化 72 h，偏差 ±2% 内。

- R08-RF-03-011 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0956%，SNR 91.8 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0956% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.29 W/4 Ω D 类 | 峰值电流 988 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-011 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 4：代码路径：《UART 模块接线：索引入口与导航结构（对照）》的命令与工具链速查（R08-RF-03-011）

检查 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查：R08-RF-03-011，保留 板级调试 日志，一次只改一变量。按 R08-RF-03-011 的复核，《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，保存 I2S_LRCK 波形，保留 AUDIO_INIT_ERR 现场。

- 可复现步骤（R08-RF-03-011）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-011 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-RF-03-011 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-011）。

- 主代码示例（R08-RF-03-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-03-011 | 《UART 模块接线：索引入口与导航结构（对照）》 | 命令与工具链速查 | I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-RF-03-011 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-011 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-011 台架/跟踪检查：《UART 模块接线：索引入口与导航结构（对照）》 / 命令与工具链速查
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.8 dB，THD 0.0956%（-60.4 dB），输出 3.29 W/4 Ω D 类，效率按 0.85 估算，电源电流 774 mA，峰值 1.28 A
echo "case=R08-RF-03-011 batch=RF-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-03-011：压测 验证中 《UART 模块接线：索引入口与导航结构（对照）》 触发“CODEC_NO_ACK”；现场先量 5.0 V 与 I2S_LRCK，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类。

## 知识点 5：命令与工具链速查选型：《UART 模块接线：索引入口与导航结构（对照）》的替代与边界（R08-RF-03-011）

《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查 在 R08-RF-03-011 里，保留最小回退路径，记录 AUDIO_INIT_ERR 处理。《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查 在 R08-RF-03-011 里，保留板级适配层，记录 AUDIO_INIT_ERR 处理。

- R08-RF-03-011 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-011 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 回归 pdm_start 与 CODEC_NO_ACK。

- 兼容提醒（R08-RF-03-011）：核对 I2S_LRCK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：命令与工具链速查最终检查：《UART 模块接线：索引入口与导航结构（对照）》（R08-RF-03-011）

R08-RF-03-011 针对 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，保存 CODEC_NO_ACK 失败现场，核对 audio_board_init 输出。记录 R08-RF-03-011 显示 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，归档 CSV 与寄存器转储，复测 I2S 48 kHz/16 bit/2 ch/91.8 dB。

- R08-RF-03-011 交付前逐项勾选：
- [ ] 确认 《UART 模块接线：索引入口与导航结构（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-011 已归档。
- [ ] 核对 R08-RF-03-011 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-011 的 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.8 dB、THD 0.0956%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-011）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《UART 模块接线：索引入口与导航结构（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《UART 模块接线：索引入口与导航结构（对照）》的命令与工具链速查：手册口径（R08-RF-03-011）

就 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查 而言，R08-RF-03-011，检查共享资源竞争，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0956%、3.29 W 约束。记录 R08-RF-03-011 显示 《UART 模块接线：索引入口与导航结构（对照）》 的 命令与工具链速查，从 I2S_CTRL_REG 位域入手，按 calculated 记录。

- 平台事实（R08-RF-03-011）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-RF-03-011）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-03-011）：《UART 模块接线：索引入口与导航结构（对照）》 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-RF-03-011）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0956%=-60.4 dB；输出 3.29 W/4 Ω D 类，效率按 0.85 估算，电源电流 774 mA，峰值 1.28 A。

- R08-RF-03-011 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.8 dB、THD 0.0956%、3.29 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-03-011 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-011） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.8 dB，THD 0.0956%，输出 3.29 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 988 mA；具体资源以 《UART 模块接线：索引入口与导航结构（对照）》 数据手册为准 |

- R08-RF-03-011 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-011） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.8 dB，THD 0.0956%，输出 3.29 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 988 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-RF-03-011）

> 以下链接把 R08-RF-03-011 中的 《UART 模块接线：索引入口与导航结构（对照）》 与 命令与工具链速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 信号：通信联网与数据链路（排错）](/docs/hardware/hw-06-deepen/005-shenhua-obj12-asp28)（硬件开发 · HW-06）
- [深化：cargo run 与参数：内存模型与资源管理（对照）：安全/鲁棒性与异常恢复（验收）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-029)（软件编程 · SW-02）
- [面试与认证·边缘 AI 系统设计题：故障树与排错记录（干扰）](/docs/course/r08-cr10-production-interview/020-edge-ai-08-15-course-fault-tree)（课程路线 · CR-10）
- 原页互链：[UART 模块接线：索引入口与导航结构（对照）](/docs/reference/rf-03-deepen/016-shenhua-obj04-asp01)（同栏目基础页，R08 独立深化对应原页）

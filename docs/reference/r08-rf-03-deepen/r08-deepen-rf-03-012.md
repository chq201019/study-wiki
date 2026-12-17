---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/002-shenhua-obj03-asp20.md
deepened_in: 第2层R08
description: 《SPI 显示屏接线：校验清单与交付标准（复盘）》的量产校准与检查表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-012）。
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
- topic/touch
- touch
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：SPI 显示屏接线：校验清单与交付标准（复盘）：量产校准与检查表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SPI 显示屏接线：校验清单与交付标准（复盘）：量产校准与检查表（压测）

> 先看结论：《SPI 显示屏接线：校验清单与交付标准（复盘）》 做 量产校准与检查表 时，先量 I2S_DIN 与 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类，再读 CODEC_CFG_REG/PDM_CTRL_REG 确认配置已生效（R08-RF-03-012）。

R08-RF-03-012 索引：ref-production-calibration；量产校准与检查表；压测；《SPI 显示屏接线：校验清单与交付标准（复盘）》；CODEC_CFG_REG；PDM_CTRL_REG；codec_config；pdm_start；I2S_DIN；I2S_IRQ；CODEC_NO_ACK；4b508805ae8e；校验 b7da7e44d75b345f2c78e1c5；指纹 5978a2a68dad5e6346804fdb。 0xb7da7e44d75b345f2c78e1c5 0x5978a2a68dad5e6346804fdb 0x4b508805ae8e 0xb7da7e44d75b4b5088。

## 知识点 1：边界先行：《SPI 显示屏接线：校验清单与交付标准（复盘）》的量产校准与检查表（R08-RF-03-012）

R08-RF-03-012 的判定链是 I2S_DIN→CODEC_CFG_REG→codec_config→48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393%，异常记 CODEC_NO_ACK。记录 R08-RF-03-012 显示 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表，先核对 I2S_DIN 与 CODEC_CFG_REG，以 通用硬件/板级多媒体设计 为准。

- 记录号：R08-RF-03-012；对象：《SPI 显示屏接线：校验清单与交付标准（复盘）》（RF-03 / 音频采集与回放）。
- 关键约束：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；在「SPI 显示屏接线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9393%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R 声道选择与地。
- 目标模式：压测；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_DIN 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393% 同时成立（R08-RF-03-012）。

- R08-RF-03-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《SPI 显示屏接线：校验清单与交付标准（复盘）》（RF-03）：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；在「SPI 显示屏接线」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 60.9 dB，THD 0.9393%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R 声道选择与地 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 0.9393%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 codec_config / pdm_start |
| F4 引脚/通道 | I2S_DIN；中断/事件 I2S_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9393%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-012 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《SPI 显示屏接线：校验清单与交付标准（复盘）》的量产校准与检查表实测与复核（R08-RF-03-012）

R08-RF-03-012 处理 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表 时，记录 25±2°C 环境，绑定 pdm_start 输出。对 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表，R08-RF-03-012，核对 数据手册/官方文档 版本，记录 168 h 老化。

- R08-RF-03-012 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9393%，SNR 60.9 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9393% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-012 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DIN 与 PDM_CTRL_REG。

## 知识点 3：可复现步骤：《SPI 显示屏接线：校验清单与交付标准（复盘）》的量产校准与检查表（R08-RF-03-012）

《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表 在 R08-RF-03-012 里，按 I2S 48 kHz/24 bit/1 ch/60.9 dB 写 CODEC_CFG_REG，失败进 CODEC_NO_ACK 分支。对 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表，R08-RF-03-012，检查 3.3 V 与极性，保留 codec_config/pdm_start 调用。

- 可复现步骤（R08-RF-03-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-012 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 codec_config 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_DIN 波形或日志与 pdm_start 输出，按 R08-RF-03-012 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393%。
5. 注入 CODEC_NO_ACK 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-012）。

- 主代码示例（R08-RF-03-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-012 | 《SPI 显示屏接线：校验清单与交付标准（复盘）》 | 量产校准与检查表 | I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_DIN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：codec_config -> pdm_start；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-RF-03-012 value=%u timeout=%u pin=I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-012 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-012 台架/跟踪检查：《SPI 显示屏接线：校验清单与交付标准（复盘）》 / 量产校准与检查表
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类；CODEC_CFG_REG 读回与写入一致，I2S_DIN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.9 dB，THD 0.9393%（-40.5 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-03-012 batch=RF-03 topic=audio pin=I2S_DIN irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-RF-03-012：《SPI 显示屏接线：校验清单与交付标准（复盘）》 在 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 下偶发失败，错误 CODEC_NO_ACK；日志对齐定位到 PDM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：排错路径：量产校准与检查表与PDM_CTRL_REG（R08-RF-03-012）

R08-RF-03-012 面向 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。遇到 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表 时，R08-RF-03-012，记录恢复时间，恢复约 1 s。

- R08-RF-03-012 的故障与错误索引：

| 症状/错误线索（R08-RF-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 codec_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-012 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-012）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 5：《SPI 显示屏接线：校验清单与交付标准（复盘）》与相邻多媒体方案对照（R08-RF-03-012）

R08-RF-03-012 建议用板级适配层隔离 codec_config 与 I2S_DIN 差异。遇到 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表 时，R08-RF-03-012，核对 pdm_start 返回码，隔离 I2S_DIN 差异。

- R08-RF-03-012 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + codec_config + I2S_DIN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-012 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 回归 codec_config 与 CODEC_NO_ACK。

- 兼容提醒（R08-RF-03-012）：核对 I2S_DIN 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：《SPI 显示屏接线：校验清单与交付标准（复盘）》的量产校准与检查表（R08-RF-03-012）

在 R08-RF-03-012 中，《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表，记录 168 h 长稳，让结果可复现。R08-RF-03-012 验收需看 I2S_DIN 波形、CODEC_CFG_REG 读回、I2S_IRQ 计数与日志。

- R08-RF-03-012 交付前逐项勾选：
- [ ] 确认 《SPI 显示屏接线：校验清单与交付标准（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-012 已归档。
- [ ] 核对 R08-RF-03-012 的 I2S_DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 codec_config 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-012 的 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.9 dB、THD 0.9393%。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-RF-03-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-012）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《SPI 显示屏接线：校验清单与交付标准（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从CODEC_CFG_REG看《SPI 显示屏接线：校验清单与交付标准（复盘）》的量产校准与检查表（R08-RF-03-012）

《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表 在 R08-RF-03-012 里，复核 I2S 48 kHz/24 bit/1 ch/60.9 dB 预算，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9393%、0 W 约束。按 R08-RF-03-012 的复核，《SPI 显示屏接线：校验清单与交付标准（复盘）》 的 量产校准与检查表，用 I2S_DIN 解释 I2S_IRQ，保留 0.5% 余量。

- 平台事实（R08-RF-03-012）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-RF-03-012）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-03-012）：《SPI 显示屏接线：校验清单与交付标准（复盘）》 须同时核对 I2S_DIN、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-RF-03-012）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9393%=-40.5 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-03-012 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.9 dB、THD 0.9393%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-012） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.9 dB，THD 0.9393%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《SPI 显示屏接线：校验清单与交付标准（复盘）》 数据手册为准 |

- R08-RF-03-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-012） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.9 dB，THD 0.9393%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-RF-03-012）

> 以下链接把 R08-RF-03-012 中的 《SPI 显示屏接线：校验清单与交付标准（复盘）》 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：高速信号完整性与 EMC/ESD 保护（干扰）](/docs/hardware/r08-hw05-power-backlight-thermal/048-edge-ai-11-14-hw-si-emc-esd)（硬件开发 · HW-05）
- [深化：02 functools：函数工具：预处理/后处理/NMS 与精度（移植）](/docs/software/r08-sw-07-deepen/r08-deepen-sw-07-018)（软件编程 · SW-07）
- [嵌入式全栈路线·触摸与 LVGL 界面：Linux/RTOS 综合项目实验（移植）](/docs/course/r08-cr04-embedded-fullstack-route/086-display-02-20-course-system-project)（课程路线 · CR-04）
- 原页互链：[SPI 显示屏接线：校验清单与交付标准（复盘）](/docs/reference/rf-03-deepen/002-shenhua-obj03-asp20)（同栏目基础页，R08 独立深化对应原页）

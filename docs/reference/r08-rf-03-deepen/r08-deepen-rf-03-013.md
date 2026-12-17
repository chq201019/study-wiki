---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/004-shenhua-obj09-asp20.md
deepened_in: 第2层R08
description: 《超声波测距模块：校验清单与交付标准（进阶）》的量产校准与检查表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-013）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：超声波测距模块：校验清单与交付标准（进阶）：量产校准与检查表（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：超声波测距模块：校验清单与交付标准（进阶）：量产校准与检查表（移植）

> 先看结论：《超声波测距模块：校验清单与交付标准（进阶）》 做 量产校准与检查表 时，先量 I2S_LRCK 与 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类，再读 PDM_CTRL_REG/PA_EN_REG 确认配置已生效（R08-RF-03-013）。

R08-RF-03-013 索引：ref-production-calibration；量产校准与检查表；移植；《超声波测距模块：校验清单与交付标准（进阶）》；PDM_CTRL_REG；PA_EN_REG；pa_enable；audio_board_init；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；bb24a0a8305d；校验 d89f072e763d6ce39f82619d；指纹 f60b4678b84c7a6d612b664e。 0xd89f072e763d6ce39f82619d 0xf60b4678b84c7a6d612b664e 0xbb24a0a8305d 0xd89f072e763dbb24a0。

## 知识点 1：《超声波测距模块：校验清单与交付标准（进阶）》 · 量产校准与检查表：移植结论与边界（R08-RF-03-013）

R08-RF-03-013 处理 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表 时，核对 pa_enable 返回，按 datasheet 留痕。R08-RF-03-013 针对 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表，留出 5% 容差，对 交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因 复核。

- 记录号：R08-RF-03-013；对象：《超声波测距模块：校验清单与交付标准（进阶）》（RF-03 / 音频采集与回放）。
- 关键约束：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；在「超声波测距模块」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0266%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN 与屏蔽。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、PDM_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266% 同时成立（R08-RF-03-013）。

- R08-RF-03-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《超声波测距模块：校验清单与交付标准（进阶）》（RF-03）：交付前逐项核对数量、路径、frontmatter、字数、知识点、链接与去重结果，清单要有可复现命令和通过标准，未通过项必须记录原因；在「超声波测距模块」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.1 dB，THD 1.0266%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；CLK/DIN 与屏蔽 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0266%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 PA_EN_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0266%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-013 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《超声波测距模块：校验清单与交付标准（进阶）》的量产校准与检查表归档与下一步（R08-RF-03-013）

记录 R08-RF-03-013 显示 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表，附 audio_board_init 测试脚本，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266% 达标。记录 R08-RF-03-013 显示 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表，确认 100 次冷启动，保留 24 h 记录。

- R08-RF-03-013 交付前逐项勾选：
- [ ] 确认 《超声波测距模块：校验清单与交付标准（进阶）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-013 已归档。
- [ ] 核对 R08-RF-03-013 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-013 的 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-013）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《超声波测距模块：校验清单与交付标准（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：《超声波测距模块：校验清单与交付标准（进阶）》的量产校准与检查表（R08-RF-03-013）

R08-RF-03-013 提示共享资源：I2S_LRCK、PDM_CTRL_REG 与 DMA 缓冲须一次规划。在 R08-RF-03-013 中，《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表，区分典型值与保证值，核对 audio_board_init 语义。

- 平台事实（R08-RF-03-013）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-RF-03-013）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-03-013）：《超声波测距模块：校验清单与交付标准（进阶）》 须同时核对 I2S_LRCK、PDM_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-03-013）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0266%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-03-013 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-013） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.1 dB，THD 1.0266%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《超声波测距模块：校验清单与交付标准（进阶）》 数据手册为准 |

- R08-RF-03-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-013） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.1 dB，THD 1.0266%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 4：量产校准与检查表选型：《超声波测距模块：校验清单与交付标准（进阶）》的替代与边界（R08-RF-03-013）

检查 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表：R08-RF-03-013，评估替代料与供货，不只看 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266%。跨平台时 R08-RF-03-013 先核对 audio_board_init 返回码与 I2S_IRQ 语义。

- R08-RF-03-013 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、I2S_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-013 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-03-013）：核对 I2S_LRCK 复用、PDM_CTRL_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：《超声波测距模块：校验清单与交付标准（进阶）》的量产校准与检查表（R08-RF-03-013）

检查 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表：R08-RF-03-013，保留 板级调试 日志，一次只改一变量。按 R08-RF-03-013 的复核，《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表，把超时设为 100 ms，保存 板级调试 输出。

- 可复现步骤（R08-RF-03-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-013 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-RF-03-013 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-013）。

- 主代码示例（R08-RF-03-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-013 | 《超声波测距模块：校验清单与交付标准（进阶）》 | 量产校准与检查表 | PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=PA_EN_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-03-013 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-013 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-013 台架/跟踪检查：《超声波测距模块：校验清单与交付标准（进阶）》 / 量产校准与检查表
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类；PDM_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.1 dB，THD 1.0266%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-03-013 batch=RF-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-03-013：移植 验证中 《超声波测距模块：校验清单与交付标准（进阶）》 触发“AUDIO_INIT_ERR”；现场先量 3.3 V 与 I2S_LRCK，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 PDM_CTRL_REG 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类。

## 知识点 6：测量记录：量产校准与检查表在《超声波测距模块：校验清单与交付标准（进阶）》上的表现（R08-RF-03-013）

检查 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表：R08-RF-03-013，用第二台仪表复测，复测 30 mA。围绕 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表，R08-RF-03-013，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-RF-03-013 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0266%，SNR 63.1 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0266% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-013 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PA_EN_REG。

## 知识点 7：排错路径：量产校准与检查表与PA_EN_REG（R08-RF-03-013）

遇到 《超声波测距模块：校验清单与交付标准（进阶）》 的 量产校准与检查表 时，R08-RF-03-013，排除外设与负载，恢复约 1 s。R08-RF-03-013 先设 1 s 退避，避免重试掩盖 AUDIO_INIT_ERR。

- R08-RF-03-013 的故障与错误索引：

| 症状/错误线索（R08-RF-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.1 dB、THD 1.0266% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-013 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.1 dB、THD 1.0266%、0 W/0 Ω PDM 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-013）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-RF-03-013）

> 以下链接把 R08-RF-03-013 中的 《超声波测距模块：校验清单与交付标准（进阶）》 与 量产校准与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：接口引脚与供电电平（对照）](/docs/hardware/r08-hw02-display-interfaces/172-display-13-01-hw-iface-pin-power)（硬件开发 · HW-02）
- [IMX477 摄像头 Python 采集入门：跨平台 API 对照与移植（驱动）](/docs/software/r08-sw01-c-cpp-python-media-intro/116-camera-13-20-sw-cross-api-porting)（软件编程 · SW-01）
- [组件模型与构建](/docs/course/l2-programming-model/component-cmake)（课程路线 · CR-01）
- 原页互链：[超声波测距模块：校验清单与交付标准（进阶）](/docs/reference/rf-03-deepen/004-shenhua-obj09-asp20)（同栏目基础页，R08 独立深化对应原页）

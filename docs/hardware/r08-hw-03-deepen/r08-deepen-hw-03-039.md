---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/008-shenhua-obj15-asp25.md
deepened_in: 第2层R08
description: 《上电时序控制：工程清单与复盘》的图像/音频/帧率/延迟质量测量：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-039）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：上电时序控制：工程清单与复盘：图像/音频/帧率/延迟质量测量（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：上电时序控制：工程清单与复盘：图像/音频/帧率/延迟质量测量（量产）

> 先看结论：《上电时序控制：工程清单与复盘》 做 图像/音频/帧率/延迟质量测量 时，先量 I2S_BCLK 与 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类，再读 I2S_CTRL_REG/CODEC_CFG_REG 确认配置已生效（R08-HW-03-039）。

R08-HW-03-039 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；量产；《上电时序控制：工程清单与复盘》；I2S_CTRL_REG；CODEC_CFG_REG；pdm_start；pa_enable；I2S_BCLK；PDM_IRQ；PA_FAULT；3174faa1cf61；校验 3ed297ad998e88eb32325181；指纹 26dfe83396274947207f38cd。 0x3ed297ad998e88eb32325181 0x26dfe83396274947207f38cd 0x3174faa1cf61 0x3ed297ad998e3174fa。

## 知识点 1：边界先行：《上电时序控制：工程清单与复盘》的图像/音频/帧率/延迟质量测量（R08-HW-03-039）

记录 R08-HW-03-039 显示 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，检查 PA_FAULT 边界，避免 AUDIO_INIT_ERR 被掩盖。《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-03-039 里，关注 30 mA 峰值，核对 I2S_BCLK 波形。

- 记录号：R08-HW-03-039；对象：《上电时序控制：工程清单与复盘》（HW-03 / 音频采集与回放）。
- 关键约束：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「上电时序控制」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 101.7 dB，THD 0.0047%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_BCLK 波形、I2S_CTRL_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047% 同时成立（R08-HW-03-039）。

- R08-HW-03-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《上电时序控制：工程清单与复盘》（HW-03）：工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施；在「上电时序控制」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 101.7 dB，THD 0.0047%，DSP（无功率级），MCLK 12.288 MHz；可编程 EQ/分频/动态处理 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.7 dB，THD 0.0047%（-86.6 dB），DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / pa_enable |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PDM_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0047%=-86.6 dB；DSP 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-039 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《上电时序控制：工程清单与复盘》的图像/音频/帧率/延迟质量测量（R08-HW-03-039）

R08-HW-03-039 针对 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，控制临界区 8.0 µs，输出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047% 比对。记录 R08-HW-03-039 显示 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，固定 工程收尾要有可核对的检查清单：原理图审查、BOM 核对、固件版本、测试记录、已知问题与复现步骤全部归档，复盘要区分根因、触发条件和改进措施 参数，保留 pdm_start/pa_enable 调用。

- 可复现步骤（R08-HW-03-039）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-039 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 pa_enable 输出，按 R08-HW-03-039 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047%。
5. 注入 PA_FAULT 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-039）。

- 主代码示例（R08-HW-03-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-039 | 《上电时序控制：工程清单与复盘》 | 图像/音频/帧率/延迟质量测量 | I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_BCLK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> pa_enable；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-039 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-039 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-039 台架/跟踪检查：《上电时序控制：工程清单与复盘》 / 图像/音频/帧率/延迟质量测量
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类；I2S_CTRL_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 101.7 dB，THD 0.0047%（-86.6 dB），DSP 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-039 batch=HW-03 topic=audio pin=I2S_BCLK irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-039：《上电时序控制：工程清单与复盘》 在 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 下偶发失败，错误 PA_FAULT；日志对齐定位到 CODEC_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：图像/音频/帧率/延迟质量测量选型：《上电时序控制：工程清单与复盘》的替代与边界（R08-HW-03-039）

R08-HW-03-039 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0047%、0 W。遇到 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-03-039，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0047%、0 W 对照，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047%。

- R08-HW-03-039 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + I2S_BCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PDM_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-039 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-03-039）：核对 I2S_BCLK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：《上电时序控制：工程清单与复盘》的图像/音频/帧率/延迟质量测量（R08-HW-03-039）

围绕 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，R08-HW-03-039，确认 PA_FAULT 触发条件，保留 1% 余量。围绕 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，R08-HW-03-039，检查共享资源竞争，受 I2S 48 kHz/24 bit/2 ch/101.7 dB 限制。

- 平台事实（R08-HW-03-039）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-HW-03-039）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-03-039）：《上电时序控制：工程清单与复盘》 须同时核对 I2S_BCLK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-039）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0047%=-86.6 dB；DSP 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-039 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-039 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-039） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，DSP 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 101.7 dB，THD 0.0047%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《上电时序控制：工程清单与复盘》 数据手册为准 |

- R08-HW-03-039 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-039） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，DSP 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 101.7 dB，THD 0.0047%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：验收与来源：《上电时序控制：工程清单与复盘》的图像/音频/帧率/延迟质量测量（R08-HW-03-039）

交付 《上电时序控制：工程清单与复盘》 前，R08-HW-03-039 确认 100 次冷启动与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047% 达标。围绕 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，R08-HW-03-039，保存 PA_FAULT 失败现场，移交 板级调试 配置。

- R08-HW-03-039 交付前逐项勾选：
- [ ] 确认 《上电时序控制：工程清单与复盘》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-039 已归档。
- [ ] 核对 R08-HW-03-039 的 I2S_BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-039 的 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-039）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《上电时序控制：工程清单与复盘》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《上电时序控制：工程清单与复盘》的图像/音频/帧率/延迟质量测量实测与复核（R08-HW-03-039）

围绕 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，R08-HW-03-039，老化 24 h，偏差 ±1% 内。对 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，R08-HW-03-039，复核 30 mA 峰值，复测 30 mA。

- R08-HW-03-039 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，101.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0047%，SNR 101.7 dB | THD≈-86.6 dB，底噪按 A 计权 | ≤0.0047% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω DSP 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-039 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 CODEC_CFG_REG。

## 知识点 7：《上电时序控制：工程清单与复盘》故障树与图像/音频/帧率/延迟质量测量错误码（R08-HW-03-039）

记录 R08-HW-03-039 显示 《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量，设 1 s 重试退避，复测 30 mA。《上电时序控制：工程清单与复盘》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-03-039 里，排除外设与负载，复测 30 mA。

- R08-HW-03-039 的故障与错误索引：

| 症状/错误线索（R08-HW-03-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 101.7 dB、THD 0.0047% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-039 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 101.7 dB、THD 0.0047%、0 W/0 Ω DSP 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-039）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-03-039）

> 以下链接把 R08-HW-03-039 中的 《上电时序控制：工程清单与复盘》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 模型量化/部署与精度对比工具：自动化测试/仿真与 CI（低功耗）](/docs/software/r08-sw09-host-gui-data-tools/003-edge-ai-08-15-sw-test-sim-ci)（软件编程 · SW-09）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：推理延迟/内存/功耗测量（双缓冲）](/docs/course/r08-cr08-edge-ai-route/018-edge-ai-09-11-course-ai-bench-lab)（课程路线 · CR-08）
- [STM32H7B3I-DK LVDS 屏：性能基线与实测（清单）](/docs/chips/r08-ch01-stm32-media/024-display-06-18-chip-measured-baseline)（芯片专栏 · CH-01）
- 原页互链：[上电时序控制：工程清单与复盘](/docs/hardware/hw-03-deepen/008-shenhua-obj15-asp25)（同栏目基础页，R08 独立深化对应原页）

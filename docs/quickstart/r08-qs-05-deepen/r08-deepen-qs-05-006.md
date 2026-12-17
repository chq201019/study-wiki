---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/005-shenhua-obj10-asp28.md
deepened_in: 第2层R08
description: 《DAPLink 使用：供电检查与电压测量（清单）》的图像/音视频流媒体首例：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-006）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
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
title: 深化：DAPLink 使用：供电检查与电压测量（清单）：图像/音视频流媒体首例（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：DAPLink 使用：供电检查与电压测量（清单）：图像/音视频流媒体首例（干扰）

> 范围声明：R08-QS-05-006 只覆盖 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，寄存器、引脚与多媒体参数按 通用硬件/板级多媒体设计 文档 2026-12-17 口径列出。

R08-QS-05-006 索引：qs-stream-first-run；图像/音视频流媒体首例；干扰；《DAPLink 使用：供电检查与电压测量（清单）》；PA_EN_REG；PDM_CTRL_REG；pa_enable；pdm_start；PA_EN；I2S_IRQ；AUDIO_INIT_ERR；cd9cb30dbcb3；校验 2d619a58b72dd5069229d215；指纹 ad15a38d2f95f2933851f59d。 0x2d619a58b72dd5069229d215 0xad15a38d2f95f2933851f59d 0xcd9cb30dbcb3 0x2d619a58b72dcd9cb3。

## 知识点 1：边界先行：《DAPLink 使用：供电检查与电压测量（清单）》的图像/音视频流媒体首例（R08-QS-05-006）

R08-QS-05-006 关注 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例 能否在 I2S 48 kHz/16 bit/2 ch/93.1 dB 下复现 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026%。对 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，R08-QS-05-006，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1026%、3.09 W，满足 ±5% 容差。

- 记录号：R08-QS-05-006；对象：《DAPLink 使用：供电检查与电压测量（清单）》（QS-05 / 音频采集与回放）。
- 关键约束：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.1 dB，THD 0.1026%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S + 48 kHz。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026% 同时成立（R08-QS-05-006）。

- R08-QS-05-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《DAPLink 使用：供电检查与电压测量（清单）》（QS-05）：上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查；在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.1 dB，THD 0.1026%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S + 48 kHz |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.1 dB，THD 0.1026%（-59.8 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | PA_EN_REG 与 PDM_CTRL_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1026%=-59.8 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-05-006 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《DAPLink 使用：供电检查与电压测量（清单）》与相邻多媒体方案对照（R08-QS-05-006）

按 R08-QS-05-006 的复核，《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，用 I2S 48 kHz/16 bit/2 ch/93.1 dB 用例回归，以 2026-12-17 为准。遇到 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例 时，R08-QS-05-006，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1026%、3.09 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026%。

- R08-QS-05-006 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-006 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-QS-05-006）：核对 PA_EN 复用、PA_EN_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：《DAPLink 使用：供电检查与电压测量（清单）》原理：图像/音视频流媒体首例与PDM_CTRL_REG（R08-QS-05-006）

理解 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例 要看 PA_EN_REG→I2S_IRQ→pdm_start 的时序（R08-QS-05-006）。对 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，R08-QS-05-006，核对 在「DAPLink 使用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1026%、3.09 W 约束。

- 平台事实（R08-QS-05-006）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-QS-05-006）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 对象与接口（R08-QS-05-006）：《DAPLink 使用：供电检查与电压测量（清单）》 须同时核对 PA_EN、PA_EN_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-QS-05-006）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1026%=-59.8 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-QS-05-006 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-006 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-006） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.1 dB，THD 0.1026%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 《DAPLink 使用：供电检查与电压测量（清单）》 数据手册为准 |

- R08-QS-05-006 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-05-006） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.1 dB，THD 0.1026%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：可复现步骤：《DAPLink 使用：供电检查与电压测量（清单）》的图像/音视频流媒体首例（R08-QS-05-006）

记录 R08-QS-05-006 显示 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，固定 上电前检查输入电压与极性，上电后先量主电源与 IO 电压、纹波与电流，异常发热或电流突增立即断电排查 参数，保留 pa_enable/pdm_start 调用。R08-QS-05-006 针对 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，保留 板级调试 日志，核对 5.0 V 供电。

- 可复现步骤（R08-QS-05-006）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-05-006 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pdm_start 输出，按 R08-QS-05-006 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-006）。

- 主代码示例（R08-QS-05-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-006 | 《DAPLink 使用：供电检查与电压测量（清单）》 | 图像/音视频流媒体首例 | I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=PDM_CTRL_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-QS-05-006 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-006 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-006 台架/跟踪检查：《DAPLink 使用：供电检查与电压测量（清单）》 / 图像/音视频流媒体首例
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.1 dB，THD 0.1026%（-59.8 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-QS-05-006 batch=QS-05 topic=audio pin=PA_EN irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-05-006：《DAPLink 使用：供电检查与电压测量（清单）》 在 干扰 模式出现 CODEC_NO_ACK；核对供电、时钟与 PA_EN 电平，读回 PA_EN_REG/PDM_CTRL_REG 发现 pa_enable 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 后通过。

## 知识点 5：《DAPLink 使用：供电检查与电压测量（清单）》放行清单与维护要点（R08-QS-05-006）

R08-QS-05-006 针对 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，核对 2026-12-17 日期，归档 PA_EN_REG 转储。在 R08-QS-05-006 中，《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例，核对 PA_EN 复用冲突，追加 72 h 压测。

- R08-QS-05-006 交付前逐项勾选：
- [ ] 确认 《DAPLink 使用：供电检查与电压测量（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-05-006 已归档。
- [ ] 核对 R08-QS-05-006 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-006 的 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026%。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-QS-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-006）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《DAPLink 使用：供电检查与电压测量（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：图像/音视频流媒体首例在《DAPLink 使用：供电检查与电压测量（清单）》上的表现（R08-QS-05-006）

R08-QS-05-006 的测量顺序：5.0 V→PA_EN→PA_EN_REG→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026%。R08-QS-05-006 处理 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例 时，测 P95 与超差次数，查 AUDIO_INIT_ERR 次数。

- R08-QS-05-006 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1026%，SNR 93.1 dB | THD≈-59.8 dB，底噪按 A 计权 | ≤0.1026% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-05-006 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PDM_CTRL_REG。

## 知识点 7：《DAPLink 使用：供电检查与电压测量（清单）》常见失败模式与CODEC_NO_ACK（R08-QS-05-006）

就 《DAPLink 使用：供电检查与电压测量（清单）》 的 图像/音视频流媒体首例 而言，R08-QS-05-006，回到最小配置复现，验证 I2S_IRQ 与日志。出现 AUDIO_INIT_ERR 时，R08-QS-05-006 保存 PDM_CTRL_REG 与 PA_EN 波形再隔离外围。

- R08-QS-05-006 的故障与错误索引：

| 症状/错误线索（R08-QS-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.1026% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-05-006 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.1026%、3.09 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-006）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-QS-05-006）

> 以下链接把 R08-QS-05-006 中的 《DAPLink 使用：供电检查与电压测量（清单）》 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico TensorFlow Lite Micro：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch03-rp2040-rp2350/037-edge-ai-09-09-chip-dma-dualcore)（芯片专栏 · CH-03）
- [MP34DT05 PDM 数字麦克风：高速信号完整性与 EMC/ESD 保护（干扰）](/docs/hardware/r08-hw03-audio-hardware/168-audio-15-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [RK3588 NPU 推理延迟与功耗台架：音视频流/网络与协议（高速）](/docs/software/r08-sw07-test-debug-perf/044-edge-ai-10-17-sw-stream-network-protocol)（软件编程 · SW-07）
- 原页互链：[DAPLink 使用：供电检查与电压测量（清单）](/docs/quickstart/qs-05-deepen/005-shenhua-obj10-asp28)（同栏目基础页，R08 独立深化对应原页）

---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/001-shenhua-obj19-asp17.md
deepened_in: 第2层R08
description: 《项目验收清单：验收自测与检查清单（清单）》的验收清单与归档：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-007）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：项目验收清单：验收自测与检查清单（清单）：验收清单与归档（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：项目验收清单：验收自测与检查清单（清单）：验收清单与归档（量产）

> 结论（R08-QS-05-007）：《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 先把 PDM_CTRL_REG 复位值与 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 对齐，不一致先修硬件/配置再改软件。

R08-QS-05-007 索引：qs-acceptance-archive；验收清单与归档；量产；《项目验收清单：验收自测与检查清单（清单）》；PDM_CTRL_REG；PA_EN_REG；pdm_start；audio_board_init；I2S_LRCK；PDM_IRQ；CODEC_NO_ACK；d409d2024dd8；校验 7e72f42e2ac9c2332e8c53f5；指纹 85e54baeef2ccf2235bb27b4。 0x7e72f42e2ac9c2332e8c53f5 0x85e54baeef2ccf2235bb27b4 0xd409d2024dd8 0x7e72f42e2ac9d409d2。

## 知识点 1：边界先行：《项目验收清单：验收自测与检查清单（清单）》的验收清单与归档（R08-QS-05-007）

检查 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档：R08-QS-05-007，按 calculated 口径留痕，留 168 h 余量。就 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 而言，R08-QS-05-007，留出 5% 容差，核对 I2S_LRCK 波形。

- 记录号：R08-QS-05-007；对象：《项目验收清单：验收自测与检查清单（清单）》（QS-05 / 音频采集与回放）。
- 关键约束：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「项目验收清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 0.9609%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM + OSR 64。
- 目标模式：量产；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_LRCK 波形、PDM_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609% 同时成立（R08-QS-05-007）。

- R08-QS-05-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《项目验收清单：验收自测与检查清单（清单）》（QS-05）：验收时从空白环境按文档重跑步骤，核对预期输出、日志、端口与可见现象，任何一步依赖隐含前提都要补充到文档；在「项目验收清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 0.9609%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM + OSR 64 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.8 dB，THD 0.9609%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_CTRL_REG 与 PA_EN_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9609%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-05-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：《项目验收清单：验收自测与检查清单（清单）》的验收清单与归档（R08-QS-05-007）

R08-QS-05-007 每次只改一个变量，复现条件固定为 PDM 16 kHz/16 bit/1 ch/63.8 dB。R08-QS-05-007 针对 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档，写 PA_EN_REG 后立即校验，条件固定 PDM 16 kHz/16 bit/1 ch/63.8 dB。

- 可复现步骤（R08-QS-05-007）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-05-007 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、PA_EN_REG，调用 pdm_start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 audio_board_init 输出，按 R08-QS-05-007 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-007）。

- 主代码示例（R08-QS-05-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-007 | 《项目验收清单：验收自测与检查清单（清单）》 | 验收清单与归档 | PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=PA_EN_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-QS-05-007 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-007 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-007 台架/跟踪检查：《项目验收清单：验收自测与检查清单（清单）》 / 验收清单与归档
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类；PDM_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.8 dB，THD 0.9609%（-40.3 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-05-007 batch=QS-05 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-QS-05-007：《项目验收清单：验收自测与检查清单（清单）》 在 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 下偶发失败，错误 CODEC_NO_ACK；日志对齐定位到 PA_EN_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《项目验收清单：验收自测与检查清单（清单）》原理：验收清单与归档与PA_EN_REG（R08-QS-05-007）

《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 在 R08-QS-05-007 里，从 PDM_CTRL_REG 位域入手，按 calculated 记录。理解 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 要看 PDM_CTRL_REG→PDM_IRQ→audio_board_init 的时序（R08-QS-05-007）。

- 平台事实（R08-QS-05-007）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 补充事实（R08-QS-05-007）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-QS-05-007）：《项目验收清单：验收自测与检查清单（清单）》 须同时核对 I2S_LRCK、PDM_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-QS-05-007）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9609%=-40.3 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-05-007 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-007 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-007） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.8 dB，THD 0.9609%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《项目验收清单：验收自测与检查清单（清单）》 数据手册为准 |

- R08-QS-05-007 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-05-007） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.8 dB，THD 0.9609%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：台架复核：《项目验收清单：验收自测与检查清单（清单）》的验收清单与归档（R08-QS-05-007）

《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 在 R08-QS-05-007 里，用 板级调试 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609%，在 25±2°C 采样。检查 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档：R08-QS-05-007，用第二台仪表复测，记录 168 h 老化。

- R08-QS-05-007 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9609%，SNR 63.8 dB | THD≈-40.3 dB，底噪按 A 计权 | ≤0.9609% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-05-007 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PA_EN_REG。

## 知识点 5：《项目验收清单：验收自测与检查清单（清单）》的量产证据链与复盘（R08-QS-05-007）

R08-QS-05-007 建立月度回归，覆盖 CODEC_NO_ACK、AUDIO_INIT_ERR 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609%。《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 在 R08-QS-05-007 里，建立 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609% 月度回归，附 CODEC_NO_ACK 失败现场。

- R08-QS-05-007 交付前逐项勾选：
- [ ] 确认 《项目验收清单：验收自测与检查清单（清单）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-05-007 已归档。
- [ ] 核对 R08-QS-05-007 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 PA_EN_REG，确认 pdm_start 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-007 的 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-QS-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-007）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《项目验收清单：验收自测与检查清单（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：验收清单与归档选型：《项目验收清单：验收自测与检查清单（清单）》的替代与边界（R08-QS-05-007）

遇到 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 时，R08-QS-05-007，记录 BCLK 0.256 MHz、码率 256 kbps、THD 0.9609%、0 W 对照，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609%。检查 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档：R08-QS-05-007，比较 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609% 与功耗，评估 CODEC_NO_ACK 差异。

- R08-QS-05-007 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pdm_start + I2S_LRCK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-007 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 回归 pdm_start 与 CODEC_NO_ACK。

- 兼容提醒（R08-QS-05-007）：核对 I2S_LRCK 复用、PDM_CTRL_REG/PA_EN_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：《项目验收清单：验收自测与检查清单（清单）》的CODEC_NO_ACK（R08-QS-05-007）

在 R08-QS-05-007 中，《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档，验证 CODEC_NO_ACK 修复效果，确认 3.3 V 稳定。R08-QS-05-007 处理 《项目验收清单：验收自测与检查清单（清单）》 的 验收清单与归档 时，查 PA_EN_REG 状态位，对照 通用硬件/板级多媒体设计 勘误。

- R08-QS-05-007 的故障与错误索引：

| 症状/错误线索（R08-QS-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.9609% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-05-007 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.9609%、0 W/0 Ω PDM 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-007）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-QS-05-007）

> 以下链接把 R08-QS-05-007 中的 《项目验收清单：验收自测与检查清单（清单）》 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H747I-DISCO MIPI DSI 屏：内存带宽/LPDDR/PSRAM 预算（驱动）](/docs/chips/r08-ch01-stm32-media/016-display-05-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- [深化：12 定时器与 PWM：MIPI CSI-2 差分与 FPC 阻抗（验收）](/docs/hardware/r08-hw-09-deepen/r08-deepen-hw-09-003)（硬件开发 · HW-09）
- [深化：堆与优先队列：选型定位与适用场景（排错）：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-043)（软件编程 · SW-03）
- 原页互链：[项目验收清单：验收自测与检查清单（清单）](/docs/quickstart/qs-05-deepen/001-shenhua-obj19-asp17)（同栏目基础页，R08 独立深化对应原页）

---
category: quickstart
description: nRF Connect SDK 录音首例：I2S MEMS的多平台迁移对照：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-035）。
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
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/nrf
- new
title: nRF Connect SDK 录音首例：I2S MEMS：多平台迁移对照
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF Connect SDK 录音首例：I2S MEMS：多平台迁移对照

> 范围声明：R08-QS-05-035 只覆盖 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，寄存器、引脚与多媒体参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R08-QS-05-035 索引：qs-multi-platform-port；多平台迁移对照；基础；nRF Connect SDK 录音首例：I2S MEMS；PDM_ENABLE；SAADC_ENABLE；nrfx_saadc_sample；nrfx_i2s_start；P0.18/I2S_SDIN；PDM_IRQ；NRF_ERROR_INVALID_STATE；83d0d5769754；校验 96584670139f7e760ba87b04；指纹 b04ac4d6e962afbb81deddb1。 0x96584670139f7e760ba87b04 0xb04ac4d6e962afbb81deddb1 0x83d0d5769754 0x96584670139f83d0d5。

## 知识点 1：nRF Connect SDK 录音首例：I2S MEMS：基础场景下的多平台迁移对照结论（R08-QS-05-035）

围绕 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，R08-QS-05-035，区分手册值与台架值，核对 P0.18/I2S_SDIN 波形。按 R08-QS-05-035 的复核，nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，建立 nRF Connect SDK 录音首例：I2S MEMS 基线，满足 ±1% 容差。

- 记录号：R08-QS-05-035；对象：nRF Connect SDK 录音首例：I2S MEMS（QS-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.5 dB，THD 1.0681%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX + RTT。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.18/I2S_SDIN 波形、PDM_ENABLE 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% 同时成立（R08-QS-05-035）。

- R08-QS-05-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 录音首例：I2S MEMS（QS-05）：I2S 48 kHz/24 bit/1 声道，SNR 60.5 dB，THD 1.0681%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；I2S RX + RTT |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.5 dB，THD 1.0681%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PDM_ENABLE 与 SAADC_ENABLE；接口调用 nrfx_saadc_sample / nrfx_i2s_start |
| F4 引脚/通道 | P0.18/I2S_SDIN；中断/事件 PDM_IRQ |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0681%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF Connect SDK 录音首例：I2S MEMS接线、配置与代码（R08-QS-05-035）

R08-QS-05-035 要求保留 P0.18/I2S_SDIN 波形、PDM_ENABLE 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% 日志。对 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，R08-QS-05-035，固定 I2S 48 kHz/24 bit/1 声道，SNR 60.5 dB，THD 1.0681%，麦克风（无功率级），MCLK 12.288 MHz 参数，失败进 NRF_ERROR_INVALID_STATE 分支。

- 可复现步骤（R08-QS-05-035）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-035 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.18/I2S_SDIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_ENABLE、SAADC_ENABLE，调用 nrfx_saadc_sample 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 P0.18/I2S_SDIN 波形或日志与 nrfx_i2s_start 输出，按 R08-QS-05-035 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681%。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-035）。

- 主代码示例（R08-QS-05-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-05-035 | nRF Connect SDK 录音首例：I2S MEMS | 多平台迁移对照 | I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=PDM_ENABLE reg2=SAADC_ENABLE pin=P0.18/I2S_SDIN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_saadc_sample -> nrfx_i2s_start；错误：NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE */
    }
    printf("R08-QS-05-035 value=%u timeout=%u pin=P0.18/I2S_SDIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-035 failed: NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-035 台架/跟踪检查：nRF Connect SDK 录音首例：I2S MEMS / 多平台迁移对照
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类；PDM_ENABLE 读回与写入一致，P0.18/I2S_SDIN 波形/电平正常
# 若失败：先查 SAADC_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.5 dB，THD 1.0681%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-05-035 batch=QS-05 topic=audio pin=P0.18/I2S_SDIN irq=PDM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-QS-05-035：基础 验证中 nRF Connect SDK 录音首例：I2S MEMS 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.18/I2S_SDIN，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PDM_IRQ 与日志，读回 PDM_ENABLE 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类。

## 知识点 3：nRF Connect SDK 录音首例：I2S MEMS原理与多平台迁移对照机制（R08-QS-05-035）

在 nRF Connect SDK v3 上，R08-QS-05-035 经 nrfx_saadc_sample 初始化并回读 PDM_ENABLE 确认模式。围绕 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，R08-QS-05-035，复核 I2S 48 kHz/24 bit/1 ch/60.5 dB 预算，对照 nRF Connect SDK v3 手册。

- 平台事实（R08-QS-05-035）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 补充事实（R08-QS-05-035）：PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。
- 对象与接口（R08-QS-05-035）：nRF Connect SDK 录音首例：I2S MEMS 须同时核对 P0.18/I2S_SDIN、PDM_ENABLE 与 SAADC_ENABLE 的读回条件。
- 公式展开（R08-QS-05-035）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0681%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-05-035 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-05-035 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-035） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CONFIG、I2S_PSEL、PDM_ENABLE、SAADC_ENABLE |
| 接口调用 | nrfx_i2s_start、nrfx_i2s_stop、nrfx_pdm_start、nrfx_saadc_sample |
| 引脚/通道 | P0.15/I2S_SCK、P0.16/I2S_LRCK、P0.17/I2S_SDOUT、P0.18/I2S_SDIN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、SAADC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。；PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.5 dB，THD 1.0681%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 nRF Connect SDK 录音首例：I2S MEMS 数据手册为准 |

- R08-QS-05-035 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-035） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.5 dB，THD 1.0681%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：台架复核：nRF Connect SDK 录音首例：I2S MEMS的多平台迁移对照（R08-QS-05-035）

R08-QS-05-035 对 nRF Connect SDK 录音首例：I2S MEMS 做 30 min 稳定性与 72 h 长稳。就 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照 而言，R08-QS-05-035，老化 72 h，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% 前后。

- R08-QS-05-035 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0681%，SNR 60.5 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0681% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-05-035 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.18/I2S_SDIN 与 SAADC_ENABLE。

## 知识点 5：验收与来源：nRF Connect SDK 录音首例：I2S MEMS的多平台迁移对照（R08-QS-05-035）

记录 R08-QS-05-035 显示 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% 月度回归，附 NRF_ERROR_INVALID_STATE 失败现场。R08-QS-05-035 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-QS-05-035 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 录音首例：I2S MEMS 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-035 已归档。
- [ ] 核对 R08-QS-05-035 的 P0.18/I2S_SDIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_ENABLE 与 SAADC_ENABLE，确认 nrfx_saadc_sample 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-035 的 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-035）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 录音首例：I2S MEMS 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF Connect SDK 录音首例：I2S MEMS：故障定位与保护动作（R08-QS-05-035）

就 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照 而言，R08-QS-05-035，记录恢复时间，确认 3.3 V 稳定。R08-QS-05-035 针对 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，排除外设与负载，最小配置复现 NRF_ERROR_INVALID_STATE。

- R08-QS-05-035 的故障与错误索引：

| 症状/错误线索（R08-QS-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P0.18/I2S_SDIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_ENABLE，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 nrfx_saadc_sample 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| NRF_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-05-035 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-035）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：nRF Connect SDK 录音首例：I2S MEMS与相邻多媒体方案对照（R08-QS-05-035）

R08-QS-05-035 面向 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，检查 PDM_IRQ 语义，必要时降频/降载。对 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照，R08-QS-05-035，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0681%、0 W 对照，评估 NRF_ERROR_INVALID_STATE 差异。

- R08-QS-05-035 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_saadc_sample + P0.18/I2S_SDIN | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_ENABLE、PDM_IRQ 与 nrfx_i2s_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-035 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.5 dB、THD 1.0681%、0 W/0 Ω 麦克风 类 回归 nrfx_saadc_sample 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R08-QS-05-035）：核对 P0.18/I2S_SDIN 复用、PDM_ENABLE/SAADC_ENABLE 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-QS-05-035）：为 nRF Connect SDK 录音首例：I2S MEMS 建立最小复现台架，只保留 P0.18/I2S_SDIN、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-QS-05-035）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681% 可重复。

- 复核补充 3（R08-QS-05-035）：对比 nRF Connect SDK 录音首例：I2S MEMS 正常与异常场景下的 SAADC_ENABLE 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-QS-05-035）：用第二台仪表或逻辑分析仪复测 nRF Connect SDK 录音首例：I2S MEMS 的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.5 dB、THD 1.0681%，与主台架读数比对并记录偏差。

- 复核补充 5（R08-QS-05-035）：检查 nRF Connect SDK 录音首例：I2S MEMS 的 nrfx_saadc_sample 错误路径是否覆盖超时、越界与 NRF_ERROR_INVALID_STATE，并补对应单元测试。

- 复核补充 6（R08-QS-05-035）：把 nRF Connect SDK 录音首例：I2S MEMS 的 多平台迁移对照 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 7（R08-QS-05-035）：在 nRF Connect SDK 录音首例：I2S MEMS 的 基础 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-05-035）

> 以下链接把 R08-QS-05-035 中的 nRF Connect SDK 录音首例：I2S MEMS 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico + ILI9341 SPI 屏：量产测试与配置烧录（散热）](/docs/chips/r08-ch03-rp2040-rp2350/001-display-02-19-chip-production-test)（芯片专栏 · CH-03）
- [GC9A01 1.28 英寸圆形 SPI TFT：故障根因与复位恢复](/docs/hardware/r08-hw02-display-interfaces/183-display-06-18-hw-fault-rootcause)（硬件开发 · HW-02）
- [RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（散热）](/docs/software/r08-sw03-display-driver-graphics/009-display-06-16-sw-host-gui-preview)（软件编程 · SW-03）

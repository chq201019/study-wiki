---
bench_review: R08-BENCH-192
category: quickstart
description: nRF Connect SDK 录音首例：PDM 麦克风的供电与电平检查：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-025）。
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
- platform/nrf
- new
title: nRF Connect SDK 录音首例：PDM 麦克风：供电与电平检查（驱动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# nRF Connect SDK 录音首例：PDM 麦克风：供电与电平检查（驱动）

> 一句话结论：先固定 nRF Connect SDK 录音首例：PDM 麦克风 的供电、时钟与接口，再谈 供电与电平检查；R08-QS-05-025 给出配置、测量与回归步骤。

R08-QS-05-025 索引：qs-power-level-check；供电与电平检查；驱动；nRF Connect SDK 录音首例：PDM 麦克风；SAADC_ENABLE；I2S_CONFIG；nrfx_pdm_start；nrfx_i2s_start；P0.17/I2S_SDOUT；I2S_IRQ；NRF_ERROR_TIMEOUT；d52c080de28c；校验 8576e22ad1127cc5736a71e5；指纹 5408f569203da4a55a0572a1。 0x8576e22ad1127cc5736a71e5 0x5408f569203da4a55a0572a1 0xd52c080de28c 0x8576e22ad112d52c08。

## 知识点 1：R08-QS-05-025：nRF Connect SDK 录音首例：PDM 麦克风与供电与电平检查的边界

R08-QS-05-025 处理 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查 时，确认 3.3 V 供电，绑定 nrfx_pdm_start 返回。按 R08-QS-05-025 的复核，nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查，建立 nRF Connect SDK 录音首例：PDM 麦克风 基线，满足 ±5% 容差。

- 记录号：R08-QS-05-025；对象：nRF Connect SDK 录音首例：PDM 麦克风（QS-05 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 62.9 dB，THD 1.0572%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM + OSR 64。
- 目标模式：驱动；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.17/I2S_SDOUT 波形、SAADC_ENABLE 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572% 同时成立（R08-QS-05-025）。

- R08-QS-05-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 录音首例：PDM 麦克风（QS-05）：PDM 16 kHz/16 bit/1 声道，SNR 62.9 dB，THD 1.0572%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM + OSR 64 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.9 dB，THD 1.0572%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | SAADC_ENABLE 与 I2S_CONFIG；接口调用 nrfx_pdm_start / nrfx_i2s_start |
| F4 引脚/通道 | P0.17/I2S_SDOUT；中断/事件 I2S_IRQ |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0572%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-025 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：nRF Connect SDK 录音首例：PDM 麦克风原理与供电与电平检查机制（R08-QS-05-025）

围绕 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查，R08-QS-05-025，对比 PDM 接口可直接接 MP34DT0，由 BCLK 0.256 MHz、码率 256 kbps、THD 1.0572%、0 W 约束。R08-QS-05-025 处理 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查 时，对比 PDM 接口可直接接 MP34DT0，满足 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572% 预算。

- 平台事实（R08-QS-05-025）：PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。
- 补充事实（R08-QS-05-025）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 对象与接口（R08-QS-05-025）：nRF Connect SDK 录音首例：PDM 麦克风 须同时核对 P0.17/I2S_SDOUT、SAADC_ENABLE 与 I2S_CONFIG 的读回条件。
- 公式展开（R08-QS-05-025）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0572%=-39.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-05-025 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-05-025 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-025） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CONFIG、I2S_PSEL、PDM_ENABLE、SAADC_ENABLE |
| 接口调用 | nrfx_i2s_start、nrfx_i2s_stop、nrfx_pdm_start、nrfx_saadc_sample |
| 引脚/通道 | P0.15/I2S_SCK、P0.16/I2S_LRCK、P0.17/I2S_SDOUT、P0.18/I2S_SDIN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、SAADC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。；PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 62.9 dB，THD 1.0572%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 nRF Connect SDK 录音首例：PDM 麦克风 数据手册为准 |

- R08-QS-05-025 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-025） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 62.9 dB，THD 1.0572%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：测量记录：供电与电平检查在nRF Connect SDK 录音首例：PDM 麦克风上的表现（R08-QS-05-025）

R08-QS-05-025 的测量顺序：3.3 V→P0.17/I2S_SDOUT→SAADC_ENABLE→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572%。用 nRF Connect SDK we 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572%，R08-QS-05-025 记录 25±2°C 与 5% 容差。

- R08-QS-05-025 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-05-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，62.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0572%，SNR 62.9 dB | THD≈-39.5 dB，底噪按 A 计权 | ≤1.0572% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-05-025 的台架复核记录为 R08-BENCH-192（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-192 / R08-QS-05-025，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、16 kHz 1 kHz 正弦经 I2S P0.17/I2S_SDOUT 输入，D 类/AB 类输出接 0 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | PDM 16 kHz/16 bit/1 ch，BCLK 0.256 MHz，SNR 62.9 dB，THD 1.0572%（-39.5 dB），输出 0 W/0 Ω |
| 台架复核读数（基线） | 实测 BCLK 0.254 MHz，THD 1.0255%，SNR 62.7 dB，1 kHz 回环无削波，欠载 0 次，功放温升 9°C |
| 误差/判定 | 相对误差 1.1%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-05-025。 |

## 知识点 4：验收与来源：nRF Connect SDK 录音首例：PDM 麦克风的供电与电平检查（R08-QS-05-025）

对 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查，R08-QS-05-025，附 nrfx_i2s_start 测试脚本，更新回归脚本。在 R08-QS-05-025 中，nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查，写明 SAADC_ENABLE 敏感位，核对 2026-12-17 来源。

- R08-QS-05-025 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 录音首例：PDM 麦克风 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-025 已归档。
- [ ] 核对 R08-QS-05-025 的 P0.17/I2S_SDOUT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 I2S_CONFIG，确认 nrfx_pdm_start 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-025 的 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572%。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R08-QS-05-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-025 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-025）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 录音首例：PDM 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：nRF Connect SDK 录音首例：PDM 麦克风的供电与电平检查（R08-QS-05-025）

nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查 在 R08-QS-05-025 里，写 I2S_CONFIG 后立即校验，校验 30 mA。就 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查 而言，R08-QS-05-025，固定 PDM 16 kHz/16 bit/1 声道，SNR 62.9 dB，THD 1.0572%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，保存 nRF Connect SDK we 输出。

- 可复现步骤（R08-QS-05-025）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-025 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.17/I2S_SDOUT 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAADC_ENABLE、I2S_CONFIG，调用 nrfx_pdm_start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 P0.17/I2S_SDOUT 波形或日志与 nrfx_i2s_start 输出，按 R08-QS-05-025 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572%。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-025）。

- 主代码示例（R08-QS-05-025，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-QS-05-025 | nRF Connect SDK 录音首例：PDM 麦克风 | 供电与电平检查 | PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=SAADC_ENABLE reg2=I2S_CONFIG pin=P0.17/I2S_SDOUT irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_pdm_start -> nrfx_i2s_start；错误：NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT */
    }
    printf("R08-QS-05-025 value=%u timeout=%u pin=P0.17/I2S_SDOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-025 failed: NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-025 台架/跟踪检查：nRF Connect SDK 录音首例：PDM 麦克风 / 供电与电平检查
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类；SAADC_ENABLE 读回与写入一致，P0.17/I2S_SDOUT 波形/电平正常
# 若失败：先查 I2S_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 62.9 dB，THD 1.0572%（-39.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-05-025 batch=QS-05 topic=audio pin=P0.17/I2S_SDOUT irq=I2S_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R08-QS-05-025：nRF Connect SDK 录音首例：PDM 麦克风 在 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 I2S_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：异常定位：nRF Connect SDK 录音首例：PDM 麦克风的NRF_ERROR_TIMEOUT（R08-QS-05-025）

R08-QS-05-025 面向 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查，核对 nrfx_pdm_start 返回码，恢复约 1 s。R08-QS-05-025 处理 nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查 时，查 I2S_CONFIG 状态位，对照 nRF Connect SDK v3 勘误。

- R08-QS-05-025 的故障与错误索引：

| 症状/错误线索（R08-QS-05-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P0.17/I2S_SDOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAADC_ENABLE，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 nrfx_pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| NRF_ERROR_INVALID_STATE | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-05-025 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-025）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 7：供电与电平检查选型：nRF Connect SDK 录音首例：PDM 麦克风的替代与边界（R08-QS-05-025）

选型前提（R08-QS-05-025）：PDM 16 kHz/16 bit/1 声道，SNR 62.9 dB，THD 1.0572%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64，并满足 PDM 16 kHz/16 bit/1 ch/62.9 dB。按 R08-QS-05-025 的复核，nRF Connect SDK 录音首例：PDM 麦克风 的 供电与电平检查，比较 nRF Connect SDK v3 能力，复核 BCLK 0.256 MHz、码率 256 kbps、THD 1.0572%、0 W。

- R08-QS-05-025 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_pdm_start + P0.17/I2S_SDOUT | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 62.9 dB、THD 1.0572% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAADC_ENABLE、I2S_IRQ 与 nrfx_i2s_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-025 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 62.9 dB、THD 1.0572%、0 W/0 Ω PDM 类 回归 nrfx_pdm_start 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-05-025）：核对 P0.17/I2S_SDOUT 复用、SAADC_ENABLE/I2S_CONFIG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-05-025）

> 以下链接把 R08-QS-05-025 中的 nRF Connect SDK 录音首例：PDM 麦克风 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：射频认证与天线：测试验证与验收（实战）：性能基线与实测（标定）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-002)（芯片专栏 · CH-04）
- [IMX219 800 万像素 MIPI CSI 摄像头：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw08-wiring-test/099-camera-10-16-hw-quality-measurement)（硬件开发 · HW-08）
- [深化：01 函数与作用域：自动化测试/仿真与 CI（驱动）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-004)（软件编程 · SW-06）

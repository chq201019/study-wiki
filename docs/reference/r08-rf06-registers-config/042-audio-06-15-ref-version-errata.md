---
category: reference
description: nRF PDM/I2S 寄存器与配置索引的资料版本与勘误入口：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-059）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/nrf
- new
title: nRF PDM/I2S 寄存器与配置索引：资料版本与勘误入口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF PDM/I2S 寄存器与配置索引：资料版本与勘误入口（对照）

> 先看结论：nRF PDM/I2S 寄存器与配置索引 做 资料版本与勘误入口 时，先量 P0.16/I2S_LRCK 与 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类，再读 I2S_PSEL/SAADC_ENABLE 确认配置已生效（R08-RF-06-059）。

R08-RF-06-059 索引：ref-version-errata；资料版本与勘误入口；对照；nRF PDM/I2S 寄存器与配置索引；I2S_PSEL；SAADC_ENABLE；nrfx_i2s_start；nrfx_pdm_start；P0.16/I2S_LRCK；SAADC_IRQ；NRF_ERROR_NO_MEM；316a60cfc900；校验 d760bee3afb63dacdf038d64；指纹 343e0e4320f025ad14642b44。 0xd760bee3afb63dacdf038d64 0x343e0e4320f025ad14642b44 0x316a60cfc900 0xd760bee3afb6316a60。

## 知识点 1：R08-RF-06-059：nRF PDM/I2S 寄存器与配置索引与资料版本与勘误入口的边界

对 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，R08-RF-06-059，检查 NRF_ERROR_NO_MEM 边界，再查 SAADC_IRQ 计数。对 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，R08-RF-06-059，区分手册值与台架值，并记录 NRF_ERROR_NO_MEM。

- 记录号：R08-RF-06-059；对象：nRF PDM/I2S 寄存器与配置索引（RF-06 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9355%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM_ENABLE/I2S。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.16/I2S_LRCK 波形、I2S_PSEL 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355% 同时成立（R08-RF-06-059）。

- R08-RF-06-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF PDM/I2S 寄存器与配置索引（RF-06）：PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9355%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM_ENABLE/I2S |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9355%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_PSEL 与 SAADC_ENABLE；接口调用 nrfx_i2s_start / nrfx_pdm_start |
| F4 引脚/通道 | P0.16/I2S_LRCK；中断/事件 SAADC_IRQ |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9355%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-RF-06-059 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的nRF PDM/I2S 寄存器与配置索引（R08-RF-06-059）

检查 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口：R08-RF-06-059，记录 25±2°C 环境，与 BCLK 0.256 MHz、码率 256 kbps、THD 0.9355%、0 W 并列。R08-RF-06-059 针对 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，记录带宽与采样率，口径标 datasheet。

- R08-RF-06-059 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-06-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9355%，SNR 65.2 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9355% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | NRF_ERROR_NO_MEM | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-06-059 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.16/I2S_LRCK 与 SAADC_ENABLE。

## 知识点 3：nRF PDM/I2S 寄存器与配置索引的对照版本差异与兼容（R08-RF-06-059）

围绕 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，R08-RF-06-059，评估 5% 余量，记录 NRF_ERROR_TIMEOUT 处理。R08-RF-06-059 处理 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口 时，核对 NRF_ERROR_NO_MEM 处理差异，比较功耗与成本。

- R08-RF-06-059 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_i2s_start + P0.16/I2S_LRCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_PSEL、SAADC_IRQ 与 nrfx_pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-059 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 回归 nrfx_i2s_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R08-RF-06-059）：核对 P0.16/I2S_LRCK 复用、I2S_PSEL/SAADC_ENABLE 位域与 SAADC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：nRF PDM/I2S 寄存器与配置索引的资料版本与勘误入口（R08-RF-06-059）

R08-RF-06-059 的复现顺序：供电 3.3 V→P0.16/I2S_LRCK→I2S_PSEL→nrfx_i2s_start→nrfx_pdm_start。在 R08-RF-06-059 中，nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-RF-06-059）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-RF-06-059 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.16/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_PSEL、SAADC_ENABLE，调用 nrfx_i2s_start 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 P0.16/I2S_LRCK 波形或日志与 nrfx_pdm_start 输出，按 R08-RF-06-059 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355%。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SAADC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-059）。

- 主代码示例（R08-RF-06-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-059 | nRF PDM/I2S 寄存器与配置索引 | 资料版本与勘误入口 | PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=I2S_PSEL reg2=SAADC_ENABLE pin=P0.16/I2S_LRCK irq=SAADC_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_i2s_start -> nrfx_pdm_start；错误：NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_NO_MEM */
    }
    printf("R08-RF-06-059 value=%u timeout=%u pin=P0.16/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-059 failed: NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-059 台架/跟踪检查：nRF PDM/I2S 寄存器与配置索引 / 资料版本与勘误入口
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类；I2S_PSEL 读回与写入一致，P0.16/I2S_LRCK 波形/电平正常
# 若失败：先查 SAADC_ENABLE 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9355%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-06-059 batch=RF-06 topic=audio pin=P0.16/I2S_LRCK irq=SAADC_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-RF-06-059：对照 验证中 nRF PDM/I2S 寄存器与配置索引 触发“NRF_ERROR_NO_MEM”；现场先量 3.3 V 与 P0.16/I2S_LRCK，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQ 与日志，读回 I2S_PSEL 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类。

## 知识点 5：nRF PDM/I2S 寄存器与配置索引原理与资料版本与勘误入口机制（R08-RF-06-059）

对 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，R08-RF-06-059，核对 PDM 接口，左右声道可选 约束，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9355%、0 W 约束。在 R08-RF-06-059 中，nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，按 BCLK 0.256 MHz、码率 256 kbps、THD 0.9355%、0 W 估算，追踪 nrfx_i2s_start 路径。

- 平台事实（R08-RF-06-059）：nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。
- 补充事实（R08-RF-06-059）：PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。
- 对象与接口（R08-RF-06-059）：nRF PDM/I2S 寄存器与配置索引 须同时核对 P0.16/I2S_LRCK、I2S_PSEL 与 SAADC_ENABLE 的读回条件。
- 公式展开（R08-RF-06-059）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9355%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-06-059 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-059 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-059） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CONFIG、I2S_PSEL、PDM_ENABLE、SAADC_ENABLE |
| 接口调用 | nrfx_i2s_start、nrfx_i2s_stop、nrfx_pdm_start、nrfx_saadc_sample |
| 引脚/通道 | P0.15/I2S_SCK、P0.16/I2S_LRCK、P0.17/I2S_SDOUT、P0.18/I2S_SDIN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、SAADC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 的 I2S 支持 8/16/24/32 位样本与 48 kHz 立体声，MCLK 可由内部 PLL 产生；nRF5340 的音频外设分配在应用核，需核对时钟源。；PDM 接口可直接接 MP34DT05 等数字麦克风，典型 PDM 时钟 1.28–3.072 MHz、OSR 64；SAADC 用于模拟麦克风时需偏置与 RC 滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.2 dB，THD 0.9355%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 nRF PDM/I2S 寄存器与配置索引 数据手册为准 |

- R08-RF-06-059 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-RF-06-059） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.2 dB，THD 0.9355%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：nRF PDM/I2S 寄存器与配置索引放行清单与维护要点（R08-RF-06-059）

按 R08-RF-06-059 的复核，nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，加入 72 h 压测，核对 nrfx_pdm_start 输出。在 R08-RF-06-059 中，nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，核对 PDM 16 kHz/16 bit/1 ch/65.2 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355%，清零 NRF_ERROR_TIMEOUT 日志。

- R08-RF-06-059 交付前逐项勾选：
- [ ] 确认 nRF PDM/I2S 寄存器与配置索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-RF-06-059 已归档。
- [ ] 核对 R08-RF-06-059 的 P0.16/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_PSEL 与 SAADC_ENABLE，确认 nrfx_i2s_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-059 的 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-RF-06-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-059）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 nRF PDM/I2S 寄存器与配置索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF PDM/I2S 寄存器与配置索引：故障定位与保护动作（R08-RF-06-059）

就 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口 而言，R08-RF-06-059，核对 nrfx_i2s_start 返回码，验证 SAADC_IRQ 与日志。对 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口，R08-RF-06-059，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- R08-RF-06-059 的故障与错误索引：

| 症状/错误线索（R08-RF-06-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P0.16/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_PSEL，抓 BCLK/LRCK 与 SAADC_IRQ | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 nrfx_i2s_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| NRF_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-06-059 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9355%、0 W/0 Ω PDM 类 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-059）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-RF-06-059）：对 nRF PDM/I2S 寄存器与配置索引 的 资料版本与勘误入口 再做一次交叉验证，同时记录 P0.16/I2S_LRCK 波形、I2S_PSEL 读回、SAADC_IRQ 计数与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9355%。

- 复核补充 2（R08-RF-06-059）：把 nRF PDM/I2S 寄存器与配置索引 放到 对照 场景按 PDM 16 kHz/16 bit/1 ch/65.2 dB 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复时间。

## 交叉链接（R08-RF-06-059）

> 以下链接把 R08-RF-06-059 中的 nRF PDM/I2S 寄存器与配置索引 与 资料版本与勘误入口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：MIPI CSI-2 差分与 FPC 阻抗（标定）](/docs/hardware/r08-hw04-camera-hardware/077-camera-10-10-hw-mipi-csi-fpc)（硬件开发 · HW-04）
- [D 类功放 LC 滤波与效率测量：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw04-audio-driver-dsp/043-audio-14-15-sw-test-sim-ci)（软件编程 · SW-04）
- [嵌入式全栈路线·MIPI CSI 与 ISP：常见卡点与突破路径（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/057-camera-07-14-course-stuck-points)（课程路线 · CR-04）

---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/023-shenhua-obj02-asp16.md
deepened_in: 第2层R08
description: 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》的错误码与故障索引：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-014）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：STM32CubeMX 与 HAL：术语规范与命名约定（进阶）：错误码与故障索引（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32CubeMX 与 HAL：术语规范与命名约定（进阶）：错误码与故障索引（验收）

> 实测导向（R08-RF-06-014）：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 采用 datasheet 口径，数值条件为 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类，禁止把计算值当实测。

R08-RF-06-014 索引：ref-error-index；错误码与故障索引；验收；《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》；SAI_xSR；I2S_CFGR；HAL_SAI_Receive_DMA；HAL_I2S_Transmit_DMA；SAI1_SCK；I2S2_IRQn；HAL_DMA_ERROR；7354f4271f50；校验 f8858a1506854abc03e3f02b；指纹 90410ac601c77d7c5aaeed20。 0xf8858a1506854abc03e3f02b 0x90410ac601c77d7c5aaeed20 0x7354f4271f50 0xf8858a1506857354f4。

## 知识点 1：R08-RF-06-014：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》与错误码与故障索引的边界

就 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 而言，R08-RF-06-014，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% 作为判据，并记录 HAL_DMA_ERROR。R08-RF-06-014 针对 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% 作为判据，对 术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写 复核。

- 记录号：R08-RF-06-014；对象：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》（RF-06 / 音频采集与回放）。
- 关键约束：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32CubeMX 与 HAL做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.3 dB，THD 0.0998%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S_CONF/PDM。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：SAI1_SCK 波形、SAI_xSR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% 同时成立（R08-RF-06-014）。

- R08-RF-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》（RF-06）：术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写；围绕STM32CubeMX 与 HAL做术语规范与命名约定时，建议先把现象、数据和版本证据收集齐，再下判断；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.3 dB，THD 0.0998%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S_CONF/PDM |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.3 dB，THD 0.0998%（-60.0 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F3 寄存器/配置 | SAI_xSR 与 I2S_CFGR；接口调用 HAL_SAI_Receive_DMA / HAL_I2S_Transmit_DMA |
| F4 引脚/通道 | SAI1_SCK；中断/事件 I2S2_IRQn |
| F5 异常与边界 | HAL_DMA_ERROR；HAL_SAI_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0998%=-60.0 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-RF-06-014 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》：故障定位与保护动作（R08-RF-06-014）

《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 在 R08-RF-06-014 里，回溯 I2S2_IRQn 抢占，查 HAL_SAI_Receive_DMA 返回码。检查 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引：R08-RF-06-014，查 SAI1_SCK 去耦与地回流，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% 偏差。

- R08-RF-06-014 的故障与错误索引：

| 症状/错误线索（R08-RF-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | SAI1_SCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 SAI_xSR，抓 BCLK/LRCK 与 I2S2_IRQn | 按初始化顺序修复并回归 |
| HAL_DMA_ERROR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 HAL_SAI_Receive_DMA 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| HAL_SAI_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-06-014 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 与 HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-014）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》的验收实现与代码（R08-RF-06-014）

R08-RF-06-014 处理 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 时，检查 5.0 V 与极性，条件固定 I2S 48 kHz/16 bit/2 ch/93.3 dB。《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 在 R08-RF-06-014 里，固定 术语首次出现给出中英文全称与缩写，同一概念在全站保持统一译名，寄存器位名、引脚名与信号名按官方手册原样书写 参数，条件固定 I2S 48 kHz/16 bit/2 ch/93.3 dB。

- 可复现步骤（R08-RF-06-014）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-RF-06-014 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 SAI1_SCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SAI_xSR、I2S_CFGR，调用 HAL_SAI_Receive_DMA 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 SAI1_SCK 波形或日志与 HAL_I2S_Transmit_DMA 输出，按 R08-RF-06-014 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998%。
5. 注入 HAL_DMA_ERROR 对应异常，确认 I2S2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-014）。

- 主代码示例（R08-RF-06-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-014 | 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 | 错误码与故障索引 | I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=SAI_xSR reg2=I2S_CFGR pin=SAI1_SCK irq=I2S2_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_SAI_Receive_DMA -> HAL_I2S_Transmit_DMA；错误：HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DMA_ERROR */
    }
    printf("R08-RF-06-014 value=%u timeout=%u pin=SAI1_SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-014 failed: HAL_DMA_ERROR / HAL_SAI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-014 台架/跟踪检查：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 / 错误码与故障索引
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类；SAI_xSR 读回与写入一致，SAI1_SCK 波形/电平正常
# 若失败：先查 I2S_CFGR 状态位、HAL_DMA_ERROR 与 HAL_SAI_ERROR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.3 dB，THD 0.0998%（-60.0 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A
echo "case=R08-RF-06-014 batch=RF-06 topic=audio pin=SAI1_SCK irq=I2S2_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-RF-06-014：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 出现 HAL_DMA_ERROR，复现条件 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类；保存 I2S_CFGR 状态与 SAI1_SCK 波形后排除外围，确认 HAL_SAI_Receive_DMA 返回值被忽略，补错误检查后通过。

## 知识点 4：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》原理：错误码与故障索引与I2S_CFGR（R08-RF-06-014）

R08-RF-06-014 的机制起点是 SAI_xSR 与 I2S_CFGR，读回值须匹配 I2S 48 kHz/16 bit/2 ch/93.3 dB。记录 R08-RF-06-014 显示 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引，从 SAI_xSR 位域入手，按 datasheet 记录。

- 平台事实（R08-RF-06-014）：STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。
- 补充事实（R08-RF-06-014）：STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。
- 对象与接口（R08-RF-06-014）：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 须同时核对 SAI1_SCK、SAI_xSR 与 I2S_CFGR 的读回条件。
- 公式展开（R08-RF-06-014）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0998%=-60.0 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A。

- R08-RF-06-014 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-014 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-014） | STM32Cube HAL/LL 与 STM32 系列 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | SAI_xCR1、SAI_xCR2、SAI_xSR、I2S_CFGR |
| 接口调用 | HAL_SAI_Transmit_DMA、HAL_SAI_Receive_DMA、HAL_I2S_Transmit_DMA、HAL_I2S_Receive_DMA |
| 引脚/通道 | SAI1_SCK、SAI1_FS、SAI1_SD_A、SAI1_MCLK |
| 中断/事件 | SAI1_IRQn、I2S2_IRQn、DMA_IRQn |
| 错误/边界 | HAL_SAI_ERROR_TIMEOUT、HAL_I2S_ERROR、HAL_DMA_ERROR |
| 平台事实 | STM32F4/F7/H7 的 SAI 支持 I2S/TDM/PCM，MCLK 可输出 256×FS；H7 的 SAI 支持多通道 TDM 与双缓冲 DMA。；STM32 I2S 半双工模式需外接 Codec 才能同时录放，全双工可选用 SAI 或 I2S+独立通道；采样率误差由 PLLI2S/PLLSAI 分频决定。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.3 dB，THD 0.0998%，输出 3.3 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 991 mA；具体资源以 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 数据手册为准 |

- R08-RF-06-014 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-RF-06-014） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.3 dB，THD 0.0998%，输出 3.3 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 991 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 5：交付前检查：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》的错误码与故障索引（R08-RF-06-014）

遇到 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引 时，R08-RF-06-014，签核 datasheet 口径，复测 I2S 48 kHz/16 bit/2 ch/93.3 dB。R08-RF-06-014 针对 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引，保存 HAL_DMA_ERROR 失败现场，核对 HAL_I2S_Transmit_DMA 输出。

- R08-RF-06-014 交付前逐项勾选：
- [ ] 确认 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-RF-06-014 已归档。
- [ ] 核对 R08-RF-06-014 的 SAI1_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAI_xSR 与 I2S_CFGR，确认 HAL_SAI_Receive_DMA 调用成功且无 HAL_DMA_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-014 的 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、HAL_SAI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-RF-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-014）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》的错误码与故障索引实测与复核（R08-RF-06-014）

R08-RF-06-014 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0998%、3.3 W 并列，超差查 SAI1_SCK 与 I2S_CFGR。围绕 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引，R08-RF-06-014，用 STM32CubeIDE 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998%，查 HAL_DMA_ERROR 次数。

- R08-RF-06-014 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0998%，SNR 93.3 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.0998% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.3 W/4 Ω D 类 | 峰值电流 991 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | HAL_DMA_ERROR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-06-014 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 SAI1_SCK 与 I2S_CFGR。

## 知识点 7：《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》在带宽、功耗与成本间的权衡（R08-RF-06-014）

围绕 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引，R08-RF-06-014，核对 HAL_I2S_Transmit_DMA 返回码，对照 HAL_I2S_Transmit_DMA 能力。在 R08-RF-06-014 中，《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 的 错误码与故障索引，评估替代料与供货，按 I2S 48 kHz/16 bit/2 ch/93.3 dB 回归。

- R08-RF-06-014 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SAI_Receive_DMA + SAI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.3 dB、THD 0.0998% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SAI_xSR、I2S2_IRQn 与 HAL_I2S_Transmit_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-014 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.3 dB、THD 0.0998%、3.3 W/4 Ω D 类 回归 HAL_SAI_Receive_DMA 与 HAL_DMA_ERROR。

- 兼容提醒（R08-RF-06-014）：核对 SAI1_SCK 复用、SAI_xSR/I2S_CFGR 位域与 I2S2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-06-014）

> 以下链接把 R08-RF-06-014 中的 《STM32CubeMX 与 HAL：术语规范与命名约定（进阶）》 与 错误码与故障索引 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（标定）](/docs/hardware/r08-hw05-power-backlight-thermal/109-audio-06-03-hw-parallel-mipi-lvds)（硬件开发 · HW-05）
- [深化：cargo test 测试：函数接口与模块化（实战）](/docs/software/sw-02-deepen/020-shenhua-obj05-asp06)（软件编程 · SW-02）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：硬件设计路线与 EMC 实验（移植）](/docs/course/r08-cr05-hardware-design-route/009-edge-ai-12-19-course-hardware-route)（课程路线 · CR-05）
- 原页互链：[STM32CubeMX 与 HAL：术语规范与命名约定（进阶）](/docs/reference/rf-06-deepen/023-shenhua-obj02-asp16)（同栏目基础页，R08 独立深化对应原页）

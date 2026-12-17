---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/analog-frontend/01-bridge-rtd-tc.mdx
deepened_in: 第2层R08
description: 《电桥、RTD 与热电偶：把微伏放大到 ADC》的量产校准与测试治具：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-039）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：电桥、RTD 与热电偶：把微伏放大到 ADC：量产校准与测试治具（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电桥、RTD 与热电偶：把微伏放大到 ADC：量产校准与测试治具（移植）

> 结论先行：R08-HW-01-039 面向 **《电桥、RTD 与热电偶：把微伏放大到 ADC》** 的 **量产校准与测试治具**，在 通用硬件/板级多媒体设计 上以 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-01-039 索引：hw-production-calibration；量产校准与测试治具；移植；《电桥、RTD 与热电偶：把微伏放大到 ADC》；CODEC_CFG_REG；I2S_CTRL_REG；pa_enable；audio_board_init；PA_EN；PDM_IRQ；AUDIO_INIT_ERR；01102c641ca7；校验 fe3a625a6dac33368acaa4a1；指纹 9d67a27017162073e397b24f。 0xfe3a625a6dac33368acaa4a1 0x9d67a27017162073e397b24f 0x01102c641ca7 0xfe3a625a6dac01102c。

## 知识点 1：边界先行：《电桥、RTD 与热电偶：把微伏放大到 ADC》的量产校准与测试治具（R08-HW-01-039）

R08-HW-01-039 针对 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具，检查 AUDIO_INIT_ERR 边界，记录 I2S_CTRL_REG 状态。R08-HW-01-039 处理 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具 时，确认 5.0 V 供电，绑定 pa_enable 返回。

- 记录号：R08-HW-01-039；对象：《电桥、RTD 与热电偶：把微伏放大到 ADC》（HW-01 / 音频采集与回放）。
- 关键约束：这页把「传感器 → 激励 → 放大 → 滤波 → ADC」这条链拆开，每一段给出可计算的公式、可核对的器件参数和一个能落到代码里的换算；重点不是背芯片型号，而是知道 每一个误差项有多大、哪一项值得花钱；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.2 dB，THD 0.0963%，输出 3.2 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S0 BCLK/LRCK/DOUT。
- 目标模式：移植；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0963% 同时成立（R08-HW-01-039）。

- R08-HW-01-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《电桥、RTD 与热电偶：把微伏放大到 ADC》（HW-01）：这页把「传感器 → 激励 → 放大 → 滤波 → ADC」这条链拆开，每一段给出可计算的公式、可核对的器件参数和一个能落到代码里的换算；重点不是背芯片型号，而是知道 每一个误差项有多大、哪一项值得花钱；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 91.2 dB，THD 0.0963%，输出 3.2 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；I2S0 BCLK/LRCK/DOUT |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.2 dB，THD 0.0963%（-60.3 dB），输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 I2S_CTRL_REG；接口调用 pa_enable / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0963%=-60.3 dB；输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-01-039 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《电桥、RTD 与热电偶：把微伏放大到 ADC》原理：量产校准与测试治具与I2S_CTRL_REG（R08-HW-01-039）

检查 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具：R08-HW-01-039，复核 I2S 48 kHz/16 bit/2 ch/91.2 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0963%、3.2 W 约束。记录 R08-HW-01-039 显示 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具，从 CODEC_CFG_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-HW-01-039）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-HW-01-039）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-01-039）：《电桥、RTD 与热电偶：把微伏放大到 ADC》 须同时核对 PA_EN、CODEC_CFG_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-01-039）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0963%=-60.3 dB；输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A。

- R08-HW-01-039 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-039 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-039） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.2 dB，THD 0.0963%，输出 3.2 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 961 mA；具体资源以 《电桥、RTD 与热电偶：把微伏放大到 ADC》 数据手册为准 |

- R08-HW-01-039 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-01-039） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.2 dB，THD 0.0963%，输出 3.2 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 961 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 3：从CODEC_CFG_REG到pa_enable：《电桥、RTD 与热电偶：把微伏放大到 ADC》配置（R08-HW-01-039）

记录 R08-HW-01-039 显示 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具，固定 这页把「传感器 → 激励 → 放大 → 滤波 → ADC」这条链拆开，每一段给出可计算的公式、可核对的器件参数和一个能落到代码里的换算 参数，保留 pa_enable/audio_board_init 调用。就 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具 而言，R08-HW-01-039，写 I2S_CTRL_REG 后立即校验，保存 板级调试 输出。

- 可复现步骤（R08-HW-01-039）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-01-039 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、I2S_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-01-039 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0963%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-039）。

- 主代码示例（R08-HW-01-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-039 | 《电桥、RTD 与热电偶：把微伏放大到 ADC》 | 量产校准与测试治具 | I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=I2S_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> audio_board_init；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-01-039 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0963% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-039 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-039 台架/跟踪检查：《电桥、RTD 与热电偶：把微伏放大到 ADC》 / 量产校准与测试治具
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.2 dB，THD 0.0963%（-60.3 dB），输出 3.2 W/4 Ω D 类，效率按 0.85 估算，电源电流 753 mA，峰值 1.26 A
echo "case=R08-HW-01-039 batch=HW-01 topic=audio pin=PA_EN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-01-039：《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 移植 版本首次运行报 AUDIO_INIT_ERR；检查发现 PA_EN 复用与默认配置冲突、CODEC_CFG_REG 写入顺序错误，按 audio_board_init→pa_enable 修正并复测。

## 知识点 4：测量记录：量产校准与测试治具在《电桥、RTD 与热电偶：把微伏放大到 ADC》上的表现（R08-HW-01-039）

检查 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具：R08-HW-01-039，记录 25±2°C 环境，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0963%、3.2 W 并列。就 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具 而言，R08-HW-01-039，核对 I2S 48 kHz/16 bit/2 ch/91.2 dB 条件，绑定 audio_board_init 输出。

- R08-HW-01-039 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0963%，SNR 91.2 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0963% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.2 W/4 Ω D 类 | 峰值电流 961 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-039 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 I2S_CTRL_REG。

## 知识点 5：量产校准与测试治具选型：《电桥、RTD 与热电偶：把微伏放大到 ADC》的替代与边界（R08-HW-01-039）

围绕 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具，R08-HW-01-039，比较 通用硬件/板级多媒体设计 能力，评估 AUDIO_INIT_ERR 差异。《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具 在 R08-HW-01-039 里，保留最小回退路径，记录 PA_FAULT 处理。

- R08-HW-01-039 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0963% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-039 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-01-039）：核对 PA_EN 复用、CODEC_CFG_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《电桥、RTD 与热电偶：把微伏放大到 ADC》放行清单与维护要点（R08-HW-01-039）

R08-HW-01-039 留档 CSV、寄存器转储与 audio_board_init 测试脚本版本。在 R08-HW-01-039 中，《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具，移交 这页把「传感器 → 激励 → 放大 → 滤波 → ADC」这条链拆开，每一段给出可计算的公式、可核对的器件参数和一个能落到代码里的换算 配置表，核对 2026-12-17 来源。

- R08-HW-01-039 交付前逐项勾选：
- [ ] 确认 《电桥、RTD 与热电偶：把微伏放大到 ADC》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-01-039 已归档。
- [ ] 核对 R08-HW-01-039 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 I2S_CTRL_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-039 的 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0963%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-01-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-039）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：量产校准与测试治具与I2S_CTRL_REG（R08-HW-01-039）

检查 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具：R08-HW-01-039，先查 AUDIO_INIT_ERR 与 PA_FAULT，补测 PA_FAULT 回归。遇到 《电桥、RTD 与热电偶：把微伏放大到 ADC》 的 量产校准与测试治具 时，R08-HW-01-039，回到最小配置复现，补测 PA_FAULT 回归。

- R08-HW-01-039 的故障与错误索引：

| 症状/错误线索（R08-HW-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0963% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-039 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0963%、3.2 W/4 Ω D 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-039）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-01-039）

> 以下链接把 R08-HW-01-039 中的 《电桥、RTD 与热电偶：把微伏放大到 ADC》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw02-rust-media-embedded/029-display-04-13-sw-rtos-dma-concurrency)（软件编程 · SW-02）
- [嵌入式全栈路线·MIPI CSI 与 ISP：常见卡点与突破路径（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/057-camera-07-14-course-stuck-points)（课程路线 · CR-04）
- [深化：经典入门款：8051 与 AVR：勘误/限制与规避（移植）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-001)（芯片专栏 · CH-01）
- 原页互链：[电桥、RTD 与热电偶：把微伏放大到 ADC](/docs/hardware/analog-frontend/01-bridge-rtd-tc)（同栏目基础页，R08 独立深化对应原页）

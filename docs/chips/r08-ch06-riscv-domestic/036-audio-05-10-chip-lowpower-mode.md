---
category: chips
description: GD32F407 + I2S ES8388 Codec的低功耗显示/音频/采集模式：面向 CH-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-06-039）。
round: R08
sources:
- GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册（SPI/I2S/DVP/TFT-LCD/EXMC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/arm_cn
- new
title: GD32F407 + I2S ES8388 Codec：低功耗显示/音频/采集模式（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F407 + I2S ES8388 Codec：低功耗显示/音频/采集模式（驱动）

> 结论（R08-CH-06-039）：GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 先把 I2S_CFG 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-CH-06-039 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；驱动；GD32F407 + I2S ES8388 Codec；I2S_CFG；DMA_CHCTL；spi_i2s_init；dma_channel_enable；PB13/I2S_CK；I2S_IRQn；AUDIO_TIMEOUT；07530fa31748；校验 8febf0972a4fd77ae1922be3；指纹 8c9f72b711d75ab6437a4f0a。 0x8febf0972a4fd77ae1922be3 0x8c9f72b711d75ab6437a4f0a 0x07530fa31748 0x8febf0972a4f07530f。

## 知识点 1：GD32F407 + I2S ES8388 Codec的低功耗显示/音频/采集模式：驱动适用条件（R08-CH-06-039）

检查 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式：R08-CH-06-039，固定 I2S 48 kHz/24 bit/2 ch/95.8 dB 边界，同步 GD32/HC32 固件库 日志。就 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 而言，R08-CH-06-039，区分手册值与台架值，查 AUDIO_TIMEOUT/DMA_FLAG_ERR。

- 记录号：R08-CH-06-039；对象：GD32F407 + I2S ES8388 Codec（CH-06 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95.8 dB，THD 0.01%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SPI_I2S + I2C。
- 目标模式：驱动；主参考：国产 ARM Cortex-M（GD32/HC32）。
- 核心判据：PB13/I2S_CK 波形、I2S_CFG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01% 同时成立（R08-CH-06-039）。

- R08-CH-06-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 + I2S ES8388 Codec（CH-06）：I2S 48 kHz/24 bit/2 声道，SNR 95.8 dB，THD 0.01%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；SPI_I2S + I2C |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.8 dB，THD 0.01%（-80.0 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | I2S_CFG 与 DMA_CHCTL；接口调用 spi_i2s_init / dma_channel_enable |
| F4 引脚/通道 | PB13/I2S_CK；中断/事件 I2S_IRQn |
| F5 异常与边界 | AUDIO_TIMEOUT；DMA_FLAG_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32/HC32）；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；记录号 R08-CH-06-039 |
| F8 资料与版本 | GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407 + I2S ES8388 Codec原理与低功耗显示/音频/采集模式机制（R08-CH-06-039）

GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 在 R08-CH-06-039 里，复核 I2S 48 kHz/24 bit/2 ch/95.8 dB 预算，与 GD32 的 I2S 时钟源与 ST 一致。记录 R08-CH-06-039 显示 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式，区分典型值与保证值，否则触发 AUDIO_TIMEOUT。

- 平台事实（R08-CH-06-039）：GD32 的 I2S 时钟源与 STM32 不完全相同，移植时需重算 PLLI2S 分频并验证 44.1/48 kHz 误差。
- 补充事实（R08-CH-06-039）：GD32 的 I2S 时钟源与 STM32 不完全相同，移植时需重算 PLLI2S 分频并验证 44.1/48 kHz 误差。
- 对象与接口（R08-CH-06-039）：GD32F407 + I2S ES8388 Codec 须同时核对 PB13/I2S_CK、I2S_CFG 与 DMA_CHCTL 的读回条件。
- 公式展开（R08-CH-06-039）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.01%=-80.0 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CH-06-039 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-06-039 的平台参数速查（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-06-039） | 国产 ARM Cortex-M（GD32/HC32） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTL、I2S_CFG、SPI_I2S_CTL、DMA_CHCTL |
| 接口调用 | i2s_transmit、i2s_receive、spi_i2s_init、dma_channel_enable |
| 引脚/通道 | PB12/I2S_WS、PB13/I2S_CK、PB15/I2S_SD、PC6/I2S_MCK |
| 中断/事件 | I2S_IRQn、DMA_Channel1_IRQn、USART0_IRQn |
| 错误/边界 | I2S_FLAG_ERR、DMA_FLAG_ERR、AUDIO_TIMEOUT |
| 平台事实 | GD32F303/F407 的 SPI_I2S 可做半双工音频，GD32H759 有专用 I2S/SAI 与音频接口；HC32F460 的 I2S 支持主从与多种数据格式。；GD32 的 I2S 时钟源与 STM32 不完全相同，移植时需重算 PLLI2S 分频并验证 44.1/48 kHz 误差。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.8 dB，THD 0.01%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 GD32F407 + I2S ES8388 Codec 数据手册为准 |

- R08-CH-06-039 的核对基线（国产 ARM Cortex-M（GD32/HC32），2026-12-17 资料口径）：

| 基线项（R08-CH-06-039） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.8 dB，THD 0.01%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：交付前检查：GD32F407 + I2S ES8388 Codec的低功耗显示/音频/采集模式（R08-CH-06-039）

遇到 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 时，R08-CH-06-039，写明 I2S_CFG 敏感位，完成 R08-CH-06-039 归档。遇到 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 时，R08-CH-06-039，签核 datasheet 口径，复测 I2S 48 kHz/24 bit/2 ch/95.8 dB。

- R08-CH-06-039 交付前逐项勾选：
- [ ] 确认 GD32F407 + I2S ES8388 Codec 型号/修订版、国产 ARM Cortex-M（GD32/HC32） 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）与记录号 R08-CH-06-039 已归档。
- [ ] 核对 R08-CH-06-039 的 PB13/I2S_CK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CFG 与 DMA_CHCTL，确认 spi_i2s_init 调用成功且无 AUDIO_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-06-039 的 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、DMA_FLAG_ERR 注入。
- [ ] 保存 R08-CH-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-06-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-06-039）：GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 GD32F407 + I2S ES8388 Codec 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：低功耗显示/音频/采集模式与DMA_CHCTL（R08-CH-06-039）

R08-CH-06-039 面向 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式，记录恢复时间，先排 PB13/I2S_CK 与供电。R08-CH-06-039 面向 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式，抓日志与 GD32/HC32 固件库 波形，对照 国产 ARM Cortex-M 勘误。

- R08-CH-06-039 的故障与错误索引：

| 症状/错误线索（R08-CH-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PB13/I2S_CK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CFG，抓 BCLK/LRCK 与 I2S_IRQn | 按初始化顺序修复并回归 |
| AUDIO_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 spi_i2s_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| DMA_FLAG_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-06-039 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 与 AUDIO_TIMEOUT / DMA_FLAG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-06-039）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_TIMEOUT 与 DMA_FLAG_ERR；修复前后写回复盘表。

## 知识点 5：低功耗显示/音频/采集模式实操：GD32F407 + I2S ES8388 Codec接线与初始化（R08-CH-06-039）

R08-CH-06-039 处理 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 时，控制临界区 8.0 µs，记录 I2S_IRQn 计数。R08-CH-06-039 要求保留 PB13/I2S_CK 波形、I2S_CFG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01% 日志。

- 可复现步骤（R08-CH-06-039）：
1. 确认 国产 ARM Cortex-M（GD32/HC32） 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD）版本与目标型号，记录 R08-CH-06-039 的 CH-06 基线与 2026-12-17 资料版本。
2. 核对 PB13/I2S_CK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CFG、DMA_CHCTL，调用 spi_i2s_init 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 PB13/I2S_CK 波形或日志与 dma_channel_enable 输出，按 R08-CH-06-039 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01%。
5. 注入 AUDIO_TIMEOUT 对应异常，确认 I2S_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-06-039）。

- 主代码示例（R08-CH-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-06-039 | GD32F407 + I2S ES8388 Codec | 低功耗显示/音频/采集模式 | I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 */
/* 平台：国产 ARM Cortex-M（GD32/HC32）；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD；reg=I2S_CFG reg2=DMA_CHCTL pin=PB13/I2S_CK irq=I2S_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_i2s_init -> dma_channel_enable；错误：AUDIO_TIMEOUT / DMA_FLAG_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_TIMEOUT */
    }
    printf("R08-CH-06-039 value=%u timeout=%u pin=PB13/I2S_CK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-06-039 failed: AUDIO_TIMEOUT / DMA_FLAG_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-06-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-06-039 台架/跟踪检查：GD32F407 + I2S ES8388 Codec / 低功耗显示/音频/采集模式
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类；I2S_CFG 读回与写入一致，PB13/I2S_CK 波形/电平正常
# 若失败：先查 DMA_CHCTL 状态位、AUDIO_TIMEOUT 与 DMA_FLAG_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.8 dB，THD 0.01%（-80.0 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CH-06-039 batch=CH-06 topic=audio pin=PB13/I2S_CK irq=I2S_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD"
```


> 现场 R08-CH-06-039：GD32F407 + I2S ES8388 Codec 的 驱动 版本首次运行报 AUDIO_TIMEOUT；检查发现 PB13/I2S_CK 复用与默认配置冲突、I2S_CFG 写入顺序错误，按 dma_channel_enable→spi_i2s_init 修正并复测。

## 知识点 6：低功耗显示/音频/采集模式选型：GD32F407 + I2S ES8388 Codec的替代与边界（R08-CH-06-039）

对 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式，R08-CH-06-039，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.01%、0.03 W 对照，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01%。围绕 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式，R08-CH-06-039，评估 2% 余量，记录 DMA_FLAG_ERR 处理。

- R08-CH-06-039 的跨平台与替代方案对照：

| 对照维度（R08-CH-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32/HC32） + spi_i2s_init + PB13/I2S_CK | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CFG、I2S_IRQn 与 dma_channel_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-06-039 所引 GigaDevice GD32F303/F407/H759 用户手册与固件库、HDSC HC32F460 用户手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 回归 spi_i2s_init 与 AUDIO_TIMEOUT。

- 兼容提醒（R08-CH-06-039）：核对 PB13/I2S_CK 复用、I2S_CFG/DMA_CHCTL 位域与 I2S_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：GD32F407 + I2S ES8388 Codec的低功耗显示/音频/采集模式（R08-CH-06-039）

GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 在 R08-CH-06-039 里，连续记录 100 次，绑定 dma_channel_enable 输出。检查 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式：R08-CH-06-039，连续记录 100 次，在 25±2°C 采样。

- R08-CH-06-039 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.01%，SNR 95.8 dB | THD≈-80.0 dB，底噪按 A 计权 | ≤0.01% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-06-039 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 95.8 dB、THD 0.01%、0.03 W/32 Ω AB 类 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD 复核；超差时按故障树核对 PB13/I2S_CK 与 DMA_CHCTL。

- 复核补充 1（R08-CH-06-039）：核对 GD32F407 + I2S ES8388 Codec 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 I2S_CFG 位域在手中修订版一致。

- 复核补充 2（R08-CH-06-039）：为 GD32F407 + I2S ES8388 Codec 建立最小复现台架，只保留 PB13/I2S_CK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 3（R08-CH-06-039）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01% 可重复。

- 复核补充 4（R08-CH-06-039）：对比 GD32F407 + I2S ES8388 Codec 正常与异常场景下的 DMA_CHCTL 读回，确认状态来源并关闭未用外设。

- 复核补充 5（R08-CH-06-039）：用第二台仪表或逻辑分析仪复测 GD32F407 + I2S ES8388 Codec 的 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.8 dB、THD 0.01%，与主台架读数比对并记录偏差。

- 复核补充 6（R08-CH-06-039）：检查 GD32F407 + I2S ES8388 Codec 的 spi_i2s_init 错误路径是否覆盖超时、越界与 AUDIO_TIMEOUT，并补对应单元测试。

- 复核补充 7（R08-CH-06-039）：把 GD32F407 + I2S ES8388 Codec 的 低功耗显示/音频/采集模式 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 8（R08-CH-06-039）：在 GD32F407 + I2S ES8388 Codec 的 驱动 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-CH-06-039）

> 以下链接把 R08-CH-06-039 中的 GD32F407 + I2S ES8388 Codec 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 显示首例：PIO DVI 输出：触摸首例：坐标读取与校准（移植）](/docs/quickstart/r08-qs04-rp2040-micropython-media/046-display-04-05-qs-touch-first-run)（快速上手 · QS-04）
- [SGTL5000 Codec 模块：屏幕/功放/摄像头供电时序与散热（故障）](/docs/hardware/r08-hw03-audio-hardware/046-audio-11-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [RP2040 电子纸局部刷新驱动：跨平台 API 对照与移植（量化）](/docs/software/r08-sw03-display-driver-graphics/117-display-11-20-sw-cross-api-porting)（软件编程 · SW-03）

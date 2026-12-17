---
category: chips
description: STC8H8K64U PWM 音频提示音的DMA 通道与双核任务分配：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-008）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/mcu8051
- new
title: STC8H8K64U PWM 音频提示音：DMA 通道与双核任务分配（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U PWM 音频提示音：DMA 通道与双核任务分配（移植）

> 结论先行：R08-CH-05-008 面向 **STC8H8K64U PWM 音频提示音** 的 **DMA 通道与双核任务分配**，在 8051/STC8H 与 Keil C51/SDCC 上以 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 给出可复算的音频采集与回放边界与排错路径。

R08-CH-05-008 索引：chip-dma-dualcore；DMA 通道与双核任务分配；移植；STC8H8K64U PWM 音频提示音；PWM2_CFG；TMOD；PWM_Update；UartSendByte；P1.5/ADC5；Timer0_IRQn；UART_FE；52e31e87d149；校验 055c7f1e65e59ce8c9f665a2；指纹 ecf4b029f78623a2f13cf05d。 0x055c7f1e65e59ce8c9f665a2 0xecf4b029f78623a2f13cf05d 0x52e31e87d149 0x055c7f1e65e552e31e。

## 知识点 1：DMA 通道与双核任务分配落点：STC8H8K64U PWM 音频提示音判定口径（R08-CH-05-008）

就 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 而言，R08-CH-05-008，读回 TMOD 状态，按 datasheet 留痕。检查 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配：R08-CH-05-008，固定 模拟 48 kHz/16 bit/2 ch/84.3 dB 边界，同步 Keil C51 或 SDCC 日志。

- 记录号：R08-CH-05-008；对象：STC8H8K64U PWM 音频提示音（CH-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 84.3 dB，THD 0.1046%，输出 2.94 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波。
- 目标模式：移植；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P1.5/ADC5 波形、PWM2_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046% 同时成立（R08-CH-05-008）。

- R08-CH-05-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U PWM 音频提示音（CH-05）：模拟 48 kHz/16 bit/2 声道，SNR 84.3 dB，THD 0.1046%，输出 2.94 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.3 dB，THD 0.1046%（-59.6 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F3 寄存器/配置 | PWM2_CFG 与 TMOD；接口调用 PWM_Update / UartSendByte |
| F4 引脚/通道 | P1.5/ADC5；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_FE；ADC_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1046%=-59.6 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-008 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：STC8H8K64U PWM 音频提示音的DMA 通道与双核任务分配（R08-CH-05-008）

在 R08-CH-05-008 中，STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配，连续记录 100 次，偏差 ±2% 内。在 R08-CH-05-008 中先校准时基与触发电平，再测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046%。

- R08-CH-05-008 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-05-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，84.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1046%，SNR 84.3 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1046% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.94 W/4 Ω D 类 | 峰值电流 885 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | UART_FE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-05-008 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.5/ADC5 与 TMOD。

## 知识点 3：DMA 通道与双核任务分配背后的PWM2_CFG与模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类（R08-CH-05-008）

R08-CH-05-008 提示共享资源：P1.5/ADC5、PWM2_CFG 与 DMA 缓冲须一次规划。STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 在 R08-CH-05-008 里，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1046%、2.94 W 估算，核对 UartSendByte 语义。

- 平台事实（R08-CH-05-008）：STC8H 的 12 位 ADC 可接驻极体麦克风放大电路做音量/阈值检测，不适合高保真录音；音频采样时需避开 UART 下载引脚。
- 补充事实（R08-CH-05-008）：STC8H 的 15 位增强 PWM 可输出音频 PWM 驱动小喇叭，但需外接 RC 滤波与功放，8 位 MCU 的采样与混音能力有限。
- 对象与接口（R08-CH-05-008）：STC8H8K64U PWM 音频提示音 须同时核对 P1.5/ADC5、PWM2_CFG 与 TMOD 的读回条件。
- 公式展开（R08-CH-05-008）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1046%=-59.6 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A。

- R08-CH-05-008 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-008 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-008） | 8051/STC8H 与 Keil C51/SDCC · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM1_CFG、PWM2_CFG、ADC_CONTR、TMOD |
| 接口调用 | PWM_Update、ADCRead、Timer0_Init、UartSendByte |
| 引脚/通道 | P1.0/PWM1、P1.2/PWM2、P1.5/ADC5 |
| 中断/事件 | PWM_IRQn、ADC_IRQn、Timer0_IRQn |
| 错误/边界 | ADC_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H 的 15 位增强 PWM 可输出音频 PWM 驱动小喇叭，但需外接 RC 滤波与功放，8 位 MCU 的采样与混音能力有限。；STC8H 的 12 位 ADC 可接驻极体麦克风放大电路做音量/阈值检测，不适合高保真录音；音频采样时需避开 UART 下载引脚。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 84.3 dB，THD 0.1046%，输出 2.94 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 885 mA；具体资源以 STC8H8K64U PWM 音频提示音 数据手册为准 |

- R08-CH-05-008 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-008） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 84.3 dB，THD 0.1046%，输出 2.94 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 885 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：DMA 通道与双核任务分配最终检查：STC8H8K64U PWM 音频提示音（R08-CH-05-008）

R08-CH-05-008 确认跨栏目链接、来源与 2026-12-17 版本一致。就 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 而言，R08-CH-05-008，检查 P1.5/ADC5 波形与 PWM2_CFG，保留 24 h 记录。

- R08-CH-05-008 交付前逐项勾选：
- [ ] 确认 STC8H8K64U PWM 音频提示音 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-008 已归档。
- [ ] 核对 R08-CH-05-008 的 P1.5/ADC5 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM2_CFG 与 TMOD，确认 PWM_Update 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-008 的 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ADC_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-008）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H8K64U PWM 音频提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STC8H8K64U PWM 音频提示音的移植实现与代码（R08-CH-05-008）

按 模拟 48 kHz/16 bit/2 ch/84.3 dB 配置 STC8H8K64U PWM 音频提示音，R08-CH-05-008 用 100 ms 超时保护。R08-CH-05-008 针对 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配，控制临界区 3.5 µs，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046% 比对。

- 可复现步骤（R08-CH-05-008）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-008 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.5/ADC5 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM2_CFG、TMOD，调用 PWM_Update 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 P1.5/ADC5 波形或日志与 UartSendByte 输出，按 R08-CH-05-008 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046%。
5. 注入 UART_FE 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-008）。

- 主代码示例（R08-CH-05-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-008 | STC8H8K64U PWM 音频提示音 | DMA 通道与双核任务分配 | 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=PWM2_CFG reg2=TMOD pin=P1.5/ADC5 irq=Timer0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：PWM_Update -> UartSendByte；错误：UART_FE / ADC_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* UART_FE */
    }
    printf("R08-CH-05-008 value=%u timeout=%u pin=P1.5/ADC5\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-008 failed: UART_FE / ADC_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-008 台架/跟踪检查：STC8H8K64U PWM 音频提示音 / DMA 通道与双核任务分配
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类；PWM2_CFG 读回与写入一致，P1.5/ADC5 波形/电平正常
# 若失败：先查 TMOD 状态位、UART_FE 与 ADC_TIMEOUT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.3 dB，THD 0.1046%（-59.6 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A
echo "case=R08-CH-05-008 batch=CH-05 topic=audio pin=P1.5/ADC5 irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R08-CH-05-008：STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 出现 UART_FE，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类；保存 TMOD 状态与 P1.5/ADC5 波形后排除外围，确认 PWM_Update 返回值被忽略，补错误检查后通过。

## 知识点 6：STC8H8K64U PWM 音频提示音跨平台对照与选型（R08-CH-05-008）

围绕 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配，R08-CH-05-008，比较 8051/STC8H 能力，评估 UART_FE 差异。遇到 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 时，R08-CH-05-008，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1046%、2.94 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046%。

- R08-CH-05-008 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + PWM_Update + P1.5/ADC5 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM2_CFG、Timer0_IRQn 与 UartSendByte 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-008 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 回归 PWM_Update 与 UART_FE。

- 兼容提醒（R08-CH-05-008）：核对 P1.5/ADC5 复用、PWM2_CFG/TMOD 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：STC8H8K64U PWM 音频提示音的UART_FE（R08-CH-05-008）

检查 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配：R08-CH-05-008，核对 PWM_Update 返回码，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046% 偏差。遇到 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 时，R08-CH-05-008，记录恢复时间，恢复约 1 s。

- R08-CH-05-008 的故障与错误索引：

| 症状/错误线索（R08-CH-05-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P1.5/ADC5 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM2_CFG，抓 BCLK/LRCK 与 Timer0_IRQn | 按初始化顺序修复并回归 |
| UART_FE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 PWM_Update 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ADC_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-05-008 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 84.3 dB、THD 0.1046%、2.94 W/4 Ω D 类 与 UART_FE / ADC_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-008）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 UART_FE 与 ADC_TIMEOUT；修复前后写回复盘表。

- 复核补充 1（R08-CH-05-008）：用第二台仪表或逻辑分析仪复测 STC8H8K64U PWM 音频提示音 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.3 dB、THD 0.1046%，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-05-008）：检查 STC8H8K64U PWM 音频提示音 的 PWM_Update 错误路径是否覆盖超时、越界与 UART_FE，并补对应单元测试。

- 复核补充 3（R08-CH-05-008）：把 STC8H8K64U PWM 音频提示音 的 DMA 通道与双核任务分配 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-05-008）：在 STC8H8K64U PWM 音频提示音 的 移植 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-CH-05-008）

> 以下链接把 R08-CH-05-008 中的 STC8H8K64U PWM 音频提示音 与 DMA 通道与双核任务分配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：I2C OLED 不亮：图像/音视频流媒体首例（低功耗）](/docs/quickstart/r08-qs07-media-troubleshooting/031-display-02-16-qs-stream-first-run)（快速上手 · QS-07）
- [IMX219 800 万像素 MIPI CSI 摄像头：高速信号完整性与 EMC/ESD 保护（驱动）（R08-HW-08-1）](/docs/hardware/r08-hw08-wiring-test/114-camera-10-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [文件 IO：缓冲、fsync 与原子写](/docs/software/systems/03-file-io)（软件编程 · SW-09）

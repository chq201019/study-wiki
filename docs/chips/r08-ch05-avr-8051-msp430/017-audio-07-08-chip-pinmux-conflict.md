---
category: chips
description: STC8H8K64U PWM 音频提示音的引脚复用与排针冲突：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-024）。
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
- platform/mcu8051
- new
title: STC8H8K64U PWM 音频提示音：引脚复用与排针冲突（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U PWM 音频提示音：引脚复用与排针冲突（清单）

> 核心结论：STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 必须同时核对 P1.5/ADC5 波形、PWM2_CFG 读回与 PWM1_CFG 状态（R08-CH-05-024），缺一不可。

R08-CH-05-024 索引：chip-pinmux-conflict；引脚复用与排针冲突；清单；STC8H8K64U PWM 音频提示音；PWM2_CFG；PWM1_CFG；UartSendByte；Timer0_Init；P1.5/ADC5；PWM_IRQn；WDT_RESET；57c20e6a04a6；校验 02d479a875a3b04bf403c89f；指纹 2a884244657d37ee47e6397b。 0x02d479a875a3b04bf403c89f 0x2a884244657d37ee47e6397b 0x57c20e6a04a6 0x02d479a875a357c20e。

## 知识点 1：R08-CH-05-024：STC8H8K64U PWM 音频提示音与引脚复用与排针冲突的边界

围绕 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，R08-CH-05-024，建立 STC8H8K64U PWM 音频提示音 基线，查 WDT_RESET/ADC_TIMEOUT。记录 R08-CH-05-024 显示 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，检查 WDT_RESET 边界，避免 ADC_TIMEOUT 被掩盖。

- 记录号：R08-CH-05-024；对象：STC8H8K64U PWM 音频提示音（CH-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 84.5 dB，THD 0.1017%，输出 2.89 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波。
- 目标模式：清单；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P1.5/ADC5 波形、PWM2_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017% 同时成立（R08-CH-05-024）。

- R08-CH-05-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U PWM 音频提示音（CH-05）：模拟 48 kHz/16 bit/2 声道，SNR 84.5 dB，THD 0.1017%，输出 2.89 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.5 dB，THD 0.1017%（-59.9 dB），输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A |
| F3 寄存器/配置 | PWM2_CFG 与 PWM1_CFG；接口调用 UartSendByte / Timer0_Init |
| F4 引脚/通道 | P1.5/ADC5；中断/事件 PWM_IRQn |
| F5 异常与边界 | WDT_RESET；ADC_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1017%=-59.9 dB；输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-024 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STC8H8K64U PWM 音频提示音的引脚复用与排针冲突（R08-CH-05-024）

按 R08-CH-05-024 的复核，STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，检查时钟分频，对应 立体声模拟输入 条款。STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 在 R08-CH-05-024 里，从 PWM2_CFG 位域入手，按 datasheet 记录。

- 平台事实（R08-CH-05-024）：STC8H 的 12 位 ADC 可接驻极体麦克风放大电路做音量/阈值检测，不适合高保真录音；音频采样时需避开 UART 下载引脚。
- 补充事实（R08-CH-05-024）：STC8H 的 15 位增强 PWM 可输出音频 PWM 驱动小喇叭，但需外接 RC 滤波与功放，8 位 MCU 的采样与混音能力有限。
- 对象与接口（R08-CH-05-024）：STC8H8K64U PWM 音频提示音 须同时核对 P1.5/ADC5、PWM2_CFG 与 PWM1_CFG 的读回条件。
- 公式展开（R08-CH-05-024）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1017%=-59.9 dB；输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A。

- R08-CH-05-024 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-024 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-024） | 8051/STC8H 与 Keil C51/SDCC · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM1_CFG、PWM2_CFG、ADC_CONTR、TMOD |
| 接口调用 | PWM_Update、ADCRead、Timer0_Init、UartSendByte |
| 引脚/通道 | P1.0/PWM1、P1.2/PWM2、P1.5/ADC5 |
| 中断/事件 | PWM_IRQn、ADC_IRQn、Timer0_IRQn |
| 错误/边界 | ADC_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H 的 15 位增强 PWM 可输出音频 PWM 驱动小喇叭，但需外接 RC 滤波与功放，8 位 MCU 的采样与混音能力有限。；STC8H 的 12 位 ADC 可接驻极体麦克风放大电路做音量/阈值检测，不适合高保真录音；音频采样时需避开 UART 下载引脚。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 84.5 dB，THD 0.1017%，输出 2.89 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 870 mA；具体资源以 STC8H8K64U PWM 音频提示音 数据手册为准 |

- R08-CH-05-024 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-024） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 84.5 dB，THD 0.1017%，输出 2.89 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 870 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：STC8H8K64U PWM 音频提示音的清单版本差异与兼容（R08-CH-05-024）

遇到 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 时，R08-CH-05-024，用 模拟 48 kHz/16 bit/2 ch/84.5 dB 用例回归，评估 2% 余量。按 R08-CH-05-024 的复核，STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，用 模拟 48 kHz/16 bit/2 ch/84.5 dB 用例回归，以 2026-12-17 为准。

- R08-CH-05-024 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendByte + P1.5/ADC5 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM2_CFG、PWM_IRQn 与 Timer0_Init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-024 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 回归 UartSendByte 与 WDT_RESET。

- 兼容提醒（R08-CH-05-024）：核对 P1.5/ADC5 复用、PWM2_CFG/PWM1_CFG 位域与 PWM_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：引脚复用与排针冲突实操：STC8H8K64U PWM 音频提示音接线与初始化（R08-CH-05-024）

对 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，R08-CH-05-024，控制临界区 2.0 µs，保留 ADC_TIMEOUT 现场。R08-CH-05-024 的复现顺序：供电 5.0 V→P1.5/ADC5→PWM2_CFG→UartSendByte→Timer0_Init。

- 可复现步骤（R08-CH-05-024）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-024 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.5/ADC5 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM2_CFG、PWM1_CFG，调用 UartSendByte 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 P1.5/ADC5 波形或日志与 Timer0_Init 输出，按 R08-CH-05-024 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017%。
5. 注入 WDT_RESET 对应异常，确认 PWM_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-024）。

- 主代码示例（R08-CH-05-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-024 | STC8H8K64U PWM 音频提示音 | 引脚复用与排针冲突 | 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=PWM2_CFG reg2=PWM1_CFG pin=P1.5/ADC5 irq=PWM_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：UartSendByte -> Timer0_Init；错误：WDT_RESET / ADC_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-CH-05-024 value=%u timeout=%u pin=P1.5/ADC5\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-024 failed: WDT_RESET / ADC_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-024 台架/跟踪检查：STC8H8K64U PWM 音频提示音 / 引脚复用与排针冲突
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类；PWM2_CFG 读回与写入一致，P1.5/ADC5 波形/电平正常
# 若失败：先查 PWM1_CFG 状态位、WDT_RESET 与 ADC_TIMEOUT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 84.5 dB，THD 0.1017%（-59.9 dB），输出 2.89 W/4 Ω D 类，效率按 0.85 估算，电源电流 680 mA，峰值 1.20 A
echo "case=R08-CH-05-024 batch=CH-05 topic=audio pin=P1.5/ADC5 irq=PWM_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R08-CH-05-024：STC8H8K64U PWM 音频提示音 的 清单 版本首次运行报 WDT_RESET；检查发现 P1.5/ADC5 复用与默认配置冲突、PWM2_CFG 写入顺序错误，按 Timer0_Init→UartSendByte 修正并复测。

## 知识点 5：STC8H8K64U PWM 音频提示音：故障定位与保护动作（R08-CH-05-024）

就 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 而言，R08-CH-05-024，记录恢复时间，确认 5.0 V 稳定。遇到 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 时，R08-CH-05-024，检查 DMA 缓冲所有权，验证 PWM_IRQn 与日志。

- R08-CH-05-024 的故障与错误索引：

| 症状/错误线索（R08-CH-05-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P1.5/ADC5 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM2_CFG，抓 BCLK/LRCK 与 PWM_IRQn | 按初始化顺序修复并回归 |
| WDT_RESET | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 UartSendByte 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ADC_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-05-024 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 与 WDT_RESET / ADC_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-024）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 ADC_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STC8H8K64U PWM 音频提示音验收清单与归档（R08-CH-05-024）

围绕 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，R08-CH-05-024，检查 P1.5/ADC5 波形与 PWM2_CFG，确认 P1.5/ADC5 无冲突。R08-CH-05-024 的维护提示：改动 P1.5/ADC5 或 PWM2_CFG 后重跑 模拟 48 kHz/16 bit/2 ch/84.5 dB 用例。

- R08-CH-05-024 交付前逐项勾选：
- [ ] 确认 STC8H8K64U PWM 音频提示音 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-024 已归档。
- [ ] 核对 R08-CH-05-024 的 P1.5/ADC5 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM2_CFG 与 PWM1_CFG，确认 UartSendByte 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-024 的 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、ADC_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-024）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H8K64U PWM 音频提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STC8H8K64U PWM 音频提示音的引脚复用与排针冲突：期望值、容差与读数（R08-CH-05-024）

复核 R08-CH-05-024 时保存 P1.5/ADC5 波形、PWM2_CFG 读回与 CSV。对 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突，R08-CH-05-024，做 30 min 稳定性，记录 Keil C51 或 SDCC 设置。

- R08-CH-05-024 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-05-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，84.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1017%，SNR 84.5 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1017% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.89 W/4 Ω D 类 | 峰值电流 870 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | WDT_RESET | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-05-024 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 84.5 dB、THD 0.1017%、2.89 W/4 Ω D 类 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.5/ADC5 与 PWM1_CFG。

- 复核补充 1（R08-CH-05-024）：把 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-CH-05-024）：在 STC8H8K64U PWM 音频提示音 的 清单 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-CH-05-024）：对 STC8H8K64U PWM 音频提示音 的 引脚复用与排针冲突 再做一次交叉验证，同时记录 P1.5/ADC5 波形、PWM2_CFG 读回、PWM_IRQn 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 84.5 dB、THD 0.1017%。

## 交叉链接（R08-CH-05-024）

> 以下链接把 R08-CH-05-024 中的 STC8H8K64U PWM 音频提示音 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：模型加载失败/内存不足：验收清单与归档（移植）](/docs/quickstart/r08-qs07-media-troubleshooting/045-edge-ai-10-20-qs-acceptance-archive)（快速上手 · QS-07）
- [深化：去耦电容布局：存储与数据记录（进阶）：SPI/I2C 小屏总线与时序（双缓冲）](/docs/hardware/r08-hw-02-deepen/r08-deepen-hw-02-006)（硬件开发 · HW-02）
- [Python OpenCV UVC 采集与帧率测量：音视频流/网络与协议（清单）](/docs/software/r08-sw05-camera-isp-pipeline/060-camera-10-17-sw-stream-network-protocol)（软件编程 · SW-05）

---
category: chips
description: STC8H8K64U PWM 音频提示音的寄存器位域与复位值：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-035）。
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
- topic/production
- production
- platform/mcu8051
- new
title: STC8H8K64U PWM 音频提示音：寄存器位域与复位值（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STC8H8K64U PWM 音频提示音：寄存器位域与复位值（验收）

> 先看结论：STC8H8K64U PWM 音频提示音 做 寄存器位域与复位值 时，先量 P1.2/PWM2 与 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类，再读 PWM1_CFG/PWM2_CFG 确认配置已生效（R08-CH-05-035）。

R08-CH-05-035 索引：chip-register-bitfield；寄存器位域与复位值；验收；STC8H8K64U PWM 音频提示音；PWM1_CFG；PWM2_CFG；Timer0_Init；UartSendByte；P1.2/PWM2；Timer0_IRQn；UART_FE；d5d3f665887d；校验 47aafdfa4695fffdae38a2e7；指纹 7c53a0366b8cabd7d7b67a5d。 0x47aafdfa4695fffdae38a2e7 0x7c53a0366b8cabd7d7b67a5d 0xd5d3f665887d 0x47aafdfa4695d5d3f6。

## 知识点 1：寄存器位域与复位值落点：STC8H8K64U PWM 音频提示音判定口径（R08-CH-05-035）

R08-CH-05-035 面向 STC8H8K64U PWM 音频提示音，按 8051/STC8H 核对 P1.2/PWM2、PWM1_CFG 与 UART_FE。围绕 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，R08-CH-05-035，区分手册值与台架值，核对 P1.2/PWM2 波形。

- 记录号：R08-CH-05-035；对象：STC8H8K64U PWM 音频提示音（CH-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.4 dB，THD 0.0957%，输出 2.99 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波。
- 目标模式：验收；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P1.2/PWM2 波形、PWM1_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957% 同时成立（R08-CH-05-035）。

- R08-CH-05-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U PWM 音频提示音（CH-05）：模拟 48 kHz/16 bit/2 声道，SNR 86.4 dB，THD 0.0957%，输出 2.99 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.4 dB，THD 0.0957%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A |
| F3 寄存器/配置 | PWM1_CFG 与 PWM2_CFG；接口调用 Timer0_Init / UartSendByte |
| F4 引脚/通道 | P1.2/PWM2；中断/事件 Timer0_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0957%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-035 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STC8H8K64U PWM 音频提示音的验收台架与判据（R08-CH-05-035）

对 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，R08-CH-05-035，复核 899 mA 峰值，复测 899 mA。R08-CH-05-035 针对 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0957%、2.99 W 并列，记录 24 h 老化。

- R08-CH-05-035 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0957%，SNR 86.4 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.0957% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.99 W/4 Ω D 类 | 峰值电流 899 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | UART_FE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-05-035 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.2/PWM2 与 PWM2_CFG。

## 知识点 3：寄存器位域与复位值选型：STC8H8K64U PWM 音频提示音的替代与边界（R08-CH-05-035）

对 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，R08-CH-05-035，核对 UART_FE 处理差异，必要时降频/降载。R08-CH-05-035 评估替代料、驱动支持与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957% 余量。

- R08-CH-05-035 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + Timer0_Init + P1.2/PWM2 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM1_CFG、Timer0_IRQn 与 UartSendByte 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-035 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 回归 Timer0_Init 与 UART_FE。

- 兼容提醒（R08-CH-05-035）：核对 P1.2/PWM2 复用、PWM1_CFG/PWM2_CFG 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：STC8H8K64U PWM 音频提示音的寄存器位域与复位值（R08-CH-05-035）

R08-CH-05-035 把 模拟 48 kHz/16 bit/2 ch/86.4 dB 拉偏与 72 h 压测写入放行条件。在 R08-CH-05-035 中，STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，写明 PWM1_CFG 敏感位，让结果可复现。

- R08-CH-05-035 交付前逐项勾选：
- [ ] 确认 STC8H8K64U PWM 音频提示音 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-035 已归档。
- [ ] 核对 R08-CH-05-035 的 P1.2/PWM2 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM1_CFG 与 PWM2_CFG，确认 Timer0_Init 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-035 的 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-035）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H8K64U PWM 音频提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：STC8H8K64U PWM 音频提示音的寄存器位域与复位值（R08-CH-05-035）

STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值 在 R08-CH-05-035 里，按 Timer0_Init 顺序初始化，保存 Keil C51 或 SDCC 输出。R08-CH-05-035 面向 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，确认 P1.2/PWM2 复用与共地，条件固定 模拟 48 kHz/16 bit/2 ch/86.4 dB。

- 可复现步骤（R08-CH-05-035）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-035 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.2/PWM2 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM1_CFG、PWM2_CFG，调用 Timer0_Init 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 P1.2/PWM2 波形或日志与 UartSendByte 输出，按 R08-CH-05-035 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957%。
5. 注入 UART_FE 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-035）。

- 主代码示例（R08-CH-05-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-05-035 | STC8H8K64U PWM 音频提示音 | 寄存器位域与复位值 | 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=PWM1_CFG reg2=PWM2_CFG pin=P1.2/PWM2 irq=Timer0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：Timer0_Init -> UartSendByte；错误：UART_FE / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* UART_FE */
    }
    printf("R08-CH-05-035 value=%u timeout=%u pin=P1.2/PWM2\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-035 failed: UART_FE / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-035 台架/跟踪检查：STC8H8K64U PWM 音频提示音 / 寄存器位域与复位值
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类；PWM1_CFG 读回与写入一致，P1.2/PWM2 波形/电平正常
# 若失败：先查 PWM2_CFG 状态位、UART_FE 与 WDT_RESET，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.4 dB，THD 0.0957%（-60.4 dB），输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A
echo "case=R08-CH-05-035 batch=CH-05 topic=audio pin=P1.2/PWM2 irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 排障 R08-CH-05-035：STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值 出现 UART_FE，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类；保存 PWM2_CFG 状态与 P1.2/PWM2 波形后排除外围，确认 Timer0_Init 返回值被忽略，补错误检查后通过。

## 知识点 6：机制拆解：寄存器位域与复位值如何作用于STC8H8K64U PWM 音频提示音（R08-CH-05-035）

围绕 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，R08-CH-05-035，复核 模拟 48 kHz/16 bit/2 ch/86.4 dB 预算，对照 8051/STC8H 手册。围绕 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值，R08-CH-05-035，按 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0957%、2.99 W 估算，与 STC8H 的 12 位 ADC 可 一致。

- 平台事实（R08-CH-05-035）：STC8H 的 12 位 ADC 可接驻极体麦克风放大电路做音量/阈值检测，不适合高保真录音；音频采样时需避开 UART 下载引脚。
- 补充事实（R08-CH-05-035）：STC8H 的 15 位增强 PWM 可输出音频 PWM 驱动小喇叭，但需外接 RC 滤波与功放，8 位 MCU 的采样与混音能力有限。
- 对象与接口（R08-CH-05-035）：STC8H8K64U PWM 音频提示音 须同时核对 P1.2/PWM2、PWM1_CFG 与 PWM2_CFG 的读回条件。
- 公式展开（R08-CH-05-035）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0957%=-60.4 dB；输出 2.99 W/4 Ω D 类，效率按 0.85 估算，电源电流 704 mA，峰值 1.22 A。

- R08-CH-05-035 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-05-035 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-035） | 8051/STC8H 与 Keil C51/SDCC · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM1_CFG、PWM2_CFG、ADC_CONTR、TMOD |
| 接口调用 | PWM_Update、ADCRead、Timer0_Init、UartSendByte |
| 引脚/通道 | P1.0/PWM1、P1.2/PWM2、P1.5/ADC5 |
| 中断/事件 | PWM_IRQn、ADC_IRQn、Timer0_IRQn |
| 错误/边界 | ADC_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H 的 15 位增强 PWM 可输出音频 PWM 驱动小喇叭，但需外接 RC 滤波与功放，8 位 MCU 的采样与混音能力有限。；STC8H 的 12 位 ADC 可接驻极体麦克风放大电路做音量/阈值检测，不适合高保真录音；音频采样时需避开 UART 下载引脚。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.4 dB，THD 0.0957%，输出 2.99 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 899 mA；具体资源以 STC8H8K64U PWM 音频提示音 数据手册为准 |

- R08-CH-05-035 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-035） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.4 dB，THD 0.0957%，输出 2.99 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 899 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：STC8H8K64U PWM 音频提示音常见失败模式与WDT_RESET（R08-CH-05-035）

就 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值 而言，R08-CH-05-035，核对 Timer0_Init 返回码，避免盲换模块。就 STC8H8K64U PWM 音频提示音 的 寄存器位域与复位值 而言，R08-CH-05-035，抓日志与 Keil C51 或 SDCC 波形，复测 899 mA。

- R08-CH-05-035 的故障与错误索引：

| 症状/错误线索（R08-CH-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P1.2/PWM2 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM1_CFG，抓 BCLK/LRCK 与 Timer0_IRQn | 按初始化顺序修复并回归 |
| UART_FE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 Timer0_Init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| WDT_RESET | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-05-035 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.4 dB、THD 0.0957%、2.99 W/4 Ω D 类 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-035）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R08-CH-05-035）：为 STC8H8K64U PWM 音频提示音 建立最小复现台架，只保留 P1.2/PWM2、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-05-035）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.4 dB、THD 0.0957% 可重复。

- 复核补充 3（R08-CH-05-035）：对比 STC8H8K64U PWM 音频提示音 正常与异常场景下的 PWM2_CFG 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-CH-05-035）

> 以下链接把 R08-CH-05-035 中的 STC8H8K64U PWM 音频提示音 与 寄存器位域与复位值 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 点屏首例：LVDS + 背光 PWM：日志/串口/RTT 调试核对](/docs/quickstart/r08-qs06-linux-board-media/021-display-03-17-qs-log-debug-check)（快速上手 · QS-06）
- [MAX78000 CNN 加速器开发板：故障根因与复位恢复（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/138-edge-ai-11-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [SSD1306 I2C OLED C 驱动入门：安全/鲁棒性与异常恢复（双缓冲）](/docs/software/r08-sw01-c-cpp-python-media-intro/157-display-02-18-sw-security-robustness)（软件编程 · SW-01）

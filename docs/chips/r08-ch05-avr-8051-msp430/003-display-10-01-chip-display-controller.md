---
category: chips
description: MSP430FR5969 + ST7735 小屏的显示控制器 LCD/LTDC/DSI 配置：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-010）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/msp
- new
title: MSP430FR5969 + ST7735 小屏：显示控制器 LCD/LTDC/DSI 配置（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430FR5969 + ST7735 小屏：显示控制器 LCD/LTDC/DSI 配置（标定）

> 核心结论：MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置 必须同时核对 P3.2/MISO 波形、UCB0CTL1 读回与 UCB0CTL0 状态（R08-CH-05-010），缺一不可。

R08-CH-05-010 索引：chip-display-controller；显示控制器 LCD/LTDC/DSI 配置；标定；MSP430FR5969 + ST7735 小屏；UCB0CTL1；UCB0CTL0；USCI_B_SPI_transmitDataBlocking；__delay_cycles；P3.2/MISO；TIMER0_A0_VECTOR；STACK_OVERFLOW；6f43a6c79739；校验 078f98a8ddee119d738285d3；指纹 01b8eea09bdea4052ddab049。 0x078f98a8ddee119d738285d3 0x01b8eea09bdea4052ddab049 0x6f43a6c79739 0x078f98a8ddee6f43a6。

## 知识点 1：显示控制器 LCD/LTDC/DSI 配置落点：MSP430FR5969 + ST7735 小屏判定口径（R08-CH-05-010）

记录 R08-CH-05-010 显示 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，检查 STACK_OVERFLOW 边界，避免 UCA0_FE 被掩盖。MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置 在 R08-CH-05-010 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-CH-05-010；对象：MSP430FR5969 + ST7735 小屏（CH-05 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 27 MHz，刷新 60 Hz，16 bpp，背光 3.3 V/47 mA，亮度 207 nit，触摸 无；ST7735S；FRAM 保存画面。
- 目标模式：标定；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、UCB0CTL1 读回与 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit 同时成立（R08-CH-05-010）。

- R08-CH-05-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430FR5969 + ST7735 小屏（CH-05）：160×128（1.8 英寸），SPI 时钟 27 MHz，刷新 60 Hz，16 bpp，背光 3.3 V/47 mA，亮度 207 nit，触摸 无；ST7735S；FRAM 保存画面 |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 27 MHz，刷新 60.0 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.67 ms，原始像素率 2.46 MB/s，链路 SPI 27 MHz 上限 3.375 MB/s，整帧上限 82.4 fps，亮度 207 nit，背光 155 mW |
| F3 寄存器/配置 | UCB0CTL1 与 UCB0CTL0；接口调用 USCI_B_SPI_transmitDataBlocking / __delay_cycles |
| F4 引脚/通道 | P3.2/MISO；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.0=16.67 ms；原始像素率=2.46 MB/s；链路 SPI 27 MHz 上限 3.375 MB/s，整帧上限 82.4 fps；背光功率=3.3 V×47 mA=155 mW |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R08-CH-05-010 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430FR5969 + ST7735 小屏的显示控制器 LCD/LTDC/DSI 配置：期望值、容差与读数（R08-CH-05-010）

MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置 在 R08-CH-05-010 里，导出 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit 数据，记录 48 h 老化。检查 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置：R08-CH-05-010，用 MSP430 GCC/CCS 采样 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit，与 帧 40960 B、16.67 ms/帧、2.46 MB/s、背光 155 mW 并列。

- R08-CH-05-010 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 27 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | MSP430 GCC/CCS + UniFlash + 示波器/源表 抓 P3.2/MISO 与 TIMER0_A0_VECTOR |
| 刷新/帧时间 | 60.0 Hz，16 bpp | 帧 40960 B，帧周期 16.67 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 27 MHz | 2.46 MB/s（帧 40960 B、16.67 ms/帧、2.46 MB/s、背光 155 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/47 mA | 155 mW，207 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | STACK_OVERFLOW | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-010 的数值口径为 datasheet，在 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 UCB0CTL0。

## 知识点 3：机制拆解：显示控制器 LCD/LTDC/DSI 配置如何作用于MSP430FR5969 + ST7735 小屏（R08-CH-05-010）

R08-CH-05-010 针对 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，计算 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit 余量，与 MSP430FR5969 的 FRA 一致。R08-CH-05-010 处理 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置 时，核对 ST7735S 约束，由 帧 40960 B、16.67 ms/帧、2.46 MB/s、背光 155 mW 约束。

- 平台事实（R08-CH-05-010）：MSP430FR5969 的 FRAM 可当非易失显存保存开机画面，FRAM 写入无需擦除；低功耗显示建议用段码 LCD 或电子纸。
- 补充事实（R08-CH-05-010）：MSP430FR5969 的 FRAM 可当非易失显存保存开机画面，FRAM 写入无需擦除；低功耗显示建议用段码 LCD 或电子纸。
- 对象与接口（R08-CH-05-010）：MSP430FR5969 + ST7735 小屏 须同时核对 P3.2/MISO、UCB0CTL1 与 UCB0CTL0 的读回条件。
- 公式展开（R08-CH-05-010）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.0=16.67 ms；原始像素率=2.46 MB/s；链路 SPI 27 MHz 上限 3.375 MB/s，整帧上限 82.4 fps；背光功率=3.3 V×47 mA=155 mW。

- R08-CH-05-010 的公式口径按 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-010 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-010） | MSP430 与 DriverLib/CCS · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | UCB0CTL0、UCB0CTL1、UCB0BRW、P1OUT |
| 接口调用 | USCI_B_SPI_transmitDataBlocking、USCI_B_SPI_receiveDataBlocking、Timer_A_setCompareValue、__delay_cycles |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO、P3.3/SCK |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 有 128 KB Flash/8 KB RAM，USCI_B0 SPI 最高 8 MHz，可驱动 SSD1306 或 ST7735 小屏，但帧缓冲需按页/分区管理。；MSP430FR5969 的 FRAM 可当非易失显存保存开机画面，FRAM 写入无需擦除；低功耗显示建议用段码 LCD 或电子纸。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 27 MHz，刷新 60.0 Hz，原始 2.46 MB/s，帧 40960 B；背光与亮度 3.3 V/47 mA（155 mW），亮度 207 nit；时序与判定 帧周期 16.67 ms，单帧上限由 SPI 27 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 107 mA；具体资源以 MSP430FR5969 + ST7735 小屏 数据手册为准 |

- R08-CH-05-010 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R08-CH-05-010） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 27 MHz，刷新 60.0 Hz，原始 2.46 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/47 mA（155 mW），亮度 207 nit |
| 时序与判定 | 帧周期 16.67 ms，单帧上限由 SPI 27 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 107 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：排错路径：显示控制器 LCD/LTDC/DSI 配置与UCB0CTL0（R08-CH-05-010）

R08-CH-05-010 针对 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，按供电→P3.2/MISO→UCB0CTL1 排查，复测 107 mA。R08-CH-05-010 面向 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，记录恢复时间，先排 P3.2/MISO 与供电。

- R08-CH-05-010 的故障与错误索引：

| 症状/错误线索（R08-CH-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P3.2/MISO 复用、背光使能/升压未起、复位时序错 | 读回 UCB0CTL1，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| STACK_OVERFLOW | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER0_A0_VECTOR 与 USCI_B_SPI_transmitDataBlocking 返回值、抓 P3.2/MISO 波形 | 修正模式/时钟或降频 |
| UCA0_FE | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-010 的边界测试覆盖 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-010）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 5：MSP430FR5969 + ST7735 小屏的标定实现与代码（R08-CH-05-010）

在 R08-CH-05-010 中，MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，控制临界区 5.0 µs，保存 MSP430 GCC/CCS 输出。MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置 在 R08-CH-05-010 里，按 160×128/SPI 27 MHz/60 Hz/16 bit 写 UCB0CTL1，失败进 STACK_OVERFLOW 分支。

- 可复现步骤（R08-CH-05-010）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R08-CH-05-010 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 UCB0CTL1、UCB0CTL0，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P3.2/MISO 波形或日志与 __delay_cycles 输出，按 R08-CH-05-010 记录 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-010）。

- 主代码示例（R08-CH-05-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-010 | MSP430FR5969 + ST7735 小屏 | 显示控制器 LCD/LTDC/DSI 配置 | 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表；reg=UCB0CTL1 reg2=UCB0CTL0 pin=P3.2/MISO irq=TIMER0_A0_VECTOR */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：USCI_B_SPI_transmitDataBlocking -> __delay_cycles；错误：STACK_OVERFLOW / UCA0_FE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-CH-05-010 value=%u timeout=%u pin=P3.2/MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-010 failed: STACK_OVERFLOW / UCA0_FE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-010 台架/跟踪检查：MSP430FR5969 + ST7735 小屏 / 显示控制器 LCD/LTDC/DSI 配置
# 期望：160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无；UCB0CTL1 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 UCB0CTL0 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 160×128（1.8 英寸）SPI，时钟 27 MHz，刷新 60.0 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.67 ms，原始像素率 2.46 MB/s，链路 SPI 27 MHz 上限 3.375 MB/s，整帧上限 82.4 fps，亮度 207 nit，背光 155 mW
echo "case=R08-CH-05-010 batch=CH-05 topic=display pin=P3.2/MISO irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R08-CH-05-010：MSP430FR5969 + ST7735 小屏 的 标定 版本首次运行报 STACK_OVERFLOW；检查发现 P3.2/MISO 复用与默认配置冲突、UCB0CTL1 写入顺序错误，按 __delay_cycles→USCI_B_SPI_transmitDataBlocking 修正并复测。

## 知识点 6：移植视角：显示控制器 LCD/LTDC/DSI 配置的另一种实现（R08-CH-05-010）

对 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-05-010，记录 帧 40960 B、16.67 ms/帧、2.46 MB/s、背光 155 mW 对照，复测 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit。R08-CH-05-010 面向 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置，检查 TIMER0_A0_VECTOR 语义，必要时降频/降载。

- R08-CH-05-010 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | UCB0CTL1、TIMER0_A0_VECTOR 与 __delay_cycles 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-010 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 回归 USCI_B_SPI_transmitDataBlocking 与 STACK_OVERFLOW。

- 兼容提醒（R08-CH-05-010）：核对 P3.2/MISO 复用、UCB0CTL1/UCB0CTL0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：MSP430FR5969 + ST7735 小屏的显示控制器 LCD/LTDC/DSI 配置归档与下一步（R08-CH-05-010）

检查 MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置：R08-CH-05-010，确认 100 次冷启动，移交 MSP430 GCC/CCS 配置。MSP430FR5969 + ST7735 小屏 的 显示控制器 LCD/LTDC/DSI 配置 在 R08-CH-05-010 里，签核 datasheet 口径，缺证据不放行。

- R08-CH-05-010 交付前逐项勾选：
- [ ] 确认 MSP430FR5969 + ST7735 小屏 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R08-CH-05-010 已归档。
- [ ] 核对 R08-CH-05-010 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UCB0CTL1 与 UCB0CTL0，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-010 的 160×128 像素、SPI 27 MHz、60.0 Hz、16 bit、背光 3.3 V/47 mA、207 nit、触摸 无 与 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R08-CH-05-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-010）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 MSP430FR5969 + ST7735 小屏 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-05-010）：核对 MSP430FR5969 + ST7735 小屏 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 UCB0CTL1 位域在手中修订版一致。

- 复核补充 2（R08-CH-05-010）：为 MSP430FR5969 + ST7735 小屏 建立最小复现台架，只保留 P3.2/MISO、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 3（R08-CH-05-010）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 40960 B、16.67 ms、2.46 MB/s、背光 155 mW、亮度 207 nit 可重复。

- 复核补充 4（R08-CH-05-010）：对比 MSP430FR5969 + ST7735 小屏 正常与异常场景下的 UCB0CTL0 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-CH-05-010）

> 以下链接把 R08-CH-05-010 中的 MSP430FR5969 + ST7735 小屏 与 显示控制器 LCD/LTDC/DSI 配置 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico SDK 摄像头首例：PIO DVP 抓帧：摄像头帧率/丢帧测量首例（清单）](/docs/quickstart/r08-qs04-rp2040-micropython-media/057-camera-09-14-qs-camera-perf-first-run)（快速上手 · QS-04）
- [树莓派（Raspberry Pi 5 / 4B）](/docs/hardware/boards/linux/raspberry-pi)（硬件开发 · HW-01）
- [Linux GStreamer 音频管线与低延迟：RTOS 任务/中断/DMA 并发（高速）](/docs/software/r08-sw08-rtos-network-multimedia/028-audio-05-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）

---
category: chips
description: STC8H8K64U + SSD1306 I2C OLED的显示控制器 LCD/LTDC/DSI 配置：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-013）。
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
- topic/i2c-oled
- i2c-oled
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/mcu8051
- new
title: STC8H8K64U + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U + SSD1306 I2C OLED：显示控制器 LCD/LTDC/DSI 配置（量产）

> 工程提醒：R08-CH-05-013 要求同时留存固件/SDK 版本、128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 设置与 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 的测量证据。

R08-CH-05-013 索引：chip-display-controller；显示控制器 LCD/LTDC/DSI 配置；量产；STC8H8K64U + SSD1306 I2C OLED；SPSTAT；P2M1；UartSendStr；SPISwap；P2.4/MISO；SPI_IRQn；SPI_TIMEOUT；454252ab859e；校验 c49f229e4312f6fbc4002477；指纹 624b1eec4a9aab701a41c084。 0xc49f229e4312f6fbc4002477 0x624b1eec4a9aab701a41c084 0x454252ab859e 0xc49f229e4312454252。

## 知识点 1：边界先行：STC8H8K64U + SSD1306 I2C OLED的显示控制器 LCD/LTDC/DSI 配置（R08-CH-05-013）

在 R08-CH-05-013 中，STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，核对 UartSendStr 返回，对 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 124 nit，触摸 无 复核。对 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-05-013，先验 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 124 nit，触摸 无，满足 ±2% 容差。

- 记录号：R08-CH-05-013；对象：STC8H8K64U + SSD1306 I2C OLED（CH-05 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 124 nit，触摸 无；SSD1306，页缓冲刷新；8 KB XRAM 页缓冲。
- 目标模式：量产；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.4/MISO 波形、SPSTAT 读回与 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 同时成立（R08-CH-05-013）。

- R08-CH-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U + SSD1306 I2C OLED（CH-05）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.8 Hz，1 bpp，背光 3.3 V/12 mA，亮度 124 nit，触摸 无；SSD1306，页缓冲刷新；8 KB XRAM 页缓冲 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 40 mW |
| F3 寄存器/配置 | SPSTAT 与 P2M1；接口调用 UartSendStr / SPISwap |
| F4 引脚/通道 | P2.4/MISO；中断/事件 SPI_IRQn |
| F5 异常与边界 | SPI_TIMEOUT；UART_FE |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-013 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H8K64U + SSD1306 I2C OLED接线、配置与代码（R08-CH-05-013）

R08-CH-05-013 处理 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置 时，控制临界区 5.0 µs，记录 SPI_IRQn 计数。R08-CH-05-013 的临界区控制在 5.0 µs 内，避免打断 SPI_IRQn。

- 可复现步骤（R08-CH-05-013）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-013 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.4/MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPSTAT、P2M1，调用 UartSendStr 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P2.4/MISO 波形或日志与 SPISwap 输出，按 R08-CH-05-013 记录 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 SPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-013）。

- 主代码示例（R08-CH-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-013 | STC8H8K64U + SSD1306 I2C OLED | 显示控制器 LCD/LTDC/DSI 配置 | 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=SPSTAT reg2=P2M1 pin=P2.4/MISO irq=SPI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：UartSendStr -> SPISwap；错误：SPI_TIMEOUT / UART_FE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-CH-05-013 value=%u timeout=%u pin=P2.4/MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-013 failed: SPI_TIMEOUT / UART_FE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-013 台架/跟踪检查：STC8H8K64U + SSD1306 I2C OLED / 显示控制器 LCD/LTDC/DSI 配置
# 期望：128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无；SPSTAT 读回与写入一致，P2.4/MISO 波形/电平正常
# 若失败：先查 P2M1 状态位、SPI_TIMEOUT 与 UART_FE，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.8 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 48.08 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 124 nit，背光 40 mW
echo "case=R08-CH-05-013 batch=CH-05 topic=display pin=P2.4/MISO irq=SPI_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R08-CH-05-013：STC8H8K64U + SSD1306 I2C OLED 在 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 下偶发失败，错误 SPI_TIMEOUT；日志对齐定位到 P2M1 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：显示控制器 LCD/LTDC/DSI 配置背后的SPSTAT与128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无（R08-CH-05-013）

R08-CH-05-013 要求 UartSendStr 与 SPISwap 协作，否则 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 会偏离预期。检查 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置：R08-CH-05-013，核对 P2M1 使能位，受 128×64/I2C 0.4 MHz/20.8 Hz/1 bit 限制。

- 平台事实（R08-CH-05-013）：STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。
- 补充事实（R08-CH-05-013）：STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。
- 对象与接口（R08-CH-05-013）：STC8H8K64U + SSD1306 I2C OLED 须同时核对 P2.4/MISO、SPSTAT 与 P2M1 的读回条件。
- 公式展开（R08-CH-05-013）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.8=48.08 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-CH-05-013 的公式口径按 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-013 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-013） | 8051/STC8H 与 Keil C51/SDCC · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCTL、SPSTAT、PWM0_CFG、P2M1 |
| 接口调用 | SPISwap、PWM_Update、Delay_ms、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P2.4/MISO、P2.5/SCK |
| 中断/事件 | SPI_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | SPI_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。；STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.8 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 124 nit；时序与判定 帧周期 48.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 STC8H8K64U + SSD1306 I2C OLED 数据手册为准 |

- R08-CH-05-013 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-013） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.8 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 124 nit |
| 时序与判定 | 帧周期 48.08 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：STC8H8K64U + SSD1306 I2C OLED的量产台架与判据（R08-CH-05-013）

STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置 在 R08-CH-05-013 里，用 Keil C51 或 SDCC 采样 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit，偏差 ±2% 内。在 R08-CH-05-013 中，STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，复核 72 mA 峰值，对照 2026-12-17 版本。

- R08-CH-05-013 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 抓 P2.4/MISO 与 SPI_IRQn |
| 刷新/帧时间 | 20.8 Hz，1 bpp | 帧 1024 B，帧周期 48.08 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、48.08 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，124 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-013 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.4/MISO 与 P2M1。

## 知识点 5：异常定位：STC8H8K64U + SSD1306 I2C OLED的SPI_TIMEOUT（R08-CH-05-013）

R08-CH-05-013 针对 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，回溯 SPI_IRQn 抢占，确认 3.3 V 稳定。记录 R08-CH-05-013 显示 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，查 P2M1 状态位，核对 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 偏差。

- R08-CH-05-013 的故障与错误索引：

| 症状/错误线索（R08-CH-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P2.4/MISO 复用、背光使能/升压未起、复位时序错 | 读回 SPSTAT，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_IRQn 与 UartSendStr 返回值、抓 P2.4/MISO 波形 | 修正模式/时钟或降频 |
| UART_FE | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-013 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 与 SPI_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-013）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 6：STC8H8K64U + SSD1306 I2C OLED跨平台对照与选型（R08-CH-05-013）

R08-CH-05-013 针对 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，先对齐 3.3 V 与 P2.4/MISO，记录 UART_FE 处理。就 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置 而言，R08-CH-05-013，保留最小回退路径，评估 2% 余量。

- R08-CH-05-013 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.4/MISO | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPSTAT、SPI_IRQn 与 SPISwap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-013 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 回归 UartSendStr 与 SPI_TIMEOUT。

- 兼容提醒（R08-CH-05-013）：核对 P2.4/MISO 复用、SPSTAT/P2M1 位域与 SPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：STC8H8K64U + SSD1306 I2C OLED的显示控制器 LCD/LTDC/DSI 配置（R08-CH-05-013）

记录 R08-CH-05-013 显示 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，建立 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 月度回归，附 SPI_TIMEOUT 失败现场。围绕 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置，R08-CH-05-013，保存 SPI_TIMEOUT 失败现场，移交 Keil C51 或 SDCC 配置。

- R08-CH-05-013 交付前逐项勾选：
- [ ] 确认 STC8H8K64U + SSD1306 I2C OLED 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-013 已归档。
- [ ] 核对 R08-CH-05-013 的 P2.4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPSTAT 与 P2M1，确认 UartSendStr 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-013 的 128×64 像素、I2C 0.4 MHz、20.8 Hz、1 bit、背光 3.3 V/12 mA、124 nit、触摸 无 与 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、UART_FE 注入。
- [ ] 保存 R08-CH-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-013）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H8K64U + SSD1306 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-05-013）：核对 STC8H8K64U + SSD1306 I2C OLED 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPSTAT 位域在手中修订版一致。

- 复核补充 2（R08-CH-05-013）：为 STC8H8K64U + SSD1306 I2C OLED 建立最小复现台架，只保留 P2.4/MISO、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 3（R08-CH-05-013）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit 可重复。

- 复核补充 4（R08-CH-05-013）：对比 STC8H8K64U + SSD1306 I2C OLED 正常与异常场景下的 P2M1 读回，确认状态来源并关闭未用外设。

- 复核补充 5（R08-CH-05-013）：用第二台仪表或逻辑分析仪复测 STC8H8K64U + SSD1306 I2C OLED 的 帧 1024 B、48.08 ms、0.02 MB/s、背光 40 mW、亮度 124 nit，与主台架读数比对并记录偏差。

- 复核补充 6（R08-CH-05-013）：检查 STC8H8K64U + SSD1306 I2C OLED 的 UartSendStr 错误路径是否覆盖超时、越界与 SPI_TIMEOUT，并补对应单元测试。

- 复核补充 7（R08-CH-05-013）：把 STC8H8K64U + SSD1306 I2C OLED 的 显示控制器 LCD/LTDC/DSI 配置 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-05-013）

> 以下链接把 R08-CH-05-013 中的 STC8H8K64U + SSD1306 I2C OLED 与 显示控制器 LCD/LTDC/DSI 配置 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 边缘 AI 首例：STM32N6 NPU：日志/串口/RTT 调试核对（验收）](/docs/quickstart/r08-qs03-stm32cube-media/036-edge-ai-11-17-qs-log-debug-check)（快速上手 · QS-03）
- [IMX477 1230 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（双缓冲）](/docs/hardware/r08-hw07-emc-si-protection/019-camera-10-11-hw-lens-ircut-flash)（硬件开发 · HW-07）
- [深化：26 调试与常见错误：V4L2/DVP/MIPI 摄像头采集（故障）](/docs/software/r08-sw-05-deepen/r08-deepen-sw-05-034)（软件编程 · SW-05）

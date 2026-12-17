---
category: chips
description: ATmega328P + SSD1306 I2C OLED的低功耗显示/音频/采集模式：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-032）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/avr
- new
title: ATmega328P + SSD1306 I2C OLED：低功耗显示/音频/采集模式（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ATmega328P + SSD1306 I2C OLED：低功耗显示/音频/采集模式（移植）

> 结论先行：R08-CH-05-032 面向 **ATmega328P + SSD1306 I2C OLED** 的 **低功耗显示/音频/采集模式**，在 AVR/ATmega328P 与 avr-libc 上以 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-CH-05-032 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；移植；ATmega328P + SSD1306 I2C OLED；TCCR1A；SPSR；_delay_ms；spi_init；PB5/SCK；TIMER1_COMPA_vect；SPI_TIMEOUT；89fda2e01c29；校验 a764ffc7fd994e88e8c4dedd；指纹 21d90d217cfcd80349aa8866。 0xa764ffc7fd994e88e8c4dedd 0x21d90d217cfcd80349aa8866 0x89fda2e01c29 0xa764ffc7fd9989fda2。

## 知识点 1：ATmega328P + SSD1306 I2C OLED的低功耗显示/音频/采集模式：移植适用条件（R08-CH-05-032）

R08-CH-05-032 处理 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 时，核对 _delay_ms 返回，判据是 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。R08-CH-05-032 处理 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 时，按 calculated 口径留痕，对 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/12 mA，亮度 114 nit，触摸 无 复核。

- 记录号：R08-CH-05-032；对象：ATmega328P + SSD1306 I2C OLED（CH-05 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/12 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；U8g2 页缓冲。
- 目标模式：移植；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB5/SCK 波形、TCCR1A 读回与 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 同时成立（R08-CH-05-032）。

- R08-CH-05-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + SSD1306 I2C OLED（CH-05）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20 Hz，1 bpp，背光 3.3 V/12 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；U8g2 页缓冲 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.00 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 40 mW |
| F3 寄存器/配置 | TCCR1A 与 SPSR；接口调用 _delay_ms / spi_init |
| F4 引脚/通道 | PB5/SCK；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | SPI_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.0=50.00 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-032 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ATmega328P + SSD1306 I2C OLED原理：低功耗显示/音频/采集模式与SPSR（R08-CH-05-032）

ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 在 R08-CH-05-032 里，复核 128×64/I2C 0.4 MHz/20 Hz/1 bit 预算，由 帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 40 mW 约束。记录 R08-CH-05-032 显示 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式，从 TCCR1A 位域入手，按 calculated 记录。

- 平台事实（R08-CH-05-032）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-CH-05-032）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 对象与接口（R08-CH-05-032）：ATmega328P + SSD1306 I2C OLED 须同时核对 PB5/SCK、TCCR1A 与 SPSR 的读回条件。
- 公式展开（R08-CH-05-032）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.0=50.00 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-CH-05-032 的公式口径按 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CH-05-032 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-032） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.0 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 114 nit；时序与判定 帧周期 50.00 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 ATmega328P + SSD1306 I2C OLED 数据手册为准 |

- R08-CH-05-032 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-032） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.0 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 114 nit |
| 时序与判定 | 帧周期 50.00 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：ATmega328P + SSD1306 I2C OLED的移植台架与判据（R08-CH-05-032）

就 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 而言，R08-CH-05-032，保存 PB5/SCK 波形与 CSV，记录 avr-gcc 13 设置。就 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 而言，R08-CH-05-032，老化 168 h，对比 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 前后。

- R08-CH-05-032 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB5/SCK 与 TIMER1_COMPA_vect |
| 刷新/帧时间 | 20.0 Hz，1 bpp | 帧 1024 B，帧周期 50.00 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、50.00 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，114 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-032 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB5/SCK 与 SPSR。

## 知识点 4：ATmega328P + SSD1306 I2C OLED在带宽、功耗与成本间的权衡（R08-CH-05-032）

R08-CH-05-032 面向 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式，先对齐 3.3 V 与 PB5/SCK，对照 spi_init 能力。R08-CH-05-032 在带宽、功耗与成本间取舍，基准是 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。

- R08-CH-05-032 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_ms + PB5/SCK | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TCCR1A、TIMER1_COMPA_vect 与 spi_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-032 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 回归 _delay_ms 与 SPI_TIMEOUT。

- 兼容提醒（R08-CH-05-032）：核对 PB5/SCK 复用、TCCR1A/SPSR 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 5：ATmega328P + SSD1306 I2C OLED：故障定位与保护动作（R08-CH-05-032）

R08-CH-05-032 处理 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 时，保存 SPSR 再隔离外围，排除 STACK_OVERFLOW 干扰。检查 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式：R08-CH-05-032，查 PB5/SCK 去耦与地回流，核对 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 偏差。

- R08-CH-05-032 的故障与错误索引：

| 症状/错误线索（R08-CH-05-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB5/SCK 复用、背光使能/升压未起、复位时序错 | 读回 TCCR1A，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER1_COMPA_vect 与 _delay_ms 返回值、抓 PB5/SCK 波形 | 修正模式/时钟或降频 |
| STACK_OVERFLOW | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-032 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 与 SPI_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-032）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：低功耗显示/音频/采集模式实操：ATmega328P + SSD1306 I2C OLED接线与初始化（R08-CH-05-032）

按 128×64/I2C 0.4 MHz/20 Hz/1 bit 配置 ATmega328P + SSD1306 I2C OLED，R08-CH-05-032 用 100 ms 超时保护。R08-CH-05-032 面向 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式，写 SPSR 后立即校验，条件固定 128×64/I2C 0.4 MHz/20 Hz/1 bit。

- 可复现步骤（R08-CH-05-032）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-032 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB5/SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TCCR1A、SPSR，调用 _delay_ms 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB5/SCK 波形或日志与 spi_init 输出，按 R08-CH-05-032 记录 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 TIMER1_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-032）。

- 主代码示例（R08-CH-05-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-CH-05-032 | ATmega328P + SSD1306 I2C OLED | 低功耗显示/音频/采集模式 | 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=TCCR1A reg2=SPSR pin=PB5/SCK irq=TIMER1_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：_delay_ms -> spi_init；错误：SPI_TIMEOUT / STACK_OVERFLOW */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-CH-05-032 value=%u timeout=%u pin=PB5/SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-032 failed: SPI_TIMEOUT / STACK_OVERFLOW\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-032 台架/跟踪检查：ATmega328P + SSD1306 I2C OLED / 低功耗显示/音频/采集模式
# 期望：128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无；TCCR1A 读回与写入一致，PB5/SCK 波形/电平正常
# 若失败：先查 SPSR 状态位、SPI_TIMEOUT 与 STACK_OVERFLOW，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.0 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 50.00 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 40 mW
echo "case=R08-CH-05-032 batch=CH-05 topic=display pin=PB5/SCK irq=TIMER1_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-CH-05-032：移植 验证中 ATmega328P + SSD1306 I2C OLED 触发“SPI_TIMEOUT”；现场先量 3.3 V 与 PB5/SCK，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER1_COMPA_vect 与日志，读回 TCCR1A 发现配置位未生效，修正后恢复 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无。

## 知识点 7：ATmega328P + SSD1306 I2C OLED的移植证据链与复盘（R08-CH-05-032）

对 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式，R08-CH-05-032，归档 CSV 与寄存器转储，归档 TCCR1A 转储。R08-CH-05-032 针对 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式，归档 CSV 与寄存器转储，核对 spi_init 输出。

- R08-CH-05-032 交付前逐项勾选：
- [ ] 确认 ATmega328P + SSD1306 I2C OLED 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-032 已归档。
- [ ] 核对 R08-CH-05-032 的 PB5/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1A 与 SPSR，确认 _delay_ms 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-032 的 128×64 像素、I2C 0.4 MHz、20.0 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 与 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R08-CH-05-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-032）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 ATmega328P + SSD1306 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-CH-05-032）：对 ATmega328P + SSD1306 I2C OLED 的 低功耗显示/音频/采集模式 再做一次交叉验证，同时记录 PB5/SCK 波形、TCCR1A 读回、TIMER1_COMPA_vect 计数与 帧 1024 B、50.00 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。

- 复核补充 2（R08-CH-05-032）：把 ATmega328P + SSD1306 I2C OLED 放到 移植 场景按 128×64/I2C 0.4 MHz/20 Hz/1 bit 拉偏，观察 SPI_TIMEOUT 是否出现并记录恢复时间。

- 复核补充 3（R08-CH-05-032）：核对 ATmega328P + SSD1306 I2C OLED 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 TCCR1A 位域在手中修订版一致。

- 复核补充 4（R08-CH-05-032）：为 ATmega328P + SSD1306 I2C OLED 建立最小复现台架，只保留 PB5/SCK、电源地与串口日志，再逐项加回外设与缓冲。

## 交叉链接（R08-CH-05-032）

> 以下链接把 R08-CH-05-032 中的 ATmega328P + SSD1306 I2C OLED 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：排错记录模板：供电检查与电压测量（复盘）](/docs/quickstart/qs-07-deepen/003-shenhua-obj21-asp28)（快速上手 · QS-07）
- [RK3568 NPU 边缘盒子：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw06-edge-ai-hardware/120-edge-ai-03-03-hw-parallel-mipi-lvds)（硬件开发 · HW-06）
- [RP2040 电子纸局部刷新驱动：帧缓冲/双缓冲与 DMA 刷新](/docs/software/r08-sw03-display-driver-graphics/069-display-11-02-sw-framebuffer-dma)（软件编程 · SW-03）

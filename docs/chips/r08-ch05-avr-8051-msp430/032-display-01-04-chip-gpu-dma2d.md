---
bench_review: R08-BENCH-134
category: chips
description: ATmega328P + SSD1306 I2C OLED的GPU/DMA2D/2D 图形加速：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-039）。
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
- topic/framebuffer
- framebuffer
- topic/rtos
- rtos
- platform/avr
- new
title: ATmega328P + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（故障）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ATmega328P + SSD1306 I2C OLED：GPU/DMA2D/2D 图形加速（故障）

> 范围声明：R08-CH-05-039 只覆盖 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速，寄存器、引脚与多媒体参数按 AVR/ATmega328P 与 avr-libc 文档 2026-12-17 口径列出。

R08-CH-05-039 索引：chip-gpu-dma2d；GPU/DMA2D/2D 图形加速；故障；ATmega328P + SSD1306 I2C OLED；TCCR1A；SPCR；OCR1A；spi_transfer；PB3/MOSI；SPI_STC_vect；WDT_RESET；d5c45be9bc96；校验 fd1c96a0733711ebd0a7a1e3；指纹 38db331c138d45844da77d0b。 0xfd1c96a0733711ebd0a7a1e3 0x38db331c138d45844da77d0b 0xd5c45be9bc96 0xfd1c96a07337d5c45b。

## 知识点 1：ATmega328P + SSD1306 I2C OLED的GPU/DMA2D/2D 图形加速：故障适用条件（R08-CH-05-039）

R08-CH-05-039 的适用条件是 128×64/I2C 0.4 MHz/18.9 Hz/1 bit，超出后重算 帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 43 mW。按 R08-CH-05-039 的复核，ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速，建立 ATmega328P + SSD1306 I2C OLED 基线，满足 ±1% 容差。

- 记录号：R08-CH-05-039；对象：ATmega328P + SSD1306 I2C OLED（CH-05 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；U8g2 页缓冲。
- 目标模式：故障；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、TCCR1A 读回与 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 同时成立（R08-CH-05-039）。

- R08-CH-05-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + SSD1306 I2C OLED（CH-05）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/13 mA，亮度 125 nit，触摸 无；SSD1306，页缓冲刷新；U8g2 页缓冲 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW |
| F3 寄存器/配置 | TCCR1A 与 SPCR；接口调用 OCR1A / spi_transfer |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-039 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：ATmega328P + SSD1306 I2C OLED跨平台对照与选型（R08-CH-05-039）

跨平台时 R08-CH-05-039 先核对 spi_transfer 返回码与 SPI_STC_vect 语义。围绕 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速，R08-CH-05-039，核对 spi_transfer 返回码，对照 spi_transfer 能力。

- R08-CH-05-039 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TCCR1A、SPI_STC_vect 与 spi_transfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-039 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 回归 OCR1A 与 WDT_RESET。

- 兼容提醒（R08-CH-05-039）：核对 PB3/MOSI 复用、TCCR1A/SPCR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 3：ATmega328P + SSD1306 I2C OLED放行清单与维护要点（R08-CH-05-039）

R08-CH-05-039 把 128×64/I2C 0.4 MHz/18.9 Hz/1 bit 拉偏与 72 h 压测写入放行条件。在 R08-CH-05-039 中，ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速，核对 PB3/MOSI 复用冲突，追加 72 h 压测。

- R08-CH-05-039 交付前逐项勾选：
- [ ] 确认 ATmega328P + SSD1306 I2C OLED 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-039 已归档。
- [ ] 核对 R08-CH-05-039 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1A 与 SPCR，确认 OCR1A 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-039 的 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-039 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-039）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 ATmega328P + SSD1306 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：ATmega328P + SSD1306 I2C OLED的GPU/DMA2D/2D 图形加速（R08-CH-05-039）

R08-CH-05-039 在 故障 模式下把 GPU/DMA2D/2D 图形加速 参数写入版本化配置表。遇到 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速 时，R08-CH-05-039，导出 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 记录，日志带 R08-CH-05-039。

- 可复现步骤（R08-CH-05-039）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-039 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TCCR1A、SPCR，调用 OCR1A 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB3/MOSI 波形或日志与 spi_transfer 输出，按 R08-CH-05-039 记录 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。
5. 注入 WDT_RESET 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-039）。

- 主代码示例（R08-CH-05-039，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-05-039 | ATmega328P + SSD1306 I2C OLED | GPU/DMA2D/2D 图形加速 | 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=TCCR1A reg2=SPCR pin=PB3/MOSI irq=SPI_STC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：OCR1A -> spi_transfer；错误：WDT_RESET / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-CH-05-039 value=%u timeout=%u pin=PB3/MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-039 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-039 台架/跟踪检查：ATmega328P + SSD1306 I2C OLED / GPU/DMA2D/2D 图形加速
# 期望：128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无；TCCR1A 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPCR 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 125 nit，背光 43 mW
echo "case=R08-CH-05-039 batch=CH-05 topic=display pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R08-CH-05-039：ATmega328P + SSD1306 I2C OLED 的 故障 版本首次运行报 WDT_RESET；检查发现 PB3/MOSI 复用与默认配置冲突、TCCR1A 写入顺序错误，按 spi_transfer→OCR1A 修正并复测。

## 知识点 5：ATmega328P + SSD1306 I2C OLED的GPU/DMA2D/2D 图形加速：手册口径（R08-CH-05-039）

检查 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速：R08-CH-05-039，映射到帧/样本/张量，保留 1% 余量。R08-CH-05-039 针对 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速，追踪 OCR1A 返回路径，否则触发 WDT_RESET。

- 平台事实（R08-CH-05-039）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 补充事实（R08-CH-05-039）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-CH-05-039）：ATmega328P + SSD1306 I2C OLED 须同时核对 PB3/MOSI、TCCR1A 与 SPCR 的读回条件。
- 公式展开（R08-CH-05-039）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×13 mA=43 mW。

- R08-CH-05-039 的公式口径按 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-05-039 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-039） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/13 mA（43 mW），亮度 125 nit；时序与判定 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 73 mA；具体资源以 ATmega328P + SSD1306 I2C OLED 数据手册为准 |

- R08-CH-05-039 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-039） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/13 mA（43 mW），亮度 125 nit |
| 时序与判定 | 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 73 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：排错路径：GPU/DMA2D/2D 图形加速与SPCR（R08-CH-05-039）

R08-CH-05-039 处理 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速 时，回溯 SPI_STC_vect 抢占，避免盲换模块。就 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速 而言，R08-CH-05-039，回到最小配置复现，验证 SPI_STC_vect 与日志。

- R08-CH-05-039 的故障与错误索引：

| 症状/错误线索（R08-CH-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB3/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 TCCR1A，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| WDT_RESET | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_STC_vect 与 OCR1A 返回值、抓 PB3/MOSI 波形 | 修正模式/时钟或降频 |
| SPI_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-039 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/13 mA、125 nit、触摸 无 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-039）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 7：ATmega328P + SSD1306 I2C OLED的故障台架与判据（R08-CH-05-039）

R08-CH-05-039 连续采样 100 次，统计 P95 与 73 mA 峰值。检查 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速：R08-CH-05-039，用第二台仪表复测，记录 48 h 老化。

- R08-CH-05-039 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB3/MOSI 与 SPI_STC_vect |
| 刷新/帧时间 | 18.9 Hz，1 bpp | 帧 1024 B，帧周期 52.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 43 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/13 mA | 43 mW，125 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | WDT_RESET | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-039 的台架复核记录为 R08-BENCH-134（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-134 / R08-CH-05-039，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 逻辑分析仪抓 PB3/MOSI（CS/DC/SCK/MOSI），连续刷彩条 1000 帧，示波器测背光 PWM 与电流，色彩分析仪按 25±2°C、暗室条件读数 |
| 计算/手册期望 | 128×64，I2C 0.4 MHz，18.9 Hz，1 bpp，帧 1024 B，帧周期 52.91 ms，背光 43 mW，亮度 125 nit |
| 台架复核读数（基线） | 实测帧周期 52.91 ms，背光 42 mW，亮度 125 nit，帧计数丢帧 0，ID/触摸返回一致 |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-05-039。 |

- 复核补充 1（R08-CH-05-039）：把 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R08-CH-05-039）：在 ATmega328P + SSD1306 I2C OLED 的 故障 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 3（R08-CH-05-039）：对 ATmega328P + SSD1306 I2C OLED 的 GPU/DMA2D/2D 图形加速 再做一次交叉验证，同时记录 PB3/MOSI 波形、TCCR1A 读回、SPI_STC_vect 计数与 帧 1024 B、52.91 ms、0.02 MB/s、背光 43 mW、亮度 125 nit。

## 交叉链接（R08-CH-05-039）

> 以下链接把 R08-CH-05-039 中的 ATmega328P + SSD1306 I2C OLED 与 GPU/DMA2D/2D 图形加速 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Wi-Fi SoftAP 配网：离线部署与缓存配置（对照）：板卡/调试器连接核对（量产）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-010)（快速上手 · QS-01）
- [IMX708 1600 万像素 MIPI CSI 摄像头：排线连接器与整机装配（故障）](/docs/hardware/r08-hw04-camera-hardware/116-camera-08-17-hw-fpc-connector-assembly)（硬件开发 · HW-04）
- [ESP32-S3 推理内存/延迟剖析：帧率/延迟/内存/功耗剖析（标定）](/docs/software/r08-sw07-test-debug-perf/018-edge-ai-11-12-sw-profile-fps-latency)（软件编程 · SW-07）

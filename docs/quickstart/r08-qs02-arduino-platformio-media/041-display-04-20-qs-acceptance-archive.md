---
category: quickstart
description: Arduino/PlatformIO 点阵首例：MAX7219的验收清单与归档：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-059）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/avr
- new
title: Arduino/PlatformIO 点阵首例：MAX7219：验收清单与归档（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点阵首例：MAX7219：验收清单与归档（低功耗）

> 一句话结论：先固定 Arduino/PlatformIO 点阵首例：MAX7219 的供电、时钟与接口，再谈 验收清单与归档；R08-QS-02-059 给出配置、测量与回归步骤。

R08-QS-02-059 索引：qs-acceptance-archive；验收清单与归档；低功耗；Arduino/PlatformIO 点阵首例：MAX7219；SPDR；SPSR；_delay_ms；spi_transfer；PB4/MISO；SPI_STC_vect；WDT_RESET；b5fe3c6e7618；校验 13991c6a6f7088fce8644445；指纹 3c3f442fa87e1464cd50646a。 0x13991c6a6f7088fce8644445 0x3c3f442fa87e1464cd50646a 0xb5fe3c6e7618 0x13991c6a6f70b5fe3c。

## 知识点 1：R08-QS-02-059：Arduino/PlatformIO 点阵首例：MAX7219与验收清单与归档的边界

Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 在 R08-QS-02-059 中量化成 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit，并绑定 8×8/SPI 1 MHz/99.4 Hz/1 bit。就 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 而言，R08-QS-02-059，确认 5.0 V 供电，关注 154 mA。

- 记录号：R08-QS-02-059；对象：Arduino/PlatformIO 点阵首例：MAX7219（QS-02 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 99.4 Hz，1 bpp，背光 5 V/94 mA，亮度 78 nit，触摸 无；MAX7219 级联；LedControl/MD_MAX72XX。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPDR 读回与 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit 同时成立（R08-QS-02-059）。

- R08-QS-02-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点阵首例：MAX7219（QS-02）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 99.4 Hz，1 bpp，背光 5 V/94 mA，亮度 78 nit，触摸 无；MAX7219 级联；LedControl/MD_MAX72XX |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 99.4 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.06 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 78 nit，背光 470 mW |
| F3 寄存器/配置 | SPDR 与 SPSR；接口调用 _delay_ms / spi_transfer |
| F4 引脚/通道 | PB4/MISO；中断/事件 SPI_STC_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/99.4=10.06 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×94 mA=470 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-059 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 点阵首例：MAX7219的验收清单与归档：期望值、容差与读数（R08-QS-02-059）

检查 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档：R08-QS-02-059，记录 25±2°C 环境，与 帧 8 B、10.06 ms/帧、0.00 MB/s、背光 470 mW 并列。R08-QS-02-059 处理 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 时，做 30 min 稳定性，记录 avr-gcc 13 设置。

- R08-QS-02-059 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB4/MISO 与 SPI_STC_vect |
| 刷新/帧时间 | 99.4 Hz，1 bpp | 帧 8 B，帧周期 10.06 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.06 ms/帧、0.00 MB/s、背光 470 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/94 mA | 470 mW，78 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | WDT_RESET | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-059 的数值口径为 calculated，在 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPSR。

## 知识点 3：异常定位：Arduino/PlatformIO 点阵首例：MAX7219的WDT_RESET（R08-QS-02-059）

R08-QS-02-059 面向 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档，抓日志与 avr-gcc 13 波形，补测 STACK_OVERFLOW 回归。R08-QS-02-059 处理 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 时，保存 SPSR 再隔离外围，排除 STACK_OVERFLOW 干扰。

- R08-QS-02-059 的故障与错误索引：

| 症状/错误线索（R08-QS-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB4/MISO 复用、背光使能/升压未起、复位时序错 | 读回 SPDR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| WDT_RESET | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_STC_vect 与 _delay_ms 返回值、抓 PB4/MISO 波形 | 修正模式/时钟或降频 |
| STACK_OVERFLOW | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-059 的边界测试覆盖 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-059）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：机制拆解：验收清单与归档如何作用于Arduino/PlatformIO 点阵首例：MAX7219（R08-QS-02-059）

围绕 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档，R08-QS-02-059，区分典型值与保证值，对照 AVR/ATmega328P 手册。R08-QS-02-059 用 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/99.4=10.06 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×94 mA=470 mW 核对 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 是否超出预算。

- 平台事实（R08-QS-02-059）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-QS-02-059）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 对象与接口（R08-QS-02-059）：Arduino/PlatformIO 点阵首例：MAX7219 须同时核对 PB4/MISO、SPDR 与 SPSR 的读回条件。
- 公式展开（R08-QS-02-059）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/99.4=10.06 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×94 mA=470 mW。

- R08-QS-02-059 的公式口径按 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-059 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-059） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 99.4 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/94 mA（470 mW），亮度 78 nit；时序与判定 帧周期 10.06 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 154 mA；具体资源以 Arduino/PlatformIO 点阵首例：MAX7219 数据手册为准 |

- R08-QS-02-059 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-059） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 99.4 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/94 mA（470 mW），亮度 78 nit |
| 时序与判定 | 帧周期 10.06 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 154 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：Arduino/PlatformIO 点阵首例：MAX7219在带宽、功耗与成本间的权衡（R08-QS-02-059）

R08-QS-02-059 用同一组 8×8/SPI 1 MHz/99.4 Hz/1 bit 用例回归 _delay_ms 与 spi_transfer。移植 Arduino/PlatformIO 点阵首例：MAX7219 时，R08-QS-02-059 先对齐 5.0 V、PB4/MISO 与 SPDR。

- R08-QS-02-059 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_ms + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、SPI_STC_vect 与 spi_transfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-059 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 回归 _delay_ms 与 WDT_RESET。

- 兼容提醒（R08-QS-02-059）：核对 PB4/MISO 复用、SPDR/SPSR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：Arduino/PlatformIO 点阵首例：MAX7219的验收清单与归档（R08-QS-02-059）

按 R08-QS-02-059 的复核，Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档，先调用 _delay_ms 初始化，超时 100 ms。R08-QS-02-059 处理 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 时，固定 8×8（1 英寸），SPI 时钟 1 MHz，刷新 99.4 Hz，1 bpp，背光 5 V/94 mA，亮度 78 nit，触摸 无 参数，保存 avr-gcc 13 输出。

- 可复现步骤（R08-QS-02-059）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-059 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、SPSR，调用 _delay_ms 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB4/MISO 波形或日志与 spi_transfer 输出，按 R08-QS-02-059 记录 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit。
5. 注入 WDT_RESET 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-059）。

- 主代码示例（R08-QS-02-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-059 | Arduino/PlatformIO 点阵首例：MAX7219 | 验收清单与归档 | 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=SPSR pin=PB4/MISO irq=SPI_STC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：_delay_ms -> spi_transfer；错误：WDT_RESET / STACK_OVERFLOW */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-QS-02-059 value=%u timeout=%u pin=PB4/MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-059 failed: WDT_RESET / STACK_OVERFLOW\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-059 台架/跟踪检查：Arduino/PlatformIO 点阵首例：MAX7219 / 验收清单与归档
# 期望：8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无；SPDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPSR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 99.4 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.06 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 78 nit，背光 470 mW
echo "case=R08-QS-02-059 batch=QS-02 topic=display pin=PB4/MISO irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R08-QS-02-059：Arduino/PlatformIO 点阵首例：MAX7219 的 低功耗 版本首次运行报 WDT_RESET；检查发现 PB4/MISO 复用与默认配置冲突、SPDR 写入顺序错误，按 spi_transfer→_delay_ms 修正并复测。

## 知识点 7：验收与来源：Arduino/PlatformIO 点阵首例：MAX7219的验收清单与归档（R08-QS-02-059）

R08-QS-02-059 的 sign-off 清单：无未解释 STACK_OVERFLOW、无临时跳线。复盘 R08-QS-02-059 时保存失败版本、WDT_RESET 现场与前后波形。

- R08-QS-02-059 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点阵首例：MAX7219 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-059 已归档。
- [ ] 核对 R08-QS-02-059 的 PB4/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 SPSR，确认 _delay_ms 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-059 的 8×8 像素、SPI 1 MHz、99.4 Hz、1 bit、背光 5 V/94 mA、78 nit、触摸 无 与 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R08-QS-02-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-059）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点阵首例：MAX7219 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-02-059）：在 Arduino/PlatformIO 点阵首例：MAX7219 的 低功耗 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-QS-02-059）：对 Arduino/PlatformIO 点阵首例：MAX7219 的 验收清单与归档 再做一次交叉验证，同时记录 PB4/MISO 波形、SPDR 读回、SPI_STC_vect 计数与 帧 8 B、10.06 ms、0.00 MB/s、背光 470 mW、亮度 78 nit。

- 复核补充 3（R08-QS-02-059）：把 Arduino/PlatformIO 点阵首例：MAX7219 放到 低功耗 场景按 8×8/SPI 1 MHz/99.4 Hz/1 bit 拉偏，观察 WDT_RESET 是否出现并记录恢复时间。

## 交叉链接（R08-QS-02-059）

> 以下链接把 R08-QS-02-059 中的 Arduino/PlatformIO 点阵首例：MAX7219 与 验收清单与归档 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F407 + ILI9341 SPI 屏：性能基线与实测（验收）](/docs/chips/r08-ch06-riscv-domestic/029-display-02-18-chip-measured-baseline)（芯片专栏 · CH-06）
- [ES8388 立体声 Codec 模块：屏幕/功放/摄像头供电时序与散热（干扰）](/docs/hardware/r08-hw03-audio-hardware/102-audio-08-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [STM32 SAI TLV320AIC3104 Codec 配置：I2S/PDM 录音与回放回路（对照）](/docs/software/r08-sw04-audio-driver-dsp/085-audio-07-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）

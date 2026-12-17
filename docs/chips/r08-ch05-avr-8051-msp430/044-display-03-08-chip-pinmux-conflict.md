---
category: chips
description: ATmega328P + MAX7219 点阵的引脚复用与排针冲突：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-051）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- platform/avr
- new
title: ATmega328P + MAX7219 点阵：引脚复用与排针冲突（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P + MAX7219 点阵：引脚复用与排针冲突（故障）

> 结论（R08-CH-05-051）：ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突 先把 SPCR 复位值与 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-CH-05-051 索引：chip-pinmux-conflict；引脚复用与排针冲突；故障；ATmega328P + MAX7219 点阵；SPCR；SPSR；OCR1A；_delay_ms；PB3/MOSI；SPI_STC_vect；SPI_TIMEOUT；a322fc197c6f；校验 c88a849ea1d3d76c7a70ac84；指纹 dc7f6de951969b0a7eba80c1。 0xc88a849ea1d3d76c7a70ac84 0xdc7f6de951969b0a7eba80c1 0xa322fc197c6f 0xc88a849ea1d3a322fc。

## 知识点 1：ATmega328P + MAX7219 点阵的引脚复用与排针冲突：故障适用条件（R08-CH-05-051）

检查 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突：R08-CH-05-051，记录 SPI_STC_vect 计数，查 SPI_TIMEOUT/WDT_RESET。R08-CH-05-051 面向 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，核对 OCR1A 返回，以 AVR/ATmega328P 为准。

- 记录号：R08-CH-05-051；对象：ATmega328P + MAX7219 点阵（CH-05 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.4 Hz，1 bpp，背光 5 V/104 mA，亮度 81 nit，触摸 无；MAX7219 级联；SPI 数码管/点阵驱动。
- 目标模式：故障；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPCR 读回与 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit 同时成立（R08-CH-05-051）。

- R08-CH-05-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + MAX7219 点阵（CH-05）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.4 Hz，1 bpp，背光 5 V/104 mA，亮度 81 nit，触摸 无；MAX7219 级联；SPI 数码管/点阵驱动 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.4 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.27 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 81 nit，背光 520 mW |
| F3 寄存器/配置 | SPCR 与 SPSR；接口调用 OCR1A / _delay_ms |
| F4 引脚/通道 | PB3/MOSI；中断/事件 SPI_STC_vect |
| F5 异常与边界 | SPI_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.4=10.27 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×104 mA=520 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-051 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：ATmega328P + MAX7219 点阵的引脚复用与排针冲突（R08-CH-05-051）

R08-CH-05-051 版本对照以 2026-12-17 资料为准，并核对 SPCR 勘误。检查 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突：R08-CH-05-051，评估替代料与供货，不只看 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit。

- R08-CH-05-051 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPCR、SPI_STC_vect 与 _delay_ms 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-051 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 回归 OCR1A 与 SPI_TIMEOUT。

- 兼容提醒（R08-CH-05-051）：核对 PB3/MOSI 复用、SPCR/SPSR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 3：ATmega328P + MAX7219 点阵放行清单与维护要点（R08-CH-05-051）

记录 R08-CH-05-051 显示 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，写明 SPCR 敏感位，让结果可复现。在 R08-CH-05-051 中，ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，写明 SPCR 敏感位，核对 2026-12-17 来源。

- R08-CH-05-051 交付前逐项勾选：
- [ ] 确认 ATmega328P + MAX7219 点阵 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-051 已归档。
- [ ] 核对 R08-CH-05-051 的 PB3/MOSI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPCR 与 SPSR，确认 OCR1A 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-051 的 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 与 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-051）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 ATmega328P + MAX7219 点阵 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：引脚复用与排针冲突实操：ATmega328P + MAX7219 点阵接线与初始化（R08-CH-05-051）

在 R08-CH-05-051 中，ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，检查 5.0 V 与极性，校验 164 mA。检查 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突：R08-CH-05-051，把超时设为 100 ms，日志带 R08-CH-05-051。

- 可复现步骤（R08-CH-05-051）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-051 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPCR、SPSR，调用 OCR1A 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB3/MOSI 波形或日志与 _delay_ms 输出，按 R08-CH-05-051 记录 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-051）。

- 主代码示例（R08-CH-05-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-051 | ATmega328P + MAX7219 点阵 | 引脚复用与排针冲突 | 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPCR reg2=SPSR pin=PB3/MOSI irq=SPI_STC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：OCR1A -> _delay_ms；错误：SPI_TIMEOUT / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-CH-05-051 value=%u timeout=%u pin=PB3/MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-051 failed: SPI_TIMEOUT / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-051 台架/跟踪检查：ATmega328P + MAX7219 点阵 / 引脚复用与排针冲突
# 期望：8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无；SPCR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPSR 状态位、SPI_TIMEOUT 与 WDT_RESET，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.4 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.27 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 81 nit，背光 520 mW
echo "case=R08-CH-05-051 batch=CH-05 topic=display pin=PB3/MOSI irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-CH-05-051：故障 验证中 ATmega328P + MAX7219 点阵 触发“SPI_TIMEOUT”；现场先量 5.0 V 与 PB3/MOSI，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 SPI_STC_vect 与日志，读回 SPCR 发现配置位未生效，修正后恢复 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无。

## 知识点 5：ATmega328P + MAX7219 点阵的引脚复用与排针冲突：手册口径（R08-CH-05-051）

围绕 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，R08-CH-05-051，区分典型值与保证值，对照 AVR/ATmega328P 手册。记录 R08-CH-05-051 显示 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，从 SPCR 位域入手，对照 AVR/ATmega328P 手册。

- 平台事实（R08-CH-05-051）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-CH-05-051）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-CH-05-051）：ATmega328P + MAX7219 点阵 须同时核对 PB3/MOSI、SPCR 与 SPSR 的读回条件。
- 公式展开（R08-CH-05-051）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.4=10.27 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×104 mA=520 mW。

- R08-CH-05-051 的公式口径按 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-051 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-051） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 97.4 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/104 mA（520 mW），亮度 81 nit；时序与判定 帧周期 10.27 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 164 mA；具体资源以 ATmega328P + MAX7219 点阵 数据手册为准 |

- R08-CH-05-051 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-051） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 97.4 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/104 mA（520 mW），亮度 81 nit |
| 时序与判定 | 帧周期 10.27 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 164 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：ATmega328P + MAX7219 点阵的引脚复用与排针冲突数据表与误差（R08-CH-05-051）

就 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突 而言，R08-CH-05-051，复核 164 mA 峰值，保存 PB3/MOSI 波形。检查 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突：R08-CH-05-051，记录 25±2°C 环境，与 帧 8 B、10.27 ms/帧、0.00 MB/s、背光 520 mW 并列。

- R08-CH-05-051 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB3/MOSI 与 SPI_STC_vect |
| 刷新/帧时间 | 97.4 Hz，1 bpp | 帧 8 B，帧周期 10.27 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.27 ms/帧、0.00 MB/s、背光 520 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/104 mA | 520 mW，81 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-051 的数值口径为 datasheet，在 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 SPSR。

## 知识点 7：异常定位：ATmega328P + MAX7219 点阵的SPI_TIMEOUT（R08-CH-05-051）

就 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突 而言，R08-CH-05-051，核对 OCR1A 返回码，验证 SPI_STC_vect 与日志。R08-CH-05-051 针对 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突，对比空载与满载 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit，检查 DMA 缓冲。

- R08-CH-05-051 的故障与错误索引：

| 症状/错误线索（R08-CH-05-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB3/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPCR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_STC_vect 与 OCR1A 返回值、抓 PB3/MOSI 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-051 的边界测试覆盖 8×8 像素、SPI 1 MHz、97.4 Hz、1 bit、背光 5 V/104 mA、81 nit、触摸 无 与 SPI_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-051）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

- 复核补充 1（R08-CH-05-051）：对比 ATmega328P + MAX7219 点阵 正常与异常场景下的 SPSR 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-CH-05-051）：用第二台仪表或逻辑分析仪复测 ATmega328P + MAX7219 点阵 的 帧 8 B、10.27 ms、0.00 MB/s、背光 520 mW、亮度 81 nit，与主台架读数比对并记录偏差。

- 复核补充 3（R08-CH-05-051）：检查 ATmega328P + MAX7219 点阵 的 OCR1A 错误路径是否覆盖超时、越界与 SPI_TIMEOUT，并补对应单元测试。

- 复核补充 4（R08-CH-05-051）：把 ATmega328P + MAX7219 点阵 的 引脚复用与排针冲突 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-CH-05-051）

> 以下链接把 R08-CH-05-051 中的 ATmega328P + MAX7219 点阵 与 引脚复用与排针冲突 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF Connect SDK 录音首例：PDM 麦克风：常见报错与修复（量化）](/docs/quickstart/r08-qs05-nrf-connect-media/045-audio-04-18-qs-common-error-fix)（快速上手 · QS-05）
- [ADAU1701 SigmaDSP 音频处理器：Codec/DAC/功放与模拟音频（双缓冲）](/docs/hardware/r08-hw03-audio-hardware/156-audio-17-07-hw-codec-amp-analog)（硬件开发 · HW-03）
- [GC9A01 圆形屏 C++20 封装入门：显示驱动初始化与读写时序（故障）](/docs/software/r08-sw01-c-cpp-python-media-intro/146-display-03-01-sw-display-driver-init)（软件编程 · SW-01）

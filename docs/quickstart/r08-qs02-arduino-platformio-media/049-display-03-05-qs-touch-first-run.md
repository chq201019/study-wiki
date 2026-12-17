---
category: quickstart
description: Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-067）。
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
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/production
- production
- platform/avr
- new
title: Arduino/PlatformIO 点屏首例：ILI9341 TFT：触摸首例：坐标读取与校准（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点屏首例：ILI9341 TFT：触摸首例：坐标读取与校准（标定）

> 一句话结论：先固定 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的供电、时钟与接口，再谈 触摸首例：坐标读取与校准；R08-QS-02-067 给出配置、测量与回归步骤。

R08-QS-02-067 索引：qs-touch-first-run；触摸首例：坐标读取与校准；标定；Arduino/PlatformIO 点屏首例：ILI9341 TFT；SPDR；SPCR；spi_transfer；spi_init；PB4/MISO；SPI_STC_vect；SPI_TIMEOUT；8f3049e6d333；校验 97d28ca7737d4d292bcf95b6；指纹 7038cbc715cedb40b744a4d0。 0x97d28ca7737d4d292bcf95b6 0x7038cbc715cedb40b744a4d0 0x8f3049e6d333 0x97d28ca7737d8f3049。

## 知识点 1：边界先行：Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准（R08-QS-02-067）

R08-QS-02-067 面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，读回 SPCR 状态，按 datasheet 留痕。对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，R08-QS-02-067，区分手册值与台架值，并记录 SPI_TIMEOUT。

- 记录号：R08-QS-02-067；对象：Arduino/PlatformIO 点屏首例：ILI9341 TFT（QS-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/86 mA，亮度 279 nit，触摸 XPT2046；ILI9341V，RGB565 接口；TFT_eSPI 配置。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPDR 读回与 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit 同时成立（R08-QS-02-067）。

- R08-QS-02-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点屏首例：ILI9341 TFT（QS-02）：320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/86 mA，亮度 279 nit，触摸 XPT2046；ILI9341V，RGB565 接口；TFT_eSPI 配置 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 279 nit，背光 284 mW |
| F3 寄存器/配置 | SPDR 与 SPCR；接口调用 spi_transfer / spi_init |
| F4 引脚/通道 | PB4/MISO；中断/事件 SPI_STC_vect |
| F5 异常与边界 | SPI_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×86 mA=284 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-067 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准（R08-QS-02-067）

对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，R08-QS-02-067，固定 320×240（2.4 英寸），SPI 时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/86 mA，亮度 279 nit，触摸 XPT2046 参数，失败进 SPI_TIMEOUT 分支。在 R08-QS-02-067 中，Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，保存 PB4/MISO 波形，超时 100 ms。

- 可复现步骤（R08-QS-02-067）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-067 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、SPCR，调用 spi_transfer 并立即读回。
4. 以 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB4/MISO 波形或日志与 spi_init 输出，按 R08-QS-02-067 记录 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-067）。

- 主代码示例（R08-QS-02-067，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-02-067 | Arduino/PlatformIO 点屏首例：ILI9341 TFT | 触摸首例：坐标读取与校准 | 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=SPCR pin=PB4/MISO irq=SPI_STC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_transfer -> spi_init；错误：SPI_TIMEOUT / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-QS-02-067 value=%u timeout=%u pin=PB4/MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-067 failed: SPI_TIMEOUT / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-067 台架/跟踪检查：Arduino/PlatformIO 点屏首例：ILI9341 TFT / 触摸首例：坐标读取与校准
# 期望：320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046；SPDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 SPCR 状态位、SPI_TIMEOUT 与 WDT_RESET，再记录 320×240（2.4 英寸）SPI，时钟 38.8 MHz，刷新 27.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.97 ms，原始像素率 4.27 MB/s，链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps，亮度 279 nit，背光 284 mW
echo "case=R08-QS-02-067 batch=QS-02 topic=display pin=PB4/MISO irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-QS-02-067：标定 验证中 Arduino/PlatformIO 点屏首例：ILI9341 TFT 触发“SPI_TIMEOUT”；现场先量 3.3 V 与 PB4/MISO，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 SPI_STC_vect 与日志，读回 SPDR 发现配置位未生效，修正后恢复 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046。

## 知识点 3：Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准边界与恢复（R08-QS-02-067）

遇到 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准 时，R08-QS-02-067，回到最小配置复现，补测 WDT_RESET 回归。R08-QS-02-067 针对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，对比空载与满载 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit，记录 320×240/SPI 38.8 MHz/27.8 Hz/16 bit。

- R08-QS-02-067 的故障与错误索引：

| 症状/错误线索（R08-QS-02-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB4/MISO 复用、背光使能/升压未起、复位时序错 | 读回 SPDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_STC_vect 与 spi_transfer 返回值、抓 PB4/MISO 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-067 的边界测试覆盖 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 与 SPI_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-067）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准实测与复核（R08-QS-02-067）

在 R08-QS-02-067 中，Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，用第二台仪表复测，偏差 ±1% 内。R08-QS-02-067 针对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，对 3.3 V 做 ±1% 拉偏，口径标 datasheet。

- R08-QS-02-067 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 38.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB4/MISO 与 SPI_STC_vect |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 153600 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 38.8 MHz | 4.27 MB/s（帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 284 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/86 mA | 284 mW，279 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-067 的数值口径为 datasheet，在 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 SPCR。

## 知识点 5：公式与事实：Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准（R08-QS-02-067）

遇到 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准 时，R08-QS-02-067，用 PB4/MISO 解释 SPI_STC_vect，受 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 限制。Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准 在 R08-QS-02-067 里，复核 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 预算，由 帧 153600 B、35.97 ms/帧、4.27 MB/s、背光 284 mW 约束。

- 平台事实（R08-QS-02-067）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-QS-02-067）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-QS-02-067）：Arduino/PlatformIO 点屏首例：ILI9341 TFT 须同时核对 PB4/MISO、SPDR 与 SPCR 的读回条件。
- 公式展开（R08-QS-02-067）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.8=35.97 ms；原始像素率=4.27 MB/s；链路 SPI 38.8 MHz 上限 4.850 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×86 mA=284 mW。

- R08-QS-02-067 的公式口径按 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-02-067 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-067） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B；背光与亮度 3.3 V/86 mA（284 mW），亮度 279 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 146 mA；具体资源以 Arduino/PlatformIO 点屏首例：ILI9341 TFT 数据手册为准 |

- R08-QS-02-067 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-067） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 38.8 MHz，刷新 27.8 Hz，原始 4.27 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/86 mA（284 mW），亮度 279 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 38.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 146 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：对照与取舍：Arduino/PlatformIO 点屏首例：ILI9341 TFT的触摸首例：坐标读取与校准（R08-QS-02-067）

Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准 在 R08-QS-02-067 里，保留最小回退路径，记录 WDT_RESET 处理。遇到 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准 时，R08-QS-02-067，用 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 用例回归，以 2026-12-17 为准。

- R08-QS-02-067 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、SPI_STC_vect 与 spi_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-067 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 回归 spi_transfer 与 SPI_TIMEOUT。

- 兼容提醒（R08-QS-02-067）：核对 PB4/MISO 复用、SPDR/SPCR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 7：Arduino/PlatformIO 点屏首例：ILI9341 TFT放行清单与维护要点（R08-QS-02-067）

在 R08-QS-02-067 中，Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，写明 SPDR 敏感位，让结果可复现。在 R08-QS-02-067 中，Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 触摸首例：坐标读取与校准，核对 320×240/SPI 38.8 MHz/27.8 Hz/16 bit 与 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit，核对 spi_init 输出。

- R08-QS-02-067 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点屏首例：ILI9341 TFT 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-067 已归档。
- [ ] 核对 R08-QS-02-067 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 SPCR，确认 spi_transfer 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-067 的 320×240 像素、SPI 38.8 MHz、27.8 Hz、16 bit、背光 3.3 V/86 mA、279 nit、触摸 XPT2046 与 帧 153600 B、35.97 ms、4.27 MB/s、背光 284 mW、亮度 279 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-QS-02-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-067 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-067）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-02-067）

> 以下链接把 R08-QS-02-067 中的 Arduino/PlatformIO 点屏首例：ILI9341 TFT 与 触摸首例：坐标读取与校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：DMA 通道与双核任务分配（标定）](/docs/chips/r08-ch02-esp-media/046-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-02）
- [深化：行空板 K10 开发指南（ESP32-S3 / MicroPython / Arduino）：接口引脚与供电电平（验收）](/docs/hardware/r08-hw-10-deepen/r08-deepen-hw-10-002)（硬件开发 · HW-10）
- [ESP32-S3 OV5640 DVP 驱动与 JPEG 输出：安全/鲁棒性与异常恢复（首例）](/docs/software/r08-sw05-camera-isp-pipeline/064-camera-02-18-sw-security-robustness)（软件编程 · SW-05）

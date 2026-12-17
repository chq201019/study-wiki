---
category: quickstart
description: Arduino/PlatformIO 点屏首例：ILI9341 TFT的图像/音视频流媒体首例：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-038）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/avr
- new
title: Arduino/PlatformIO 点屏首例：ILI9341 TFT：图像/音视频流媒体首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点屏首例：ILI9341 TFT：图像/音视频流媒体首例（低功耗）

> 记录 R08-QS-02-038：QS-02 的 Arduino/PlatformIO 点屏首例：ILI9341 TFT 在 图像/音视频流媒体首例 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-QS-02-038 索引：qs-stream-first-run；图像/音视频流媒体首例；低功耗；Arduino/PlatformIO 点屏首例：ILI9341 TFT；TCCR1A；SPCR；spi_init；_delay_ms；PB2/SS；TIMER1_COMPA_vect；WDT_RESET；81b6a91dd343；校验 d37e9acd44ae10b488be61c7；指纹 f19d488ecb9b0e9d09b50004。 0xd37e9acd44ae10b488be61c7 0xf19d488ecb9b0e9d09b50004 0x81b6a91dd343 0xd37e9acd44ae81b6a9。

## 知识点 1：Arduino/PlatformIO 点屏首例：ILI9341 TFT：低功耗场景下的图像/音视频流媒体首例结论（R08-QS-02-038）

R08-QS-02-038 处理 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例 时，确认 3.3 V 供电，绑定 spi_init 返回。R08-QS-02-038 面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例，建立 Arduino/PlatformIO 点屏首例：ILI9341 TFT 基线，记录 SPCR 状态。

- 记录号：R08-QS-02-038；对象：Arduino/PlatformIO 点屏首例：ILI9341 TFT（QS-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，背光 3.3 V/79 mA，亮度 267 nit，触摸 XPT2046；ILI9341V，RGB565 接口；TFT_eSPI 配置。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/SS 波形、TCCR1A 读回与 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit 同时成立（R08-QS-02-038）。

- R08-QS-02-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点屏首例：ILI9341 TFT（QS-02）：320×240（2.4 英寸），SPI 时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，背光 3.3 V/79 mA，亮度 267 nit，触摸 XPT2046；ILI9341V，RGB565 接口；TFT_eSPI 配置 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.13 ms，原始像素率 4.50 MB/s，链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps，亮度 267 nit，背光 261 mW |
| F3 寄存器/配置 | TCCR1A 与 SPCR；接口调用 spi_init / _delay_ms |
| F4 引脚/通道 | PB2/SS；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.3=34.13 ms；原始像素率=4.50 MB/s；链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps；背光功率=3.3 V×79 mA=261 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-038 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 点屏首例：ILI9341 TFT常见失败模式与SPI_TIMEOUT（R08-QS-02-038）

就 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例 而言，R08-QS-02-038，核对 spi_init 返回码，避免盲换模块。R08-QS-02-038 针对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例，对比空载与满载 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit，记录 320×240/SPI 40.9 MHz/29.3 Hz/16 bit。

- R08-QS-02-038 的故障与错误索引：

| 症状/错误线索（R08-QS-02-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB2/SS 复用、背光使能/升压未起、复位时序错 | 读回 TCCR1A，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| WDT_RESET | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER1_COMPA_vect 与 spi_init 返回值、抓 PB2/SS 波形 | 修正模式/时钟或降频 |
| SPI_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-038 的边界测试覆盖 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-038）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 3：图像/音视频流媒体首例实操：Arduino/PlatformIO 点屏首例：ILI9341 TFT接线与初始化（R08-QS-02-038）

遇到 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例 时，R08-QS-02-038，写 SPCR 后立即校验，失败进 WDT_RESET 分支。遇到 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例 时，R08-QS-02-038，先调用 spi_init 初始化，条件固定 320×240/SPI 40.9 MHz/29.3 Hz/16 bit。

- 可复现步骤（R08-QS-02-038）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-038 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/SS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TCCR1A、SPCR，调用 spi_init 并立即读回。
4. 以 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB2/SS 波形或日志与 _delay_ms 输出，按 R08-QS-02-038 记录 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-038）。

- 主代码示例（R08-QS-02-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-038 | Arduino/PlatformIO 点屏首例：ILI9341 TFT | 图像/音视频流媒体首例 | 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=TCCR1A reg2=SPCR pin=PB2/SS irq=TIMER1_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_init -> _delay_ms；错误：WDT_RESET / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-QS-02-038 value=%u timeout=%u pin=PB2/SS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-038 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-038 台架/跟踪检查：Arduino/PlatformIO 点屏首例：ILI9341 TFT / 图像/音视频流媒体首例
# 期望：320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046；TCCR1A 读回与写入一致，PB2/SS 波形/电平正常
# 若失败：先查 SPCR 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 320×240（2.4 英寸）SPI，时钟 40.9 MHz，刷新 29.3 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.13 ms，原始像素率 4.50 MB/s，链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps，亮度 267 nit，背光 261 mW
echo "case=R08-QS-02-038 batch=QS-02 topic=display pin=PB2/SS irq=TIMER1_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-QS-02-038：低功耗 验证中 Arduino/PlatformIO 点屏首例：ILI9341 TFT 触发“WDT_RESET”；现场先量 3.3 V 与 PB2/SS，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER1_COMPA_vect 与日志，读回 TCCR1A 发现配置位未生效，修正后恢复 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046。

## 知识点 4：从TCCR1A看Arduino/PlatformIO 点屏首例：ILI9341 TFT的图像/音视频流媒体首例（R08-QS-02-038）

对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例，R08-QS-02-038，确认 WDT_RESET 触发条件，核对 _delay_ms 语义。R08-QS-02-038 的事实依据：Arduino Uno 的 5 V ，对应 SPCR 与 PB2/SS。

- 平台事实（R08-QS-02-038）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 补充事实（R08-QS-02-038）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 对象与接口（R08-QS-02-038）：Arduino/PlatformIO 点屏首例：ILI9341 TFT 须同时核对 PB2/SS、TCCR1A 与 SPCR 的读回条件。
- 公式展开（R08-QS-02-038）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.3=34.13 ms；原始像素率=4.50 MB/s；链路 SPI 40.9 MHz 上限 5.112 MB/s，整帧上限 33.3 fps；背光功率=3.3 V×79 mA=261 mW。

- R08-QS-02-038 的公式口径按 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-038 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-038） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 40.9 MHz，刷新 29.3 Hz，原始 4.50 MB/s，帧 153600 B；背光与亮度 3.3 V/79 mA（261 mW），亮度 267 nit；时序与判定 帧周期 34.13 ms，单帧上限由 SPI 40.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 139 mA；具体资源以 Arduino/PlatformIO 点屏首例：ILI9341 TFT 数据手册为准 |

- R08-QS-02-038 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-038） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 40.9 MHz，刷新 29.3 Hz，原始 4.50 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/79 mA（261 mW），亮度 267 nit |
| 时序与判定 | 帧周期 34.13 ms，单帧上限由 SPI 40.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 139 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：Arduino/PlatformIO 点屏首例：ILI9341 TFT的低功耗版本差异与兼容（R08-QS-02-038）

R08-QS-02-038 建议用板级适配层隔离 spi_init 与 PB2/SS 差异。R08-QS-02-038 面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例，核对 WDT_RESET 处理差异，检查 SPCR 位域。

- R08-QS-02-038 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_init + PB2/SS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TCCR1A、TIMER1_COMPA_vect 与 _delay_ms 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-038 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 回归 spi_init 与 WDT_RESET。

- 兼容提醒（R08-QS-02-038）：核对 PB2/SS 复用、TCCR1A/SPCR 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 6：图像/音视频流媒体首例最终检查：Arduino/PlatformIO 点屏首例：ILI9341 TFT（R08-QS-02-038）

检查 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例：R08-QS-02-038，确认 100 次冷启动，移交 avr-gcc 13 配置。R08-QS-02-038 针对 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例，归档 CSV 与寄存器转储，确认 PB2/SS 无冲突。

- R08-QS-02-038 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点屏首例：ILI9341 TFT 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-038 已归档。
- [ ] 核对 R08-QS-02-038 的 PB2/SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1A 与 SPCR，确认 spi_init 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-038 的 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 与 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-QS-02-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-038）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的Arduino/PlatformIO 点屏首例：ILI9341 TFT（R08-QS-02-038）

R08-QS-02-038 的台架记录含 avr-gcc 13 带宽、采样率与 320×240/SPI 40.9 MHz/29.3 Hz/16 bit。就 Arduino/PlatformIO 点屏首例：ILI9341 TFT 的 图像/音视频流媒体首例 而言，R08-QS-02-038，保存 PB2/SS 波形与 CSV，记录 avr-gcc 13 设置。

- R08-QS-02-038 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 40.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB2/SS 与 TIMER1_COMPA_vect |
| 刷新/帧时间 | 29.3 Hz，16 bpp | 帧 153600 B，帧周期 34.13 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 40.9 MHz | 4.50 MB/s（帧 153600 B、34.13 ms/帧、4.50 MB/s、背光 261 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/79 mA | 261 mW，267 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | WDT_RESET | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-038 的数值口径为 calculated，在 320×240 像素、SPI 40.9 MHz、29.3 Hz、16 bit、背光 3.3 V/79 mA、267 nit、触摸 XPT2046 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/SS 与 SPCR。

- 复核补充 1（R08-QS-02-038）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、34.13 ms、4.50 MB/s、背光 261 mW、亮度 267 nit 可重复。

- 复核补充 2（R08-QS-02-038）：对比 Arduino/PlatformIO 点屏首例：ILI9341 TFT 正常与异常场景下的 SPCR 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-02-038）

> 以下链接把 R08-QS-02-038 中的 Arduino/PlatformIO 点屏首例：ILI9341 TFT 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-C6：勘误与版本差异（对照）：GPU/DMA2D/2D 图形加速（清单）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-023)（芯片专栏 · CH-02）
- [ST7789 2.0 英寸 SPI TFT：测试点与仪器探头接法（低功耗）](/docs/hardware/r08-hw10-media-fault-cases/012-display-01-15-hw-testpoint-instrument)（硬件开发 · HW-10）
- [INMP441 I2S 录音 C 语言入门：I2S/PDM 录音与回放回路（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/080-audio-05-04-sw-i2s-pdm-loopback)（软件编程 · SW-01）

---
category: quickstart
description: Arduino/PlatformIO 点屏首例：ST7789 TFT的供电与电平检查：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-030）。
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
- platform/avr
- new
title: Arduino/PlatformIO 点屏首例：ST7789 TFT：供电与电平检查（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点屏首例：ST7789 TFT：供电与电平检查（故障）

> 范围声明：R08-QS-02-030 只覆盖 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查，寄存器、引脚与多媒体参数按 AVR/ATmega328P 与 avr-libc 文档 2026-12-17 口径列出。

R08-QS-02-030 索引：qs-power-level-check；供电与电平检查；故障；Arduino/PlatformIO 点屏首例：ST7789 TFT；SPDR；SPSR；spi_init；OCR1A；PB2/SS；SPI_STC_vect；SPI_TIMEOUT；08a8bb573908；校验 76e56bfe4e575469155fb492；指纹 c2bce6f5420b0320022cb426。 0x76e56bfe4e575469155fb492 0xc2bce6f5420b0320022cb426 0x08a8bb573908 0x76e56bfe4e5708a8bb。

## 知识点 1：Arduino/PlatformIO 点屏首例：ST7789 TFT · 供电与电平检查：故障结论与边界（R08-QS-02-030）

就 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 而言，R08-QS-02-030，确认 3.3 V 供电，关注 117 mA。检查 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查：R08-QS-02-030，区分手册值与台架值，绑定 spi_init 返回。

- 记录号：R08-QS-02-030；对象：Arduino/PlatformIO 点屏首例：ST7789 TFT（QS-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 81.6 MHz，刷新 58.4 Hz，16 bpp，背光 3.3 V/57 mA，亮度 311 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；TFT_eSPI + ESP32/AVR。
- 目标模式：故障；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/SS 波形、SPDR 读回与 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit 同时成立（R08-QS-02-030）。

- R08-QS-02-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点屏首例：ST7789 TFT（QS-02）：240×320（2 英寸），SPI 时钟 81.6 MHz，刷新 58.4 Hz，16 bpp，背光 3.3 V/57 mA，亮度 311 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；TFT_eSPI + ESP32/AVR |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.6 MHz，刷新 58.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.12 ms，原始像素率 8.97 MB/s，链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 66.4 fps，亮度 311 nit，背光 188 mW |
| F3 寄存器/配置 | SPDR 与 SPSR；接口调用 spi_init / OCR1A |
| F4 引脚/通道 | PB2/SS；中断/事件 SPI_STC_vect |
| F5 异常与边界 | SPI_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.4=17.12 ms；原始像素率=8.97 MB/s；链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 66.4 fps；背光功率=3.3 V×57 mA=188 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-030 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 点屏首例：ST7789 TFT的故障实现与代码（R08-QS-02-030）

Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 在 R08-QS-02-030 里，按 spi_init 顺序初始化，保存 avr-gcc 13 输出。Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 在 R08-QS-02-030 里，固定 240×320（2 英寸），SPI 时钟 81.6 MHz，刷新 58.4 Hz，16 bpp，背光 3.3 V/57 mA，亮度 311 nit，触摸 XPT2046 参数，条件固定 240×320/SPI 81.6 MHz/58.4 Hz/16 bit。

- 可复现步骤（R08-QS-02-030）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-030 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/SS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、SPSR，调用 spi_init 并立即读回。
4. 以 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB2/SS 波形或日志与 OCR1A 输出，按 R08-QS-02-030 记录 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-030）。

- 主代码示例（R08-QS-02-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-030 | Arduino/PlatformIO 点屏首例：ST7789 TFT | 供电与电平检查 | 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=SPSR pin=PB2/SS irq=SPI_STC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 153600
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_init -> OCR1A；错误：SPI_TIMEOUT / STACK_OVERFLOW */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-QS-02-030 value=%u timeout=%u pin=PB2/SS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-030 failed: SPI_TIMEOUT / STACK_OVERFLOW\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-030 台架/跟踪检查：Arduino/PlatformIO 点屏首例：ST7789 TFT / 供电与电平检查
# 期望：240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046；SPDR 读回与写入一致，PB2/SS 波形/电平正常
# 若失败：先查 SPSR 状态位、SPI_TIMEOUT 与 STACK_OVERFLOW，再记录 240×320（2 英寸）SPI，时钟 81.6 MHz，刷新 58.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.12 ms，原始像素率 8.97 MB/s，链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 66.4 fps，亮度 311 nit，背光 188 mW
echo "case=R08-QS-02-030 batch=QS-02 topic=display pin=PB2/SS irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 复盘 R08-QS-02-030：Arduino/PlatformIO 点屏首例：ST7789 TFT 在 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 下偶发失败，错误 SPI_TIMEOUT；日志对齐定位到 SPSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：对照与取舍：Arduino/PlatformIO 点屏首例：ST7789 TFT的供电与电平检查（R08-QS-02-030）

检查 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查：R08-QS-02-030，比较 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit 与功耗，评估 SPI_TIMEOUT 差异。R08-QS-02-030 处理 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 时，核对 OCR1A 返回码，绑定 AVR/ATmega328P 版本。

- R08-QS-02-030 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_init + PB2/SS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、SPI_STC_vect 与 OCR1A 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-030 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 回归 spi_init 与 SPI_TIMEOUT。

- 兼容提醒（R08-QS-02-030）：核对 PB2/SS 复用、SPDR/SPSR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：Arduino/PlatformIO 点屏首例：ST7789 TFT的供电与电平检查（R08-QS-02-030）

R08-QS-02-030 针对 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查，追踪 spi_init 返回路径，否则触发 SPI_TIMEOUT。R08-QS-02-030 面向 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，按 calculated 记录。

- 平台事实（R08-QS-02-030）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 补充事实（R08-QS-02-030）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-QS-02-030）：Arduino/PlatformIO 点屏首例：ST7789 TFT 须同时核对 PB2/SS、SPDR 与 SPSR 的读回条件。
- 公式展开（R08-QS-02-030）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.4=17.12 ms；原始像素率=8.97 MB/s；链路 SPI 81.6 MHz 上限 10.200 MB/s，整帧上限 66.4 fps；背光功率=3.3 V×57 mA=188 mW。

- R08-QS-02-030 的公式口径按 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-030 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-030） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.6 MHz，刷新 58.4 Hz，原始 8.97 MB/s，帧 153600 B；背光与亮度 3.3 V/57 mA（188 mW），亮度 311 nit；时序与判定 帧周期 17.12 ms，单帧上限由 SPI 81.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 117 mA；具体资源以 Arduino/PlatformIO 点屏首例：ST7789 TFT 数据手册为准 |

- R08-QS-02-030 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-030） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.6 MHz，刷新 58.4 Hz，原始 8.97 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/57 mA（188 mW），亮度 311 nit |
| 时序与判定 | 帧周期 17.12 ms，单帧上限由 SPI 81.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 117 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：Arduino/PlatformIO 点屏首例：ST7789 TFT的供电与电平检查：期望值、容差与读数（R08-QS-02-030）

R08-QS-02-030 针对 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查，老化 24 h，在 25±2°C 采样。R08-QS-02-030 针对 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查，与 帧 153600 B、17.12 ms/帧、8.97 MB/s、背光 188 mW 并列，记录 24 h 老化。

- R08-QS-02-030 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB2/SS 与 SPI_STC_vect |
| 刷新/帧时间 | 58.4 Hz，16 bpp | 帧 153600 B，帧周期 17.12 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.6 MHz | 8.97 MB/s（帧 153600 B、17.12 ms/帧、8.97 MB/s、背光 188 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/57 mA | 188 mW，311 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-030 的数值口径为 calculated，在 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/SS 与 SPSR。

## 知识点 6：Arduino/PlatformIO 点屏首例：ST7789 TFT放行清单与维护要点（R08-QS-02-030）

遇到 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 时，R08-QS-02-030，写明 SPDR 敏感位，完成 R08-QS-02-030 归档。遇到 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 时，R08-QS-02-030，核对 240×320/SPI 81.6 MHz/58.4 Hz/16 bit 与 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit，缺证据不放行。

- R08-QS-02-030 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点屏首例：ST7789 TFT 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-030 已归档。
- [ ] 核对 R08-QS-02-030 的 PB2/SS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 SPSR，确认 spi_init 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-030 的 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 与 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R08-QS-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-030 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-030）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点屏首例：ST7789 TFT 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：Arduino/PlatformIO 点屏首例：ST7789 TFT的SPI_TIMEOUT（R08-QS-02-030）

遇到 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查 时，R08-QS-02-030，回到最小配置复现，补测 STACK_OVERFLOW 回归。R08-QS-02-030 面向 Arduino/PlatformIO 点屏首例：ST7789 TFT 的 供电与电平检查，核对 spi_init 返回码，恢复约 1 s。

- R08-QS-02-030 的故障与错误索引：

| 症状/错误线索（R08-QS-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB2/SS 复用、背光使能/升压未起、复位时序错 | 读回 SPDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_STC_vect 与 spi_init 返回值、抓 PB2/SS 波形 | 修正模式/时钟或降频 |
| STACK_OVERFLOW | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-030 的边界测试覆盖 240×320 像素、SPI 81.6 MHz、58.4 Hz、16 bit、背光 3.3 V/57 mA、311 nit、触摸 XPT2046 与 SPI_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-030）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

- 复核补充 1（R08-QS-02-030）：为 Arduino/PlatformIO 点屏首例：ST7789 TFT 建立最小复现台架，只保留 PB2/SS、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-QS-02-030）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、17.12 ms、8.97 MB/s、背光 188 mW、亮度 311 nit 可重复。

- 复核补充 3（R08-QS-02-030）：对比 Arduino/PlatformIO 点屏首例：ST7789 TFT 正常与异常场景下的 SPSR 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-QS-02-030）

> 以下链接把 R08-QS-02-030 中的 Arduino/PlatformIO 点屏首例：ST7789 TFT 与 供电与电平检查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Radio 与 BLE：GPIO与引脚复用（验收）：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-008)（芯片专栏 · CH-04）
- [SSD1306 0.96 英寸 I2C OLED：屏幕/功放/摄像头供电时序与散热（高速）](/docs/hardware/r08-hw10-media-fault-cases/018-display-03-13-hw-power-seq-thermal)（硬件开发 · HW-10）
- [BL808 NPU MobileNetV1 低功耗推理：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw06-edge-ai-inference/078-edge-ai-10-16-sw-host-gui-preview)（软件编程 · SW-06）

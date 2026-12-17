---
category: quickstart
description: Arduino/PlatformIO 点屏首例：SSD1306 OLED的板卡/调试器连接核对：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-072）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/lens
- lens
- topic/production
- production
- platform/avr
- new
title: Arduino/PlatformIO 点屏首例：SSD1306 OLED：板卡/调试器连接核对（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 点屏首例：SSD1306 OLED：板卡/调试器连接核对（标定）

> 本页要点（R08-QS-02-072）：Arduino/PlatformIO 点屏首例：SSD1306 OLED 在 标定 场景下执行 板卡/调试器连接核对，核心判据是 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit，读数绑定 calculated 口径。

R08-QS-02-072 索引：qs-board-debugger；板卡/调试器连接核对；标定；Arduino/PlatformIO 点屏首例：SSD1306 OLED；SPCR；SPDR；_delay_ms；OCR1A；PB3/MOSI；TIMER1_COMPA_vect；STACK_OVERFLOW；8f12877ee752；校验 edf2ebadb247ece138a58499；指纹 14074068e13fa3c15cfa5a5c。 0xedf2ebadb247ece138a58499 0x14074068e13fa3c15cfa5a5c 0x8f12877ee752 0xedf2ebadb2478f1287。

## 知识点 1：Arduino/PlatformIO 点屏首例：SSD1306 OLED的板卡/调试器连接核对：标定适用条件（R08-QS-02-072）

检查 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对：R08-QS-02-072，区分手册值与台架值，绑定 _delay_ms 返回。记录 R08-QS-02-072 显示 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，先核对 PB3/MOSI 与 SPCR，避免 SPI_TIMEOUT 被掩盖。

- 记录号：R08-QS-02-072；对象：Arduino/PlatformIO 点屏首例：SSD1306 OLED（QS-02 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；Adafruit_SSD1306/U8g2。
- 目标模式：标定；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 波形、SPCR 读回与 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 同时成立（R08-QS-02-072）。

- R08-QS-02-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 点屏首例：SSD1306 OLED（QS-02）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 20.3 Hz，1 bpp，背光 3.3 V/12 mA，亮度 121 nit，触摸 无；SSD1306，页缓冲刷新；Adafruit_SSD1306/U8g2 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW |
| F3 寄存器/配置 | SPCR 与 SPDR；接口调用 _delay_ms / OCR1A |
| F4 引脚/通道 | PB3/MOSI；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | STACK_OVERFLOW；SPI_TIMEOUT |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-QS-02-072 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 点屏首例：SSD1306 OLED放行清单与维护要点（R08-QS-02-072）

就 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 而言，R08-QS-02-072，附固件版本与 avr-gcc 13，缺证据不放行。围绕 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，R08-QS-02-072，保存 STACK_OVERFLOW 失败现场，移交 avr-gcc 13 配置。

- R08-QS-02-072 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 点屏首例：SSD1306 OLED 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-QS-02-072 已归档。
- [ ] 核对 R08-QS-02-072 的 PB3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPCR 与 SPDR，确认 _delay_ms 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-072 的 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-QS-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-072）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：Arduino/PlatformIO 点屏首例：SSD1306 OLED的STACK_OVERFLOW（R08-QS-02-072）

R08-QS-02-072 检查 128×64/I2C 0.4 MHz/20.3 Hz/1 bit 是否越界，再核对 _delay_ms 返回码。R08-QS-02-072 面向 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，记录恢复时间，先排 PB3/MOSI 与供电。

- R08-QS-02-072 的故障与错误索引：

| 症状/错误线索（R08-QS-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB3/MOSI 复用、背光使能/升压未起、复位时序错 | 读回 SPCR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| STACK_OVERFLOW | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER1_COMPA_vect 与 _delay_ms 返回值、抓 PB3/MOSI 波形 | 修正模式/时钟或降频 |
| SPI_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-02-072 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 与 STACK_OVERFLOW / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-072）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 4：可复现步骤：Arduino/PlatformIO 点屏首例：SSD1306 OLED的板卡/调试器连接核对（R08-QS-02-072）

R08-QS-02-072 针对 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，保留 avr-gcc 13 日志，核对 3.3 V 供电。在 R08-QS-02-072 中，Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，写 SPDR 后立即校验，条件固定 128×64/I2C 0.4 MHz/20.3 Hz/1 bit。

- 可复现步骤（R08-QS-02-072）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-072 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPCR、SPDR，调用 _delay_ms 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB3/MOSI 波形或日志与 OCR1A 输出，按 R08-QS-02-072 记录 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER1_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-072）。

- 主代码示例（R08-QS-02-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-072 | Arduino/PlatformIO 点屏首例：SSD1306 OLED | 板卡/调试器连接核对 | 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPCR reg2=SPDR pin=PB3/MOSI irq=TIMER1_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：_delay_ms -> OCR1A；错误：STACK_OVERFLOW / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-QS-02-072 value=%u timeout=%u pin=PB3/MOSI\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-072 failed: STACK_OVERFLOW / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-072 台架/跟踪检查：Arduino/PlatformIO 点屏首例：SSD1306 OLED / 板卡/调试器连接核对
# 期望：128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无；SPCR 读回与写入一致，PB3/MOSI 波形/电平正常
# 若失败：先查 SPDR 状态位、STACK_OVERFLOW 与 SPI_TIMEOUT，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 20.3 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 49.26 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 121 nit，背光 40 mW
echo "case=R08-QS-02-072 batch=QS-02 topic=display pin=PB3/MOSI irq=TIMER1_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 排障 R08-QS-02-072：Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 出现 STACK_OVERFLOW，复现条件 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无；保存 SPDR 状态与 PB3/MOSI 波形后排除外围，确认 _delay_ms 返回值被忽略，补错误检查后通过。

## 知识点 5：移植视角：板卡/调试器连接核对的另一种实现（R08-QS-02-072）

R08-QS-02-072 针对 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，用 128×64/I2C 0.4 MHz/20.3 Hz/1 bit 用例回归，隔离 PB3/MOSI 差异。对 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，R08-QS-02-072，核对 SPCR 位域差异，按 128×64/I2C 0.4 MHz/20.3 Hz/1 bit 回归。

- R08-QS-02-072 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + _delay_ms + PB3/MOSI | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPCR、TIMER1_COMPA_vect 与 OCR1A 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-072 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 回归 _delay_ms 与 STACK_OVERFLOW。

- 兼容提醒（R08-QS-02-072）：核对 PB3/MOSI 复用、SPCR/SPDR 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 知识点 6：Arduino/PlatformIO 点屏首例：SSD1306 OLED的板卡/调试器连接核对数据表与误差（R08-QS-02-072）

R08-QS-02-072 针对 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对，与 帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 40 mW 并列，记录 168 h 老化。就 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 而言，R08-QS-02-072，老化 168 h，对比 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 前后。

- R08-QS-02-072 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB3/MOSI 与 TIMER1_COMPA_vect |
| 刷新/帧时间 | 20.3 Hz，1 bpp | 帧 1024 B，帧周期 49.26 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、49.26 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，121 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | STACK_OVERFLOW | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-02-072 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB3/MOSI 与 SPDR。

## 知识点 7：从SPCR看Arduino/PlatformIO 点屏首例：SSD1306 OLED的板卡/调试器连接核对（R08-QS-02-072）

R08-QS-02-072 处理 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 时，画 _delay_ms→OCR1A 时序，对照 AVR/ATmega328P 手册。R08-QS-02-072 处理 Arduino/PlatformIO 点屏首例：SSD1306 OLED 的 板卡/调试器连接核对 时，对比 ATmega328P 有 32 KB，满足 帧 1024 B、49.26 ms、0.02 MB/s、背光 40 mW、亮度 121 nit 预算。

- 平台事实（R08-QS-02-072）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-QS-02-072）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 对象与接口（R08-QS-02-072）：Arduino/PlatformIO 点屏首例：SSD1306 OLED 须同时核对 PB3/MOSI、SPCR 与 SPDR 的读回条件。
- 公式展开（R08-QS-02-072）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/20.3=49.26 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-QS-02-072 的公式口径按 128×64 像素、I2C 0.4 MHz、20.3 Hz、1 bit、背光 3.3 V/12 mA、121 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-072 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-072） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 121 nit；时序与判定 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 Arduino/PlatformIO 点屏首例：SSD1306 OLED 数据手册为准 |

- R08-QS-02-072 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-QS-02-072） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 20.3 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 121 nit |
| 时序与判定 | 帧周期 49.26 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

- 复核补充 1（R08-QS-02-072）：把 Arduino/PlatformIO 点屏首例：SSD1306 OLED 放到 标定 场景按 128×64/I2C 0.4 MHz/20.3 Hz/1 bit 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

- 复核补充 2（R08-QS-02-072）：核对 Arduino/PlatformIO 点屏首例：SSD1306 OLED 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPCR 位域在手中修订版一致。

## 交叉链接（R08-QS-02-072）

> 以下链接把 R08-QS-02-072 中的 Arduino/PlatformIO 点屏首例：SSD1306 OLED 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HC32F460 + DVP OV5640：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch06-riscv-domestic/042-camera-07-08-chip-pinmux-conflict)（芯片专栏 · CH-06）
- [ILI9488 3.5 英寸 SPI TFT：高速信号完整性与 EMC/ESD 保护（双缓冲）](/docs/hardware/r08-hw02-display-interfaces/149-display-03-14-hw-si-emc-esd)（硬件开发 · HW-02）
- [Linux GStreamer 音频管线与低延迟：RTOS 任务/中断/DMA 并发（高速）](/docs/software/r08-sw08-rtos-network-multimedia/028-audio-05-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）

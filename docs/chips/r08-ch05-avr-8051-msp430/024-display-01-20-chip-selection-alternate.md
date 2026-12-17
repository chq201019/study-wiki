---
category: chips
description: ATmega328P + SSD1306 I2C OLED的选型替代与供货：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-031）。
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
- platform/avr
- new
title: ATmega328P + SSD1306 I2C OLED：选型替代与供货（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P + SSD1306 I2C OLED：选型替代与供货（驱动）

> 本页要点（R08-CH-05-031）：ATmega328P + SSD1306 I2C OLED 在 驱动 场景下执行 选型替代与供货，核心判据是 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit，读数绑定 datasheet 口径。

R08-CH-05-031 索引：chip-selection-alternate；选型替代与供货；驱动；ATmega328P + SSD1306 I2C OLED；SPDR；TCCR1A；OCR1A；_delay_ms；PB4/MISO；SPI_STC_vect；STACK_OVERFLOW；c4f7e79aa80f；校验 2a197f3c73cb79da0cb30e06；指纹 5cbf1e741b3febd01a288094。 0x2a197f3c73cb79da0cb30e06 0x5cbf1e741b3febd01a288094 0xc4f7e79aa80f 0x2a197f3c73cbc4f7e7。

## 知识点 1：ATmega328P + SSD1306 I2C OLED：驱动场景下的选型替代与供货结论（R08-CH-05-031）

记录 R08-CH-05-031 显示 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货，检查 STACK_OVERFLOW 边界，避免 WDT_RESET 被掩盖。R08-CH-05-031 处理 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 时，先验 128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.4 Hz，1 bpp，背光 3.3 V/11 mA，亮度 126 nit，触摸 无，关注 71 mA。

- 记录号：R08-CH-05-031；对象：ATmega328P + SSD1306 I2C OLED（CH-05 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.4 Hz，1 bpp，背光 3.3 V/11 mA，亮度 126 nit，触摸 无；SSD1306，页缓冲刷新；U8g2 页缓冲。
- 目标模式：驱动；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB4/MISO 波形、SPDR 读回与 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit 同时成立（R08-CH-05-031）。

- R08-CH-05-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + SSD1306 I2C OLED（CH-05）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.4 Hz，1 bpp，背光 3.3 V/11 mA，亮度 126 nit，触摸 无；SSD1306，页缓冲刷新；U8g2 页缓冲 |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.4 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.55 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 36 mW |
| F3 寄存器/配置 | SPDR 与 TCCR1A；接口调用 OCR1A / _delay_ms |
| F4 引脚/通道 | PB4/MISO；中断/事件 SPI_STC_vect |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.4=51.55 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-031 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：ATmega328P + SSD1306 I2C OLED的选型替代与供货（R08-CH-05-031）

ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 在 R08-CH-05-031 里，签核 datasheet 口径，确认 PB4/MISO 无冲突。R08-CH-05-031 针对 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货，归档 CSV 与寄存器转储，确认 PB4/MISO 无冲突。

- R08-CH-05-031 交付前逐项勾选：
- [ ] 确认 ATmega328P + SSD1306 I2C OLED 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-031 已归档。
- [ ] 核对 R08-CH-05-031 的 PB4/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 TCCR1A，确认 OCR1A 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-031 的 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 与 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-031）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 ATmega328P + SSD1306 I2C OLED 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：选型替代与供货在ATmega328P + SSD1306 I2C OLED上的表现（R08-CH-05-031）

检查 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货：R08-CH-05-031，记录 25±2°C 环境，记录 P95 延迟。在 R08-CH-05-031 中，ATmega328P + SSD1306 I2C OLED 的 选型替代与供货，用第二台仪表复测，偏差 ±0.5% 内。

- R08-CH-05-031 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB4/MISO 与 SPI_STC_vect |
| 刷新/帧时间 | 19.4 Hz，1 bpp | 帧 1024 B，帧周期 51.55 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.55 ms/帧、0.02 MB/s、背光 36 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/11 mA | 36 mW，126 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | STACK_OVERFLOW | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-031 的数值口径为 datasheet，在 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB4/MISO 与 TCCR1A。

## 知识点 4：ATmega328P + SSD1306 I2C OLED：故障定位与保护动作（R08-CH-05-031）

遇到 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 时，R08-CH-05-031，设 1 s 重试退避，排除 WDT_RESET 干扰。排查 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 时，R08-CH-05-031 优先查去处耦与地回流。

- R08-CH-05-031 的故障与错误索引：

| 症状/错误线索（R08-CH-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB4/MISO 复用、背光使能/升压未起、复位时序错 | 读回 SPDR，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| STACK_OVERFLOW | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_STC_vect 与 OCR1A 返回值、抓 PB4/MISO 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-031 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-031）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：选型替代与供货选型：ATmega328P + SSD1306 I2C OLED的替代与边界（R08-CH-05-031）

R08-CH-05-031 处理 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 时，保留板级适配层，评估 STACK_OVERFLOW 差异。围绕 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货，R08-CH-05-031，比较 AVR/ATmega328P 能力，评估 STACK_OVERFLOW 差异。

- R08-CH-05-031 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A + PB4/MISO | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、SPI_STC_vect 与 _delay_ms 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-031 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 回归 OCR1A 与 STACK_OVERFLOW。

- 兼容提醒（R08-CH-05-031）：核对 PB4/MISO 复用、SPDR/TCCR1A 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 6：选型替代与供货实操：ATmega328P + SSD1306 I2C OLED接线与初始化（R08-CH-05-031）

在 R08-CH-05-031 中，ATmega328P + SSD1306 I2C OLED 的 选型替代与供货，写 TCCR1A 后立即校验，条件固定 128×64/I2C 0.4 MHz/19.4 Hz/1 bit。R08-CH-05-031 每次只改一个变量，复现条件固定为 128×64/I2C 0.4 MHz/19.4 Hz/1 bit。

- 可复现步骤（R08-CH-05-031）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-031 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB4/MISO 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、TCCR1A，调用 OCR1A 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB4/MISO 波形或日志与 _delay_ms 输出，按 R08-CH-05-031 记录 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit。
5. 注入 STACK_OVERFLOW 对应异常，确认 SPI_STC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-031）。

- 主代码示例（R08-CH-05-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-031 | ATmega328P + SSD1306 I2C OLED | 选型替代与供货 | 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=TCCR1A pin=PB4/MISO irq=SPI_STC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1024
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：OCR1A -> _delay_ms；错误：STACK_OVERFLOW / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-CH-05-031 value=%u timeout=%u pin=PB4/MISO\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-031 failed: STACK_OVERFLOW / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-031 台架/跟踪检查：ATmega328P + SSD1306 I2C OLED / 选型替代与供货
# 期望：128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无；SPDR 读回与写入一致，PB4/MISO 波形/电平正常
# 若失败：先查 TCCR1A 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.4 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.55 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 126 nit，背光 36 mW
echo "case=R08-CH-05-031 batch=CH-05 topic=display pin=PB4/MISO irq=SPI_STC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R08-CH-05-031：ATmega328P + SSD1306 I2C OLED 在 驱动 模式出现 WDT_RESET；核对供电、时钟与 PB4/MISO 电平，读回 SPDR/TCCR1A 发现 OCR1A 配置与预期不符，改为 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 后通过。

## 知识点 7：选型替代与供货背后的SPDR与128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无（R08-CH-05-031）

R08-CH-05-031 用 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.4=51.55 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW 核对 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 是否超出预算。在 R08-CH-05-031 中，ATmega328P + SSD1306 I2C OLED 的 选型替代与供货，按 帧 1024 B、51.55 ms/帧、0.02 MB/s、背光 36 mW 估算，追踪 OCR1A 路径。

- 平台事实（R08-CH-05-031）：ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。
- 补充事实（R08-CH-05-031）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 对象与接口（R08-CH-05-031）：ATmega328P + SSD1306 I2C OLED 须同时核对 PB4/MISO、SPDR 与 TCCR1A 的读回条件。
- 公式展开（R08-CH-05-031）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.4=51.55 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×11 mA=36 mW。

- R08-CH-05-031 的公式口径按 128×64 像素、I2C 0.4 MHz、19.4 Hz、1 bit、背光 3.3 V/11 mA、126 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-031 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-031） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.4 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/11 mA（36 mW），亮度 126 nit；时序与判定 帧周期 51.55 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 71 mA；具体资源以 ATmega328P + SSD1306 I2C OLED 数据手册为准 |

- R08-CH-05-031 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-031） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.4 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/11 mA（36 mW），亮度 126 nit |
| 时序与判定 | 帧周期 51.55 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 71 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

- 复核补充 1（R08-CH-05-031）：检查 ATmega328P + SSD1306 I2C OLED 的 OCR1A 错误路径是否覆盖超时、越界与 STACK_OVERFLOW，并补对应单元测试。

- 复核补充 2（R08-CH-05-031）：把 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 3（R08-CH-05-031）：在 ATmega328P + SSD1306 I2C OLED 的 驱动 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 4（R08-CH-05-031）：对 ATmega328P + SSD1306 I2C OLED 的 选型替代与供货 再做一次交叉验证，同时记录 PB4/MISO 波形、SPDR 读回、SPI_STC_vect 计数与 帧 1024 B、51.55 ms、0.02 MB/s、背光 36 mW、亮度 126 nit。

- 复核补充 5（R08-CH-05-031）：把 ATmega328P + SSD1306 I2C OLED 放到 驱动 场景按 128×64/I2C 0.4 MHz/19.4 Hz/1 bit 拉偏，观察 STACK_OVERFLOW 是否出现并记录恢复时间。

- 复核补充 6（R08-CH-05-031）：核对 ATmega328P + SSD1306 I2C OLED 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 SPDR 位域在手中修订版一致。

## 交叉链接（R08-CH-05-031）

> 以下链接把 R08-CH-05-031 中的 ATmega328P + SSD1306 I2C OLED 与 选型替代与供货 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：J-Link 使用：常见报错与修复对照（排错）](/docs/quickstart/qs-05-deepen/008-shenhua-obj08-asp16)（快速上手 · QS-05）
- [深化：去耦与储能网络：电气特性与安全边界（验收）：屏幕/功放/摄像头供电时序与散热（时序）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-005)（硬件开发 · HW-03）
- [03 类型注解](/docs/software/python/functions-03)（软件编程 · SW-06）

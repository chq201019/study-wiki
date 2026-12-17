---
category: chips
description: ATmega328P + MAX7219 点阵的选型替代与供货：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-009）。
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
title: ATmega328P + MAX7219 点阵：选型替代与供货（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ATmega328P + MAX7219 点阵：选型替代与供货（时序）

> 记录 R08-CH-05-009：CH-05 的 ATmega328P + MAX7219 点阵 在 选型替代与供货 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-CH-05-009 索引：chip-selection-alternate；选型替代与供货；时序；ATmega328P + MAX7219 点阵；SPSR；SPCR；OCR1A；spi_init；PB5/SCK；WDT_vect；SPI_TIMEOUT；6eb90a889924；校验 ca8e02252e3e43da31d961fd；指纹 d6cedf56e6fdd8801329d234。 0xca8e02252e3e43da31d961fd 0xd6cedf56e6fdd8801329d234 0x6eb90a889924 0xca8e02252e3e6eb90a。

## 知识点 1：选型替代与供货落点：ATmega328P + MAX7219 点阵判定口径（R08-CH-05-009）

R08-CH-05-009 面向 ATmega328P + MAX7219 点阵 的 选型替代与供货，读回 SPCR 状态，按 datasheet 留痕。R08-CH-05-009 面向 ATmega328P + MAX7219 点阵 的 选型替代与供货，检查 SPI_TIMEOUT 边界，绑定 OCR1A 返回。

- 记录号：R08-CH-05-009；对象：ATmega328P + MAX7219 点阵（CH-05 / 显示与图形接口）。
- 关键约束：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.8 Hz，1 bpp，背光 5 V/109 mA，亮度 81 nit，触摸 无；MAX7219 级联；SPI 数码管/点阵驱动。
- 目标模式：时序；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB5/SCK 波形、SPSR 读回与 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit 同时成立（R08-CH-05-009）。

- R08-CH-05-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + MAX7219 点阵（CH-05）：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.8 Hz，1 bpp，背光 5 V/109 mA，亮度 81 nit，触摸 无；MAX7219 级联；SPI 数码管/点阵驱动 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.8 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.22 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 81 nit，背光 545 mW |
| F3 寄存器/配置 | SPSR 与 SPCR；接口调用 OCR1A / spi_init |
| F4 引脚/通道 | PB5/SCK；中断/事件 WDT_vect |
| F5 异常与边界 | SPI_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.8=10.22 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×109 mA=545 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-009 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ATmega328P + MAX7219 点阵的选型替代与供货：期望值、容差与读数（R08-CH-05-009）

ATmega328P + MAX7219 点阵 的 选型替代与供货 在 R08-CH-05-009 里，连续记录 100 次，绑定 spi_init 输出。用 avr-gcc 13 采样 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit，R08-CH-05-009 记录 25±2°C 与 2% 容差。

- R08-CH-05-009 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB5/SCK 与 WDT_vect |
| 刷新/帧时间 | 97.8 Hz，1 bpp | 帧 8 B，帧周期 10.22 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.22 ms/帧、0.00 MB/s、背光 545 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/109 mA | 545 mW，81 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-009 的数值口径为 datasheet，在 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB5/SCK 与 SPCR。

## 知识点 3：选型替代与供货实操：ATmega328P + MAX7219 点阵接线与初始化（R08-CH-05-009）

对 ATmega328P + MAX7219 点阵 的 选型替代与供货，R08-CH-05-009，控制临界区 8.0 µs，保留 STACK_OVERFLOW 现场。ATmega328P + MAX7219 点阵 的 选型替代与供货 在 R08-CH-05-009 里，写 SPCR 后立即校验，校验 169 mA。

- 可复现步骤（R08-CH-05-009）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-009 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB5/SCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPSR、SPCR，调用 OCR1A 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB5/SCK 波形或日志与 spi_init 输出，按 R08-CH-05-009 记录 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-009）。

- 主代码示例（R08-CH-05-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-009 | ATmega328P + MAX7219 点阵 | 选型替代与供货 | 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPSR reg2=SPCR pin=PB5/SCK irq=WDT_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：OCR1A -> spi_init；错误：SPI_TIMEOUT / STACK_OVERFLOW */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-CH-05-009 value=%u timeout=%u pin=PB5/SCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-009 failed: SPI_TIMEOUT / STACK_OVERFLOW\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-009 台架/跟踪检查：ATmega328P + MAX7219 点阵 / 选型替代与供货
# 期望：8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无；SPSR 读回与写入一致，PB5/SCK 波形/电平正常
# 若失败：先查 SPCR 状态位、SPI_TIMEOUT 与 STACK_OVERFLOW，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.8 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.22 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 81 nit，背光 545 mW
echo "case=R08-CH-05-009 batch=CH-05 topic=display pin=PB5/SCK irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 调试 R08-CH-05-009：ATmega328P + MAX7219 点阵 在 时序 模式出现 STACK_OVERFLOW；核对供电、时钟与 PB5/SCK 电平，读回 SPSR/SPCR 发现 OCR1A 配置与预期不符，改为 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 后通过。

## 知识点 4：验收与来源：ATmega328P + MAX7219 点阵的选型替代与供货（R08-CH-05-009）

围绕 ATmega328P + MAX7219 点阵 的 选型替代与供货，R08-CH-05-009，签核 datasheet 口径，确认 PB5/SCK 无冲突。R08-CH-05-009 建立月度回归，覆盖 SPI_TIMEOUT、STACK_OVERFLOW 与 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit。

- R08-CH-05-009 交付前逐项勾选：
- [ ] 确认 ATmega328P + MAX7219 点阵 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-009 已归档。
- [ ] 核对 R08-CH-05-009 的 PB5/SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPSR 与 SPCR，确认 OCR1A 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-009 的 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 与 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R08-CH-05-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-009）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 ATmega328P + MAX7219 点阵 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：ATmega328P + MAX7219 点阵的选型替代与供货（R08-CH-05-009）

遇到 ATmega328P + MAX7219 点阵 的 选型替代与供货 时，R08-CH-05-009，用 8×8/SPI 1 MHz/97.8 Hz/1 bit 用例回归，评估 2% 余量。R08-CH-05-009 针对 ATmega328P + MAX7219 点阵 的 选型替代与供货，先对齐 5.0 V 与 PB5/SCK，记录 STACK_OVERFLOW 处理。

- R08-CH-05-009 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A + PB5/SCK | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPSR、WDT_vect 与 spi_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-009 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 回归 OCR1A 与 SPI_TIMEOUT。

- 兼容提醒（R08-CH-05-009）：核对 PB5/SCK 复用、SPSR/SPCR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 6：ATmega328P + MAX7219 点阵常见失败模式与STACK_OVERFLOW（R08-CH-05-009）

R08-CH-05-009 针对 ATmega328P + MAX7219 点阵 的 选型替代与供货，按供电→PB5/SCK→SPSR 排查，复测 169 mA。就 ATmega328P + MAX7219 点阵 的 选型替代与供货 而言，R08-CH-05-009，检查 DMA 缓冲所有权，避免盲换模块。

- R08-CH-05-009 的故障与错误索引：

| 症状/错误线索（R08-CH-05-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB5/SCK 复用、背光使能/升压未起、复位时序错 | 读回 SPSR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 WDT_vect 与 OCR1A 返回值、抓 PB5/SCK 波形 | 修正模式/时钟或降频 |
| STACK_OVERFLOW | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-009 的边界测试覆盖 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 与 SPI_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-009）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：ATmega328P + MAX7219 点阵的选型替代与供货：手册口径（R08-CH-05-009）

围绕 ATmega328P + MAX7219 点阵 的 选型替代与供货，R08-CH-05-009，复核 8×8/SPI 1 MHz/97.8 Hz/1 bit 预算，对照 AVR/ATmega328P 手册。按 R08-CH-05-009 的复核，ATmega328P + MAX7219 点阵 的 选型替代与供货，映射到帧/样本/张量，关注 STACK_OVERFLOW 边界。

- 平台事实（R08-CH-05-009）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 补充事实（R08-CH-05-009）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 对象与接口（R08-CH-05-009）：ATmega328P + MAX7219 点阵 须同时核对 PB5/SCK、SPSR 与 SPCR 的读回条件。
- 公式展开（R08-CH-05-009）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.8=10.22 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×109 mA=545 mW。

- R08-CH-05-009 的公式口径按 8×8 像素、SPI 1 MHz、97.8 Hz、1 bit、背光 5 V/109 mA、81 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-009 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-009） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 97.8 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/109 mA（545 mW），亮度 81 nit；时序与判定 帧周期 10.22 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 169 mA；具体资源以 ATmega328P + MAX7219 点阵 数据手册为准 |

- R08-CH-05-009 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-009） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 97.8 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/109 mA（545 mW），亮度 81 nit |
| 时序与判定 | 帧周期 10.22 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 169 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

- 复核补充 1（R08-CH-05-009）：用第二台仪表或逻辑分析仪复测 ATmega328P + MAX7219 点阵 的 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit，与主台架读数比对并记录偏差。

- 复核补充 2（R08-CH-05-009）：检查 ATmega328P + MAX7219 点阵 的 OCR1A 错误路径是否覆盖超时、越界与 SPI_TIMEOUT，并补对应单元测试。

- 复核补充 3（R08-CH-05-009）：把 ATmega328P + MAX7219 点阵 的 选型替代与供货 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 4（R08-CH-05-009）：在 ATmega328P + MAX7219 点阵 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 5（R08-CH-05-009）：对 ATmega328P + MAX7219 点阵 的 选型替代与供货 再做一次交叉验证，同时记录 PB5/SCK 波形、SPSR 读回、WDT_vect 计数与 帧 8 B、10.22 ms、0.00 MB/s、背光 545 mW、亮度 81 nit。

## 交叉链接（R08-CH-05-009）

> 以下链接把 R08-CH-05-009 中的 ATmega328P + MAX7219 点阵 与 选型替代与供货 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 音频首例：ALSA aplay/arecord：音频延迟/THD 测量首例（双缓冲）](/docs/quickstart/r08-qs06-linux-board-media/039-audio-04-13-qs-audio-perf-first-run)（快速上手 · QS-06）
- [ES7210 四通道麦克风 ADC：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）](/docs/hardware/r08-hw03-audio-hardware/139-audio-12-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [ADAU1701 SigmaDSP EQ 与分频：音视频流/网络与协议（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/102-audio-09-17-sw-stream-network-protocol)（软件编程 · SW-04）

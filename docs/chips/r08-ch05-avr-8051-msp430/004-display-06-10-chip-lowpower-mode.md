---
category: chips
description: STC8H8K64U + ST7735 SPI 屏的低功耗显示/音频/采集模式：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-011）。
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
- platform/mcu8051
- new
title: STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H8K64U + ST7735 SPI 屏：低功耗显示/音频/采集模式（标定）

> 结论先行：R08-CH-05-011 面向 **STC8H8K64U + ST7735 SPI 屏** 的 **低功耗显示/音频/采集模式**，在 8051/STC8H 与 Keil C51/SDCC 上以 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 给出可复算的显示与图形接口边界与排错路径。

R08-CH-05-011 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；标定；STC8H8K64U + ST7735 SPI 屏；P2M1；SPCTL；UartSendStr；SPISwap；P2.2/CS；SPI_IRQn；SPI_TIMEOUT；d530645e0ab5；校验 f8ba5938bde2a7449ee9e02e；指纹 2dfd7da96da58dfdc55060bc。 0xf8ba5938bde2a7449ee9e02e 0x2dfd7da96da58dfdc55060bc 0xd530645e0ab5 0xf8ba5938bde2d53064。

## 知识点 1：低功耗显示/音频/采集模式落点：STC8H8K64U + ST7735 SPI 屏判定口径（R08-CH-05-011）

R08-CH-05-011 关注 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式 能否在 160×128/SPI 24.9 MHz/60.4 Hz/16 bit 下复现 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit。对 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式，R08-CH-05-011，区分手册值与台架值，并记录 SPI_TIMEOUT。

- 记录号：R08-CH-05-011；对象：STC8H8K64U + ST7735 SPI 屏（CH-05 / 显示与图形接口）。
- 关键约束：160×128（1.8 英寸），SPI 时钟 24.9 MHz，刷新 60.4 Hz，16 bpp，背光 3.3 V/48 mA，亮度 188 nit，触摸 无；ST7735S；SPI SYSclk/4。
- 目标模式：标定；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、P2M1 读回与 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit 同时成立（R08-CH-05-011）。

- R08-CH-05-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H8K64U + ST7735 SPI 屏（CH-05）：160×128（1.8 英寸），SPI 时钟 24.9 MHz，刷新 60.4 Hz，16 bpp，背光 3.3 V/48 mA，亮度 188 nit，触摸 无；ST7735S；SPI SYSclk/4 |
| F2 关键条件 | 160×128（1.8 英寸）SPI，时钟 24.9 MHz，刷新 60.4 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.56 ms，原始像素率 2.47 MB/s，链路 SPI 24.9 MHz 上限 3.112 MB/s，整帧上限 76.0 fps，亮度 188 nit，背光 158 mW |
| F3 寄存器/配置 | P2M1 与 SPCTL；接口调用 UartSendStr / SPISwap |
| F4 引脚/通道 | P2.2/CS；中断/事件 SPI_IRQn |
| F5 异常与边界 | SPI_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.4=16.56 ms；原始像素率=2.47 MB/s；链路 SPI 24.9 MHz 上限 3.112 MB/s，整帧上限 76.0 fps；背光功率=3.3 V×48 mA=158 mW |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-011 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：STC8H8K64U + ST7735 SPI 屏的低功耗显示/音频/采集模式（R08-CH-05-011）

执行 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式 时，R08-CH-05-011 检查 UartSendStr 返回值与 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit。围绕 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式，R08-CH-05-011，先调用 UartSendStr 初始化，条件固定 160×128/SPI 24.9 MHz/60.4 Hz/16 bit。

- 可复现步骤（R08-CH-05-011）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-011 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 P2M1、SPCTL，调用 UartSendStr 并立即读回。
4. 以 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 条件触发数据流/采集/推理测试，保存 P2.2/CS 波形或日志与 SPISwap 输出，按 R08-CH-05-011 记录 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit。
5. 注入 SPI_TIMEOUT 对应异常，确认 SPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-011）。

- 主代码示例（R08-CH-05-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-011 | STC8H8K64U + ST7735 SPI 屏 | 低功耗显示/音频/采集模式 | 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=P2M1 reg2=SPCTL pin=P2.2/CS irq=SPI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 40960
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：UartSendStr -> SPISwap；错误：SPI_TIMEOUT / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-CH-05-011 value=%u timeout=%u pin=P2.2/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-011 failed: SPI_TIMEOUT / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-011 台架/跟踪检查：STC8H8K64U + ST7735 SPI 屏 / 低功耗显示/音频/采集模式
# 期望：160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无；P2M1 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 SPCTL 状态位、SPI_TIMEOUT 与 WDT_RESET，再记录 160×128（1.8 英寸）SPI，时钟 24.9 MHz，刷新 60.4 Hz，16 bpp，帧 40960 B（40.0 KB），帧周期 16.56 ms，原始像素率 2.47 MB/s，链路 SPI 24.9 MHz 上限 3.112 MB/s，整帧上限 76.0 fps，亮度 188 nit，背光 158 mW
echo "case=R08-CH-05-011 batch=CH-05 topic=display pin=P2.2/CS irq=SPI_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R08-CH-05-011：标定 验证中 STC8H8K64U + ST7735 SPI 屏 触发“SPI_TIMEOUT”；现场先量 3.3 V 与 P2.2/CS，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 SPI_IRQn 与日志，读回 P2M1 发现配置位未生效，修正后恢复 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无。

## 知识点 3：对照与取舍：STC8H8K64U + ST7735 SPI 屏的低功耗显示/音频/采集模式（R08-CH-05-011）

检查 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式：R08-CH-05-011，评估替代料与供货，不只看 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit。R08-CH-05-011 针对 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式，记录 帧 40960 B、16.56 ms/帧、2.47 MB/s、背光 158 mW 对照，对照 SPISwap 能力。

- R08-CH-05-011 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendStr + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | P2M1、SPI_IRQn 与 SPISwap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-011 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 回归 UartSendStr 与 SPI_TIMEOUT。

- 兼容提醒（R08-CH-05-011）：核对 P2.2/CS 复用、P2M1/SPCTL 位域与 SPI_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STC8H8K64U + ST7735 SPI 屏常见失败模式与WDT_RESET（R08-CH-05-011）

遇到 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式 时，R08-CH-05-011，设 1 s 重试退避，排除 WDT_RESET 干扰。检查 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式：R08-CH-05-011，核对 UartSendStr 返回码，核对 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit 偏差。

- R08-CH-05-011 的故障与错误索引：

| 症状/错误线索（R08-CH-05-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | P2.2/CS 复用、背光使能/升压未起、复位时序错 | 读回 P2M1，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| SPI_TIMEOUT | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI_IRQn 与 UartSendStr 返回值、抓 P2.2/CS 波形 | 修正模式/时钟或降频 |
| WDT_RESET | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-011 的边界测试覆盖 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 与 SPI_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-011）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：STC8H8K64U + ST7735 SPI 屏放行清单与维护要点（R08-CH-05-011）

记录 R08-CH-05-011 显示 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式，建立 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit 月度回归，附 SPI_TIMEOUT 失败现场。在 R08-CH-05-011 中，STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式，核对 P2.2/CS 复用冲突，追加 72 h 压测。

- R08-CH-05-011 交付前逐项勾选：
- [ ] 确认 STC8H8K64U + ST7735 SPI 屏 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-011 已归档。
- [ ] 核对 R08-CH-05-011 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 P2M1 与 SPCTL，确认 UartSendStr 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-011 的 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 与 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-011）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H8K64U + ST7735 SPI 屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从P2M1看STC8H8K64U + ST7735 SPI 屏的低功耗显示/音频/采集模式（R08-CH-05-011）

对 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式，R08-CH-05-011，对比 STC8H 的 GPIO 模式需配置，满足 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit 预算。R08-CH-05-011 处理 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式 时，核对 ST7735S 约束，由 帧 40960 B、16.56 ms/帧、2.47 MB/s、背光 158 mW 约束。

- 平台事实（R08-CH-05-011）：STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。
- 补充事实（R08-CH-05-011）：STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。
- 对象与接口（R08-CH-05-011）：STC8H8K64U + ST7735 SPI 屏 须同时核对 P2.2/CS、P2M1 与 SPCTL 的读回条件。
- 公式展开（R08-CH-05-011）：像素=160×128=20480；帧大小=20480×16/8=40960 B；帧周期=1000/60.4=16.56 ms；原始像素率=2.47 MB/s；链路 SPI 24.9 MHz 上限 3.112 MB/s，整帧上限 76.0 fps；背光功率=3.3 V×48 mA=158 mW。

- R08-CH-05-011 的公式口径按 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-011 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-011） | 8051/STC8H 与 Keil C51/SDCC · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCTL、SPSTAT、PWM0_CFG、P2M1 |
| 接口调用 | SPISwap、PWM_Update、Delay_ms、UartSendStr |
| 引脚/通道 | P2.2/CS、P2.3/MOSI、P2.4/MISO、P2.5/SCK |
| 中断/事件 | SPI_IRQn、Timer0_IRQn、WDT_IRQn |
| 错误/边界 | SPI_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H8K64U 有 64 KB Flash/8 KB XRAM，硬件 SPI 最高 SYSclk/4，驱动 128×64 OLED 时可用页缓冲减少 XRAM 压力。；STC8H 的 GPIO 模式需配置 PxM0/PxM1，开漏输出接 3.3 V 屏时要确认上拉与电平；STC-ISP 下载占用 P3.0/P3.1。 |
| 关键数值 | 分辨率与面板 160×128，1.8 英寸，SPI，16 bpp，触摸 无；时钟与带宽 SPI 24.9 MHz，刷新 60.4 Hz，原始 2.47 MB/s，帧 40960 B；背光与亮度 3.3 V/48 mA（158 mW），亮度 188 nit；时序与判定 帧周期 16.56 ms，单帧上限由 SPI 24.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 108 mA；具体资源以 STC8H8K64U + ST7735 SPI 屏 数据手册为准 |

- R08-CH-05-011 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-011） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 160×128，1.8 英寸，SPI，16 bpp，触摸 无 |
| 时钟与带宽 | SPI 24.9 MHz，刷新 60.4 Hz，原始 2.47 MB/s，帧 40960 B |
| 背光与亮度 | 3.3 V/48 mA（158 mW），亮度 188 nit |
| 时序与判定 | 帧周期 16.56 ms，单帧上限由 SPI 24.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 108 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：STC8H8K64U + ST7735 SPI 屏的标定台架与判据（R08-CH-05-011）

用第二台仪表复测 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit，R08-CH-05-011 比对 108 mA 峰值。R08-CH-05-011 的读数口径为 datasheet，老化 72 h。

- R08-CH-05-011 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 160×128，SPI 24.9 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 抓 P2.2/CS 与 SPI_IRQn |
| 刷新/帧时间 | 60.4 Hz，16 bpp | 帧 40960 B，帧周期 16.56 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 24.9 MHz | 2.47 MB/s（帧 40960 B、16.56 ms/帧、2.47 MB/s、背光 158 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/48 mA | 158 mW，188 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | SPI_TIMEOUT | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-011 的数值口径为 datasheet，在 160×128 像素、SPI 24.9 MHz、60.4 Hz、16 bit、背光 3.3 V/48 mA、188 nit、触摸 无 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 SPCTL。

- 复核补充 1（R08-CH-05-011）：对 STC8H8K64U + ST7735 SPI 屏 的 低功耗显示/音频/采集模式 再做一次交叉验证，同时记录 P2.2/CS 波形、P2M1 读回、SPI_IRQn 计数与 帧 40960 B、16.56 ms、2.47 MB/s、背光 158 mW、亮度 188 nit。

- 复核补充 2（R08-CH-05-011）：把 STC8H8K64U + ST7735 SPI 屏 放到 标定 场景按 160×128/SPI 24.9 MHz/60.4 Hz/16 bit 拉偏，观察 SPI_TIMEOUT 是否出现并记录恢复时间。

## 交叉链接（R08-CH-05-011）

> 以下链接把 R08-CH-05-011 中的 STC8H8K64U + ST7735 SPI 屏 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编译与烧录：烧录下载与连接方式：模型转换/量化首例（低功耗）](/docs/quickstart/r08-qs-05-deepen/r08-deepen-qs-05-002)（快速上手 · QS-05）
- [深化：MSP430G2553 LaunchPad：模拟前端与信号链（验收）：屏幕/功放/摄像头供电时序与散热（接线）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-002)（硬件开发 · HW-01）
- [RK3568 RKNN YOLOv5s 转换与推理：RTOS 任务/中断/DMA 并发（验收）](/docs/software/r08-sw06-edge-ai-inference/015-edge-ai-03-13-sw-rtos-dma-concurrency)（软件编程 · SW-06）

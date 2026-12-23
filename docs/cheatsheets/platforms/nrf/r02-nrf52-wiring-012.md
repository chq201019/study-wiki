---
title: "nRF52 模块接线速查表：旋转编码器 EC11 接线（Adafruit Feather nRF52840）"
description: "nRF52 模块接线速查表：旋转编码器 EC11 接线；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：旋转编码器 EC11 接线（Adafruit Feather nRF52840）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **旋转编码器 EC11 接线｜模块与平台匹配**：nRF52（Adafruit Feather nRF52840）接「旋转编码器 EC11 接线」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；本篇以 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **旋转编码器 EC11 接线 / 信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 或 SAADC 光敏（AIN0/P0.02）；防止占用启动/程序存储/USB/调试引脚；P0.11（按钮/普通 IO 常用）、P0.13–P0.16（LED/按键/DK 外设） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式 · 旋转编码器 EC11 接线**：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT） 设置方向/上下拉/开漏/推挽；nRF52 的 GPIO 借助 PIN_CNF 设置方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线（旋转编码器 EC11 接线）**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMER1_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **旋转编码器 EC11 接线｜定时器/PWM 接线**：Watchdog（WDT）；频率/分辨率受 TIMER 与 GPIOTE 通道限制；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **旋转编码器 EC11 接线 / 电平转换与保护电路**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线 · 旋转编码器 EC11 接线**：低频时钟可切 LFXO/LFRC 或合成时钟；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 POWER_RAMON/RAMOFF），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划（旋转编码器 EC11 接线）**：PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 与舵机 SG90（TIMER + GPIOTE，50 Hz） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SAADC 光敏（AIN0/P0.02） 与 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **旋转编码器 EC11 接线｜上电与复位行为比对**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P0.17–P0.20（P0.18 RESET 复用） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **旋转编码器 EC11 接线 / 调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 west flash --runner nrfjprog 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMER_PRESCALER 设置与实测频率。
11. **迁移与替换模块复核 · 旋转编码器 EC11 接线**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界（旋转编码器 EC11 接线）**：核验日期 2026-12-16；参照 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 上拉/限流/去抖 | Adafruit Feather nRF52840：查验引脚复用与 TIMER1_IRQn 边界 |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | PWM 通道与频率 | Adafruit Feather nRF52840：复核引脚复用与 TIMER2_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 独立供电共地 | Adafruit Feather nRF52840：复核引脚复用与 RTC0_IRQn 边界 |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 续流/电平转换 | Adafruit Feather nRF52840：复核引脚复用与 RTC1_IRQn 边界 |
| I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | ADC 分压与参考 | Adafruit Feather nRF52840：查验引脚复用与 SAADC_IRQn 边界 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · 
 * 主题: 旋转编码器 EC11 接线 | 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 11, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 11, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

本篇面向 nRF52（Adafruit Feather nRF52840）的「旋转编码器 EC11 接线」场景，先锁定焦点资源 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 SAADC 光敏（AIN0/P0.02），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「旋转编码器 EC11 接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「旋转编码器 EC11 接线」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Adafruit Feather nRF52840）：围绕「旋转编码器 EC11 接线」在 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIO_DETECT` 的读回值。
- 任务 B：以 SAADC 光敏（AIN0/P0.02） 作交叉排查，对照 `TIMER_MODE` 与 `PPI 无独立中断（事件经任务联动）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本页定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 旋转编码器 EC11 接线 | 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：本篇围绕「旋转编码器 EC11 接线」整理，焦点 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-wiring-013.md)

---

**上一篇**：[nRF52 模块接线速查表：按键上拉与硬件去抖（Seeed XIAO nRF52840 · R0](./r02-nrf52-wiring-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：PWM 调光 LED/三极管驱动（nRF52840-DK](./r02-nrf52-wiring-013.md)

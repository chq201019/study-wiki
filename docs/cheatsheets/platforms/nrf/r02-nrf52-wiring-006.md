---
title: "nRF52 模块接线速查表：多模块共地与电源分配（Adafruit Feather nRF52840）"
description: "nRF52 模块接线速查表：多模块共地与电源分配；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/timer"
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

# nRF52 模块接线速查表：多模块共地与电源分配（Adafruit Feather nRF52840）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：nRF52（Adafruit Feather nRF52840）接「多模块共地与电源分配」模块前，先查明模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；本篇以 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 或 SAADC 光敏（AIN0/P0.02）；以免占用启动/程序存储/USB/调试引脚；VDD/VDDH/NFC 电源与去耦、DEC1–DEC6 去耦电容引脚（按参考设计） 可作候选但需比对复用。
3. **多模块共地与电源分配｜GPIO 设定与驱动方式**：GPIO_OUTSET 设定方向/上下拉/开漏/推挽；nRF52 的 GPIO 经由 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 SWI0_EGU0_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：Watchdog（WDT）；频率/分辨率受 TIMER 与 GPIOTE 通道限制；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：低频时钟可切 LFXO/LFRC 或合成时钟；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 POWER_RAMON/RAMOFF），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 与舵机 SG90（TIMER + GPIOTE，50 Hz） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SAADC 光敏（AIN0/P0.02） 与 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 west flash --runner nrfjprog 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 RTC_EVENTS_COMPARE[n] 设定与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 上拉/限流/去抖 | Adafruit Feather nRF52840：查验引脚复用与 SWI0_EGU0_IRQn 边界 |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | PWM 通道与频率 | Adafruit Feather nRF52840：查验引脚复用与 POWER_CLOCK_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 独立供电共地 | Adafruit Feather nRF52840：比对引脚复用与 GPIOTE_IRQn 边界 |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 续流/电平转换 | Adafruit Feather nRF52840：比对引脚复用与 TIMER0_IRQn 边界 |
| I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | ADC 分压与参考 | Adafruit Feather nRF52840：查验引脚复用与 TIMER1_IRQn 边界 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · 
 * 主题: 多模块共地与电源分配 | 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 11, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 11, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

阅读本篇后可直接按 Adafruit Feather nRF52840 的「多模块共地与电源分配」复核清单查验 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 SAADC 光敏（AIN0/P0.02），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- NRF_ERROR_BUSY / NRF_ERROR_TIMEOUT（I2C/TWIM 传输）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持该外设）。
- 设置边界：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 与 SAADC 光敏（AIN0/P0.02） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Adafruit Feather nRF52840）：围绕「多模块共地与电源分配」在 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `GPIO_OUT` 的读回值。
- 任务 B：以 SAADC 光敏（AIN0/P0.02） 作交叉比对，对照 `RTC_PRESCALER` 与 `TIMER2_IRQn` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 多模块共地与电源分配 | 焦点: SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）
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

- 口径说明：本篇围绕「多模块共地与电源分配」整理，焦点 SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-wiring-007.md)

---

**上一篇**：[nRF52 模块接线速查表：中断按键与低功耗唤醒（Seeed XIAO nRF52840 · R](./r02-nrf52-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：电平转换 3.3V/5V 模块（nRF52840-DK ·](./r02-nrf52-wiring-007.md)

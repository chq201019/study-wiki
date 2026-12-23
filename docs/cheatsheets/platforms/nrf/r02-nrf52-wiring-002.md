---
title: "nRF52 模块接线速查表：1-Wire DS18B20 温度传感器（nRF52840 Dongle）"
description: "nRF52 模块接线速查表：1-Wire DS18B20 温度传感器；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：1-Wire DS18B20 温度传感器（nRF52840 Dongle）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：nRF52（nRF52840 Dongle）接「1-Wire DS18B20 温度传感器」模块前，先查明模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；本篇以低功耗唤醒按键（SENSE + System OFF） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接低功耗唤醒按键（SENSE + System OFF） 或按键（P0.11 上拉 + GPIOTE PORT/IN 事件）；以免占用启动/程序存储/USB/调试引脚；SWDIO/SWCLK（调试，固定引脚）、VDD/VDDH/NFC 电源与去耦可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIO_OUT 设定方向/上下拉/开漏/推挽；P1 端口仅在 nRF52840/52833 等型号存在；nRF52 的 GPIO 借助 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 PPI 无独立中断（事件经任务联动），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；无独立硬 PWM 外设（nRF52 无 PWM 控制器）；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 GPIO_PIN_CNF[n].SENSE（唤醒）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） 与 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 与低功耗唤醒按键（SENSE + System OFF） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为复核 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；DEC1–DEC6 去耦电容引脚（按参考设计） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 west build -t menuconfig 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 RTC_CC[0–3] 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16） | 低功耗唤醒按键（SENSE + System OFF） | 上拉/限流/去抖 | nRF52840 Dongle：比对引脚复用与 PPI 无独立中断（事件经任务联动） 边界 |
| I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | 低功耗唤醒按键（SENSE + System OFF） | PWM 通道与频率 | nRF52840 Dongle：查验引脚复用与 SWI0_EGU0_IRQn 边界 |
| SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） | 低功耗唤醒按键（SENSE + System OFF） | 独立供电共地 | nRF52840 Dongle：比对引脚复用与 POWER_CLOCK_IRQn 边界 |
| 超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） | 低功耗唤醒按键（SENSE + System OFF） | 续流/电平转换 | nRF52840 Dongle：比对引脚复用与 GPIOTE_IRQn 边界 |
| SAADC 光敏（AIN0/P0.02） | 低功耗唤醒按键（SENSE + System OFF） | ADC 分压与参考 | nRF52840 Dongle：查验引脚复用与 TIMER0_IRQn 边界 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF52 · nRF52840 Dongle · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: 低功耗唤醒按键（SENSE + System OFF） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1200, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本页后可直接按 nRF52840 Dongle 的「1-Wire DS18B20 温度传感器」比对清单复核低功耗唤醒按键（SENSE + System OFF） 与按键（P0.11 上拉 + GPIOTE PORT/IN 事件），以免把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- 设置边界：低功耗唤醒按键（SENSE + System OFF） 与按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52840 Dongle）：围绕「1-Wire DS18B20 温度传感器」在低功耗唤醒按键（SENSE + System OFF） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并复核 `GPIO_PIN_CNF[n]（DIR/INPUT/PULL/P0.00 等）` 的读回值。
- 任务 B：以按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 作交叉复核，对照 `TIMER_TASKS_START/STOP/CLEAR` 与 `TIMER1_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「APP_ERROR_CHECK 触发断言/死循环」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 低功耗唤醒按键（SENSE + System OFF）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：核验口径：nRF52 的低功耗唤醒按键（SENSE + System OFF） 与按键（P0.11 上拉 + GPIOTE PORT/IN 事件） 相关数据来自 nRF52840 Product Specification v1.11 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf52-wiring-003.md)

---

**上一篇**：[nRF52 模块接线速查表：光敏/LDR 与 ADC 分压（nRF52840-DK ·](./r02-nrf52-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 模块接线速查表：电机驱动 A4988/TB6612（nRF52832-DK · R0](./r02-nrf52-wiring-003.md)

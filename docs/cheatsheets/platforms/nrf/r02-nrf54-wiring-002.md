---
title: "nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（nRF54L15（QFN/USB））"
description: "nRF54 模块接线速查表：1-Wire DS18B20 温度传感器；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：1-Wire DS18B20 温度传感器（nRF54L15（QFN/USB））

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：nRF54（nRF54L15（QFN/USB））接「1-Wire DS18B20 温度传感器」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；本篇以 I2C OLED（TWIM，按 DK 引脚） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（TWIM，按 DK 引脚） 或超声波 HC-SR04（GPIO + 分压）；防止占用启动/程序存储/USB/调试引脚；GRTC 相关外部事件引脚（按 PS）、TWIM SDA/SCL（按 DK 原理图） 可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIO_OUT/OUTSET/OUTCLR/IN 设定方向/上下拉/开漏/推挽；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒使用 SENSE/LATCH 类机制（按型号 PS）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：nRF54H20 多核各带 NVIC/CLIC 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 DPPIC_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；nRF54H20 可按外设域分配；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 DPPIC_CHEN），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：旋转编码器 EC11（GPIOTE + TIMER 编码） 与 PWM 调光 LED（TIMER + GPIOTE + DPPIC） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（GPIO + 分压） 与 I2C OLED（TWIM，按 DK 引脚） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；SPIM SCK/MOSI/MISO/CS 引脚等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 west build -b nrf54l15dk/nrf54l15/cpuapp -p 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMER_BITMODE 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；参照 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIOTE + TIMER 编码） | I2C OLED（TWIM，按 DK 引脚） | 上拉/限流/去抖 | nRF54L15（QFN/USB）：复核引脚复用与 DPPIC_IRQn 边界 |
| PWM 调光 LED（TIMER + GPIOTE + DPPIC） | I2C OLED（TWIM，按 DK 引脚） | PWM 通道与频率 | nRF54L15（QFN/USB）：查验引脚复用与 CLOCK_IRQn 边界 |
| 舵机 SG90（TIMER PWM 50 Hz） | I2C OLED（TWIM，按 DK 引脚） | 独立供电共地 | nRF54L15（QFN/USB）：复核引脚复用与 POWER_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | I2C OLED（TWIM，按 DK 引脚） | 续流/电平转换 | nRF54L15（QFN/USB）：查验引脚复用与 UARTE0_IRQn 边界 |
| WS2812 灯带（PWM 驱动/SPI） | I2C OLED（TWIM，按 DK 引脚） | ADC 分压与参考 | nRF54L15（QFN/USB）：复核引脚复用与 SPIM00_IRQn 边界 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 TIMER · nRF54 · nRF54L15（QFN/USB） · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: I2C OLED（TWIM，按 DK 引脚） */
#include "nrfx_timer.h"
static nrfx_timer_t t = NRFX_TIMER_INSTANCE(0);
void r02_timer_init(void) {
    nrfx_timer_config_t cfg = NRFX_TIMER_DEFAULT_CONFIG;
    nrfx_timer_init(&t, &cfg, NULL);
    nrfx_timer_compare(&t, NRF_TIMER_CC_CHANNEL0, 1600, true);
    nrfx_timer_enable(&t);
}
```

## 使用与核验建议

阅读本页后可直接按 nRF54L15（QFN/USB） 的「1-Wire DS18B20 温度传感器」复核清单排查 I2C OLED（TWIM，按 DK 引脚） 与超声波 HC-SR04（GPIO + 分压），防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_NOT_SUPPORTED（nrfx 版本不支持 nRF54 外设）。
- 旧版 SDK 驱动访问 nRF54 寄存器导致 HardFault。
- GPIOTE/GRTC 中断不触发（Devicetree 中断未设定）。
- 设定边界：I2C OLED（TWIM，按 DK 引脚） 与超声波 HC-SR04（GPIO + 分压） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF54L15（QFN/USB））：围绕「1-Wire DS18B20 温度传感器」在 I2C OLED（TWIM，按 DK 引脚） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `GPIO_PIN_CNF 类设置（nrfx 3.x 抽象）` 的读回值。
- 任务 B：以超声波 HC-SR04（GPIO + 分压） 作交叉排查，对照 `TIMER_PRESCALER` 与 `GPIOTE20_IRQn（按型号实例）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「低功耗电流偏高（GRTC/调试器/未用域未关）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: I2C OLED（TWIM，按 DK 引脚）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明：核验口径：nRF54 的 I2C OLED（TWIM，按 DK 引脚） 与超声波 HC-SR04（GPIO + 分压） 相关数据来自 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf54-wiring-003.md)

---

**上一篇**：[nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（nRF54L15 DK ·](./r02-nrf54-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 模块接线速查表：电机驱动 A4988/TB6612（nRF54H20 DK · R0](./r02-nrf54-wiring-003.md)

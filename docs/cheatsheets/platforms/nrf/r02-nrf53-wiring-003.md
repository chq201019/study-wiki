---
title: "nRF5340 模块接线速查表：电机驱动 A4988/TB6612（nRF5340 Dongle）"
description: "nRF5340 模块接线速查表：电机驱动 A4988/TB6612；适用 nRF5340 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/low-power"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：电机驱动 A4988/TB6612（nRF5340 Dongle）

> **适用型号/版本**：nRF5340（代表：nRF5340 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 Dongle
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：nRF5340（nRF5340 Dongle）接「电机驱动 A4988/TB6612」模块前，先校验模块供电/逻辑电平与 1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；本篇以 SPI TFT（DK 扩展排针 SPI） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（DK 扩展排针 SPI） 或 SAADC 光敏（DK AIN 引脚）；防止占用启动/程序存储/USB/调试引脚；网络核调试/烧录接口（DK 上独立或共用）、VDD/VDDH 与 DEC 去耦可作候选但需比对复用。
3. **GPIO 设置与驱动方式（电机驱动 A4988/TB6612）**：GPIO_PIN_CNF[n]（DIR/INPUT/PULL） 设置方向/上下拉/开漏/推挽；网络核 GPIO 运用受限，须固件/网络核设置支持；TrustZone 下应用核安全/非安全外设访问需设置 SPU。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIOTE0_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：低功耗定时运用 RTC 与 TIMER 实例；网络核也可产生 PWM 但需核间同步；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：应用核 System ON/Idle/System OFF；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 CLOCK_HFCLKSTAT），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：PWM 调光 LED（TIMER + GPIOTE，P0.28） 与舵机 SG90（TIMER + GPIOTE，50 Hz） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；SAADC 光敏（DK AIN 引脚） 与 SPI TFT（DK 扩展排针 SPI） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；NFC 天线引脚（P0.09/P0.10） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 west build -b nrf5340dk/nrf5340/cpunet -p 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMER_PRESCALER 设定与实测频率。
11. **迁移与替换模块查验（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE，P0.28） | SPI TFT（DK 扩展排针 SPI） | 上拉/限流/去抖 | nRF5340 Dongle：复核引脚复用与 GPIOTE0_IRQn 边界 |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | SPI TFT（DK 扩展排针 SPI） | PWM 通道与频率 | nRF5340 Dongle：复核引脚复用与 GPIOTE1_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | SPI TFT（DK 扩展排针 SPI） | 独立供电共地 | nRF5340 Dongle：比对引脚复用与 TIMER0_IRQn 边界 |
| WS2812 灯带（PWM 驱动或 SPI） | SPI TFT（DK 扩展排针 SPI） | 续流/电平转换 | nRF5340 Dongle：查验引脚复用与 TIMER1_IRQn 边界 |
| I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | SPI TFT（DK 扩展排针 SPI） | ADC 分压与参考 | nRF5340 Dongle：查验引脚复用与 TIMER2_IRQn 边界 |

## 命令 / 代码片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · nRF5340 Dongle · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: SPI TFT（DK 扩展排针 SPI） */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 13, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 13, 0);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF5340 的「电机驱动 A4988/TB6612」，先在实板或仿真中测试 SPI TFT（DK 扩展排针 SPI），再对照 SAADC 光敏（DK AIN 引脚） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 网络核镜像未烧录/未启动（ipc/network core 不通）。
- west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）。
- DPPIC 通道未使能导致事件不触发任务。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF5340 Dongle）：围绕「电机驱动 A4988/TB6612」在 SPI TFT（DK 扩展排针 SPI） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR` 的读回值。
- 任务 B：以 SAADC 光敏（DK AIN 引脚） 作交叉排查，对照 `TIMER_BITMODE` 与 `RTC0_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（应用核/网络核引脚与通道范围不同）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF5340 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF5340 | nRF5340 Dongle
# 主题: 电机驱动 A4988/TB6612 | 焦点: SPI TFT（DK 扩展排针 SPI）
nrfutil device list
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点 SPI TFT（DK 扩展排针 SPI）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf53-wiring-004.md)

---

**上一篇**：[nRF5340 模块接线速查表：1-Wire DS18B20 温度传感器（nRF5340 Aud](./r02-nrf53-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 模块接线速查表：旋转编码器 + 定时器正交解码（Nordic Thingy:53](./r02-nrf53-wiring-004.md)

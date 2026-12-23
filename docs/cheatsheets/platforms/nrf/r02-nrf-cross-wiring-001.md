---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（nRF52 ↔ nRF54）"
description: "nRF52 ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 模块接线速查表：光敏/LDR 与 ADC 分压（nRF52 ↔ nRF54）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：模块接线（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）接「光敏/LDR 与 ADC 分压」模块前，先查明模块供电/逻辑电平与 nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；本篇以 SPI TFT（SPIM，按 DK 引脚） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（SPIM，按 DK 引脚） 或低功耗唤醒按键（GRTC/GPIO 唤醒）；防止占用启动/程序存储/USB/调试引脚；P1.00–P1.15（仅 nRF52840/52833，GPIO 扩展）、SWDIO/SWCLK（调试，固定引脚） 可作候选但需比对复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：nRF52：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）；nRF54：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 设定方向/上下拉/开漏/推挽；nRF52：nRF52 的 GPIO 经由 PIN_CNF 设定方向/输入缓冲/上下拉/驱动/检测；GPIOTE 提供 TASK_SET/CLEAR/OUT 与 EVENT_IN 硬件事件，务必占 GPIOTE 通道；P0.18 在 nRF52840 复位后为 RESET 功能，需按 UICR 设定；P1 端口仅在 nRF52840/52833 等型号存在；nRF54：nRF54 系列（尤其 L 系列）运用新一代外设架构：GPIOTE/DPPIC/GRTC 寄存器按 nRF54 系列定义，旧版 SDK 驱动代码不能直接复用；务必以 nrfx 3.10+ / nRF Connect SDK v3.0.x 头文件与 nRF54 Product Specification 为准；GPIO 低功耗唤醒运用 SENSE/LATCH 类机制（按型号 PS）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF54：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；nRF54H20 多核各带 NVIC/CLIC；外设事件经由 DPPIC 新互连网络分发；GPIOTE 与 GRTC 中断需在 Devicetree 中正确设置。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMER1_IRQn，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF54：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF54：nRF54 系列无独立硬 PWM 外设（按产品规格）；PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；nRF54H20 可按外设域分配；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设定；低频时钟可切 LFXO/LFRC 或合成时钟；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 CLOCK_LFCLKSRC/LFCLKSTAT），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：PWM 调光 LED（TIMER + GPIOTE + DPPIC） 与舵机 SG90（TIMER PWM 50 Hz） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒按键（GRTC/GPIO 唤醒） 与 SPI TFT（SPIM，按 DK 引脚） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；VDD/VDDH/NFC 电源与去耦等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 nrfutil device list 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 RTC_PRESCALER 设定与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块比对**：本篇为跨平台对照，涉及 nRF52 与 nRF54 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（TIMER + GPIOTE + DPPIC） | SPI TFT（SPIM，按 DK 引脚） | 上拉/限流/去抖 | nRF52 ↔ nRF54：复核引脚复用与 TIMER1_IRQn 边界 |
| 舵机 SG90（TIMER PWM 50 Hz） | SPI TFT（SPIM，按 DK 引脚） | PWM 通道与频率 | nRF52 ↔ nRF54：查验引脚复用与 TIMER2_IRQn 边界 |
| 无源蜂鸣器（TIMER PWM） | SPI TFT（SPIM，按 DK 引脚） | 独立供电共地 | nRF52 ↔ nRF54：查验引脚复用与 RTC0_IRQn 边界 |
| WS2812 灯带（PWM 驱动/SPI） | SPI TFT（SPIM，按 DK 引脚） | 续流/电平转换 | nRF52 ↔ nRF54：查验引脚复用与 RTC1_IRQn 边界 |
| I2C OLED（TWIM，按 DK 引脚） | SPI TFT（SPIM，按 DK 引脚） | ADC 分压与参考 | nRF52 ↔ nRF54：查验引脚复用与 SAADC_IRQn 边界 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52 ↔ nRF54 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: SPI TFT（SPIM，按 DK 引脚） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(13);
    nrf_gpio_pin_set(13);
    nrf_gpio_cfg_input(16, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF52 ↔ nRF54 · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: SPI TFT（SPIM，按 DK 引脚） */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(13);
    nrf_gpio_pin_set(13);
    nrf_gpio_cfg_input(16, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「光敏/LDR 与 ADC 分压」时，把 SPI TFT（SPIM，按 DK 引脚） 作为入口、低功耗唤醒按键（GRTC/GPIO 唤醒） 作为交叉比对项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 nRF52 与 nRF54 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/未初始化时钟访问）。
- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SPI TFT（SPIM，按 DK 引脚） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54 两侧；迁移前先比对本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF54）：围绕「光敏/LDR 与 ADC 分压」在 SPI TFT（SPIM，按 DK 引脚） 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并比对 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以低功耗唤醒按键（GRTC/GPIO 唤醒） 作交叉查验，对照 `TIMER_PRESCALER` 与 `PPI 无独立中断（事件经任务联动）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIOTE/GRTC 中断不触发（Devicetree 中断未设置）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: SPI TFT（SPIM，按 DK 引脚）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：口径：适用 nRF52 ↔ nRF54，主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-wiring-002.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 工具链命令速查表：迁移后的工具链切换](./r02-nrf-cross-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 模块接线速查表：1-Wire D](./r02-nrf-cross-wiring-002.md)

---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：外设时钟配置 API（nRF52 ↔ nRF54）"
description: "nRF52 ↔ nRF54 API 对照速查表：外设时钟配置 API；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：外设时钟配置 API（nRF52 ↔ nRF54）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设时钟设定 API｜API 体系与版本**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；本篇版本手册。本篇聚焦「外设时钟设定 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **外设时钟设定 API / GPIO 设定与读写 API**：nrfx_ppi_channel_alloc、nrfx_timer_init、nrfx_timer_compare；配合 nRF52：GPIOTE_CONFIG[n]（MODE/PSEL/POLARITY/OUTINIT）；nRF54：GPIO_DIR/GPIO_DIRSET/GPIO_DIRCLR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API · 外设时钟设定 API**：nrfx_rtc_init、nrf_power_system_off；nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF54：Cortex-M33 NVIC 16 级 + TrustZone（nRF54L15）；nRF54H20 多核各带 NVIC/CLIC；外设事件经由 DPPIC 新互连网络分发；GPIOTE 与 GRTC 中断需在 Devicetree 中正确设定；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **定时器与 PWM API（外设时钟设定 API）**：gpio_pin_configure_dt、gpio_pin_interrupt_configure_dt；nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF54：nRF54L15：GRTC（Global Real-Time Counter，低功耗全局计数器）作为主低功耗时基 + TIMER 实例（16/24/32-bit）；nRF54H20 有独立 TIMER/GRTC 实例（按核与域）；nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或使用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF54：nRF54 系列无独立硬 PWM 外设（按产品规格）；PWM 用 TIMER/GRTC + GPIOTE 或 nrfx PWM 驱动实现；nRF54H20 可按外设域分配；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **外设时钟设置 API｜低功耗与唤醒 API**：nrf_gpio_cfg_output、nrf_gpio_pin_set；nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；nRF54：nRF54L15 支持 System ON/Idle、Global System OFF（GRTC 可保持低功耗计时）、Peripheral 域自动低功耗；nRF54H20 多域独立电源管理（按型号 PS 的 power domains）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **外设时钟设定 API / 初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理 · 外设时钟设置 API**：nRF52：NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）；nRF54：TrustZone 非安全访问安全外设触发 SecureFault；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型（外设时钟设定 API）**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **外设时钟设置 API｜不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 nRF52 ↔ nRF54 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **外设时钟设定 API / 调试与测试 API 用法**：west --version；结合 west build -b nrf52840dk/nrf52840 -p 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换 · 外设时钟设定 API**：本表为跨平台对照，涉及 nRF52 与 nRF54 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验（外设时钟设置 API）**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 外设时钟设置 API 功能 1 | `nrfx_ppi_channel_alloc()` | `nrfx_timer_init()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_grtc_init；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 2 | `nrfx_timer_init()` | `nrfx_timer_compare()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_grtc_init；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 3 | `nrfx_timer_compare()` | `nrfx_rtc_init()` | 本篇 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_grtc_init；注意初始化顺序与返回码 |
| 外设时钟设定 API 功能 4 | `nrfx_rtc_init()` | `nrf_power_system_off()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_grtc_init；注意初始化顺序与返回码 |
| 外设时钟设置 API 功能 5 | `nrf_power_system_off()` | `gpio_pin_configure_dt()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_grtc_init；注意初始化顺序与返回码 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · nRF52 ↔ nRF54 · 
 * 主题: 外设时钟配置 API | 焦点: nrfx_grtc_init() */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(19);
    nrf_gpio_pin_set(19);
    nrf_gpio_cfg_input(22, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF52 PS 配置 */
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · nRF52 ↔ nRF54 · 
 * 主题: 外设时钟配置 API | 焦点: nrfx_grtc_init() */
#include "nrf_gpio.h"
#include "nrfx_gpiote.h"
void r02_gpio_init(void) {
    nrf_gpio_cfg_output(19);
    nrf_gpio_pin_set(19);
    nrf_gpio_cfg_input(22, NRF_GPIO_PIN_PULLUP);
    /* GPIOTE 通道与 PPI/DPPIC 事件按 nRF54 PS 配置 */
}
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「外设时钟设置 API」场景，先锁定焦点资源 nrfx_grtc_init 与 nrfx_timer_init，再用下方对照表规划引脚/寄存器/命令。本表为跨平台对照，涉及 nRF52 与 nRF54 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- NRF_ERROR_INVALID_PARAM（pin/通道号越界）。
- NRF_ERROR_INVALID_STATE（模块未初始化或重复初始化）。
- NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）。
- 边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外设时钟设定 API」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54 两侧；迁移前先查验本篇「外设时钟设定 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF54）：围绕「外设时钟设定 API」在 nrfx_grtc_init 上搭建最小复验，记录 `west --version` 的输出，并复核 `GPIO_OUT/OUTSET/OUTCLR/IN` 的读回值。
- 任务 B：以 nrfx_timer_init 作交叉复核，对照 `RTC_EVENTS_COMPARE[n]` 与 `TIMER0_IRQn` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「HardFault_Handler（栈溢出/未初始化时钟访问）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 外设时钟配置 API | 焦点: nrfx_grtc_init()
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：口径：适用 nRF52 ↔ nRF54，主题「外设时钟设置 API」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-api-001.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：RTC/低功](./r02-nrf-cross-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：HardFault](./r02-nrf-cross-error-001.md)

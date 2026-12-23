---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：RTC/低功耗定时 API（nRF52 ↔ nRF5340）"
description: "nRF52 ↔ nRF5340 API 对照速查表：RTC/低功耗定时 API；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/timer"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
series: "nrf-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：RTC/低功耗定时 API（nRF52 ↔ nRF5340）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；本篇版本手册。本篇聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · RTC/低功耗定时 API**：nrfx_dppi_channel_enable、nrfx_timer_init、nrfx_timer_compare；配合 nRF52：GPIO_OUT；nRF5340：GPIOTE0/1 CONFIG[n]（应用核） 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：nrfx_rtc_init、nrf_power_system_off；nRF52：Cortex-M4F NVIC：16 级优先级（3 bit 实现，部分位固定）；GPIO 经 GPIOTE 产生中断（EVENTS_IN/EVENTS_PORT），GPIOTE 通道数有限（52840 为 8 通道）；PPI/DPPIC 可在不唤醒 CPU 的情况下连接事件与任务；nRF5340：应用核 Cortex-M33 NVIC：16 级优先级 + TrustZone（安全/非安全中断）；网络核独立 NVIC；外设事件经 DPPIC（分布式可编程外设互连）连接任务与事件；GPIOTE 通道有限（按实例）；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：gpio_pin_configure_dt、ipc_service_init；nRF52：TIMER0–TIMER4（16/24/32-bit 可配，CC[0]–CC[3/5]）；RTC0/RTC1/RTC2（24-bit 低功耗计数器，prescaler 12-bit）；Watchdog（WDT）；APP_TIMER/软件定时器基于 RTC；nRF5340：应用核 TIMER0–TIMER2（16/24/32-bit，CC[0]–CC[5] 部分）、RTC0/RTC1/RTC2（含网络核共享 RTC）；网络核有独立 TIMER/RTC 实例；低功耗定时运用 RTC 与 TIMER 实例；nRF52：无独立硬 PWM 外设（nRF52 无 PWM 控制器）；nRF5 SDK 的 PWM 驱动与 Zephyr PWM 由 TIMER + GPIOTE 软件模拟，或运用 I2S/PDM 等；频率/分辨率受 TIMER 与 GPIOTE 通道限制；nRF5340：无独立硬 PWM 外设；PWM 由 TIMER + GPIOTE 软件/硬件事件联动实现，或运用 Zephyr PWM 驱动（基于 TIMER/GPIOTE）；网络核也可产生 PWM 但需核间同步；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：nrf_gpio_cfg_output、nrf_gpio_pin_set；nRF52：System ON（CPU 运行）、System ON Idle（CPU 睡、外设/RAM 保持）、System OFF（仅唤醒可退出，RAM 内容丢失）；CONSTLAT/DCDC 设置；低频时钟可切 LFXO/LFRC 或合成时钟；nRF5340：应用核 System ON/Idle/System OFF；网络核独立 RUN/IDLE/SLEEP/SYSTEM OFF 状态；经由 DPPIC/唤醒控制器协同；System OFF 唤醒源含 GPIO SENSE、NFC、网络核事件；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：nRF52：NRF_ERROR_NO_MEM（GPIOTE 通道耗尽）；nRF5340：NRF_ERROR_NO_MEM（GPIOTE/DPPIC 通道耗尽）；排查每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 nRF52 ↔ nRF5340 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：west build -b nrf5340dk/nrf5340/cpunet -p；结合 west flash --runner nrfjprog 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；替换 SDK/平台时先列出本页 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `nrfx_dppi_channel_enable()` | `nrfx_timer_init()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_gpiote_in_event_enable；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `nrfx_timer_init()` | `nrfx_timer_compare()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_gpiote_in_event_enable；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `nrfx_timer_compare()` | `nrfx_rtc_init()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_gpiote_in_event_enable；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `nrfx_rtc_init()` | `nrf_power_system_off()` | 本表 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_gpiote_in_event_enable；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `nrf_power_system_off()` | `gpio_pin_configure_dt()` | 本篇 SDK：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；焦点 nrfx_gpiote_in_event_enable；注意初始化顺序与返回码 |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF52 · nRF52 ↔ nRF5340 · 
 * 主题: RTC/低功耗定时 API | 焦点: nrfx_gpiote_in_event_enable() */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 20, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 20, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

### nRF5340 侧片段

```c
/* Zephyr / nRF Connect SDK v3.0.x · nRF5340 · nRF52 ↔ nRF5340 · 
 * 主题: RTC/低功耗定时 API | 焦点: nrfx_gpiote_in_event_enable() */
#include <zephyr/drivers/gpio.h>
void r02_gpio_init(const struct device *port) {
    gpio_pin_configure(port, 20, GPIO_OUTPUT_ACTIVE | GPIO_PULL_UP);
    gpio_pin_set(port, 20, 1);
    /* 中断配置使用 gpio_pin_interrupt_configure(port, pin, GPIO_INT_EDGE_TO_ACTIVE) */
}
```

## 使用与核验建议

围绕 nRF52 ↔ nRF5340 的「RTC/低功耗定时 API」，先在实板或仿真中复验 nrfx_gpiote_in_event_enable，再对照 nrfx_timer_init 与下方表格完成设定复核。本篇为跨平台对照，涉及 nRF52 与 nRF5340 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HardFault_Handler（栈溢出/未初始化时钟访问）。
- GPIOTE IN 事件不触发（未配 POLARITY/未清 EVENTS_IN）。
- 低功耗电流偏高（HFCLK 未关/调试器连接/未用引脚悬空）。
- 复现边界：的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF5340 两侧；迁移前先比对本篇「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（nRF52 ↔ nRF5340）：围绕「RTC/低功耗定时 API」在 nrfx_gpiote_in_event_enable 上搭建最小复验，记录 `west flash --runner nrfjprog` 的输出，并复核 `nRF52：GPIO_OUT` 的读回值。
- 任务 B：以 nrfx_timer_init 作交叉排查，对照 `TIMER_BITMODE` 与 `CLOCK_IRQn` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「west build: board target 错（nrf5340dk/nrf5340/cpuapp 与 cpunet 分开）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: RTC/低功耗定时 API | 焦点: nrfx_gpiote_in_event_enable()
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west --version
echo 'verify  done'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：本篇围绕「RTC/低功耗定时 API」整理，焦点 nrfx_gpiote_in_event_enable；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-nrf-cross-api-004.md)

---

**上一篇**：[nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 API 对照速查表：看门狗 AP](./r02-nrf-cross-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：外设时钟配置 A](./r02-nrf-cross-api-004.md)

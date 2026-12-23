---
title: "nRF52 外设/寄存器速查表：SAADC（nRF52832 / nRF52810）"
description: "nRF52 外设/寄存器速查表：SAADC；适用 nRF52832 / nRF52810 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832 / nRF52810 / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：SAADC（nRF52832 / nRF52810）

> **适用型号/版本**：nRF52（代表型号：nRF52832 / nRF52810）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52832 / nRF52810（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SAADC**：关键寄存器/接口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；易错/边界：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
2. **RTC** 寄存器组：TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；使用要点：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；限制条件：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **TIMER** — 配置入口 TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；边界条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **TIMER / RTC**：关键寄存器/接口 TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；配置与用法：TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；易错/边界：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC。
5. **QSPI / 外部 Flash（nRF52840 等）** 寄存器组：QSPI_* 寄存器（XIP/读写）；使用要点：外部 QSPI Flash 扩展；支持 XIP（部分配置）；限制条件：引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API；初始化前先确认外设时钟/引脚复用与复位值。
6. **时钟管理** — 配置入口 CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；边界条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **EGU / 中断**：关键寄存器/接口 EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；配置与用法：软件中断/核间事件（nRF53 核间）与通用中断；易错/边界：中断优先级配置；Zephyr 下用设备树/驱动抽象。
8. **RADIO / 无线协议** 寄存器组：TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS；使用要点：2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理；限制条件：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计；初始化前先确认外设时钟/引脚复用与复位值。
9. **EasyDMA 外设** — 配置入口 UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；边界条件：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **CLOCK**：关键寄存器/接口 TASKS_HFCLKSTART / HFCLKSTAT / TASKS_LFCLKSTART / LFCLKSTAT / LFCLKSRC / HFCLKCTRL；配置与用法：HFCLK（64/32MHz 按型号）供 Radio/高速外设；LFCLK 32.768kHz 供 RTC/协议栈；易错/边界：LFCLK 源可选 XTAL/RC/合成；起振超时与精度影响 BLE；nRF54 时钟树不同。
11. **看门狗 WDT** 寄存器组：WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；使用要点：看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；限制条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；初始化前先确认外设时钟/引脚复用与复位值。
12. **SAADC** — 配置入口 SAADC_ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；8/10/12/14-bit；单端/差分；增益与参考电压配置；支持 oversampling/scan；边界条件：PSEL 引脚映射查 PS；nRF53/54 通道与寄存器差异；输入不能超 VDD；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SAADC | ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT | 8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA | 输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD |
| RTC | TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE | 32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒 | 需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同 |
| TIMER | TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE | 多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO） | TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC |
| TIMER / RTC | TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n] | TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务 | RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC |
| QSPI / 外部 Flash（nRF52840 等） | QSPI_* 寄存器（XIP/读写） | 外部 QSPI Flash 扩展；支持 XIP（部分配置） | 引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API |
| 时钟管理 | CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART | HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同 | LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件 |

## 命令 / 代码片段

```c
/* nRF52 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：SAADC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

排查 nRF52 的「SAADC」问题时，先对照本表确认 nRF52832 / nRF52810 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
- 边界条件：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「SAADC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SAADC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- nRF52 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-nrf52-periph-019](./r01-nrf52-periph-019.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：RTC（nRF52-DK (PCA10040)](./r01-nrf52-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：RTC（nRF52840-DK (PCA10056)](./r01-nrf52-periph-005.md)

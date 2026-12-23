---
title: "nRF52 外设/寄存器速查表：GPIO（nRF52840 Dongle (PCA10059)）"
description: "nRF52 外设/寄存器速查表：GPIO；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle (PCA10059) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：GPIO（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO**：关键寄存器/接口 OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；配置与用法：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；易错/边界：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments。
2. **EasyDMA 外设** 寄存器组：UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；使用要点：外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；限制条件：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区；初始化前先确认外设时钟/引脚复用与复位值。
3. **TIMER / RTC** — 配置入口 TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；边界条件：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PWM（按型号）**：关键寄存器/接口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；配置与用法：硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；易错/边界：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API。
5. **PPI / DPPIC** 寄存器组：PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；使用要点：事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；限制条件：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts；初始化前先确认外设时钟/引脚复用与复位值。
6. **RADIO / BLE / 802.15.4** — 配置入口 RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS；2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议；边界条件：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **TWIM / TWIS**：关键寄存器/接口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；配置与用法：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；易错/边界：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
8. **SAADC** 寄存器组：ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；使用要点：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；限制条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；初始化前先确认外设时钟/引脚复用与复位值。
9. **POWER / 低功耗** — 配置入口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；边界条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **EGU / 中断**：关键寄存器/接口 EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；配置与用法：软件中断/核间事件（nRF53 核间）与通用中断；易错/边界：中断优先级配置；Zephyr 下用设备树/驱动抽象。
11. **TIMER** 寄存器组：TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；使用要点：多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；限制条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
12. **AES / AAR / CCM / ECB / RNG** — 配置入口 ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；边界条件：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO | OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH | 每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号） | 复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments |
| EasyDMA 外设 | UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA | 外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐 | EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区 |
| TIMER / RTC | TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n] | TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务 | RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC |
| PWM（按型号） | PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER | 硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机 | 具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP | 事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用 | nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts |
| RADIO / BLE / 802.15.4 | RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS | 2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议 | Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离 |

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
    // 备注：GPIO；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF52 的「GPIO」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52840 Dongle (PCA10059) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments。
- 边界条件：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「GPIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-005](./r01-nrf52-periph-005.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：TIMER（nRF52840-DK (PCA10056) · R](./r01-nrf52-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：RADIO / 无线协议（nRF52-DK (PCA10040)](./r01-nrf52-periph-011.md)

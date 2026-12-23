---
title: "nRF52 外设/寄存器速查表：POWER / 低功耗（nRF52840 Dongle (PCA10059)）"
description: "nRF52 外设/寄存器速查表：POWER / 低功耗；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 外设/寄存器速查表：POWER / 低功耗（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **POWER / 低功耗**：关键寄存器/接口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；配置与用法：nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；易错/边界：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试。
2. **EGU / 中断** 寄存器组：EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；使用要点：软件中断/核间事件（nRF53 核间）与通用中断；限制条件：中断优先级配置；Zephyr 下用设备树/驱动抽象；初始化前先确认外设时钟/引脚复用与复位值。
3. **EasyDMA 外设** — 配置入口 UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；边界条件：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RTC**：关键寄存器/接口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；配置与用法：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；易错/边界：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
5. **TIMER** 寄存器组：TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；使用要点：多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；限制条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
6. **POWER / 低功耗** — 配置入口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；边界条件：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **UARTE（EasyDMA）**：关键寄存器/接口 ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；配置与用法：带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；易错/边界：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号。
8. **温度 / 比较器 / QDEC / PDM / I2S** 寄存器组：TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；使用要点：片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；限制条件：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准；初始化前先确认外设时钟/引脚复用与复位值。
9. **SAADC** — 配置入口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；边界条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO**：关键寄存器/接口 OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；配置与用法：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；易错/边界：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments。
11. **NFCT** 寄存器组：NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；使用要点：NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；限制条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；初始化前先确认外设时钟/引脚复用与复位值。
12. **看门狗 WDT** — 配置入口 WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；边界条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持 | nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感 | 未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试 |
| EGU / 中断 | EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC | 软件中断/核间事件（nRF53 核间）与通用中断 | 中断优先级配置；Zephyr 下用设备树/驱动抽象 |
| EasyDMA 外设 | UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA | 外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐 | EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区 |
| RTC | TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE | 32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒 | 需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同 |
| TIMER | TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE | 多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO） | TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER | System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持 | 未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试 |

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
    // 备注：POWER / 低功耗；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF52 的「POWER / 低功耗」往往牵涉时钟、复用与电平三处约束，nRF52840 Dongle (PCA10059) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试。
- 边界条件：中断优先级配置；Zephyr 下用设备树/驱动抽象。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「POWER / 低功耗」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「POWER / 低功耗」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-013](./r01-nrf52-periph-013.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF52840](./r01-nrf52-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF5](./r01-nrf52-periph-015.md)

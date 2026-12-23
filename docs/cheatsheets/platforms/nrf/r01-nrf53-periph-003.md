---
title: "nRF5340 外设/寄存器速查表：PPI / DPPIC（nRF5340 SoC (QKAA)）"
description: "nRF5340 外设/寄存器速查表：PPI / DPPIC；适用 nRF5340 SoC (QKAA) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC (QKAA) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：PPI / DPPIC（nRF5340 SoC (QKAA)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 SoC (QKAA)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC (QKAA)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PPI / DPPIC**：关键寄存器/接口 PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；配置与用法：硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；易错/边界：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同。
2. **看门狗 WDT** 寄存器组：WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；使用要点：看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；限制条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；初始化前先确认外设时钟/引脚复用与复位值。
3. **TIMER** — 配置入口 TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；边界条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SAADC**：关键寄存器/接口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；易错/边界：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
5. **UARTE（EasyDMA）** 寄存器组：ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；使用要点：带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；限制条件：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号；初始化前先确认外设时钟/引脚复用与复位值。
6. **PWM（按型号）** — 配置入口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；边界条件：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **PPI / DPPIC**：关键寄存器/接口 PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；配置与用法：事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；易错/边界：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts。
8. **TIMER / RTC** 寄存器组：TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；使用要点：TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；限制条件：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
9. **AES / AAR / CCM / ECB / RNG** — 配置入口 ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；边界条件：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **QSPI / 外部 Flash（nRF52840 等）**：关键寄存器/接口 QSPI_* 寄存器（XIP/读写）；配置与用法：外部 QSPI Flash 扩展；支持 XIP（部分配置）；易错/边界：引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API。
11. **EGU / 中断** 寄存器组：EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；使用要点：软件中断/核间事件（nRF53 核间）与通用中断；限制条件：中断优先级配置；Zephyr 下用设备树/驱动抽象；初始化前先确认外设时钟/引脚复用与复位值。
12. **POWER / 低功耗** — 配置入口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；边界条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP | 硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转 | nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同 |
| 看门狗 WDT | WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n] | 看门狗超时复位；支持多个 reload 寄存器；低功耗下保持 | 启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算 |
| TIMER | TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE | 多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO） | TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC |
| SAADC | ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT | 8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA | 输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD |
| UARTE（EasyDMA） | ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY | 带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止 | 缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号 |
| PWM（按型号） | PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER | 硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机 | 具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API |

## 命令 / 代码片段

```c
/* nRF5340 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：PPI / DPPIC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

排查 nRF5340 的「PPI / DPPIC」问题时，先对照本表确认 nRF5340 SoC (QKAA) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同。
- 边界条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「PPI / DPPIC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PPI / DPPIC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation
- nRF5340 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-nrf53-periph-008](./r01-nrf53-periph-008.md)

---

**上一篇**：[nRF5340 外设/寄存器速查表：PPI / DPPIC（nRF5340 Audio DK](./r01-nrf53-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：TIMER（nRF5340-DK (PCA10095)](./r01-nrf53-periph-004.md)

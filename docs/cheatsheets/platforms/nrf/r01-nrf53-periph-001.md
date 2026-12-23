---
title: "nRF5340 外设/寄存器速查表：EGU / 中断（nRF5340-DK (PCA10095)）"
description: "nRF5340 外设/寄存器速查表：EGU / 中断；适用 nRF5340-DK (PCA10095) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK (PCA10095) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO"
  - "Nordic nRF5340 Errata v1.x; nRF5340-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x Dual-core & IPC Documentation"
  - "nRF5340 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：EGU / 中断（nRF5340-DK (PCA10095)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340-DK (PCA10095)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340-DK (PCA10095)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **EGU / 中断**：关键寄存器/接口 EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；配置与用法：软件中断/核间事件（nRF53 核间）与通用中断；易错/边界：中断优先级配置；Zephyr 下用设备树/驱动抽象。
2. **看门狗 WDT** 寄存器组：WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；使用要点：看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；限制条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO** — 配置入口 OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；边界条件：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **UARTE（EasyDMA）**：关键寄存器/接口 ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；配置与用法：带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；易错/边界：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号。
5. **TWIM / TWIS** 寄存器组：PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；使用要点：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；限制条件：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **温度 / 比较器 / QDEC / PDM / I2S** — 配置入口 TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；边界条件：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **POWER / 低功耗**：关键寄存器/接口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；配置与用法：System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；易错/边界：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试。
8. **时钟管理** 寄存器组：CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；使用要点：HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；限制条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件；初始化前先确认外设时钟/引脚复用与复位值。
9. **PPI / DPPIC** — 配置入口 PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；边界条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **POWER / 低功耗**：关键寄存器/接口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；配置与用法：nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；易错/边界：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试。
11. **PPI / DPPIC** 寄存器组：PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；使用要点：事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；限制条件：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts；初始化前先确认外设时钟/引脚复用与复位值。
12. **PWM（按型号）** — 配置入口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；边界条件：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| EGU / 中断 | EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC | 软件中断/核间事件（nRF53 核间）与通用中断 | 中断优先级配置；Zephyr 下用设备树/驱动抽象 |
| 看门狗 WDT | WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n] | 看门狗超时复位；支持多个 reload 寄存器；低功耗下保持 | 启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算 |
| GPIO | OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH | 每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号） | 复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments |
| UARTE（EasyDMA） | ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY | 带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止 | 缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号 |
| TWIM / TWIS | PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX | I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发 | 需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同 |
| 温度 / 比较器 / QDEC / PDM / I2S | TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号） | 片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号） | 外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准 |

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
    // 备注：EGU / 中断；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF5340 的「EGU / 中断」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF5340-DK (PCA10095) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：中断优先级配置；Zephyr 下用设备树/驱动抽象。
- 边界条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「EGU / 中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「EGU / 中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf53-periph-004](./r01-nrf53-periph-004.md)

---

**上一篇**：[nRF5340 错误码速查表：west flash: Timeout / Failed to f](./r01-nrf53-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：PPI / DPPIC（nRF5340 Audio DK](./r01-nrf53-periph-002.md)

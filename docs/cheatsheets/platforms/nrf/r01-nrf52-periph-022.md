---
title: "nRF52 外设/寄存器速查表：PPI / DPPIC（nRF52840 Dongle (PCA10059)）"
description: "nRF52 外设/寄存器速查表：PPI / DPPIC；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 外设/寄存器速查表：PPI / DPPIC（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PPI / DPPIC**：关键寄存器/接口 PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；配置与用法：事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；易错/边界：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts。
2. **时钟管理** 寄存器组：CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；使用要点：HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；限制条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件；初始化前先确认外设时钟/引脚复用与复位值。
3. **SPIM / SPIS** — 配置入口 PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START；主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号；边界条件：SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RTC**：关键寄存器/接口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；配置与用法：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；易错/边界：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
5. **AES / AAR / CCM / ECB / RNG** 寄存器组：ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；使用要点：硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；限制条件：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期；初始化前先确认外设时钟/引脚复用与复位值。
6. **看门狗 WDT** — 配置入口 WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；边界条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **EasyDMA 外设**：关键寄存器/接口 UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；配置与用法：外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；易错/边界：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区。
8. **SAADC** 寄存器组：ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；使用要点：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；限制条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；初始化前先确认外设时钟/引脚复用与复位值。
9. **温度 / 比较器 / QDEC / PDM / I2S** — 配置入口 TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；边界条件：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **UARTE（EasyDMA）**：关键寄存器/接口 ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；配置与用法：带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；易错/边界：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号。
11. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；使用要点：nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；限制条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
12. **PWM（按型号）** — 配置入口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；边界条件：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP | 事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用 | nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts |
| 时钟管理 | CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART | HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同 | LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件 |
| SPIM / SPIS | PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START | 主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号 | SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS |
| RTC | TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE | 32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒 | 需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同 |
| AES / AAR / CCM / ECB / RNG | ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器 | 硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密 | 使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期 |
| 看门狗 WDT | WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n] | 看门狗超时复位；支持多个 reload 寄存器；低功耗下保持 | 启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算 |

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
    // 备注：PPI / DPPIC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF52 的「PPI / DPPIC」往往牵涉时钟、复用与电平三处约束，nRF52840 Dongle (PCA10059) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts。
- 边界条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「PPI / DPPIC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PPI / DPPIC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-004](./r01-nrf52-periph-004.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF5](./r01-nrf52-periph-021.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：UARTE（EasyDMA）（nRF52-DK (PCA1004](./r01-nrf52-periph-023.md)

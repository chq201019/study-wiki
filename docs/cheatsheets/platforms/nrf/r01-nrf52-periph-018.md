---
title: "nRF52 外设/寄存器速查表：TWIM / TWIS（nRF52840 Dongle (PCA10059)）"
description: "nRF52 外设/寄存器速查表：TWIM / TWIS；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 外设/寄存器速查表：TWIM / TWIS（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TWIM / TWIS**：关键寄存器/接口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；配置与用法：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；易错/边界：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
2. **PPI / DPPIC** 寄存器组：PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；使用要点：硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；限制条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **NFCT** — 配置入口 NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；边界条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **UARTE（EasyDMA）**：关键寄存器/接口 ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；配置与用法：带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；易错/边界：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号。
5. **RADIO / 无线协议** 寄存器组：TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS；使用要点：2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理；限制条件：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计；初始化前先确认外设时钟/引脚复用与复位值。
6. **PPI / DPPIC** — 配置入口 PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；边界条件：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RTC**：关键寄存器/接口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；配置与用法：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；易错/边界：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
8. **SPIM / SPIS** 寄存器组：PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START；使用要点：主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号；限制条件：SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS；初始化前先确认外设时钟/引脚复用与复位值。
9. **POWER / 低功耗** — 配置入口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；边界条件：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SAADC**：关键寄存器/接口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；易错/边界：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
11. **GPIO** 寄存器组：OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；使用要点：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；限制条件：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments；初始化前先确认外设时钟/引脚复用与复位值。
12. **EasyDMA 外设** — 配置入口 UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；边界条件：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| TWIM / TWIS | PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX | I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发 | 需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同 |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP | 硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转 | nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同 |
| NFCT | NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE | NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚 | 使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈 |
| UARTE（EasyDMA） | ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY | 带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止 | 缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号 |
| RADIO / 无线协议 | TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS | 2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理 | 应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计 |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP | 事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用 | nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts |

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
    // 备注：TWIM / TWIS；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF52 的「TWIM / TWIS」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF52840 Dongle (PCA10059) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
- 边界条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「TWIM / TWIS」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「TWIM / TWIS」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-022](./r01-nrf52-periph-022.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF52840](./r01-nrf52-periph-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：GPIO（nRF52-DK (PCA10040)](./r01-nrf52-periph-019.md)

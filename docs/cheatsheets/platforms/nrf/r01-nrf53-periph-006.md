---
title: "nRF5340 外设/寄存器速查表：RTC（nRF5340 SoC (QKAA)）"
description: "nRF5340 外设/寄存器速查表：RTC；适用 nRF5340 SoC (QKAA) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF5340 外设/寄存器速查表：RTC（nRF5340 SoC (QKAA)）

> **适用型号/版本**：nRF5340（代表型号：nRF5340 SoC (QKAA)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF5340 SoC (QKAA)（nRF5340）
- 芯片/内核：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz
- 存储/SDK 版本：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF5340 Product Specification v1.7.0, Application/Network Core & GPIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC**：关键寄存器/接口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；配置与用法：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；易错/边界：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
2. **USB（按型号）** 寄存器组：USBD_* 寄存器 / USB 设备栈；使用要点：nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID；限制条件：nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题；初始化前先确认外设时钟/引脚复用与复位值。
3. **EasyDMA 外设** — 配置入口 UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；边界条件：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **TWIM / TWIS**：关键寄存器/接口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；配置与用法：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；易错/边界：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
5. **QSPI / 外部 Flash（nRF52840 等）** 寄存器组：QSPI_* 寄存器（XIP/读写）；使用要点：外部 QSPI Flash 扩展；支持 XIP（部分配置）；限制条件：引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API；初始化前先确认外设时钟/引脚复用与复位值。
6. **CLOCK** — 配置入口 TASKS_HFCLKSTART / HFCLKSTAT / TASKS_LFCLKSTART / LFCLKSTAT / LFCLKSRC / HFCLKCTRL；HFCLK（64/32MHz 按型号）供 Radio/高速外设；LFCLK 32.768kHz 供 RTC/协议栈；边界条件：LFCLK 源可选 XTAL/RC/合成；起振超时与精度影响 BLE；nRF54 时钟树不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SAADC**：关键寄存器/接口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；易错/边界：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
8. **GPIO** 寄存器组：OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；使用要点：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；限制条件：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments；初始化前先确认外设时钟/引脚复用与复位值。
9. **TIMER** — 配置入口 TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；边界条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **时钟管理**：关键寄存器/接口 CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；配置与用法：HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；易错/边界：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件。
11. **AES / AAR / CCM / ECB / RNG** 寄存器组：ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；使用要点：硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；限制条件：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期；初始化前先确认外设时钟/引脚复用与复位值。
12. **NFCT** — 配置入口 NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG；NFC-A 标签/reader 模拟；外接 NFC 线圈；边界条件：P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| RTC | TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE | 32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒 | 需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同 |
| USB（按型号） | USBD_* 寄存器 / USB 设备栈 | nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID | nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题 |
| EasyDMA 外设 | UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA | 外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐 | EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区 |
| TWIM / TWIS | PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX | I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发 | 需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同 |
| QSPI / 外部 Flash（nRF52840 等） | QSPI_* 寄存器（XIP/读写） | 外部 QSPI Flash 扩展；支持 XIP（部分配置） | 引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API |
| CLOCK | TASKS_HFCLKSTART / HFCLKSTAT / TASKS_LFCLKSTART / LFCLKSTAT / LFCLKSRC / HFCLKCTRL | HFCLK（64/32MHz 按型号）供 Radio/高速外设；LFCLK 32.768kHz 供 RTC/协议栈 | LFCLK 源可选 XTAL/RC/合成；起振超时与精度影响 BLE；nRF54 时钟树不同 |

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
    // 备注：RTC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本表用于 nRF5340 的「RTC」核对：先确认供电/共地与 nRF5340 SoC (QKAA) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
- 边界条件：nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF5340 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「RTC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RTC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[nRF5340 外设/寄存器速查表：时钟管理（nRF5340 Audio DK](./r01-nrf53-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF5340 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nR](./r01-nrf53-periph-007.md)

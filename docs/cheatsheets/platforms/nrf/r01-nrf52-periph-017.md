---
title: "nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF52840-DK (PCA10056)）"
description: "nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK (PCA10056) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：RADIO / BLE / 802.15.4（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RADIO / BLE / 802.15.4**：关键寄存器/接口 RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS；配置与用法：2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议；易错/边界：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离。
2. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；使用要点：nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；限制条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
3. **POWER / 低功耗** — 配置入口 POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；边界条件：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **AES / AAR / CCM / ECB / RNG**：关键寄存器/接口 ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；配置与用法：硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；易错/边界：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期。
5. **NFCT** 寄存器组：NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG；使用要点：NFC-A 标签/reader 模拟；外接 NFC 线圈；限制条件：P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计；初始化前先确认外设时钟/引脚复用与复位值。
6. **PPI / DPPIC** — 配置入口 PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；边界条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **EGU / 中断**：关键寄存器/接口 EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；配置与用法：软件中断/核间事件（nRF53 核间）与通用中断；易错/边界：中断优先级配置；Zephyr 下用设备树/驱动抽象。
8. **CLOCK** 寄存器组：TASKS_HFCLKSTART / HFCLKSTAT / TASKS_LFCLKSTART / LFCLKSTAT / LFCLKSRC / HFCLKCTRL；使用要点：HFCLK（64/32MHz 按型号）供 Radio/高速外设；LFCLK 32.768kHz 供 RTC/协议栈；限制条件：LFCLK 源可选 XTAL/RC/合成；起振超时与精度影响 BLE；nRF54 时钟树不同；初始化前先确认外设时钟/引脚复用与复位值。
9. **GPIO** — 配置入口 OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；边界条件：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **TWIM / TWIS**：关键寄存器/接口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；配置与用法：I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；易错/边界：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同。
11. **TIMER / RTC** 寄存器组：TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；使用要点：TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；限制条件：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
12. **TIMER** — 配置入口 TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；边界条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| RADIO / BLE / 802.15.4 | RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS | 2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议 | Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离 |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持 | nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感 | 未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试 |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER | System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持 | 未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试 |
| AES / AAR / CCM / ECB / RNG | ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器 | 硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密 | 使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期 |
| NFCT | NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG | NFC-A 标签/reader 模拟；外接 NFC 线圈 | P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计 |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP | 硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转 | nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同 |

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
    // 备注：RADIO / BLE / 802.15.4；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

在 nRF52840-DK (PCA10056) 上落实「RADIO / BLE / 802.15.4」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离。
- 边界条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「RADIO / BLE / 802.15.4」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RADIO / BLE / 802.15.4」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-020](./r01-nrf52-periph-020.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：PWM（按型号）（nRF52832 / nRF52810 · R](./r01-nrf52-periph-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：TWIM / TWIS（nRF52840 Dongle (PCA](./r01-nrf52-periph-018.md)

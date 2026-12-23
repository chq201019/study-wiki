---
title: "nRF54 外设/寄存器速查表：AES / AAR / CCM / ECB / RNG（nRF54L15）"
description: "nRF54 外设/寄存器速查表：AES / AAR / CCM / ECB / RNG；适用 nRF54L15 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：AES / AAR / CCM / ECB / RNG（nRF54L15）

> **适用型号/版本**：nRF54（代表型号：nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **AES / AAR / CCM / ECB / RNG**：关键寄存器/接口 ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器；配置与用法：硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密；易错/边界：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期。
2. **RADIO / 无线协议** 寄存器组：TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS；使用要点：2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理；限制条件：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计；初始化前先确认外设时钟/引脚复用与复位值。
3. **PPI / DPPIC** — 配置入口 PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；边界条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPIM / SPIS**：关键寄存器/接口 PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START；配置与用法：主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号；易错/边界：SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS。
5. **RADIO / BLE / 802.15.4** 寄存器组：RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS；使用要点：2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议；限制条件：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离；初始化前先确认外设时钟/引脚复用与复位值。
6. **USB（按型号）** — 配置入口 USBD_* 寄存器 / USB 设备栈；nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID；边界条件：nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **CLOCK**：关键寄存器/接口 TASKS_HFCLKSTART / HFCLKSTAT / TASKS_LFCLKSTART / LFCLKSTAT / LFCLKSRC / HFCLKCTRL；配置与用法：HFCLK（64/32MHz 按型号）供 Radio/高速外设；LFCLK 32.768kHz 供 RTC/协议栈；易错/边界：LFCLK 源可选 XTAL/RC/合成；起振超时与精度影响 BLE；nRF54 时钟树不同。
8. **TIMER / RTC** 寄存器组：TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；使用要点：TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；限制条件：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
9. **TIMER** — 配置入口 TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；边界条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SAADC**：关键寄存器/接口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；易错/边界：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
11. **PPI / DPPIC** 寄存器组：PPI_CH[n].EEP / TEP / FORK.TEP；DPPIC_CH[n].EEP/TEP；使用要点：事件到任务硬件联动，无需 CPU；定时器捕获/PWM 常用；限制条件：nRF53/54 使用 DPPIC；通道数与配置方式不同；Zephyr 下用 nrfx_dppi/dts；初始化前先确认外设时钟/引脚复用与复位值。
12. **NFCT** — 配置入口 NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；边界条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| AES / AAR / CCM / ECB / RNG | ECB / CCM / AAR / CRYPTOCELL（nRF52840）/ RNG 寄存器 | 硬件 AES-128/256、CCM、地址解析、随机数；安全连接/加密 | 使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期 |
| RADIO / 无线协议 | TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS | 2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理 | 应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计 |
| PPI / DPPIC | PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP | 硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转 | nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同 |
| SPIM / SPIS | PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START | 主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号 | SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS |
| RADIO / BLE / 802.15.4 | RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS | 2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议 | Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离 |
| USB（按型号） | USBD_* 寄存器 / USB 设备栈 | nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID | nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题 |

## 命令 / 代码片段

```c
/* nRF54 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：AES / AAR / CCM / ECB / RNG；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

排查 nRF54 的「AES / AAR / CCM / ECB / RNG」问题时，先对照本表确认 nRF54L15 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：使用 SoftDevice/协议栈时部分外设被保留；密钥管理与生命周期。
- 边界条件：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「AES / AAR / CCM / ECB / RNG」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「AES / AAR / CCM / ECB / RNG」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- nRF54 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-nrf54-periph-008](./r01-nrf54-periph-008.md)

---

**上一篇**：[nRF54 外设/寄存器速查表：EasyDMA 外设（nRF54L15-DK (PCA10156](./r01-nrf54-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 外设/寄存器速查表：EGU / 中断（nRF54L05）](./r01-nrf54-periph-003.md)

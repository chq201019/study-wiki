---
title: "nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF52-DK (PCA10040)）"
description: "nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S；适用 nRF52-DK (PCA10040) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52-DK (PCA10040) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "nRF52 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF52-DK (PCA10040)）

> **适用型号/版本**：nRF52（代表型号：nRF52-DK (PCA10040)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK (PCA10040)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **温度 / 比较器 / QDEC / PDM / I2S**：关键寄存器/接口 TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；配置与用法：片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；易错/边界：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准。
2. **时钟管理** 寄存器组：CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；使用要点：HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；限制条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件；初始化前先确认外设时钟/引脚复用与复位值。
3. **UARTE（EasyDMA）** — 配置入口 ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY；带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止；边界条件：缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **QSPI / 外部 Flash（nRF52840 等）**：关键寄存器/接口 QSPI_* 寄存器（XIP/读写）；配置与用法：外部 QSPI Flash 扩展；支持 XIP（部分配置）；易错/边界：引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API。
5. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；使用要点：System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；限制条件：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
6. **NFCT** — 配置入口 NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；边界条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **RADIO / 无线协议**：关键寄存器/接口 TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS；配置与用法：2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理；易错/边界：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计。
8. **TIMER** 寄存器组：TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；使用要点：多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；限制条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
9. **TWIM / TWIS** — 配置入口 PSEL.SCL/SDA / ADDRESS / FREQUENCY / TXD.PTR/MAXCNT / RXD.PTR/MAXCNT / SHORTS / TASKS_STARTTX；I2C 主/从；EasyDMA；支持 clock stretching；shortcut 自动收发；边界条件：需外部上拉；总线挂死/NACK 错误处理；nRF5340/54 可映射引脚不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **NFCT**：关键寄存器/接口 NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG；配置与用法：NFC-A 标签/reader 模拟；外接 NFC 线圈；易错/边界：P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计。
11. **SAADC** 寄存器组：SAADC_ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；使用要点：8/10/12/14-bit；单端/差分；增益与参考电压配置；支持 oversampling/scan；限制条件：PSEL 引脚映射查 PS；nRF53/54 通道与寄存器差异；输入不能超 VDD；初始化前先确认外设时钟/引脚复用与复位值。
12. **PPI / DPPIC** — 配置入口 PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；边界条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 温度 / 比较器 / QDEC / PDM / I2S | TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号） | 片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号） | 外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准 |
| 时钟管理 | CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART | HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同 | LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件 |
| UARTE（EasyDMA） | ENABLE / PSEL.RXD/TXD/CTS/RTS / BAUDRATE / RXD.PTR/MAXCNT / TXD.PTR/MAXCNT / EVENTS_RXDRDY | 带 EasyDMA 的高效 UART；支持硬件流控；低功耗下可配 PPP/停止 | 缓冲区需在 RAM；TXD/RXD 引脚由 PSEL 选择；nRF5340/54 引脚映射按型号 |
| QSPI / 外部 Flash（nRF52840 等） | QSPI_* 寄存器（XIP/读写） | 外部 QSPI Flash 扩展；支持 XIP（部分配置） | 引脚与封装按型号；nRF54 有 RRAM 内置存储；驱动用 nrfx/Zephyr flash API |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER | System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持 | 未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试 |
| NFCT | NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE | NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚 | 使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈 |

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
    // 备注：温度 / 比较器 / QDEC / PDM / I2S；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本表用于 nRF52 的「温度 / 比较器 / QDEC / PDM / I2S」核对：先确认供电/共地与 nRF52-DK (PCA10040) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准。
- 边界条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「温度 / 比较器 / QDEC / PDM / I2S」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「温度 / 比较器 / QDEC / PDM / I2S」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-016](./r01-nrf52-periph-016.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：POWER / 低功耗（nRF52840 Dongle (PCA](./r01-nrf52-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：PWM（按型号）（nRF52832 / nRF52810 · R](./r01-nrf52-periph-016.md)

---
title: "nRF52 外设/寄存器速查表：RTC（nRF52840-DK (PCA10056)）"
description: "nRF52 外设/寄存器速查表：RTC；适用 nRF52840-DK (PCA10056) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# nRF52 外设/寄存器速查表：RTC（nRF52840-DK (PCA10056)）

> **适用型号/版本**：nRF52（代表型号：nRF52840-DK (PCA10056)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840-DK (PCA10056)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC**：关键寄存器/接口 TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE；配置与用法：32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒；易错/边界：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
2. **TIMER** 寄存器组：TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE；使用要点：多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO）；限制条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC；初始化前先确认外设时钟/引脚复用与复位值。
3. **NFCT** — 配置入口 NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG；NFC-A 标签/reader 模拟；外接 NFC 线圈；边界条件：P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RADIO / 无线协议**：关键寄存器/接口 TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS；配置与用法：2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理；易错/边界：应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计。
5. **GPIO** 寄存器组：OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；使用要点：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；限制条件：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments；初始化前先确认外设时钟/引脚复用与复位值。
6. **SAADC** — 配置入口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；边界条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **TIMER / RTC**：关键寄存器/接口 TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；配置与用法：TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；易错/边界：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC。
8. **温度 / 比较器 / QDEC / PDM / I2S** 寄存器组：TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；使用要点：片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；限制条件：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准；初始化前先确认外设时钟/引脚复用与复位值。
9. **PWM（按型号）** — 配置入口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；边界条件：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **看门狗 WDT**：关键寄存器/接口 WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；配置与用法：看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；易错/边界：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算。
11. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；使用要点：System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；限制条件：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
12. **PPI / DPPIC** — 配置入口 PPI_CH[n].EEP / TEP / FORK.TEP / CHG；DPPIC_CH[n].EEP/TEP；硬件事件-任务自动触发，无需 CPU；用于定时采样/GPIO 翻转；边界条件：nRF52 用 PPI；nRF53/54 用 DPPIC（分布式）；通道数与配置方式不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| RTC | TASKS_START / TASKS_CLEAR / TASKS_TRIGOVRFLW / COUNTER / PRESCALER / CC[n] / EVENTS_COMPARE | 32.768kHz 低功耗实时计数器；多实例；比较事件可唤醒 | 需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同 |
| TIMER | TASKS_START / TASKS_CAPTURE[n] / TASKS_CLEAR / MODE / BITMODE / PRESCALER / CC[n] / SHORTS / EVENTS_COMPARE | 多实例 8/16/24/32-bit；捕获/比较/PWM（配 PPI/GPIO） | TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC |
| NFCT | NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG | NFC-A 标签/reader 模拟；外接 NFC 线圈 | P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计 |
| RADIO / 无线协议 | TASKS_TXEN/RXEN / PACKETPTR / FREQUENCY / PCNF0/1 / CRCCNF / SHORTS | 2.4GHz 私有协议/BLE/802.15.4 底层；通常由协议栈（SoftDevice/蓝牙栈/NCS）管理 | 应用通常不直接写 RADIO；nRF5340 网络核/ nRF54 新特性；RF 认证与天线设计 |
| GPIO | OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH | 每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号） | 复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments |
| SAADC | ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT | 8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA | 输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD |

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
    // 备注：RTC；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF52「RTC」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF52840-DK (PCA10056) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：需 LFCLK 运行；写入 COUNTER 需先停止/同步；不同实例 CC 数量不同。
- 边界条件：TIMER 时钟来自 PCLK（16MHz/64MHz 按型号）；低功耗睡眠时停止，周期计时用 RTC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF5340 时：先核对目标平台 Pin Definitions/设备树中与「RTC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RTC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf52-periph-021](./r01-nrf52-periph-021.md)

---

**上一篇**：[nRF52 外设/寄存器速查表：SAADC（nRF52832 / nRF52810 ·](./r01-nrf52-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 外设/寄存器速查表：AES / AAR / CCM / ECB / RNG（nRF5](./r01-nrf52-periph-006.md)

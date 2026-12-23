---
title: "nRF54 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF54H20）"
description: "nRF54 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S；适用 nRF54H20 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：温度 / 比较器 / QDEC / PDM / I2S（nRF54H20）

> **适用型号/版本**：nRF54（代表型号：nRF54H20）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **温度 / 比较器 / QDEC / PDM / I2S**：关键寄存器/接口 TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；配置与用法：片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；易错/边界：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准。
2. **看门狗 WDT** 寄存器组：WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；使用要点：看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；限制条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；初始化前先确认外设时钟/引脚复用与复位值。
3. **RADIO / BLE / 802.15.4** — 配置入口 RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS；2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议；边界条件：Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **NFCT**：关键寄存器/接口 NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；配置与用法：NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；易错/边界：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈。
5. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER；使用要点：System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持；限制条件：未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
6. **PWM（按型号）** — 配置入口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；边界条件：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SAADC**：关键寄存器/接口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；配置与用法：8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；易错/边界：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD。
8. **时钟管理** 寄存器组：CLOCK_TASKS_HFCLKSTART / HFCLKSTAT / LFCLKSRC / TASKS_LFCLKSTART；使用要点：HFCLK 用于 Radio/高速外设；LFCLK 32.768kHz 用于 RTC/低功耗；nRF53/54 时钟树不同；限制条件：LFCLK 未启动或 XTAL 失效会影响 BLE/睡眠精度；启动前等待事件；初始化前先确认外设时钟/引脚复用与复位值。
9. **SAADC** — 配置入口 SAADC_ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；8/10/12/14-bit；单端/差分；增益与参考电压配置；支持 oversampling/scan；边界条件：PSEL 引脚映射查 PS；nRF53/54 通道与寄存器差异；输入不能超 VDD；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **EGU / 中断**：关键寄存器/接口 EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；配置与用法：软件中断/核间事件（nRF53 核间）与通用中断；易错/边界：中断优先级配置；Zephyr 下用设备树/驱动抽象。
11. **USB（按型号）** 寄存器组：USBD_* 寄存器 / USB 设备栈；使用要点：nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID；限制条件：nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题；初始化前先确认外设时钟/引脚复用与复位值。
12. **TIMER / RTC** — 配置入口 TIMER_MODE / BITMODE / PRESCALER / CC[n] / SHORTS；RTC_COUNTER / PRESCALER / CC[n]；TIMER 高频应用，RTC 32.768kHz 低功耗计时；PPI 连接比较事件到任务；边界条件：RTC 频率固定 32768Hz（不从 PCLK 分频需配）；低功耗下 TIMER 停止需用 RTC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 温度 / 比较器 / QDEC / PDM / I2S | TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号） | 片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号） | 外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准 |
| 看门狗 WDT | WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n] | 看门狗超时复位；支持多个 reload 寄存器；低功耗下保持 | 启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算 |
| RADIO / BLE / 802.15.4 | RADIO_TASKS_TXEN/RXEN、PACKETPTR、FREQUENCY、PCNF0/1、CRCCNF、SHORTS | 2.4GHz 多协议收发；nRF52 单核运行协议栈，nRF53 网络核，nRF54 新 radio/协议 | Radio 寄存器通常由协议栈独占，应用不要直接写；天线匹配与供电去耦影响距离 |
| NFCT | NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE | NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚 | 使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈 |
| POWER / 低功耗 | POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM[0].POWER | System ON idle 自动休眠；System OFF 最低功耗；DCDC 需外部电感（按型号）；RAM 域保持 | 未用外设/引脚漏电；调试器供电/电流测量；APPROTECT 影响调试 |
| PWM（按型号） | PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER | 硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机 | 具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API |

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
    // 备注：温度 / 比较器 / QDEC / PDM / I2S；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF54 的「温度 / 比较器 / QDEC / PDM / I2S」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF54H20 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准。
- 边界条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「温度 / 比较器 / QDEC / PDM / I2S」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「温度 / 比较器 / QDEC / PDM / I2S」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-nrf54-periph-005](./r01-nrf54-periph-005.md)

---

**上一篇**：[nRF54 外设/寄存器速查表：TIMER / RTC（nRF54L05）](./r01-nrf54-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：NFC / RF（nRF54L15-DK (PCA10156)](./r01-nrf54-pinout-001.md)

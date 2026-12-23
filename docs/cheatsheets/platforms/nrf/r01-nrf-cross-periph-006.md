---
title: "nRF52/53/54 跨系列外设/寄存器速查表：PWM（按型号）（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）"
description: "nRF52/53/54 跨系列外设/寄存器速查表：PWM（按型号）；适用 nRF52-DK vs nRF5340-DK vs nRF54L15-DK 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52-DK vs nRF5340-DK vs nRF54L15-DK / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# nRF52/53/54 跨系列外设/寄存器速查表：PWM（按型号）（nRF52-DK vs nRF5340-DK vs nRF54L15-DK）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52-DK vs nRF5340-DK vs nRF54L15-DK（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：外设/寄存器（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM（按型号）**：关键寄存器/接口 PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER；配置与用法：硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机；易错/边界：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API。
2. **NFCT** 寄存器组：NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG；使用要点：NFC-A 标签/reader 模拟；外接 NFC 线圈；限制条件：P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计；初始化前先确认外设时钟/引脚复用与复位值。
3. **USB（按型号）** — 配置入口 USBD_* 寄存器 / USB 设备栈；nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID；边界条件：nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **EasyDMA 外设**：关键寄存器/接口 UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA；配置与用法：外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐；易错/边界：EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区。
5. **看门狗 WDT** 寄存器组：WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n]；使用要点：看门狗超时复位；支持多个 reload 寄存器；低功耗下保持；限制条件：启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算；初始化前先确认外设时钟/引脚复用与复位值。
6. **NFCT** — 配置入口 NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE；NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚；边界条件：使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **EGU / 中断**：关键寄存器/接口 EGU_INTEN/INTENSET/INTENCLR/EVENTS_TRIGGERED；NVIC；配置与用法：软件中断/核间事件（nRF53 核间）与通用中断；易错/边界：中断优先级配置；Zephyr 下用设备树/驱动抽象。
8. **POWER / 低功耗** 寄存器组：POWER_DCDCEN / POWER_SYSTEMOFF / POWER_GPREGRET / POWER_RESETREAS / RAM 保持；使用要点：nRF52 System ON idle 自动低功耗；System OFF 可唤醒仅特定引脚/复位；DCDC 需外部电感；限制条件：未配置 LFCLK 会退默认 RC 精度差；调试器连接时低功耗电流不可信；APPROTECT 影响调试；初始化前先确认外设时钟/引脚复用与复位值。
9. **温度 / 比较器 / QDEC / PDM / I2S** — 配置入口 TEMP / COMP / LPCOMP / QDEC / PDM / I2S 寄存器（按型号）；片内温度、模拟比较器、正交解码、PDM 麦克风、I2S 音频（按型号）；边界条件：外设按型号差异大；音频时钟与引脚配置查 PS；温度精度有限需校准；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO**：关键寄存器/接口 OUT / OUTSET / OUTCLR / IN / DIR / DIRSET / DIRCLR / PIN_CNF[n] / LATCH；配置与用法：每脚独立配置方向/输入缓冲/上下拉/驱动/感测；端口 P0/P1（及 P2 按型号）；易错/边界：复位默认输入断开；驱动高电流负载需外部 MOSFET；引脚复用见 PS pin assignments。
11. **SPIM / SPIS** 寄存器组：PSEL.SCK/MOSI/MISO/CSN / FREQUENCY / CONFIG / RXD.PTR/MAXCNT/AMOUNT / TXD.PTR/MAXCNT / TASKS_START；使用要点：主/从 SPI；EasyDMA；支持 8/16/24/32-bit 等配置；最高频率按型号；限制条件：SPIM 与 SPIS 实例/引脚按型号；片选自动管理；多从机需额外 GPIO CS 或 SPIS；初始化前先确认外设时钟/引脚复用与复位值。
12. **SAADC** — 配置入口 ENABLE / CH[n].PSELP/PSELN / CH[n].CONFIG / RESOLUTION / SAMPLERATE / TASKS_SAMPLE / EVENTS_END / RESULT；8/10/12/14-bit；单端/差分；增益与参考；过采样/扫描；EasyDMA；边界条件：输入范围与增益配置；PSEL 引脚映射；nRF54 寄存器/通道可能不同；输入不可超 VDD；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PWM（按型号） | PWM_ENABLE / PSEL.OUT[n] / COUNTERTOP / SEQ[n].PTR / SEQ[n].CNT / LOOP / DECODER | 硬件 PWM 带 EasyDMA 序列；可驱动 LED/蜂鸣器/舵机 | 具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API |
| NFCT | NFCT_TXD / RXD / FRAMEDELAY / MODE / PADCONFIG | NFC-A 标签/reader 模拟；外接 NFC 线圈 | P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计 |
| USB（按型号） | USBD_* 寄存器 / USB 设备栈 | nRF52840/nRF5340 带 USB 2.0 Full-Speed；CDC ACM/MSC/HID | nRF54L15 无 USB（按型号）；USB 供电/走线/枚举问题 |
| EasyDMA 外设 | UARTE/SPIM/TWIM/SAADC/PWM 等带 DMA | 外设通过 EasyDMA 直接访问 RAM，减少 CPU；缓冲需保持在 RAM 且地址对齐 | EasyDMA 缓冲生命周期与中断处理需谨慎；Zephyr 下用设备驱动管理缓冲区 |
| 看门狗 WDT | WDT_TASKS_START / WDT_CRV / WDT_RREN / WDT_RR[n] | 看门狗超时复位；支持多个 reload 寄存器；低功耗下保持 | 启用后调试器停止 CPU 可能触发复位；Zephyr 用 watchdog API；注意 CRV 计算 |
| NFCT | NFCT_TXD / NFCT_RXD / NFCT_FRAMEDELAY / NFCT_MODE | NFC-A 标签/reader 模式；P0.09/P0.10 天线引脚 | 使用 NFCT 时相关引脚不可作 GPIO；需要外部调谐电容匹配线圈 |

## 命令 / 代码片段

```c
/* nRF52/53/54 跨系列 Zephyr/nRF Connect SDK GPIO 与 I2C 片段 */
#include <zephyr/kernel.h>
#include <zephyr/drivers/gpio.h>
static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_ALIAS(led0), gpios);
void board_init(void) {
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_ACTIVE);
    gpio_pin_set_dt(&led, 1);
    k_msleep(100);
    gpio_pin_toggle_dt(&led);
    // 备注：PWM（按型号）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：nRF52/53/54 跨系列的「PWM（按型号）」往往牵涉时钟、复用与电平三处约束，nRF52-DK vs nRF5340-DK vs nRF54L15-DK 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：具体实例与引脚按型号；nRF54 外设命名/数量变化；Zephyr 用 pwm API。
- 边界条件：P0.09/P0.10（按型号）作天线脚不可作 GPIO；需调谐电容与参考设计。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF5340 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「PWM（按型号）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM（按型号）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-nrf-cross-periph-005](./r01-nrf-cross-periph-005.md)

---

**上一篇**：[nRF52/53/54 跨系列外设/寄存器速查表：SAADC（nRF52840 vs nRF5](./r01-nrf-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列引脚映射速查表：电源与去耦（nRF52/53/54 跨系列）（n](./r01-nrf-cross-pinout-001.md)

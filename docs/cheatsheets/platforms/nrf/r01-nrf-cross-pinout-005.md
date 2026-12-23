---
title: "nRF52/53/54 跨系列引脚映射速查表：电气与驱动能力（nRF52/53/54 跨系列）（nRF52840 vs nRF5340 vs nRF54L15）"
description: "nRF52/53/54 跨系列引脚映射速查表：电气与驱动能力（nRF52/53/54 跨系列）；适用 nRF52840 vs nRF5340 vs nRF54L15 与 nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52/53/54 跨系列 / nRF52840 vs nRF5340 vs nRF54L15 / nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）"
sources:
  - "Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）"
  - "Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support"
  - "Nordic Product Anomaly Sheets / Errata（2026-12 核验）"
  - "nRF52/53/54 跨系列 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF52/53/54 跨系列引脚映射速查表：电气与驱动能力（nRF52/53/54 跨系列）（nRF52840 vs nRF5340 vs nRF54L15）

> **适用型号/版本**：nRF52/53/54 跨系列（代表型号：nRF52840 vs nRF5340 vs nRF54L15）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 vs nRF5340 vs nRF54L15（nRF52/53/54 跨系列）
- 芯片/内核：Cortex-M4F → Cortex-M33 单核 → Cortex-M33 多核/双核
- 存储/SDK 版本：Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；nRF Connect SDK v3.0.x（统一 Zephyr 工具链）/ nRF5 SDK v17.1（仅 nRF52）
- 文档版本：Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（nRF52/53/54 跨系列）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **RADIO/BLE**（nRF52 单核运行协议栈；nRF53 网络核运行控制器（hci_ipc）；nRF54 支持 BLE 6.0 等新特性）：应用代码尽量走 Zephyr Bluetooth API；nRF5 SDK 代码需迁移到 NCS；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UARTE** 支持 nRF52/53/54 均有 UARTE EasyDMA；边界条件：PSEL/TXD/RXD 通过设备树 pinctrl 配置；nRF54 控制台默认引脚不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **定时器**：复用/功能为 nRF52 RTC/TIMER + app_timer；nRF53/54 Zephyr k_timer/k_work 与 RTC/TIMER；电气与使用约束：低功耗定时用 RTC/k_timer；高频 PWM 用 TIMER/PWM 外设。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **引脚分配与 strapping 检查（nRF52/53/54 跨系列）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 nRF52840 vs nRF5340 vs nRF54L15；3.3V 逻辑非 5V 容忍；供电范围随型号（1.7–5.5V 或 1.8–3.6V）；按 Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/唤醒（nRF52/53/54 跨系列）** 支持 3.3V 逻辑非 5V 容忍；供电范围随型号（1.7–5.5V 或 1.8–3.6V）；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **安全**：复用/功能为 nRF52 无 TrustZone；nRF53/54 支持 TrustZone/安全启动；电气与使用约束：开启安全启动/APPROTECT 后调试与烧录流程改变，量产前配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（nRF52/53/54 跨系列）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **Flash/PSRAM/存储占用（nRF52/53/54 跨系列）** 支持 Flash 256 KB–2 MB；RAM 32 KB–1 MB；nRF54 新增 RRAM/NVM 与 TrustZone；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SAADC**：复用/功能为 nRF52 SAADC 8 通道；nRF53/54 SAADC 通道与分辨率/增益选项有差异；电气与使用约束：先改 dts adc 节点与通道号，再核对参考电压/增益配置。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PPI/DPPIC**（nRF52 PPI；nRF53/54 DPPIC 与分布式 DPPIC）：事件-任务联动配置方式不同；NCS 下用 nrfx_dppi 或设备树；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **TWIM/SPIM** 支持 nRF52 使用 TWIM/SPIM；nRF53/54 同样由 nrfx/Zephyr 驱动；边界条件：迁移时改设备树 compatible 与 pinctrl；检查时钟频率上限；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（nRF52/53/54 跨系列） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 nRF52/53/54 跨系列数据手册确认默认功能/上下拉后使用 |
| RADIO/BLE | nRF52 单核运行协议栈；nRF53 网络核运行控制器（hci_ipc）；nRF54 支持 BLE 6.0 等新特性 | 应用代码尽量走 Zephyr Bluetooth API；nRF5 SDK 代码需迁移到 NCS | 按 nRF52/53/54 跨系列数据手册确认默认功能/上下拉后使用 |
| UARTE | nRF52/53/54 均有 UARTE EasyDMA | PSEL/TXD/RXD 通过设备树 pinctrl 配置；nRF54 控制台默认引脚不同 | 按 nRF52/53/54 跨系列数据手册确认默认功能/上下拉后使用 |
| 定时器 | nRF52 RTC/TIMER + app_timer；nRF53/54 Zephyr k_timer/k_work 与 RTC/TIMER | 低功耗定时用 RTC/k_timer；高频 PWM 用 TIMER/PWM 外设 | 按 nRF52/53/54 跨系列数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（nRF52/53/54 跨系列） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 nRF52840 vs nRF5340 vs nRF54L15；3.3V 逻辑非 5V 容忍；供电范围随型号（1.7–5.5V 或 1.8–3.6V）；按 Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 nRF52/53/54 跨系列数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（nRF52/53/54 跨系列） | 3.3V 逻辑非 5V 容忍；供电范围随型号（1.7–5.5V 或 1.8–3.6V） | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 nRF52/53/54 跨系列数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电气与驱动能力（nRF52/53/54 跨系列）；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

把本表当作 nRF52/53/54 跨系列的「电气与驱动能力（nRF52/53/54 跨系列）」检查单：硬件上先查 nRF52840 vs nRF5340 vs nRF54L15 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：应用代码尽量走 Zephyr Bluetooth API；nRF5 SDK 代码需迁移到 NCS。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52/53/54 跨系列对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（nRF52/53/54 跨系列）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（nRF52/53/54 跨系列）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF52 / nRF53 / nRF54 Product Specifications（2026-12 核验版）
- Nordic nRF Connect SDK v3.0.x Migration Guides & Board Support
- Nordic Product Anomaly Sheets / Errata（2026-12 核验）
- nRF52/53/54 跨系列 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-nrf-cross-pinout-004](./r01-nrf-cross-pinout-004.md)

---

**上一篇**：[nRF52/53/54 跨系列引脚映射速查表：低功耗（nRF52-DK vs nRF5340](./r01-nrf-cross-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52/53/54 跨系列移植/验证速查表：从 nRF52 迁到 STM32F4：GPIO](./r01-nrf-cross-porting-001.md)

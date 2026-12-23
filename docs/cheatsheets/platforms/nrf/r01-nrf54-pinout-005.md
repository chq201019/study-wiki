---
title: "nRF54 引脚映射速查表：SAADC AIN0–AINx（nRF54L15-DK (PCA10156)）"
description: "nRF54 引脚映射速查表：SAADC AIN0–AINx；适用 nRF54L15-DK (PCA10156) 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15-DK (PCA10156) / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "nRF54 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# nRF54 引脚映射速查表：SAADC AIN0–AINx（nRF54L15-DK (PCA10156)）

> **适用型号/版本**：nRF54（代表型号：nRF54L15-DK (PCA10156)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54L15-DK (PCA10156)（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：引脚映射（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SAADC AIN0–AINx**：复用/功能为模拟输入通道（单端/差分）；电气与使用约束：增益/参考/采样时间配置；输入 0–VDD；外部传感器缓冲/滤波。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **TrustZone / 安全属性**（Cortex-M33 TrustZone、外设权限隔离）：非安全/安全分区配置影响外设访问；调试前确认 BUILD_ASSERT/设备树权限；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（nRF54）** 支持 1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM/定时器资源（nRF54）**：复用/功能为 Cortex-M33 128 MHz（nRF54H20 多核） 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **NFC / RF**（NFC 天线与 2.4GHz 射频）：注意天线净空与匹配网络；NFC 引脚使用 NFCT 时不可作 GPIO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **P1.26–P1.31** 支持 GPIO 扩展 / 外设复用（按型号）；边界条件：nRF54 系列不同型号端口数量不同；以具体型号 PS 为准；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **调试 SWD / RESET**：复用/功能为 SWDIO/SWCLK/RESET（nRF54L15-DK）；电气与使用约束：板载调试器/外部 J-Link；使用 west flash/probe-rs；APPROTECT/安全配置影响调试。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚分配与 strapping 检查（nRF54）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 nRF54L15-DK (PCA10156)；1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；按 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（nRF54）** 支持 UART TX=P1.04、RX=P1.05；I2C SDA=P1.06、SCL=P1.07；SPI MOSI=P1.08、SCK=P1.10；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **NFCT 天线引脚**：复用/功能为 NFC-A 天线（按型号是否支持）；电气与使用约束：nRF54 系列 NFC 支持情况按型号；使用 NFCT 时引脚不可 GPIO；天线调谐。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P1.00–P1.03**（GPIO / 模拟输入（AIN 通道，按 PS））：nRF54L15-DK 引脚；3.3V 逻辑；模拟输入 0–VDD；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **下载与调试接口（nRF54）** 支持 RESET / SWDIO/SWCLK；边界条件：记录 nRF54 下载/调试引脚、电平与工具链（nRF Connect SDK v3.0.x / Zephyr 4.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| SAADC AIN0–AINx | 模拟输入通道（单端/差分） | 增益/参考/采样时间配置；输入 0–VDD；外部传感器缓冲/滤波 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| TrustZone / 安全属性 | Cortex-M33 TrustZone、外设权限隔离 | 非安全/安全分区配置影响外设访问；调试前确认 BUILD_ASSERT/设备树权限 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（nRF54） | 1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（nRF54） | Cortex-M33 128 MHz（nRF54H20 多核） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| NFC / RF | NFC 天线与 2.4GHz 射频 | 注意天线净空与匹配网络；NFC 引脚使用 NFCT 时不可作 GPIO | 按 nRF54 数据手册确认默认功能/上下拉后使用 |
| P1.26–P1.31 | GPIO 扩展 / 外设复用（按型号） | nRF54 系列不同型号端口数量不同；以具体型号 PS 为准 | 按 nRF54 数据手册确认默认功能/上下拉后使用 |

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
    // 备注：SAADC AIN0–AINx；引脚与 bus 以 board dts/overlay 为准
}
```

## 使用与核验建议

本页聚焦 nRF54 的「SAADC AIN0–AINx」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 nRF54L15-DK (PCA10156) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：增益/参考/采样时间配置；输入 0–VDD；外部传感器缓冲/滤波。
- 边界条件：非安全/安全分区配置影响外设访问；调试前确认 BUILD_ASSERT/设备树权限。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 nRF54 时：先核对目标平台 Pin Definitions/设备树中与「SAADC AIN0–AINx」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SAADC AIN0–AINx」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- nRF54 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-nrf54-pinout-008](./r01-nrf54-pinout-008.md)

---

**上一篇**：[nRF54 引脚映射速查表：P1.06 / P1.07（nRF54H20）](./r01-nrf54-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 引脚映射速查表：调试 SWD / RESET（nRF54L15）](./r01-nrf54-pinout-006.md)

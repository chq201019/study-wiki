---
title: "RP2040/RP2350 跨代引脚映射速查表：低功耗/唤醒（RP2040/RP2350 跨代）（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代引脚映射速查表：低功耗/唤醒（RP2040/RP2350 跨代）；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Pico W vs Pico 2 W / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RP2040/RP2350 跨代引脚映射速查表：低功耗/唤醒（RP2040/RP2350 跨代）（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗/唤醒（RP2040/RP2350 跨代）**：复用/功能为两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **SRAM**（264KB → 520KB）：内存更大但链接脚本/堆栈布局不同；迁移后重新测量栈使用与堆余量；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GP0–GP22** 支持 Pico 与 Pico 2 40-pin 排针兼容的 GPIO 范围；边界条件：两代引脚编号兼容，但外设基址/数量与 PIO 块数不同；代码不能用硬编码寄存器地址；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC 通道**：复用/功能为 Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装；电气与使用约束：输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Memory/SRAM**（RP2040 264KB SRAM；RP2350 520KB SRAM）：链接脚本/堆栈/缓冲布局变化；迁移后检查 RAM 余量与 PIO/DMA 缓冲大小；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **引脚分配与 strapping 检查（RP2040/RP2350 跨代）** 支持上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；边界条件：适用 Raspberry Pi Pico vs Pico 2；两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；按 Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电气与驱动能力（RP2040/RP2350 跨代）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash / XIP**（RP2040 2MB / RP2350 4MB（Pico 2）；QSPI XIP）：UF2 family ID 不同：RP2040 与 RP2350 的 UF2 不可互刷；检查 picotool 输出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM 通道** 支持两代均 8 个 PWM 切片（16 通道）；边界条件：GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **安全特性**：复用/功能为 RP2040 无 TrustZone；RP2350 支持 TrustZone/Secure Boot/OTP；电气与使用约束：量产安全启动需配置 OTP 与签名镜像，开发阶段不要误烧 OTP。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **USB D+/D-**（RP2040 与 RP2350 均内置 USB 控制器）：Pico 2 的 USB 仍通过同一 micro-USB 口；UF2 引导方式相同但 family ID 不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM** 支持两代均 8 个 PWM 切片（16 通道）；边界条件：PWM 寄存器基址/位定义兼容性较好，仍建议用 pico-sdk 或 MicroPython API；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 低功耗/唤醒（RP2040/RP2350 跨代） | 两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| SRAM | 264KB → 520KB | 内存更大但链接脚本/堆栈布局不同；迁移后重新测量栈使用与堆余量 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| GP0–GP22 | Pico 与 Pico 2 40-pin 排针兼容的 GPIO 范围 | 两代引脚编号兼容，但外设基址/数量与 PIO 块数不同；代码不能用硬编码寄存器地址 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| ADC 通道 | Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装 | 输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| Memory/SRAM | RP2040 264KB SRAM；RP2350 520KB SRAM | 链接脚本/堆栈/缓冲布局变化；迁移后检查 RAM 余量与 PIO/DMA 缓冲大小 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（RP2040/RP2350 跨代） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Raspberry Pi Pico vs Pico 2；两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；按 Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// RP2040/RP2350 跨代 GPIO/PWM 片段（pico-sdk v2.1.x，）
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    stdio_init_all();
    gpio_init(0);
    gpio_set_dir(0, GPIO_OUT);
    gpio_put(0, 1);
    gpio_set_function(15, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_set_wrap(slice, 24999);
    pwm_set_gpio_level(15, 1500);
    pwm_set_enabled(slice, true);
    // 备注：低功耗/唤醒（RP2040/RP2350 跨代）
}

```

## 使用与核验建议

在 Pico W vs Pico 2 W 上落实「低功耗/唤醒（RP2040/RP2350 跨代）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。
- 边界条件：内存更大但链接脚本/堆栈布局不同；迁移后重新测量栈使用与堆余量。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「低功耗/唤醒（RP2040/RP2350 跨代）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗/唤醒（RP2040/RP2350 跨代）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-004](./r01-rp2040-rp2350-cross-pinout-004.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：PWM 通道（RP2040 vs RP2350](./r01-rp2040-rp2350-cross-pinout-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：GP23 / GP24 / GP25（Rasp](./r01-rp2040-rp2350-cross-pinout-004.md)

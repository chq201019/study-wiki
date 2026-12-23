---
title: "RP2040/RP2350 跨代引脚映射速查表：电气与驱动能力（RP2040/RP2350 跨代）（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代引脚映射速查表：电气与驱动能力（RP2040/RP2350 跨代）；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Raspberry Pi Pico vs Pico 2 / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RP2040/RP2350 跨代引脚映射速查表：电气与驱动能力（RP2040/RP2350 跨代）（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与驱动能力（RP2040/RP2350 跨代）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **TrustZone/安全启动（RP2350）**（Arm TrustZone-M、OTP、安全启动/签名镜像）：仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/XIP** 支持 RP2040 2MB / RP2350 4MB QSPI Flash（Pico/Pico 2）；边界条件：QSPI XIP 映射地址兼容；Flash 擦写需关中断/放 RAM；自定板容量配置 board header；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PIO 块**：复用/功能为 RP2040: PIO0/PIO1；RP2350: PIO0/PIO1/PIO2；电气与使用约束：RP2350 多 1 个 PIO 块与更多指令空间？以 datasheet 为准；迁移时检查 PIO 资源分配。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BOOTSEL / RUN / SWD**（BOOTSEL 拉低 QSPI CS；RUN 复位；SWD 3 针调试）：两代调试排针兼容；BOOTSEL 需上电保持拉低；UF2 family ID 不同不可互刷；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（RP2040/RP2350 跨代）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（RP2040/RP2350 跨代）**：复用/功能为 264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **主频与延时**（RP2040 133MHz；RP2350 150MHz（Arm/RISC-V））：延时循环/PIO 分频/UART 波特率按主频重算；SDK 抽象可减少差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GP23 / GP24 / GP25** 支持板载 LED/未引出（按板卡）；边界条件：Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **USB 控制器**：复用/功能为两代均 USB 1.1 Full-Speed；D+/D- 专用引脚；电气与使用约束：设备栈/TinyUSB 兼容；Pico 2 的 USB 仍经同一接口；UF2 引导相同流程。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM**（两代均 8 个 PWM 切片（16 通道））：PWM 寄存器基址/位定义兼容性较好，仍建议用 pico-sdk 或 MicroPython API；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Memory/SRAM** 支持 RP2040 264KB SRAM；RP2350 520KB SRAM；边界条件：链接脚本/堆栈/缓冲布局变化；迁移后检查 RAM 余量与 PIO/DMA 缓冲大小；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电气与驱动能力（RP2040/RP2350 跨代） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| TrustZone/安全启动（RP2350） | Arm TrustZone-M、OTP、安全启动/签名镜像 | 仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| Flash/XIP | RP2040 2MB / RP2350 4MB QSPI Flash（Pico/Pico 2） | QSPI XIP 映射地址兼容；Flash 擦写需关中断/放 RAM；自定板容量配置 board header | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| PIO 块 | RP2040: PIO0/PIO1；RP2350: PIO0/PIO1/PIO2 | RP2350 多 1 个 PIO 块与更多指令空间？以 datasheet 为准；迁移时检查 PIO 资源分配 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| BOOTSEL / RUN / SWD | BOOTSEL 拉低 QSPI CS；RUN 复位；SWD 3 针调试 | 两代调试排针兼容；BOOTSEL 需上电保持拉低；UF2 family ID 不同不可互刷 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（RP2040/RP2350 跨代） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：电气与驱动能力（RP2040/RP2350 跨代）
}

```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RP2040/RP2350 跨代「电气与驱动能力（RP2040/RP2350 跨代）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi Pico vs Pico 2 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「电气与驱动能力（RP2040/RP2350 跨代）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电气与驱动能力（RP2040/RP2350 跨代）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-003](./r01-rp2040-rp2350-cross-pinout-003.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：GP26–GP28（Pico W vs Pic](./r01-rp2040-rp2350-cross-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2](./r01-rp2040-rp2350-cross-pinout-008.md)

---
title: "RP2040/RP2350 跨代引脚映射速查表：PWM 通道（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代引脚映射速查表：PWM 通道；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RP2040/RP2350 跨代引脚映射速查表：PWM 通道（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 通道**：复用/功能为两代均 8 个 PWM 切片（16 通道）；电气与使用约束：GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **引脚分配与 strapping 检查（RP2040/RP2350 跨代）**（上电默认电平/BOOT/strapping/Flash 占用/调试脚总则）：适用 Raspberry Pi Pico vs Pico 2；两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；按 Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **时钟** 支持 RP2040 133MHz / RP2350 150MHz（Arm 或 RISC-V）；边界条件：延时循环、PIO 时钟分频与 UART 波特率需按主频重新计算；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SRAM**：复用/功能为 264KB → 520KB；电气与使用约束：内存更大但链接脚本/堆栈布局不同；迁移后重新测量栈使用与堆余量。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **SDK 兼容**（pico-sdk v2.x 同时支持 RP2040/RP2350）：使用 `pico_set_platform`/board 选择目标；检查第三方库是否支持 RP2350；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（RP2040/RP2350 跨代）** 支持 264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **TrustZone/安全启动（RP2350）**：复用/功能为 Arm TrustZone-M、OTP、安全启动/签名镜像；电气与使用约束：仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **SDK/固件兼容**（pico-sdk v2.x 双目标；MicroPython v1.25+ / Arduino-Pico 4.x）：第三方底层库可能仅支持 RP2040；迁移后回归测试 PIO/DMA/无线/USB；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC/模拟输入（RP2040/RP2350 跨代）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **安全特性**：复用/功能为 RP2040 无 TrustZone；RP2350 支持 TrustZone/Secure Boot/OTP；电气与使用约束：量产安全启动需配置 OTP 与签名镜像，开发阶段不要误烧 OTP。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GP26–GP28**（ADC0–ADC2（两代 12-bit SAR））：模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GP23 / GP24 / GP25** 支持板载 LED/未引出（按板卡）；边界条件：Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| PWM 通道 | 两代均 8 个 PWM 切片（16 通道） | GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| 引脚分配与 strapping 检查（RP2040/RP2350 跨代） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 Raspberry Pi Pico vs Pico 2；两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；按 Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| 时钟 | RP2040 133MHz / RP2350 150MHz（Arm 或 RISC-V） | 延时循环、PIO 时钟分频与 UART 波特率需按主频重新计算 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| SRAM | 264KB → 520KB | 内存更大但链接脚本/堆栈布局不同；迁移后重新测量栈使用与堆余量 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| SDK 兼容 | pico-sdk v2.x 同时支持 RP2040/RP2350 | 使用 'pico_set_platform'/board 选择目标；检查第三方库是否支持 RP2350 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（RP2040/RP2350 跨代） | 264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：PWM 通道
}

```

## 使用与核验建议

把本表当作 RP2040/RP2350 跨代的「PWM 通道」检查单：硬件上先查 RP2040 vs RP2350A/B 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys。
- 边界条件：适用 Raspberry Pi Pico vs Pico 2；两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；按 Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「PWM 通道」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 通道」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-001](./r01-rp2040-rp2350-cross-pinout-001.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（Ras](./r01-rp2040-rp2350-cross-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：低功耗/唤醒（RP2040/RP2350 跨代](./r01-rp2040-rp2350-cross-pinout-003.md)

---
title: "RP2040/RP2350 跨代引脚映射速查表：GP23 / GP24 / GP25（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代引脚映射速查表：GP23 / GP24 / GP25；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代引脚映射速查表：GP23 / GP24 / GP25（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GP23 / GP24 / GP25**：复用/功能为板载 LED/未引出（按板卡）；电气与使用约束：Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（RP2040/RP2350 跨代）**（Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Memory/SRAM** 支持 RP2040 264KB SRAM；RP2350 520KB SRAM；边界条件：链接脚本/堆栈/缓冲布局变化；迁移后检查 RAM 余量与 PIO/DMA 缓冲大小；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GP26–GP28**：复用/功能为 ADC0–ADC2（两代 12-bit SAR）；电气与使用约束：模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GP25 / 板载 LED**（Pico 非 W 的板载 LED（GP25）；Pico W/2 W 经 CYW43 控制）：两代 Pico 引脚编号兼容，但 Pico W/Pico 2 W 的 LED/无线控制代码不同；使用 board 宏；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **HSTX（仅 RP2350）** 支持 RP2350 高速串行输出（DVI/数据输出）；边界条件：专用引脚/时钟配置；Pico 2 是否引出按板卡；RP2040 无 HSTX，PIO DVI 方案不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SRAM**：复用/功能为 264KB → 520KB；电气与使用约束：内存更大但链接脚本/堆栈布局不同；迁移后重新测量栈使用与堆余量。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM 通道**（两代均 8 个 PWM 切片（16 通道））：GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GP29** 支持 VSYS/3 监测（内部）；边界条件：Pico 与 Pico 2 均用于电源监测，一般未引出；不要外接信号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **PWM**：复用/功能为两代均 8 个 PWM 切片（16 通道）；电气与使用约束：PWM 寄存器基址/位定义兼容性较好，仍建议用 pico-sdk 或 MicroPython API。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **ADC 通道**（Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装）：输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（RP2040/RP2350 跨代）** 支持两代均为 3.3V 逻辑、非 5V 容忍；VSYS 供电范围相近；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GP23 / GP24 / GP25 | 板载 LED/未引出（按板卡） | Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（RP2040/RP2350 跨代） | Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| Memory/SRAM | RP2040 264KB SRAM；RP2350 520KB SRAM | 链接脚本/堆栈/缓冲布局变化；迁移后检查 RAM 余量与 PIO/DMA 缓冲大小 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| GP26–GP28 | ADC0–ADC2（两代 12-bit SAR） | 模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| GP25 / 板载 LED | Pico 非 W 的板载 LED（GP25）；Pico W/2 W 经 CYW43 控制 | 两代 Pico 引脚编号兼容，但 Pico W/Pico 2 W 的 LED/无线控制代码不同；使用 board 宏 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| HSTX（仅 RP2350） | RP2350 高速串行输出（DVI/数据输出） | 专用引脚/时钟配置；Pico 2 是否引出按板卡；RP2040 无 HSTX，PIO DVI 方案不同 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：GP23 / GP24 / GP25
}

```

## 使用与核验建议

本页聚焦 RP2040/RP2350 跨代的「GP23 / GP24 / GP25」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Pico vs Pico 2 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「GP23 / GP24 / GP25」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GP23 / GP24 / GP25」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-006](./r01-rp2040-rp2350-cross-pinout-006.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：低功耗/唤醒（RP2040/RP2350 跨代](./r01-rp2040-rp2350-cross-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2](./r01-rp2040-rp2350-cross-pinout-005.md)

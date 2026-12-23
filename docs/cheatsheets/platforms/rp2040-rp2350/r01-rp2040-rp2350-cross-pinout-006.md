---
title: "RP2040/RP2350 跨代引脚映射速查表：GP26–GP28（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代引脚映射速查表：GP26–GP28；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代引脚映射速查表：GP26–GP28（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GP26–GP28**：复用/功能为 ADC0–ADC2（两代 12-bit SAR）；电气与使用约束：模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PIO 资源**（RP2040: PIO0/PIO1（8 状态机）；RP2350: PIO0/PIO1/PIO2（12 状态机））：指令内存仍每 PIO 32 条；迁移时检查 PIO 实例/状态机与引脚映射；RP2350 支持更多；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **HSTX（仅 RP2350）** 支持 RP2350 高速串行输出（DVI/数据输出）；边界条件：专用引脚/时钟配置；Pico 2 是否引出按板卡；RP2040 无 HSTX，PIO DVI 方案不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **时钟**：复用/功能为 RP2040 133MHz / RP2350 150MHz（Arm 或 RISC-V）；电气与使用约束：延时循环、PIO 时钟分频与 UART 波特率需按主频重新计算。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **BOOTSEL / RUN / SWD**（UF2 下载 / 复位 / 调试接口）：两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **SDK 兼容** 支持 pico-sdk v2.x 同时支持 RP2040/RP2350；边界条件：使用 `pico_set_platform`/board 选择目标；检查第三方库是否支持 RP2350；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **主频与延时**：复用/功能为 RP2040 133MHz；RP2350 150MHz（Arm/RISC-V）；电气与使用约束：延时循环/PIO 分频/UART 波特率按主频重算；SDK 抽象可减少差异。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **TrustZone/安全启动（RP2350）**（Arm TrustZone-M、OTP、安全启动/签名镜像）：仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **PWM/定时器资源（RP2040/RP2350 跨代）** 支持 Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Memory/SRAM**：复用/功能为 RP2040 264KB SRAM；RP2350 520KB SRAM；电气与使用约束：链接脚本/堆栈/缓冲布局变化；迁移后检查 RAM 余量与 PIO/DMA 缓冲大小。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电气与驱动能力（RP2040/RP2350 跨代）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **安全特性** 支持 RP2040 无 TrustZone；RP2350 支持 TrustZone/Secure Boot/OTP；边界条件：量产安全启动需配置 OTP 与签名镜像，开发阶段不要误烧 OTP；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GP26–GP28 | ADC0–ADC2（两代 12-bit SAR） | 模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| PIO 资源 | RP2040: PIO0/PIO1（8 状态机）；RP2350: PIO0/PIO1/PIO2（12 状态机） | 指令内存仍每 PIO 32 条；迁移时检查 PIO 实例/状态机与引脚映射；RP2350 支持更多 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| HSTX（仅 RP2350） | RP2350 高速串行输出（DVI/数据输出） | 专用引脚/时钟配置；Pico 2 是否引出按板卡；RP2040 无 HSTX，PIO DVI 方案不同 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| 时钟 | RP2040 133MHz / RP2350 150MHz（Arm 或 RISC-V） | 延时循环、PIO 时钟分频与 UART 波特率需按主频重新计算 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| BOOTSEL / RUN / SWD | UF2 下载 / 复位 / 调试接口 | 两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| SDK 兼容 | pico-sdk v2.x 同时支持 RP2040/RP2350 | 使用 'pico_set_platform'/board 选择目标；检查第三方库是否支持 RP2350 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：GP26–GP28
}

```

## 使用与核验建议

排查 RP2040/RP2350 跨代的「GP26–GP28」问题时，先对照本表确认 Pico W vs Pico 2 W 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象。
- 边界条件：指令内存仍每 PIO 32 条；迁移时检查 PIO 实例/状态机与引脚映射；RP2350 支持更多。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GP26–GP28」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GP26–GP28」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2](./r01-rp2040-rp2350-cross-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：电气与驱动能力（RP2040/RP2350 跨](./r01-rp2040-rp2350-cross-pinout-007.md)

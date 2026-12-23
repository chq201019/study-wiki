---
title: "RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BOOTSEL / RUN / SWD**：复用/功能为 UF2 下载 / 复位 / 调试接口；电气与使用约束：两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **USB 控制器**（两代均 USB 1.1 Full-Speed；D+/D- 专用引脚）：设备栈/TinyUSB 兼容；Pico 2 的 USB 仍经同一接口；UF2 引导相同流程；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PIO 资源** 支持 RP2040: PIO0/PIO1（8 状态机）；RP2350: PIO0/PIO1/PIO2（12 状态机）；边界条件：指令内存仍每 PIO 32 条；迁移时检查 PIO 实例/状态机与引脚映射；RP2350 支持更多；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GP29**：复用/功能为 VSYS/3 监测（内部）；电气与使用约束：Pico 与 Pico 2 均用于电源监测，一般未引出；不要外接信号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC 通道**（Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装）：输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **BOOTSEL / RUN / SWD** 支持 BOOTSEL 拉低 QSPI CS；RUN 复位；SWD 3 针调试；边界条件：两代调试排针兼容；BOOTSEL 需上电保持拉低；UF2 family ID 不同不可互刷；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM/定时器资源（RP2040/RP2350 跨代）**：复用/功能为 Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道；电气与使用约束：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **SDK 兼容**（pico-sdk v2.x 同时支持 RP2040/RP2350）：使用 `pico_set_platform`/board 选择目标；检查第三方库是否支持 RP2350；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **TrustZone/安全启动（RP2350）** 支持 Arm TrustZone-M、OTP、安全启动/签名镜像；边界条件：仅 RP2350 Arm 模式；RISC-V 模式安全特性不同；开发阶段不要误烧 OTP；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GP26–GP28**：复用/功能为 ADC0–ADC2（两代 12-bit SAR）；电气与使用约束：模拟输入仍为 0–3.3V；RP2350 ADC 通道/配置寄存器有差异，使用 SDK 抽象。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GP25 / 板载 LED**（Pico 非 W 的板载 LED（GP25）；Pico W/2 W 经 CYW43 控制）：两代 Pico 引脚编号兼容，但 Pico W/Pico 2 W 的 LED/无线控制代码不同；使用 board 宏；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GP0–GP22** 支持 Pico 与 Pico 2 40-pin 排针兼容的 GPIO 范围；边界条件：两代引脚编号兼容，但外设基址/数量与 PIO 块数不同；代码不能用硬编码寄存器地址；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| BOOTSEL / RUN / SWD | UF2 下载 / 复位 / 调试接口 | 两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| USB 控制器 | 两代均 USB 1.1 Full-Speed；D+/D- 专用引脚 | 设备栈/TinyUSB 兼容；Pico 2 的 USB 仍经同一接口；UF2 引导相同流程 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| PIO 资源 | RP2040: PIO0/PIO1（8 状态机）；RP2350: PIO0/PIO1/PIO2（12 状态机） | 指令内存仍每 PIO 32 条；迁移时检查 PIO 实例/状态机与引脚映射；RP2350 支持更多 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| GP29 | VSYS/3 监测（内部） | Pico 与 Pico 2 均用于电源监测，一般未引出；不要外接信号 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| ADC 通道 | Pico 引出 GP26–28（ADC0–2）；RP2350 更多 ADC 通道按封装 | 输入 0–3.3V；参考电压 ADC_VREF；两代寄存器/通道映射需用 SDK API 或查 datasheet | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| BOOTSEL / RUN / SWD | BOOTSEL 拉低 QSPI CS；RUN 复位；SWD 3 针调试 | 两代调试排针兼容；BOOTSEL 需上电保持拉低；UF2 family ID 不同不可互刷 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：BOOTSEL / RUN / SWD
}

```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RP2040/RP2350 跨代的「BOOTSEL / RUN / SWD」往往牵涉时钟、复用与电平三处约束，RP2040 vs RP2350A/B 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：两代调试排针兼容；RP2350 支持 Arm/RISC-V 双架构与 TrustZone 安全启动。
- 边界条件：设备栈/TinyUSB 兼容；Pico 2 的 USB 仍经同一接口；UF2 引导相同流程。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「BOOTSEL / RUN / SWD」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BOOTSEL / RUN / SWD」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-005](./r01-rp2040-rp2350-cross-pinout-005.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：电气与驱动能力（RP2040/RP2350 跨](./r01-rp2040-rp2350-cross-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：GP25 / 板载 LED（Pico W vs](./r01-rp2040-rp2350-cross-pinout-009.md)

---
title: "RP2040/RP2350 跨代引脚映射速查表：GP25 / 板载 LED（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代引脚映射速查表：GP25 / 板载 LED；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代引脚映射速查表：GP25 / 板载 LED（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：引脚映射（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GP25 / 板载 LED**：复用/功能为 Pico 非 W 的板载 LED（GP25）；Pico W/2 W 经 CYW43 控制；电气与使用约束：两代 Pico 引脚编号兼容，但 Pico W/Pico 2 W 的 LED/无线控制代码不同；使用 board 宏。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（RP2040/RP2350 跨代）**（Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PWM 通道** 支持两代均 8 个 PWM 切片（16 通道）；边界条件：GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SDK 兼容**：复用/功能为 pico-sdk v2.x 同时支持 RP2040/RP2350；电气与使用约束：使用 `pico_set_platform`/board 选择目标；检查第三方库是否支持 RP2350。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/XIP**（RP2040 2MB / RP2350 4MB QSPI Flash（Pico/Pico 2））：QSPI XIP 映射地址兼容；Flash 擦写需关中断/放 RAM；自定板容量配置 board header；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GP23 / GP24 / GP25** 支持板载 LED/未引出（按板卡）；边界条件：Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PIO 资源**：复用/功能为 RP2040: PIO0/PIO1（8 状态机）；RP2350: PIO0/PIO1/PIO2（12 状态机）；电气与使用约束：指令内存仍每 PIO 32 条；迁移时检查 PIO 实例/状态机与引脚映射；RP2350 支持更多。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **串口/总线默认引脚（RP2040/RP2350 跨代）**（UART TX=GP0、RX=GP1；I2C SDA=GP0、SCL=GP1；SPI MOSI=GP3、SCK=GP2）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **下载与调试接口（RP2040/RP2350 跨代）** 支持 BOOTSEL / SWDIO/SWCLK；边界条件：记录 RP2040/RP2350 跨代下载/调试引脚、电平与工具链（pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC/模拟输入（RP2040/RP2350 跨代）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **SDK/固件兼容**（pico-sdk v2.x 双目标；MicroPython v1.25+ / Arduino-Pico 4.x）：第三方底层库可能仅支持 RP2040；迁移后回归测试 PIO/DMA/无线/USB；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **HSTX（仅 RP2350）** 支持 RP2350 高速串行输出（DVI/数据输出）；边界条件：专用引脚/时钟配置；Pico 2 是否引出按板卡；RP2040 无 HSTX，PIO DVI 方案不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GP25 / 板载 LED | Pico 非 W 的板载 LED（GP25）；Pico W/2 W 经 CYW43 控制 | 两代 Pico 引脚编号兼容，但 Pico W/Pico 2 W 的 LED/无线控制代码不同；使用 board 宏 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（RP2040/RP2350 跨代） | Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| PWM 通道 | 两代均 8 个 PWM 切片（16 通道） | GPIO→slice 映射兼容；RP2350 主频 150MHz，频率/占空比计算按实际 clk_sys | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| SDK 兼容 | pico-sdk v2.x 同时支持 RP2040/RP2350 | 使用 'pico_set_platform'/board 选择目标；检查第三方库是否支持 RP2350 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| Flash/XIP | RP2040 2MB / RP2350 4MB QSPI Flash（Pico/Pico 2） | QSPI XIP 映射地址兼容；Flash 擦写需关中断/放 RAM；自定板容量配置 board header | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |
| GP23 / GP24 / GP25 | 板载 LED/未引出（按板卡） | Pico 非 W LED 在 GP25；Pico W/Pico 2 W 经无线芯片，代码需按板卡宏区分 | 按 RP2040/RP2350 跨代数据手册确认默认功能/上下拉后使用 |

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
    // 备注：GP25 / 板载 LED
}

```

## 使用与核验建议

本表用于 RP2040/RP2350 跨代的「GP25 / 板载 LED」核对：先确认供电/共地与 Pico W vs Pico 2 W 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：两代 Pico 引脚编号兼容，但 Pico W/Pico 2 W 的 LED/无线控制代码不同；使用 board 宏。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「GP25 / 板载 LED」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GP25 / 板载 LED」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-rp2040-rp2350-cross-pinout-007](./r01-rp2040-rp2350-cross-pinout-007.md)

---

**上一篇**：[RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（RP2](./r01-rp2040-rp2350-cross-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代移植/验证速查表：从 RP2040 迁到 ESP32-S3：G](./r01-rp2040-rp2350-cross-porting-001.md)

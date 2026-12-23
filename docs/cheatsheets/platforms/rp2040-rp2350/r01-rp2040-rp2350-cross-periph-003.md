---
title: "RP2040/RP2350 跨代外设/寄存器速查表：GPIO 功能复用（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：GPIO 功能复用；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Pico W vs Pico 2 W / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RP2040/RP2350 跨代外设/寄存器速查表：GPIO 功能复用（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 功能复用**：关键寄存器/接口 GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等）；配置与用法：每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入；易错/边界：RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效。
2. **DMA** 寄存器组：DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / CTRL / INTR / INTE；使用要点：12 通道，DREQ 触发与链式配置；支持 ring/循环；可从 PIO/ADC/SPI 搬运；限制条件：通道竞争/仲裁；DMA 与 CPU 同时访问 XIP 性能下降；注意内存对齐；初始化前先确认外设时钟/引脚复用与复位值。
3. **SPI** — 配置入口 SPI0_SSPCR0 / SSPCR1 / SSPSR / SSPDR / SSPCPSR / SSPDMACR；PL022 兼容；主机/从机；8/16-bit；CPOL/CPHA；DMA；边界条件：片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；配置与用法：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；易错/边界：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确。
5. **看门狗 / 低功耗** 寄存器组：WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK）；使用要点：看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒；限制条件：看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程；初始化前先确认外设时钟/引脚复用与复位值。
6. **HSTX（RP2350）** — 配置入口 HSTX_* 寄存器 / DVI 输出（按 SDK）；RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚；边界条件：仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **DMA**：关键寄存器/接口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；配置与用法：12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；易错/边界：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁。
8. **GPIO 控制** 寄存器组：GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ；使用要点：每脚独立功能选择 F0–F8；SIO 直接访问（快速）；中断 edge/level 配置；限制条件：复位默认高阻输入；PIO 使用需将 GPIO CTRL 设为 PIO0/PIO1（F5/F6）或 PIO2（RP2350）；初始化前先确认外设时钟/引脚复用与复位值。
9. **PIO 状态机** — 配置入口 PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译；边界条件：指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）/ SSI 寄存器；配置与用法：QSPI Flash 通过 XIP 执行代码；缓存（XIP cache）；Bootrom 从 Flash 加载；UF2 写入 Flash；易错/边界：擦写 Flash 时需关闭 XIP/在 RAM 执行；UF2 family ID 不对会拒绝；Flash 容量/分区链接脚本。
11. **UART** 寄存器组：UART0_UARTDR / UARTFR / UARTIBRD / UARTFBRD / UARTLCR_H / UARTCR / UARTIMSC / UARTMIS；使用要点：PL011 兼容 UART；分数波特率；FIFO；可选硬件流控；限制条件：GPIO 功能选择与 UART 实例；引脚默认不固定，由 GPIO CTRL 选择；3.3V TTL；初始化前先确认外设时钟/引脚复用与复位值。
12. **时钟/复位** — 配置入口 CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / CLK_USB_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB；12MHz XOSC → PLL → clk_sys 133MHz（RP2040）/150MHz（RP2350）；复位释放需按序；边界条件：时钟配置顺序错误会导致挂起；XOSC 起振等待；改主频需重算 UART/PIO 分频；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO 功能复用 | GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等） | 每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入 | RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效 |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / CTRL / INTR / INTE | 12 通道，DREQ 触发与链式配置；支持 ring/循环；可从 PIO/ADC/SPI 搬运 | 通道竞争/仲裁；DMA 与 CPU 同时访问 XIP 性能下降；注意内存对齐 |
| SPI | SPI0_SSPCR0 / SSPCR1 / SSPSR / SSPDR / SSPCPSR / SSPDMACR | PL022 兼容；主机/从机；8/16-bit；CPOL/CPHA；DMA | 片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1 |
| XIP / QSPI Flash | XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000） | 代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash | 擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确 |
| 看门狗 / 低功耗 | WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK） | 看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒 | 看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程 |
| HSTX（RP2350） | HSTX_* 寄存器 / DVI 输出（按 SDK） | RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚 | 仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档 |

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
    // 备注：GPIO 功能复用
}

```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RP2040/RP2350 跨代的「GPIO 功能复用」往往牵涉时钟、复用与电平三处约束，Pico W vs Pico 2 W 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效。
- 边界条件：通道竞争/仲裁；DMA 与 CPU 同时访问 XIP 性能下降；注意内存对齐。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 功能复用」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 功能复用」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照
- Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350
- RP2040/RP2350 跨代 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-rp2040-rp2350-cross-periph-005](./r01-rp2040-rp2350-cross-periph-005.md)

---

**上一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：DMA（RP2040 vs RP2350A](./r01-rp2040-rp2350-cross-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：时钟与复位（Raspberry Pi Pi](./r01-rp2040-rp2350-cross-periph-004.md)

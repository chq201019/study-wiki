---
title: "RP2040/RP2350 跨代外设/寄存器速查表：SPI（Pico W vs Pico 2 W）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：SPI；适用 Pico W vs Pico 2 W 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代外设/寄存器速查表：SPI（Pico W vs Pico 2 W）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Pico W vs Pico 2 W）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pico W vs Pico 2 W（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI**：关键寄存器/接口 SPI0_SSPCR0 / SSPCR1 / SSPSR / SSPDR / SSPCPSR / SSPDMACR；配置与用法：PL022 兼容；主机/从机；8/16-bit；CPOL/CPHA；DMA；易错/边界：片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1。
2. **XIP / QSPI Flash** 寄存器组：XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；使用要点：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；限制条件：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确；初始化前先确认外设时钟/引脚复用与复位值。
3. **SysTick / TIMER / RTC** — 配置入口 TIMER_TIMELR / TIMERAWH / TIMERAWM / TIMER_ALARM0；RTC_SCRATCH0；SysTick (M0+/M33)；系统定时器/低功耗 RTC 唤醒/毫秒计时；MicroPython 封装 machine.Timer；边界条件：RTC 仅 1Hz 左右且功耗低；高精度延时用 SysTick/硬件 Timer；休眠唤醒需同步时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO 控制**：关键寄存器/接口 GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ；配置与用法：每脚独立功能选择 F0–F8；SIO 直接访问（快速）；中断 edge/level 配置；易错/边界：复位默认高阻输入；PIO 使用需将 GPIO CTRL 设为 PIO0/PIO1（F5/F6）或 PIO2（RP2350）。
5. **SIO / 双核** 寄存器组：SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁；使用要点：SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython `_thread` 或 pico-sdk multicore；限制条件：双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁；初始化前先确认外设时钟/引脚复用与复位值。
6. **PIO 状态机** — 配置入口 PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译；边界条件：指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC / 温度传感器**：关键寄存器/接口 ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR；配置与用法：12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V；易错/边界：ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同。
8. **ADC** 寄存器组：ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR / ADC_FCS；使用要点：12-bit SAR；GP26–28 外部通道 + 内部温度/VSYS（ADC3/4）；FIFO/DMA；限制条件：输入 0–3.3V（经 VREF）；参考电压/输入阻抗；RP2350 ADC 通道与配置细节查 datasheet；初始化前先确认外设时钟/引脚复用与复位值。
9. **HSTX（RP2350）** — 配置入口 HSTX_* 寄存器 / DVI 输出（按 SDK）；RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚；边界条件：仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Bootrom / 启动**：关键寄存器/接口 BOOTROM 函数表 / BOOTSEL / QSPI SSI / OTP（RP2350）；配置与用法：Bootrom 支持 UF2 拖拽下载、串口/USB 启动；RP2350 有安全启动/OTP/签名验证；易错/边界：BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆。
11. **时钟/复位** 寄存器组：CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / CLK_USB_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB；使用要点：12MHz XOSC → PLL → clk_sys 133MHz（RP2040）/150MHz（RP2350）；复位释放需按序；限制条件：时钟配置顺序错误会导致挂起；XOSC 起振等待；改主频需重算 UART/PIO 分频；初始化前先确认外设时钟/引脚复用与复位值。
12. **DMA** — 配置入口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；边界条件：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI | SPI0_SSPCR0 / SSPCR1 / SSPSR / SSPDR / SSPCPSR / SSPDMACR | PL022 兼容；主机/从机；8/16-bit；CPOL/CPHA；DMA | 片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1 |
| XIP / QSPI Flash | XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000） | 代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash | 擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确 |
| SysTick / TIMER / RTC | TIMER_TIMELR / TIMERAWH / TIMERAWM / TIMER_ALARM0；RTC_SCRATCH0；SysTick (M0+/M33) | 系统定时器/低功耗 RTC 唤醒/毫秒计时；MicroPython 封装 machine.Timer | RTC 仅 1Hz 左右且功耗低；高精度延时用 SysTick/硬件 Timer；休眠唤醒需同步时钟 |
| GPIO 控制 | GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ | 每脚独立功能选择 F0–F8；SIO 直接访问（快速）；中断 edge/level 配置 | 复位默认高阻输入；PIO 使用需将 GPIO CTRL 设为 PIO0/PIO1（F5/F6）或 PIO2（RP2350） |
| SIO / 双核 | SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁 | SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython '_thread' 或 pico-sdk multicore | 双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁 |
| PIO 状态机 | PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL | 每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译 | 指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代 |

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
    // 备注：SPI
}

```

## 使用与核验建议

在 Pico W vs Pico 2 W 上落实「SPI」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1。
- 边界条件：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2350 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「SPI」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rp2040-rp2350-cross-periph-004](./r01-rp2040-rp2350-cross-periph-004.md)

---

**上一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：Bootrom / 启动（RP2040 v](./r01-rp2040-rp2350-cross-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：SIO / 双核（Raspberry Pi](./r01-rp2040-rp2350-cross-periph-007.md)

---
title: "RP2040/RP2350 跨代外设/寄存器速查表：时钟与复位（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：时钟与复位；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / Raspberry Pi Pico vs Pico 2 / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RP2040/RP2350 跨代外设/寄存器速查表：时钟与复位（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **时钟与复位**：关键寄存器/接口 CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB / WATCHDOG；配置与用法：外部晶振 12MHz 经 PLL 生成 133MHz（RP2040）/150MHz（RP2350）；clock tree 计算查 datasheet；易错/边界：改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化。
2. **HSTX（RP2350）** 寄存器组：HSTX_* 寄存器 / DVI 输出（按 SDK）；使用要点：RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚；限制条件：仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档；初始化前先确认外设时钟/引脚复用与复位值。
3. **SIO / 双核** — 配置入口 SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁；SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython `_thread` 或 pico-sdk multicore；边界条件：双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PIO 状态机**：关键寄存器/接口 PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；配置与用法：每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译；易错/边界：指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代。
5. **DMA** 寄存器组：DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；使用要点：12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；限制条件：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 控制** — 配置入口 GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ；每脚独立功能选择 F0–F8；SIO 直接访问（快速）；中断 edge/level 配置；边界条件：复位默认高阻输入；PIO 使用需将 GPIO CTRL 设为 PIO0/PIO1（F5/F6）或 PIO2（RP2350）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SIO / 双核**：关键寄存器/接口 SIO_GPIO_OUT / OE / IN / SIO_CPUID / SIO_FIFO_ST / FIFO_WR / FIFO_RD / 自旋锁；配置与用法：单周期 GPIO 访问；双核 FIFO 消息与硬件自旋锁；核间启动；易错/边界：共享内存/外设需同步；FIFO 阻塞导致死锁；多核调试复杂。
8. **UART** 寄存器组：UART0_UARTDR / UARTFR / UARTIBRD / UARTFBRD / UARTLCR_H / UARTCR / UARTIMSC / UARTMIS；使用要点：PL011 兼容 UART；分数波特率；FIFO；可选硬件流控；限制条件：GPIO 功能选择与 UART 实例；引脚默认不固定，由 GPIO CTRL 选择；3.3V TTL；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB 设备/主机** — 配置入口 USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO）；边界条件：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）/ SSI 寄存器；配置与用法：QSPI Flash 通过 XIP 执行代码；缓存（XIP cache）；Bootrom 从 Flash 加载；UF2 写入 Flash；易错/边界：擦写 Flash 时需关闭 XIP/在 RAM 执行；UF2 family ID 不对会拒绝；Flash 容量/分区链接脚本。
11. **TrustZone / 安全（RP2350）** 寄存器组：ARM TrustZone-M / OTP / 安全启动 / 签名镜像；使用要点：RP2350 Arm 模式支持 TrustZone；RISC-V 模式可用其他安全特性；OTP 存密钥/配置；限制条件：仅 RP2350；安全启动配置错误可能变砖/无法调试；量产前验证恢复路径；初始化前先确认外设时钟/引脚复用与复位值。
12. **SysTick / TIMER / RTC** — 配置入口 TIMER_TIMELR / TIMERAWH / TIMERAWM / TIMER_ALARM0；RTC_SCRATCH0；SysTick (M0+/M33)；系统定时器/低功耗 RTC 唤醒/毫秒计时；MicroPython 封装 machine.Timer；边界条件：RTC 仅 1Hz 左右且功耗低；高精度延时用 SysTick/硬件 Timer；休眠唤醒需同步时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 时钟与复位 | CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB / WATCHDOG | 外部晶振 12MHz 经 PLL 生成 133MHz（RP2040）/150MHz（RP2350）；clock tree 计算查 datasheet | 改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化 |
| HSTX（RP2350） | HSTX_* 寄存器 / DVI 输出（按 SDK） | RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚 | 仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档 |
| SIO / 双核 | SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁 | SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython '_thread' 或 pico-sdk multicore | 双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁 |
| PIO 状态机 | PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL | 每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译 | 指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代 |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR | 12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式 | DMA 通道有限，冲突时需重排；高速传输注意总线仲裁 |
| GPIO 控制 | GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ | 每脚独立功能选择 F0–F8；SIO 直接访问（快速）；中断 edge/level 配置 | 复位默认高阻输入；PIO 使用需将 GPIO CTRL 设为 PIO0/PIO1（F5/F6）或 PIO2（RP2350） |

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
    // 备注：时钟与复位
}

```

## 使用与核验建议

本表用于 RP2040/RP2350 跨代的「时钟与复位」核对：先确认供电/共地与 Raspberry Pi Pico vs Pico 2 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化。
- 边界条件：仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「时钟与复位」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「时钟与复位」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rp2040-rp2350-cross-periph-007](./r01-rp2040-rp2350-cross-periph-007.md)

---

**上一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：GPIO 功能复用（Pico W vs P](./r01-rp2040-rp2350-cross-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：Bootrom / 启动（RP2040 v](./r01-rp2040-rp2350-cross-periph-005.md)

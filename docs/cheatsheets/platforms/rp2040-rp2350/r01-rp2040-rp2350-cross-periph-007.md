---
title: "RP2040/RP2350 跨代外设/寄存器速查表：SIO / 双核（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：SIO / 双核；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代外设/寄存器速查表：SIO / 双核（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SIO / 双核**：关键寄存器/接口 SIO_GPIO_OUT / OE / IN / SIO_CPUID / SIO_FIFO_ST / FIFO_WR / FIFO_RD / 自旋锁；配置与用法：单周期 GPIO 访问；双核 FIFO 消息与硬件自旋锁；核间启动；易错/边界：共享内存/外设需同步；FIFO 阻塞导致死锁；多核调试复杂。
2. **看门狗 / 低功耗** 寄存器组：WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK）；使用要点：看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒；限制条件：看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程；初始化前先确认外设时钟/引脚复用与复位值。
3. **SysTick / TIMER / RTC** — 配置入口 TIMER_TIMELR / TIMERAWH / TIMERAWM / TIMER_ALARM0；RTC_SCRATCH0；SysTick (M0+/M33)；系统定时器/低功耗 RTC 唤醒/毫秒计时；MicroPython 封装 machine.Timer；边界条件：RTC 仅 1Hz 左右且功耗低；高精度延时用 SysTick/硬件 Timer；休眠唤醒需同步时钟；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC / 温度传感器**：关键寄存器/接口 ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR；配置与用法：12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V；易错/边界：ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同。
5. **TrustZone / 安全（RP2350）** 寄存器组：ARM TrustZone-M / OTP / 安全启动 / 签名镜像；使用要点：RP2350 Arm 模式支持 TrustZone；RISC-V 模式可用其他安全特性；OTP 存密钥/配置；限制条件：仅 RP2350；安全启动配置错误可能变砖/无法调试；量产前验证恢复路径；初始化前先确认外设时钟/引脚复用与复位值。
6. **USB 设备/主机** — 配置入口 USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO）；边界条件：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **中断 / NVIC**：关键寄存器/接口 NVIC_ISER/ICER/IPR；GPIO_IRQ / TIMER INTR / UART INTR / DMA INTR；配置与用法：Cortex-M0+ 中断优先级简化（RP2040 2 级）；RP2350 M33 支持更多优先级与 TrustZone；易错/边界：中断与共享外设需清中断标志；MicroPython 中断回调限制多；RP2350 安全/非安全中断路由。
8. **SPI** 寄存器组：SPI0_SSPCR0 / SSPCR1 / SSPSR / SSPDR / SSPCPSR / SSPDMACR；使用要点：PL022 兼容；主机/从机；8/16-bit；CPOL/CPHA；DMA；限制条件：片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC** — 配置入口 ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR / ADC_FCS；12-bit SAR；GP26–28 外部通道 + 内部温度/VSYS（ADC3/4）；FIFO/DMA；边界条件：输入 0–3.3V（经 VREF）；参考电压/输入阻抗；RP2350 ADC 通道与配置细节查 datasheet；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **时钟/复位**：关键寄存器/接口 CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / CLK_USB_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB；配置与用法：12MHz XOSC → PLL → clk_sys 133MHz（RP2040）/150MHz（RP2350）；复位释放需按序；易错/边界：时钟配置顺序错误会导致挂起；XOSC 起振等待；改主频需重算 UART/PIO 分频。
11. **PIO 状态机** 寄存器组：PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；使用要点：每 PIO 4 状态机共享 32 条指令；可自定义任意时序；pioasm 汇编；DMA 联动；限制条件：指令空间有限；状态机共享指令内存；RP2350 新增 PIO2（按 datasheet）；初始化前先确认外设时钟/引脚复用与复位值。
12. **DMA** — 配置入口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；边界条件：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SIO / 双核 | SIO_GPIO_OUT / OE / IN / SIO_CPUID / SIO_FIFO_ST / FIFO_WR / FIFO_RD / 自旋锁 | 单周期 GPIO 访问；双核 FIFO 消息与硬件自旋锁；核间启动 | 共享内存/外设需同步；FIFO 阻塞导致死锁；多核调试复杂 |
| 看门狗 / 低功耗 | WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK） | 看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒 | 看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程 |
| SysTick / TIMER / RTC | TIMER_TIMELR / TIMERAWH / TIMERAWM / TIMER_ALARM0；RTC_SCRATCH0；SysTick (M0+/M33) | 系统定时器/低功耗 RTC 唤醒/毫秒计时；MicroPython 封装 machine.Timer | RTC 仅 1Hz 左右且功耗低；高精度延时用 SysTick/硬件 Timer；休眠唤醒需同步时钟 |
| ADC / 温度传感器 | ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR | 12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V | ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同 |
| TrustZone / 安全（RP2350） | ARM TrustZone-M / OTP / 安全启动 / 签名镜像 | RP2350 Arm 模式支持 TrustZone；RISC-V 模式可用其他安全特性；OTP 存密钥/配置 | 仅 RP2350；安全启动配置错误可能变砖/无法调试；量产前验证恢复路径 |
| USB 设备/主机 | USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx | RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO） | 使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意 |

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
    // 备注：SIO / 双核
}

```

## 使用与核验建议

本页聚焦 RP2040/RP2350 跨代的「SIO / 双核」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Pico vs Pico 2 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：共享内存/外设需同步；FIFO 阻塞导致死锁；多核调试复杂。
- 边界条件：看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 RP2350 时：先核对目标平台 Pin Definitions/设备树中与「SIO / 双核」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SIO / 双核」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rp2040-rp2350-cross-periph-006](./r01-rp2040-rp2350-cross-periph-006.md)

---

**上一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：SPI（Pico W vs Pico 2](./r01-rp2040-rp2350-cross-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代引脚映射速查表：BOOTSEL / RUN / SWD（Ras](./r01-rp2040-rp2350-cross-pinout-001.md)

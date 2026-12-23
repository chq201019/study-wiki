---
title: "RP2040/RP2350 跨代外设/寄存器速查表：中断 / NVIC（Raspberry Pi Pico vs Pico 2）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：中断 / NVIC；适用 Raspberry Pi Pico vs Pico 2 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代外设/寄存器速查表：中断 / NVIC（Raspberry Pi Pico vs Pico 2）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：Raspberry Pi Pico vs Pico 2）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico vs Pico 2（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断 / NVIC**：关键寄存器/接口 NVIC_ISER/ICER/IPR；GPIO_IRQ / TIMER INTR / UART INTR / DMA INTR；配置与用法：Cortex-M0+ 中断优先级简化（RP2040 2 级）；RP2350 M33 支持更多优先级与 TrustZone；易错/边界：中断与共享外设需清中断标志；MicroPython 中断回调限制多；RP2350 安全/非安全中断路由。
2. **时钟与复位** 寄存器组：CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB / WATCHDOG；使用要点：外部晶振 12MHz 经 PLL 生成 133MHz（RP2040）/150MHz（RP2350）；clock tree 计算查 datasheet；限制条件：改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC / 温度传感器** — 配置入口 ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR；12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V；边界条件：ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA**：关键寄存器/接口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / CTRL / INTR / INTE；配置与用法：12 通道，DREQ 触发与链式配置；支持 ring/循环；可从 PIO/ADC/SPI 搬运；易错/边界：通道竞争/仲裁；DMA 与 CPU 同时访问 XIP 性能下降；注意内存对齐。
5. **GPIO 功能复用** 寄存器组：GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等）；使用要点：每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入；限制条件：RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C** — 配置入口 I2C0_IC_CON / IC_TAR / IC_DATA_CMD / IC_FS_SCL_HCNT/LCNT / IC_STATUS / IC_ENABLE；DesignWare I2C 兼容；主机/从机；支持 100k/400k/1M（按 RP 型号）；时钟拉伸；边界条件：需外部上拉；总线挂死需恢复；SCL 低/高计数按输入时钟计算；同一 I2C 可映射多组引脚；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **看门狗 / 低功耗**：关键寄存器/接口 WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK）；配置与用法：看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒；易错/边界：看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程。
8. **USB 设备/主机** 寄存器组：USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；使用要点：RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO）；限制条件：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意；初始化前先确认外设时钟/引脚复用与复位值。
9. **SPI** — 配置入口 SPI0_SSPCR0 / SSPCR1 / SSPSR / SSPDR / SSPCPSR / SSPDMACR；PL022 兼容；主机/从机；8/16-bit；CPOL/CPHA；DMA；边界条件：片选需软件或 GPIO 控制；引脚功能选择；长线降低速率；RP2040 有 SPI0/SPI1；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **UART**：关键寄存器/接口 UART0_UARTDR / UARTFR / UARTIBRD / UARTFBRD / UARTLCR_H / UARTCR / UARTIMSC / UARTMIS；配置与用法：PL011 兼容 UART；分数波特率；FIFO；可选硬件流控；易错/边界：GPIO 功能选择与 UART 实例；引脚默认不固定，由 GPIO CTRL 选择；3.3V TTL。
11. **SIO / 双核** 寄存器组：SIO_GPIO_OUT / OE / IN / SIO_CPUID / SIO_FIFO_ST / FIFO_WR / FIFO_RD / 自旋锁；使用要点：单周期 GPIO 访问；双核 FIFO 消息与硬件自旋锁；核间启动；限制条件：共享内存/外设需同步；FIFO 阻塞导致死锁；多核调试复杂；初始化前先确认外设时钟/引脚复用与复位值。
12. **Bootrom / 启动** — 配置入口 BOOTROM 函数表 / BOOTSEL / QSPI SSI / OTP（RP2350）；Bootrom 支持 UF2 拖拽下载、串口/USB 启动；RP2350 有安全启动/OTP/签名验证；边界条件：BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 中断 / NVIC | NVIC_ISER/ICER/IPR；GPIO_IRQ / TIMER INTR / UART INTR / DMA INTR | Cortex-M0+ 中断优先级简化（RP2040 2 级）；RP2350 M33 支持更多优先级与 TrustZone | 中断与共享外设需清中断标志；MicroPython 中断回调限制多；RP2350 安全/非安全中断路由 |
| 时钟与复位 | CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB / WATCHDOG | 外部晶振 12MHz 经 PLL 生成 133MHz（RP2040）/150MHz（RP2350）；clock tree 计算查 datasheet | 改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化 |
| ADC / 温度传感器 | ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR | 12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V | ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同 |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / CTRL / INTR / INTE | 12 通道，DREQ 触发与链式配置；支持 ring/循环；可从 PIO/ADC/SPI 搬运 | 通道竞争/仲裁；DMA 与 CPU 同时访问 XIP 性能下降；注意内存对齐 |
| GPIO 功能复用 | GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等） | 每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入 | RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效 |
| I2C | I2C0_IC_CON / IC_TAR / IC_DATA_CMD / IC_FS_SCL_HCNT/LCNT / IC_STATUS / IC_ENABLE | DesignWare I2C 兼容；主机/从机；支持 100k/400k/1M（按 RP 型号）；时钟拉伸 | 需外部上拉；总线挂死需恢复；SCL 低/高计数按输入时钟计算；同一 I2C 可映射多组引脚 |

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
    // 备注：中断 / NVIC
}

```

## 使用与核验建议

排查 RP2040/RP2350 跨代的「中断 / NVIC」问题时，先对照本表确认 Raspberry Pi Pico vs Pico 2 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：中断与共享外设需清中断标志；MicroPython 中断回调限制多；RP2350 安全/非安全中断路由。
- 边界条件：改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「中断 / NVIC」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「中断 / NVIC」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[RP2040/RP2350 跨代错误码速查表：DMA 卡死/数据错误（RP2040 vs RP](./r01-rp2040-rp2350-cross-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：DMA（RP2040 vs RP2350A](./r01-rp2040-rp2350-cross-periph-002.md)

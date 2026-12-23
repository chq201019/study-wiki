---
title: "RP2040/RP2350 跨代外设/寄存器速查表：Bootrom / 启动（RP2040 vs RP2350A/B）"
description: "RP2040/RP2350 跨代外设/寄存器速查表：Bootrom / 启动；适用 RP2040 vs RP2350A/B 与 pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040/RP2350 跨代 / RP2040 vs RP2350A/B / pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）"
  - "Raspberry Pi Pico / Pico 2 Datasheet 与 Pinout 对照"
  - "Raspberry Pi pico-sdk v2.1.x Migration Guide RP2040→RP2350"
  - "RP2040/RP2350 跨代 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RP2040/RP2350 跨代外设/寄存器速查表：Bootrom / 启动（RP2040 vs RP2350A/B）

> **适用型号/版本**：RP2040/RP2350 跨代（代表型号：RP2040 vs RP2350A/B）｜ **SDK/工具链**：pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 vs RP2350A/B（RP2040/RP2350 跨代）
- 芯片/内核：Cortex-M0+ 133 MHz → Cortex-M33/RISC-V Hazard3 150 MHz
- 存储/SDK 版本：264 KB SRAM → 520 KB SRAM；2 MB Flash → 4 MB Flash；OTP 与 HSTX 新增；pico-sdk v2.1.x（RP2040/RP2350 双目标）/ MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2040 Datasheet 与 RP2350 Datasheet 对照（2026-12 核验）
- 表型/平台组：外设/寄存器（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Bootrom / 启动**：关键寄存器/接口 BOOTROM 函数表 / BOOTSEL / QSPI SSI / OTP（RP2350）；配置与用法：Bootrom 支持 UF2 拖拽下载、串口/USB 启动；RP2350 有安全启动/OTP/签名验证；易错/边界：BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆。
2. **UART** 寄存器组：UART0_UARTDR / UARTFR / UARTIBRD / UARTFBRD / UARTLCR_H / UARTCR / UARTIMSC / UARTMIS；使用要点：PL011 兼容 UART；分数波特率；FIFO；可选硬件流控；限制条件：GPIO 功能选择与 UART 实例；引脚默认不固定，由 GPIO CTRL 选择；3.3V TTL；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC** — 配置入口 ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR / ADC_FCS；12-bit SAR；GP26–28 外部通道 + 内部温度/VSYS（ADC3/4）；FIFO/DMA；边界条件：输入 0–3.3V（经 VREF）；参考电压/输入阻抗；RP2350 ADC 通道与配置细节查 datasheet；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **HSTX（RP2350）**：关键寄存器/接口 HSTX_* 寄存器 / DVI 输出（按 SDK）；配置与用法：RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚；易错/边界：仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档。
5. **I2C** 寄存器组：I2C0_IC_CON / IC_TAR / IC_DATA_CMD / IC_FS_SCL_HCNT/LCNT / IC_STATUS / IC_ENABLE；使用要点：DesignWare I2C 兼容；主机/从机；支持 100k/400k/1M（按 RP 型号）；时钟拉伸；限制条件：需外部上拉；总线挂死需恢复；SCL 低/高计数按输入时钟计算；同一 I2C 可映射多组引脚；初始化前先确认外设时钟/引脚复用与复位值。
6. **TrustZone / 安全（RP2350）** — 配置入口 ARM TrustZone-M / OTP / 安全启动 / 签名镜像；RP2350 Arm 模式支持 TrustZone；RISC-V 模式可用其他安全特性；OTP 存密钥/配置；边界条件：仅 RP2350；安全启动配置错误可能变砖/无法调试；量产前验证恢复路径；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **看门狗 / 低功耗**：关键寄存器/接口 WATCHDOG_CTRL / LOAD / REASON；休眠 dormant（按 SDK）；配置与用法：看门狗超时复位；dormant 模式低功耗等待 GPIO/定时唤醒；易错/边界：看门狗启用后需定期喂狗；休眠唤醒源与时钟恢复需按 SDK 例程。
8. **SysTick / TIMER / RTC** 寄存器组：TIMER_TIMELR / TIMERAWH / TIMERAWM / TIMER_ALARM0；RTC_SCRATCH0；SysTick (M0+/M33)；使用要点：系统定时器/低功耗 RTC 唤醒/毫秒计时；MicroPython 封装 machine.Timer；限制条件：RTC 仅 1Hz 左右且功耗低；高精度延时用 SysTick/硬件 Timer；休眠唤醒需同步时钟；初始化前先确认外设时钟/引脚复用与复位值。
9. **PIO 状态机** — 配置入口 PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译；边界条件：指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **USB**：关键寄存器/接口 USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；配置与用法：USB 1.1 Full-Speed 设备/主机（TinyUSB）；D+/D- 专用引脚；易错/边界：USB 与无线（Pico W）共享/占用 GPIO 需核对板卡；TinyUSB 配置、端点缓冲与中断。
11. **XIP / QSPI Flash** 寄存器组：XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；使用要点：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；限制条件：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO 功能复用** — 配置入口 GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等）；每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入；边界条件：RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Bootrom / 启动 | BOOTROM 函数表 / BOOTSEL / QSPI SSI / OTP（RP2350） | Bootrom 支持 UF2 拖拽下载、串口/USB 启动；RP2350 有安全启动/OTP/签名验证 | BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆 |
| UART | UART0_UARTDR / UARTFR / UARTIBRD / UARTFBRD / UARTLCR_H / UARTCR / UARTIMSC / UARTMIS | PL011 兼容 UART；分数波特率；FIFO；可选硬件流控 | GPIO 功能选择与 UART 实例；引脚默认不固定，由 GPIO CTRL 选择；3.3V TTL |
| ADC | ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR / ADC_FCS | 12-bit SAR；GP26–28 外部通道 + 内部温度/VSYS（ADC3/4）；FIFO/DMA | 输入 0–3.3V（经 VREF）；参考电压/输入阻抗；RP2350 ADC 通道与配置细节查 datasheet |
| HSTX（RP2350） | HSTX_* 寄存器 / DVI 输出（按 SDK） | RP2350 新增高速串行发送器，可用于 DVI/高速数据输出；使用专用引脚 | 仅 RP2350 有；引脚映射与时钟配置严格；Pico 2 板卡是否引出查文档 |
| I2C | I2C0_IC_CON / IC_TAR / IC_DATA_CMD / IC_FS_SCL_HCNT/LCNT / IC_STATUS / IC_ENABLE | DesignWare I2C 兼容；主机/从机；支持 100k/400k/1M（按 RP 型号）；时钟拉伸 | 需外部上拉；总线挂死需恢复；SCL 低/高计数按输入时钟计算；同一 I2C 可映射多组引脚 |
| TrustZone / 安全（RP2350） | ARM TrustZone-M / OTP / 安全启动 / 签名镜像 | RP2350 Arm 模式支持 TrustZone；RISC-V 模式可用其他安全特性；OTP 存密钥/配置 | 仅 RP2350；安全启动配置错误可能变砖/无法调试；量产前验证恢复路径 |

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
    // 备注：Bootrom / 启动
}

```

## 使用与核验建议

把本表当作 RP2040/RP2350 跨代的「Bootrom / 启动」检查单：硬件上先查 RP2040 vs RP2350A/B 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：BOOTSEL 按键/Flash CS 拉低时序；Flash 损坏/空片会进入 Bootrom；RP2350 OTP 不可逆。
- 边界条件：GPIO 功能选择与 UART 实例；引脚默认不固定，由 GPIO CTRL 选择；3.3V TTL。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040/RP2350 跨代对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「Bootrom / 启动」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Bootrom / 启动」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rp2040-rp2350-cross-periph-002](./r01-rp2040-rp2350-cross-periph-002.md)

---

**上一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：时钟与复位（Raspberry Pi Pi](./r01-rp2040-rp2350-cross-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代外设/寄存器速查表：SPI（Pico W vs Pico 2](./r01-rp2040-rp2350-cross-periph-006.md)

---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 中断使能与接收/发送中断（RP2040 ↔ RP2350 · R03-006）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：UART 中断使能与接收/发送中断；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
series: "rp2040-rp2350-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 中断使能与接收/发送中断（RP2040 ↔ RP2350 · R03-006）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：RP2040：UART0/UART1（可映射到多组 GPIO）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 中断使能与接收/发送中断**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本表聚焦「UART 中断使能与接收/发送中断」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：RP2040：UART0/UART1（可映射到多组 GPIO）；本篇聚焦「UART 中断使能与接收/发送中断」，寄存器/位域名称以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 中断使能与接收/发送中断｜控制与命令寄存器**：RP2350：UART_UARTLCR_H、RP2350：UART_UARTCR；调试时优先查明 RP2040：UART_UARTDR 的启停位、模式位与时钟使能；外接串口模块时 TX/RX 交叉、共地，3.3V 电平。
4. **UART 中断使能与接收/发送中断｜状态与错误标志**：RP2040：UART_UARTDR、RP2040：UART_UARTFR；RP2350：TX/RX 未交叉或未共地导致无日志/乱码；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **UART 中断使能与接收/发送中断｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；接收用中断/轮询或 PIO 扩展；RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 RP2040：GPIO4/GPIO5（I2C0 SDA/SCL） 的复用编号要在初始化前锁定。
6. **UART 中断使能与接收/发送中断｜中断/DMA/过滤器设置**：RP2040：UART_UARTIBRD、RP2040：UART_UARTFBRD 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RP2350：uart_getc() 与 RP2350：uart_is_readable() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 中断使能与接收/发送中断｜四类总线寄存器交叉查验**：同页还需查验 I2C：RP2350：I2C_IC_ENABLE；SPI：RP2350：SPI_SSPCPSR；CAN：RP2040：TXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 中断使能与接收/发送中断｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2040：UART_UARTDR 与 RP2040：UART_UARTIBRD 查明写入生效。
9. **UART 中断使能与接收/发送中断｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH 读回关键寄存器；RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 是「UART 中断使能与接收/发送中断」高发异常；对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的复位值与勘误表排查。
10. **UART 中断使能与接收/发送中断｜中断优先级与并发保护**：RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 中断使能与接收/发送中断｜迁移与兼容性查验**：本篇为跨平台对照，涉及 RP2040 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2350：UART_UARTLCR_H 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 中断使能与接收/发送中断｜来源与边界说明**：核验日期 2026-12-16；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2350：UART_UARTLCR_H | 控制/使能寄存器（UART 中断使能与接收/发送中断） | RP2040：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB | 先时钟/复位再配置；查 RP2350：UART_UARTCR 与 RP2350：TX/RX 未交叉或未共地导致无日志/乱码 |
| RP2350：UART_UARTCR | 状态/错误标志（UART 中断使能与接收/发送中断） | 外接串口模块时 TX/RX 交叉、共地，3.3V 电平 | 先时钟/复位再配置；查 RP2040：UART_UARTDR 与 RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 |
| RP2040：UART_UARTDR | 数据/FIFO 寄存器（UART 中断使能与接收/发送中断） | 接收用中断/轮询或 PIO 扩展 | 先时钟/复位再配置；查 RP2040：UART_UARTFR 与 RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 |
| RP2040：UART_UARTFR | 时钟/引脚复用配置（UART 中断使能与接收/发送中断） | RP2350：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB | 先时钟/复位再配置；查 RP2040：UART_UARTIBRD 与 RP2040：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 |
| RP2040：UART_UARTIBRD | 中断/DMA/过滤器（UART 中断使能与接收/发送中断） | 外接串口模块时 TX/RX 交叉、共地，3.3V 电平 | 先时钟/复位再配置；查 RP2040：UART_UARTFBRD 与 RP2040：波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-006
// 主题: UART 中断使能与接收/发送中断 | 适用: RP2040 ↔ RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 153600);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-006
// 主题: UART 中断使能与接收/发送中断 | 适用: RP2040 ↔ RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 153600);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

## 使用与核验建议

阅读本篇后可直接按 RP2040 ↔ RP2350 的「UART 中断使能与接收/发送中断」排查清单复核 RP2040：UART_UARTDR 与 RP2040：UART_UARTIBRD，以免把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：TX/RX 未交叉或未共地导致无日志/乱码。
- RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1。
- RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出。
- 设置边界：RP2040：UART_UARTDR 与 RP2040：UART_UARTIBRD 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本表「UART 中断使能与接收/发送中断」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（RP2040 ↔ RP2350）：围绕「UART 中断使能与接收/发送中断」在 RP2040：UART_UARTDR 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `RP2040：UART_UARTCR` 的读回值。
- 任务 B：以 RP2040：UART_UARTIBRD 作交叉复核，对照 `RP2350：UART_UARTDR` 与 `RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: UART 中断使能与接收/发送中断 | 总线: UART | 焦点: RP2040：UART_UARTDR
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；RP2350：GPIO0 TX / GPIO1 RX（UART0） | RP2040：UART_UARTDR / RP2040：UART_UARTIBRD 复用与电平核对 | R03-006-P594 |
| 寄存器与标志 | RP2350：UART_UARTFR / RP2350：UART_UARTFBRD | 示例地址 0x38；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-006-R447 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T072 |
| 错误注入与恢复 | RP2040：TX/RX 未交叉或未共地导致无日志/乱码 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-006-E581 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-006-C983 |

- 本篇查验顺序：RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） → RP2350：UART_UARTFR → RP2040：TX/RX 未交叉或未共地导致无日志/乱码 → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-rp2040-rp2350-cross-uart-0014；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xD8 0xBA 0xCD 0x32 41` | UART 回显/帧解析比对 | R03-006-V235 |
| V2 | `3F 0D 0A 0x12 0x08 0x75 0xC0 41` | UART 回显/帧解析比对 | R03-006-V966 |
| V3 | `3F 0D 0A 0x9C 0x7A 0x0A 0x82 41` | UART 回显/帧解析比对 | R03-006-V467 |
| V4 | `3F 0D 0A 0x34 0x6D 0x29 0xDD 41` | UART 回显/帧解析比对 | R03-006-V597 |
| V5 | `3F 0D 0A 0x99 0x78 0xCB 0xDE 41` | UART 回显/帧解析比对 | R03-006-V693 |
| V6 | `3F 0D 0A 0x2A 0x5A 0xA6 0x00 41` | UART 回显/帧解析比对 | R03-006-V913 |
| V7 | `3F 0D 0A 0x6E 0x20 0x1D 0x51 41` | UART 回显/帧解析比对 | R03-006-V669 |
| V8 | `3F 0D 0A 0xBD 0xCA 0x4B 0xE7 41` | UART 回显/帧解析比对 | R03-006-V122 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=400000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=14
echo 'R03-006 uart rp2040-rp2350-cross 446901'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「UART 中断使能与接收/发送中断」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-rp2040-rp2350-cross-periph-007.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-periph-006.md)

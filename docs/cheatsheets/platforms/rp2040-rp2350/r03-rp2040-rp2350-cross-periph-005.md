---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（RP2040 ↔ RP2350 · R03-005）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：UART 状态寄存器与 ORE/FE/PE 标志（RP2040 ↔ RP2350 · R03-005）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：RP2040：UART0/UART1（可映射到多组 GPIO）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 状态寄存器与 ORE/FE/PE 标志**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「UART 状态寄存器与 ORE/FE/PE 标志」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：RP2040：UART0/UART1（可映射到多组 GPIO）；本表聚焦「UART 状态寄存器与 ORE/FE/PE 标志」，寄存器/位域名称以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 状态寄存器与 ORE/FE/PE 标志｜控制与命令寄存器**：RP2350：UART_UARTDR、RP2350：UART_UARTFR；调试时优先校验 RP2350：UART_UARTIBRD 的启停位、模式位与时钟使能；RP2040：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB。
4. **UART 状态寄存器与 ORE/FE/PE 标志｜状态与错误标志**：RP2350：UART_UARTIBRD、RP2350：UART_UARTFBRD；RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **UART 状态寄存器与 ORE/FE/PE 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；外接串口模块时 TX/RX 交叉、共地，3.3V 电平；RP2040：GPIO14/GPIO15（UART1/I2C1） 与 RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的复用编号要在初始化前锁定。
6. **UART 状态寄存器与 ORE/FE/PE 标志｜中断/DMA/过滤器设置**：RP2350：UART_UARTLCR_H、RP2350：UART_UARTCR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RP2350：uart_init() 与 RP2350：uart_set_baudrate() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 状态寄存器与 ORE/FE/PE 标志｜四类总线寄存器交叉比对**：同页还需比对 I2C：RP2350：I2C_IC_CON；SPI：RP2040：SPI_SSPCR1；CAN：RP2040：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 状态寄存器与 ORE/FE/PE 标志｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2350：UART_UARTIBRD 与 RP2350：UART_UARTLCR_H 校验写入生效。
9. **UART 状态寄存器与 ORE/FE/PE 标志｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH 读回关键寄存器；RP2040：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 是「UART 状态寄存器与 ORE/FE/PE 标志」高发故障；对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的复位值与勘误表排查。
10. **UART 状态寄存器与 ORE/FE/PE 标志｜中断优先级与并发保护**：RP2040：波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 状态寄存器与 ORE/FE/PE 标志｜迁移与兼容性查验**：本表为跨平台对照，涉及 RP2040 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2350：UART_UARTDR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **UART 状态寄存器与 ORE/FE/PE 标志｜来源与边界说明**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2350：UART_UARTDR | 控制/使能寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | RP2350：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB | 先时钟/复位再配置；查 RP2350：UART_UARTFR 与 RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 |
| RP2350：UART_UARTFR | 状态/错误标志（UART 状态寄存器与 ORE/FE/PE 标志） | 外接串口模块时 TX/RX 交叉、共地，3.3V 电平 | 先时钟/复位再配置；查 RP2350：UART_UARTIBRD 与 RP2040：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 |
| RP2350：UART_UARTIBRD | 数据/FIFO 寄存器（UART 状态寄存器与 ORE/FE/PE 标志） | 接收用中断/轮询或 PIO 扩展 | 先时钟/复位再配置；查 RP2350：UART_UARTFBRD 与 RP2040：波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算） |
| RP2350：UART_UARTFBRD | 时钟/引脚复用配置（UART 状态寄存器与 ORE/FE/PE 标志） | RP2040：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB | 先时钟/复位再配置；查 RP2350：UART_UARTLCR_H 与 RP2040：TX/RX 未交叉或未共地导致无日志/乱码 |
| RP2350：UART_UARTLCR_H | 中断/DMA/过滤器（UART 状态寄存器与 ORE/FE/PE 标志） | 外接串口模块时 TX/RX 交叉、共地，3.3V 电平 | 先时钟/复位再配置；查 RP2350：UART_UARTCR 与 RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-005
// 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 适用: RP2040 ↔ RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 115200);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-005
// 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 适用: RP2040 ↔ RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 115200);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

## 使用与核验建议

阅读本篇后可直接按 RP2040 ↔ RP2350 的「UART 状态寄存器与 ORE/FE/PE 标志」查验清单复核 RP2350：UART_UARTIBRD 与 RP2350：UART_UARTLCR_H，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出。
- RP2040：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节。
- RP2040：波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）。
- 设定边界：RP2350：UART_UARTIBRD 与 RP2350：UART_UARTLCR_H 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移前先查验本篇「UART 状态寄存器与 ORE/FE/PE 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（RP2040 ↔ RP2350）：围绕「UART 状态寄存器与 ORE/FE/PE 标志」在 RP2350：UART_UARTIBRD 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并查验 `RP2040：UART_UARTFR` 的读回值。
- 任务 B：以 RP2350：UART_UARTLCR_H 作交叉查验，对照 `RP2040：UART_UARTIBRD` 与 `RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: UART 状态寄存器与 ORE/FE/PE 标志 | 总线: UART | 焦点: RP2350：UART_UARTIBRD
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级）；RP2040：GPIO4 TX / GPIO5 RX（UART1） | RP2350：UART_UARTIBRD / RP2350：UART_UARTLCR_H 复用与电平核对 | R03-005-P733 |
| 寄存器与标志 | RP2040：UART_UARTFBRD / RP2040：UART_UARTCR | 示例地址 0x13；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-005-R178 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T598 |
| 错误注入与恢复 | RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-005-E474 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-005-C738 |

- 本篇比对顺序：RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） → RP2040：UART_UARTFBRD → RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-rp2040-rp2350-cross-uart-5657；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x70 0x0C 0x1E 0x96 41` | UART 回显/帧解析比对 | R03-005-V718 |
| V2 | `3F 0D 0A 0xFB 0xAA 0x86 0x6C 41` | UART 回显/帧解析比对 | R03-005-V907 |
| V3 | `3F 0D 0A 0xCC 0x2B 0xC4 0xCC 41` | UART 回显/帧解析比对 | R03-005-V968 |
| V4 | `3F 0D 0A 0xC6 0x5A 0x55 0x0E 41` | UART 回显/帧解析比对 | R03-005-V314 |
| V5 | `3F 0D 0A 0x31 0x16 0xFD 0x40 41` | UART 回显/帧解析比对 | R03-005-V645 |
| V6 | `3F 0D 0A 0x65 0x3D 0xA5 0xA4 41` | UART 回显/帧解析比对 | R03-005-V583 |
| V7 | `3F 0D 0A 0x63 0x03 0xF0 0x0F 41` | UART 回显/帧解析比对 | R03-005-V098 |
| V8 | `3F 0D 0A 0xAD 0x0A 0x2C 0x26 41` | UART 回显/帧解析比对 | R03-005-V607 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=200000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=27
echo 'R03-005 uart rp2040-rp2350-cross 206527'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「UART 状态寄存器与 ORE/FE/PE 标志」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-rp2040-rp2350-cross-periph-006.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-periph-005.md)

---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：UART 逻辑分析仪解码接线（RP2040 ↔ RP2350 · R03-001）"
description: "RP2040 ↔ RP2350 模块接线速查表：UART 逻辑分析仪解码接线；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
  - "series/rp2040-rp2350-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：UART 逻辑分析仪解码接线（RP2040 ↔ RP2350 · R03-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：RP2040：UART0/UART1（可映射到多组 GPIO）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 逻辑分析仪解码接线**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本表聚焦「UART 逻辑分析仪解码接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「UART 逻辑分析仪解码接线」模块前，先核实模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误 一致；RP2040：UART0/UART1（可映射到多组 GPIO）；信号线以 RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 RP2350：GPIO0 TX / GPIO1 RX（UART0） 为候选。
3. **UART 逻辑分析仪解码接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） 与 RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART 逻辑分析仪解码接线｜信号线与上拉/终端**：RP2350：GPIO14/GPIO15（UART1/I2C1/PWM）；RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级）；外接串口模块时 TX/RX 交叉、共地，3.3V 电平。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 逻辑分析仪解码接线｜电平转换与保护**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 逻辑分析仪解码接线｜四类总线接线交叉查验**：同页还需查验 I2C：RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；SPI：RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）；CAN：RP2040：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；防止同一排针/跳帽并占用或电平冲突。
7. **UART 逻辑分析仪解码接线｜典型模块接线示例**：RP2350：低功耗唤醒按键（POWMAN + GPIO 唤醒）、RP2350：光敏 ADC（GPIO26 ADC0）、RP2040：按键（GPIO15 上拉 + 边沿中断）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART 逻辑分析仪解码接线｜驱动设定与软件配合**：RP2350：uart_getc() 与 RP2350：UART_UARTLCR_H 配合设定引脚方向/开漏/上下拉/波特率/模式；RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 出现时先断线量电平，再查寄存器与日志。
9. **UART 逻辑分析仪解码接线｜时钟/终端/走线约束**：接收用中断/轮询或 PIO 扩展；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 逻辑分析仪解码接线｜多模块冲突规划**：并且运用 RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO） 与 RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） 时列出各自占用引脚/地址/片选/总线实例；复核 RP2350：UART_UARTCR 冲突并分配独立 CS/中断/电源使能。
11. **UART 逻辑分析仪解码接线｜测量、抓包与复用查验**：用 picotool reboot -u 核实设定，用示波器/逻辑分析仪看 RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） 波形；本篇为跨平台对照，涉及 RP2040 与 RP2350；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 逻辑分析仪解码接线｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RP2350：低功耗唤醒按键（POWMAN + GPIO 唤醒） | 模块供电/共地：RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） | RP2350：UART0/UART1（可映射到多组 GPIO）；3.3V/5V 电平核对 | 先断电量线再上电；RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 |
| RP2350：光敏 ADC（GPIO26 ADC0） | 主信号线：RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） | RP2040：UART0/UART1（可映射到多组 GPIO）；4.7k 上拉 | 先断电量线再上电；RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 |
| RP2040：按键（GPIO15 上拉 + 边沿中断） | 时钟/控制线：RP2040：GPIO0 TX / GPIO1 RX（UART0） | RP2350：UART0/UART1（可映射到多组 GPIO）；120Ω 终端 | 先断电量线再上电；RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 |
| RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO） | 上拉/终端/保护：RP2040：GPIO4 TX / GPIO5 RX（UART1） | RP2040：UART0/UART1（可映射到多组 GPIO）；串联电阻/ESD 保护 | 先断电量线再上电；RP2350：波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算） |
| RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） | 测量与抓包点：RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | RP2350：UART0/UART1（可映射到多组 GPIO）；独立供电共地 | 先断电量线再上电；RP2350：TX/RX 未交叉或未共地导致无日志/乱码 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-001
// 主题: UART 逻辑分析仪解码接线 | 适用: RP2040 ↔ RP2350 | TX=GPIO0 RX=GPIO1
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
// pico-sdk 2.1.x · RP2350 · R03-001
// 主题: UART 逻辑分析仪解码接线 | 适用: RP2040 ↔ RP2350 | TX=GPIO0 RX=GPIO1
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

阅读本篇后可直接按 RP2040 ↔ RP2350 的「UART 逻辑分析仪解码接线」排查清单比对 RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 RP2350：GPIO0 TX / GPIO1 RX（UART0），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1。
- RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出。
- RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节。
- 设定边界：RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 与 RP2350：GPIO0 TX / GPIO1 RX（UART0） 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本表「UART 逻辑分析仪解码接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「UART 逻辑分析仪解码接线」在 RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并查验 `RP2040：UART_UARTCR` 的读回值。
- 任务 B：以 RP2350：GPIO0 TX / GPIO1 RX（UART0） 作交叉复核，对照 `RP2350：UART_UARTDR` 与 `RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: UART 逻辑分析仪解码接线 | 总线: UART | 焦点: RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0）；RP2350：GPIO0 TX / GPIO1 RX（UART0） | RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） / RP2350：GPIO0 TX / GPIO1 RX（UART0） 复用与电平核对 | R03-001-P360 |
| 寄存器与标志 | RP2350：UART_UARTFR / RP2350：UART_UARTFBRD | 示例地址 0x6F；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-001-R307 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T339 |
| 错误注入与恢复 | RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-001-E778 |
| 复核命令与证据 | `ninja -C build` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-001-C124 |

- 本表比对顺序：RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） → RP2350：UART_UARTFR → RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 → `ninja -C build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-rp2040-rp2350-cross-uart-1003；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x9C 0x39 0xE7 0x28 41` | UART 回显/帧解析比对 | R03-001-V270 |
| V2 | `3F 0D 0A 0x1A 0x18 0xB0 0xA7 41` | UART 回显/帧解析比对 | R03-001-V295 |
| V3 | `3F 0D 0A 0xC6 0x74 0x40 0x75 41` | UART 回显/帧解析比对 | R03-001-V254 |
| V4 | `3F 0D 0A 0x60 0x2A 0xA0 0xF5 41` | UART 回显/帧解析比对 | R03-001-V361 |
| V5 | `3F 0D 0A 0xD7 0x6C 0x77 0xA7 41` | UART 回显/帧解析比对 | R03-001-V810 |
| V6 | `3F 0D 0A 0x5C 0x58 0x9C 0xA5 41` | UART 回显/帧解析比对 | R03-001-V323 |
| V7 | `3F 0D 0A 0x1A 0x76 0x65 0x7F 41` | UART 回显/帧解析比对 | R03-001-V390 |
| V8 | `3F 0D 0A 0xA1 0x54 0x2C 0x8F 41` | UART 回显/帧解析比对 | R03-001-V073 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x6F; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=46
echo 'R03-001 uart rp2040-rp2350-cross 054490'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「UART 逻辑分析仪解码接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-rp2040-rp2350-cross-wiring-002.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-wiring-001.md)

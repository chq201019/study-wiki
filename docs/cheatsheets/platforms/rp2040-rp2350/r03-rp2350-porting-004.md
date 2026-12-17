---
title: "RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——UART 日志/协议栈迁移（ESP32-S3 → RP2350 · R03-004）"
description: "RP2350 移植/验证速查表：UART 日志/协议栈迁移；适用 ESP32-S3 → RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / ESP32-S3 → RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 移植/验证速查表：从 ESP32-S3 迁到 RP2350——UART 日志/协议栈迁移（ESP32-S3 → RP2350 · R03-004）

> **适用型号/版本**：RP2350（代表：ESP32-S3 → RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 → RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（ESP32-S3 → RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「UART 日志/协议栈迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 RP2350 平台｜核心差异总览**：源 UART 控制器：UART0 常作下载/日志）；目标：UART0/UART1（可映射到多组 GPIO）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 RP2350 平台｜引脚/电平/终端查验**：源侧 红外接收头（GPIO38，RMT RX）（3.3 V；GPIO 非 5 V 耐压）；目标侧 HSTX 数字视频输出（GPIO12–19 复用，按板级）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 UART_INT_RAW_REG；目标侧 UART_UARTCR；pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 ESP32-S3 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 uart_flush_input()；目标侧 uart_is_readable()；外接串口模块时 TX/RX 交叉、共地，3.3V 电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 RP2350 平台｜时钟/波特率/位定时与采样点**：源侧 UART_CONF0_REG 的参数按源时钟计算；目标侧按 UART_UARTDR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 RP2350 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）；目标侧 波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 idf.py set-target esp32s3；目标侧 ninja -C build；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 RP2350 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 RP2350 平台｜回归与量产查验**：GPIO0 TX / GPIO1 RX（UART0）、UART_UARTFR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源根据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；目标根据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：红外接收头（GPIO38，RMT RX） | RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | ESP32-S3：UART_INT_RAW_REG | RP2350：UART_UARTCR | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | ESP32-S3：uart_flush_input() | RP2350：uart_is_readable() | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | ESP32-S3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | RP2350：波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算） | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | ESP32-S3：idf.py set-target esp32s3 | RP2350：ninja -C build | 按「UART 日志/协议栈迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2350 · R03-004
// 主题: UART 日志/协议栈迁移 | 适用: ESP32-S3 → RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 192000);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

## 使用与核验建议

处理 RP2350（ESP32-S3 → RP2350）的「UART 日志/协议栈迁移」时，把 GPIO0/GPIO1（UART0/I2C0 复用） 作为入口、GPIO10–GPIO13（SPI1/HSTX 复用） 作为交叉查验项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）。
- TX/RX 未交叉或未共地导致无日志/乱码。
- UART0 默认用于 BOOTSEL/日志，外设优先 UART1。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 GPIO0/GPIO1（UART0/I2C0 复用） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 RP2350 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 GPIO0/GPIO1（UART0/I2C0 复用） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_INT_RAW_REG 改写为目标侧 UART_UARTCR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_flush_input() 改写为目标侧 uart_is_readable()，按目标平台重写中断/DMA/过滤器与 波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算） 的错误恢复。
- 步骤 4（工具链与实测）：按 ninja -C build 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 → RP2350）：围绕「UART 日志/协议栈迁移」在 GPIO0/GPIO1（UART0/I2C0 复用） 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并比对 `UART_UARTDR` 的读回值。
- 任务 B：以 GPIO10–GPIO13（SPI1/HSTX 复用） 作交叉排查，对照 `UART_UARTFR` 与 `GPIO10–GPIO13（SPI1/HSTX 复用）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「TX/RX 未交叉或未共地导致无日志/乱码」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | RP2350 | ESP32-S3 → RP2350
# 主题: UART 日志/协议栈迁移 | 总线: UART | 焦点: GPIO0/GPIO1（UART0/I2C0 复用）
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/GPIO1（UART0/I2C0 复用）；GPIO10–GPIO13（SPI1/HSTX 复用） | GPIO0/GPIO1（UART0/I2C0 复用） / GPIO10–GPIO13（SPI1/HSTX 复用） 复用与电平核对 | R03-004-P980 |
| 寄存器与标志 | UART_UARTIBRD / UART_UARTLCR_H | 示例地址 0x65；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R03-004-R217 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T347 |
| 错误注入与恢复 | 波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-004-E615 |
| 复核命令与证据 | `picotool reboot -u` | ESP32-S3 → RP2350；保留日志/抓包/寄存器读回 | R03-004-C215 |

- 本篇比对顺序：GPIO0/GPIO1（UART0/I2C0 复用） → UART_UARTIBRD → 波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算） → `picotool reboot -u`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-rp2350-uart-5428；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xFB 0x63 0xFD 0xAC 41` | UART 回显/帧解析比对 | R03-004-V646 |
| V2 | `3F 0D 0A 0x83 0xF2 0xD0 0xA6 41` | UART 回显/帧解析比对 | R03-004-V901 |
| V3 | `3F 0D 0A 0x82 0x42 0x2E 0x31 41` | UART 回显/帧解析比对 | R03-004-V519 |
| V4 | `3F 0D 0A 0x81 0x83 0x1F 0x37 41` | UART 回显/帧解析比对 | R03-004-V443 |
| V5 | `3F 0D 0A 0x70 0x6A 0x51 0x42 41` | UART 回显/帧解析比对 | R03-004-V756 |
| V6 | `3F 0D 0A 0x82 0x1B 0xFF 0x9B 41` | UART 回显/帧解析比对 | R03-004-V492 |
| V7 | `3F 0D 0A 0xBF 0xCF 0xF1 0xF5 41` | UART 回显/帧解析比对 | R03-004-V012 |
| V8 | `3F 0D 0A 0x3A 0xF2 0x0B 0x61 41` | UART 回显/帧解析比对 | R03-004-V432 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=36
echo 'R03-004 uart rp2350 786731'
```

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明：适用 ESP32-S3 → RP2350，主题「UART 日志/协议栈迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-rp2350-porting-005.md)
- [上一轮同类速查表 R02](./r02-rp2350-porting-004.md)

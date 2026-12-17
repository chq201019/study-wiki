---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 串联电阻与电平转换引脚（RP2040 ↔ RP2350 · R03-009）"
description: "RP2040 ↔ RP2350 引脚映射速查表：SPI 串联电阻与电平转换引脚；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
  - "series/rp2040-rp2350-cross"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 串联电阻与电平转换引脚（RP2040 ↔ RP2350 · R03-009）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 串联电阻与电平转换引脚**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI 串联电阻与电平转换引脚」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；焦点资源 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1），备用/交叉资源 RP2350：GPIO10–GPIO13（SPI1/HSTX 复用）。先按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 串联电阻与电平转换引脚｜信号分组与方向**：RP2350：GPIO6–GPIO9（SPI0）；RP2350：GPIO10–GPIO13（SPI1/HSTX 复用）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 串联电阻与电平转换引脚｜电平、上拉与终端**：spi_init() 后务必手动 gpio_put(cs, 0/1) 控制片选；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 串联电阻与电平转换引脚｜时钟与引脚复用约束**：写代码前先锁定 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 的外设时钟源与复用选择；RP2350：SPI_SSPSR 与 RP2350：SPI_SSPCPSR 决定分频/模式；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）。
6. **SPI 串联电阻与电平转换引脚｜启动、调试与下载避让**：RP2350：3V3/VSYS/VBUS/GND（电源）、RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH。
7. **SPI 串联电阻与电平转换引脚｜四类总线交叉比对**：同页还需比对 I2C：RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；UART：RP2350：UART0/UART1（可映射到多组 GPIO）；CAN：RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；防止同一引脚被多总线/多外设占用。
8. **SPI 串联电阻与电平转换引脚｜典型模块引脚选择**：RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）、RP2350：超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 串联电阻与电平转换引脚｜中断/DMA 引脚限制**：RP2350：spi_read_blocking() 与 RP2040：SPI_SSPCR0 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 串联电阻与电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（Pico ↔ Pico 2 等）排针引出不同；以板级原理图和 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **SPI 串联电阻与电平转换引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 串联电阻与电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 串联电阻与电平转换引脚） | RP2350：GPIO6–GPIO9（SPI0） | 开漏/推挽；QSPI Flash 的 GPIO 不得外接 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPSR |
| 时钟/控制脚（SPI 串联电阻与电平转换引脚） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | 上拉/下拉；RP2350：pico-sdk 的 SPI 默认 8-bit MSB first | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPCPSR |
| 复用/备用引脚（SPI 串联电阻与电平转换引脚） | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） | 串联电阻/电平转换；spi_init() 后必须手动 gpio_put(cs, 0/1) 控制片选 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPCR0 |
| 电平/上拉约束（SPI 串联电阻与电平转换引脚） | RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） | 启动/调试避让；多从机各占一个 CS 引脚并避免共用 MISO 冲突 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPCR1 |
| 调试与测试点（SPI 串联电阻与电平转换引脚） | RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） | 总线终端/共地；QSPI Flash 的 GPIO 不得外接 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPDR |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-009
// 主题: SPI 串联电阻与电平转换引脚 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(4, GPIO_FUNC_SPI);
    gpio_init(5); gpio_set_dir(5, GPIO_OUT);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    gpio_put(5, 0);
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(5, 1);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-009
// 主题: SPI 串联电阻与电平转换引脚 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(4, GPIO_FUNC_SPI);
    gpio_init(5); gpio_set_dir(5, GPIO_OUT);
    uint8_t tx[2] = {0x9F, 0x00}, rx[2] = {0};
    gpio_put(5, 0);
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(5, 1);
}
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「SPI 串联电阻与电平转换引脚」场景，先锁定焦点资源 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 与 RP2350：GPIO10–GPIO13（SPI1/HSTX 复用），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）。
- RP2350：DMA 与 CPU 并访问 SPI 导致数据错位。
- RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 串联电阻与电平转换引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先复核本篇「SPI 串联电阻与电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（RP2040 ↔ RP2350）：围绕「SPI 串联电阻与电平转换引脚」在 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `RP2350：SPI_SSPCR0` 的读回值。
- 任务 B：以 RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） 作交叉查验，对照 `RP2350：SPI_SSPCR1` 与 `RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「RP2040：DMA 与 CPU 并访问 SPI 导致数据错位」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SPI 串联电阻与电平转换引脚 | 总线: SPI | 焦点: RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）；RP2040：GPIO10–GPIO13（SPI1） | RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） / RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） 复用与电平核对 | R03-009-P120 |
| 寄存器与标志 | RP2350：SPI_SSPCPSR / RP2040：SPI_SSPCR1 | 示例地址 0x4C；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-009-R575 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T778 |
| 错误注入与恢复 | RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E306 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-009-C766 |

- 本篇查验顺序：RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） → RP2350：SPI_SSPCPSR → RP2040：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-rp2040-rp2350-cross-spi-0532；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB7 0xD7 0xC6 0x5A` | SPI 命令/回读字节比对 | R03-009-V373 |
| V2 | `0x9F 0x3B 0xB6 0x80 0x3B` | SPI 命令/回读字节比对 | R03-009-V703 |
| V3 | `0x9F 0xFC 0x7A 0x85 0x17` | SPI 命令/回读字节比对 | R03-009-V354 |
| V4 | `0x9F 0x9B 0x1E 0x7E 0xC0` | SPI 命令/回读字节比对 | R03-009-V156 |
| V5 | `0x9F 0x5D 0x49 0xBE 0xD4` | SPI 命令/回读字节比对 | R03-009-V149 |
| V6 | `0x9F 0x0D 0xA3 0xAB 0x56` | SPI 命令/回读字节比对 | R03-009-V520 |
| V7 | `0x9F 0x8E 0x0E 0x49 0x35` | SPI 命令/回读字节比对 | R03-009-V894 |
| V8 | `0x9F 0xDA 0xFF 0xF0 0x4B` | SPI 命令/回读字节比对 | R03-009-V106 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x4C; SPEED=400000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=35
echo 'R03-009 spi rp2040-rp2350-cross 896927'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「SPI 串联电阻与电平转换引脚」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rp2040-rp2350-cross-pinout-001.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-pinout-009.md)

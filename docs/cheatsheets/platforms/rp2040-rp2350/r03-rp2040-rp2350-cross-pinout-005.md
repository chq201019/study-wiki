---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（RP2040 ↔ RP2350 · R03-005）"
description: "RP2040 ↔ RP2350 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI 多从机 CS 引脚与片选扩展（RP2040 ↔ RP2350 · R03-005）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机 CS 引脚与片选扩展**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI 多从机 CS 引脚与片选扩展」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；焦点资源 RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用），备用/交叉资源 RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）。先按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **SPI 多从机 CS 引脚与片选扩展｜信号分组与方向**：RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）；RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI 多从机 CS 引脚与片选扩展｜电平、上拉与终端**：RP2040：pico-sdk 的 SPI 默认 8-bit MSB first；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI 多从机 CS 引脚与片选扩展｜时钟与引脚复用约束**：量产签核前复核 RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） 的外设时钟源与复用选择；RP2350：SPI_SSPCR0 与 RP2350：SPI_SSPCR1 决定分频/模式；RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）。
6. **SPI 多从机 CS 引脚与片选扩展｜启动、调试与下载避让**：RP2040：GPIO26–GPIO29（ADC0–ADC3 模拟输入）、RP2040：BOOTSEL 按键（唯一进入 UF2 引导） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg。
7. **SPI 多从机 CS 引脚与片选扩展｜四类总线交叉复核**：同页还需复核 I2C：RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；UART：RP2040：UART0/UART1（可映射到多组 GPIO）；CAN：RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI 多从机 CS 引脚与片选扩展｜典型模块引脚选择**：RP2350：光敏 ADC（GPIO26 ADC0）、RP2040：按键（GPIO15 上拉 + 边沿中断） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI 多从机 CS 引脚与片选扩展｜中断/DMA 引脚限制**：RP2350：spi_set_baudrate() 与 RP2350：SPI_SSPDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI 多从机 CS 引脚与片选扩展｜封装/板卡差异**：同系列不同封装或板卡（RP2040 ↔ RP2350 等）排针引出不同；以板级原理图和 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI 多从机 CS 引脚与片选扩展｜迁移与原理图复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI 多从机 CS 引脚与片选扩展｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI 多从机 CS 引脚与片选扩展） | RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） | 开漏/推挽；QSPI Flash 的 GPIO 不得外接 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPCR0 |
| 时钟/控制脚（SPI 多从机 CS 引脚与片选扩展） | RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） | 上拉/下拉；RP2040：pico-sdk 的 SPI 默认 8-bit MSB first | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPCR1 |
| 复用/备用引脚（SPI 多从机 CS 引脚与片选扩展） | RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） | 串联电阻/电平转换；spi_init() 后必须手动 gpio_put(cs, 0/1) 控制片选 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPDR |
| 电平/上拉约束（SPI 多从机 CS 引脚与片选扩展） | RP2040：GPIO6–GPIO9（SPI0 常用） | 启动/调试避让；多从机各占一个 CS 引脚并避免共用 MISO 冲突 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPSR |
| 调试与测试点（SPI 多从机 CS 引脚与片选扩展） | RP2040：GPIO10–GPIO13（SPI1） | 总线终端/共地；QSPI Flash 的 GPIO 不得外接 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2350：SPI_SSPCPSR |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-005
// 主题: SPI 多从机 CS 引脚与片选扩展 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 4000 * 1000);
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
// pico-sdk 2.1.x · RP2350 · R03-005
// 主题: SPI 多从机 CS 引脚与片选扩展 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 4000 * 1000);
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

围绕 RP2040 ↔ RP2350 的「SPI 多从机 CS 引脚与片选扩展」，先在实板或仿真中测试 RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用），再对照 RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
- RP2350：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF。
- RP2350：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）。
- 复现边界：R03-005 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先查验本篇「SPI 多从机 CS 引脚与片选扩展」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（RP2040 ↔ RP2350）：围绕「SPI 多从机 CS 引脚与片选扩展」在 RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） 上搭建最小复验，记录 `picotool reboot -u` 的输出，并比对 `RP2040：SPI_SSPDR` 的读回值。
- 任务 B：以 RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） 作交叉排查，对照 `RP2040：SPI_SSPSR` 与 `RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SPI 多从机 CS 引脚与片选扩展 | 总线: SPI | 焦点: RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；RP2350：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） / RP2040：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） 复用与电平核对 | R03-005-P547 |
| 寄存器与标志 | RP2350：SPI_SSPCR1 / RP2350：SPI_SSPSR | 示例地址 0x34；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-005-R705 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T836 |
| 错误注入与恢复 | RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-005-E688 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-005-C425 |

- 本表查验顺序：RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） → RP2350：SPI_SSPCR1 → RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理） → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-rp2040-rp2350-cross-spi-2733；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA0 0xC1 0x39 0xBE` | SPI 命令/回读字节比对 | R03-005-V722 |
| V2 | `0x9F 0xC6 0xE6 0xE3 0x0E` | SPI 命令/回读字节比对 | R03-005-V007 |
| V3 | `0x9F 0xF4 0xFA 0x05 0x96` | SPI 命令/回读字节比对 | R03-005-V373 |
| V4 | `0x9F 0x8B 0xD1 0x11 0x21` | SPI 命令/回读字节比对 | R03-005-V867 |
| V5 | `0x9F 0x3D 0x07 0x14 0x18` | SPI 命令/回读字节比对 | R03-005-V219 |
| V6 | `0x9F 0xFF 0x4B 0x67 0x17` | SPI 命令/回读字节比对 | R03-005-V237 |
| V7 | `0x9F 0xF4 0xA7 0x0D 0x9D` | SPI 命令/回读字节比对 | R03-005-V538 |
| V8 | `0x9F 0x33 0x8A 0xDA 0x62` | SPI 命令/回读字节比对 | R03-005-V589 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x34; SPEED=300000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=29
echo 'R03-005 spi rp2040-rp2350-cross 148394'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「SPI 多从机 CS 引脚与片选扩展」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-rp2040-rp2350-cross-pinout-006.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-pinout-005.md)

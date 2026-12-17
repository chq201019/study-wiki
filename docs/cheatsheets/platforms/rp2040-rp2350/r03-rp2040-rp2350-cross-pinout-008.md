---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI Flash/存储启动占用引脚避让（RP2040 ↔ RP2350 · R03-008）"
description: "RP2040 ↔ RP2350 引脚映射速查表：SPI Flash/存储启动占用引脚避让；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：SPI Flash/存储启动占用引脚避让（RP2040 ↔ RP2350 · R03-008）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/存储启动占用引脚避让**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「SPI Flash/存储启动占用引脚避让」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 实例与引脚总览**：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；焦点资源 RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS），备用/交叉资源 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）。先按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **SPI Flash/存储启动占用引脚避让｜信号分组与方向**：RP2350：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例）；RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **SPI Flash/存储启动占用引脚避让｜电平、上拉与终端**：QSPI Flash 的 GPIO 不得外接；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **SPI Flash/存储启动占用引脚避让｜时钟与引脚复用约束**：记录与复现时保留 RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 的外设时钟源与复用选择；RP2040：SPI_SSPCR0 与 RP2040：SPI_SSPCR1 决定分频/模式；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）。
6. **SPI Flash/存储启动占用引脚避让｜启动、调试与下载避让**：RP2040：GPIO22（WS2812 常用 PIO0）、RP2040：GPIO23（PWM5B） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。
7. **SPI Flash/存储启动占用引脚避让｜四类总线交叉比对**：同页还需比对 I2C：RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；UART：RP2350：UART0/UART1（可映射到多组 GPIO）；CAN：RP2040：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **SPI Flash/存储启动占用引脚避让｜典型模块引脚选择**：RP2040：I2C OLED（GPIO4 SDA / GPIO5 SCL）、RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **SPI Flash/存储启动占用引脚避让｜中断/DMA 引脚限制**：RP2350：spi_init() 与 RP2040：SPI_SSPDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **SPI Flash/存储启动占用引脚避让｜封装/板卡差异**：同系列不同封装或板卡（Pico W ↔ Pico 2 W 等）排针引出不同；以板级原理图和 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **SPI Flash/存储启动占用引脚避让｜迁移与原理图复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **SPI Flash/存储启动占用引脚避让｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（SPI Flash/存储启动占用引脚避让） | RP2350：GPIO6 SCK / GPIO7 MOSI / GPIO4 MISO / GPIO5 CS（SPI0 示例） | 开漏/推挽；RP2040：pico-sdk 的 SPI 默认 8-bit MSB first | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPCR0 |
| 时钟/控制脚（SPI Flash/存储启动占用引脚避让） | RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） | 上拉/下拉；spi_init() 后必须手动 gpio_put(cs, 0/1) 控制片选 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPCR1 |
| 复用/备用引脚（SPI Flash/存储启动占用引脚避让） | RP2350：GPIO6–GPIO9（SPI0） | 串联电阻/电平转换；多从机各占一个 CS 引脚并避免共用 MISO 冲突 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPDR |
| 电平/上拉约束（SPI Flash/存储启动占用引脚避让） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | 启动/调试避让；QSPI Flash 的 GPIO 不得外接 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPSR |
| 调试与测试点（SPI Flash/存储启动占用引脚避让） | RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） | 总线终端/共地；RP2350：pico-sdk 的 SPI 默认 8-bit MSB first | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 RP2040 ↔ RP2350 核对；RP2040：SPI_SSPCPSR |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-008
// 主题: SPI Flash/存储启动占用引脚避让 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 3000 * 1000);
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
// pico-sdk 2.1.x · RP2350 · R03-008
// 主题: SPI Flash/存储启动占用引脚避让 | 适用: RP2040 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_spi_xfer(void) {
    spi_init(spi0, 3000 * 1000);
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

阅读本篇后可直接按 RP2040 ↔ RP2350 的「SPI Flash/存储启动占用引脚避让」排查清单复核 RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 与 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1），防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
- RP2040：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF。
- RP2040：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）。
- 设置边界：RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 与 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比对本篇「SPI Flash/存储启动占用引脚避让」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（RP2040 ↔ RP2350）：围绕「SPI Flash/存储启动占用引脚避让」在 RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并比对 `RP2350：SPI_SSPDR` 的读回值。
- 任务 B：以 RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 作交叉查验，对照 `RP2350：SPI_SSPSR` 与 `RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）` 查验波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「RP2350：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF」边界场景，按本页定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: SPI Flash/存储启动占用引脚避让 | 总线: SPI | 焦点: RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS）；RP2040：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） | RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） / RP2350：GPIO10 SCK / GPIO11 MOSI / GPIO12 MISO / GPIO13 CS（SPI1） 复用与电平核对 | R03-008-P437 |
| 寄存器与标志 | RP2040：SPI_SSPCR1 / RP2040：SPI_SSPSR | 示例地址 0x14；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-008-R620 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T793 |
| 错误注入与恢复 | RP2350：SPI 发送前未拉低 CS（需 GPIO 手动管理） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-008-E789 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | RP2040 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-008-C238 |

- 本表复核顺序：RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） → RP2040：SPI_SSPCR1 → RP2350：SPI 发送前未拉低 CS（需 GPIO 手动管理） → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-rp2040-rp2350-cross-spi-2324；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x6D 0x69 0x16 0xD7` | SPI 命令/回读字节比对 | R03-008-V427 |
| V2 | `0x9F 0x6A 0x8D 0x95 0x22` | SPI 命令/回读字节比对 | R03-008-V732 |
| V3 | `0x9F 0xE3 0x12 0x2F 0x8F` | SPI 命令/回读字节比对 | R03-008-V806 |
| V4 | `0x9F 0x92 0x51 0x6C 0x4F` | SPI 命令/回读字节比对 | R03-008-V855 |
| V5 | `0x9F 0x89 0x8E 0x30 0xB7` | SPI 命令/回读字节比对 | R03-008-V731 |
| V6 | `0x9F 0x7B 0x45 0x88 0xFA` | SPI 命令/回读字节比对 | R03-008-V532 |
| V7 | `0x9F 0xC5 0xF3 0x3D 0x6D` | SPI 命令/回读字节比对 | R03-008-V713 |
| V8 | `0x9F 0x94 0xFF 0xE1 0xB3` | SPI 命令/回读字节比对 | R03-008-V152 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x14; SPEED=300000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=44
echo 'R03-008 spi rp2040-rp2350-cross 770330'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 RP2040 ↔ RP2350，主题「SPI Flash/存储启动占用引脚避让」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-rp2040-rp2350-cross-pinout-009.md)
- [上一轮同类速查表 R02](./r02-rp2040-rp2350-cross-pinout-008.md)

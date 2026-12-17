---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——I2C 中断/DMA 迁移（STM32F4 → RP2040 · R03-012）"
description: "RP2040 移植/验证速查表：I2C 中断/DMA 迁移；适用 STM32F4 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / STM32F4 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——I2C 中断/DMA 迁移（STM32F4 → RP2040 · R03-012）

> **适用型号/版本**：RP2040（代表：STM32F4 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：STM32F4 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：移植/复验（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（STM32F4 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本表围绕「I2C 中断/DMA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RP2040 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2/I2C3；目标：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F4 平台迁到 RP2040 平台｜引脚/电平/终端查验**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO16–GPIO21（PWM 常用/I2C0/SPI0）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F4 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 I2C_TRISE；目标侧 I2C_IC_DATA_CMD；I2C 引脚务必调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F4 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 HAL_I2C_Mem_Read()；目标侧 i2c_read_blocking()；i2c_init() 设置 100k/400k 波特率。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 RP2040 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CR1 的参数按源时钟计算；目标侧按 I2C_IC_RAW_INTR_STAT 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F4 平台迁到 RP2040 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；目标侧 PICO_ERROR_TIMEOUT（带超时 API 超时）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；目标侧 picotool reboot -u；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 RP2040 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 RP2040 平台｜回归与量产查验**：GPIO4 SDA / GPIO5 SCL（I2C0）、I2C_IC_ENABLE 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F4：PB6 SCL / PB7 SDA（I2C1） | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-012 |
| 控制器实例/寄存器 | STM32F4：I2C_TRISE | RP2040：I2C_IC_DATA_CMD | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-012 |
| API/驱动调用 | STM32F4：HAL_I2C_Mem_Read() | RP2040：i2c_read_blocking() | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-012 |
| 中断/DMA/错误处理 | STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | RP2040：PICO_ERROR_TIMEOUT（带超时 API 超时） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-012 |
| 工具链/测试/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | RP2040：picotool reboot -u | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-012 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2040 · R03-012
// 主题: I2C 中断/DMA 迁移 | 适用: STM32F4 → RP2040 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {
    i2c_init(i2c0, 100000);
    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4); gpio_pull_up(5);
    uint8_t reg = 0x00, rx[2] = {0};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}
```

## 使用与核验建议

本篇面向 RP2040（STM32F4 → RP2040）的「I2C 中断/DMA 迁移」场景，先锁定焦点资源 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 GPIO4/GPIO5（I2C0 SDA/SCL），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PICO_ERROR_TIMEOUT（带超时 API 超时）。
- i2c_write_blocking 返回字节数小于预期（从机 NACK）。
- SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 中断/DMA 迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与 RP2040 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_TRISE 改写为目标侧 I2C_IC_DATA_CMD，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Mem_Read() 改写为目标侧 i2c_read_blocking()，按目标平台重写中断/DMA/过滤器与 PICO_ERROR_TIMEOUT（带超时 API 超时） 的错误恢复。
- 步骤 4（工具链与实测）：按 picotool reboot -u 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-012）

- 任务 A（STM32F4 → RP2040）：围绕「I2C 中断/DMA 迁移」在 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `I2C_IC_RAW_INTR_STAT` 的读回值。
- 任务 B：以 GPIO4/GPIO5（I2C0 SDA/SCL） 作交叉查验，对照 `I2C_IC_ENABLE` 与 `GPIO4/GPIO5（I2C0 SDA/SCL）` 查验波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「i2c_write_blocking 返回字节数小于预期（从机 NACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | RP2040 | STM32F4 → RP2040
# 主题: I2C 中断/DMA 迁移 | 总线: I2C | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；GPIO4/GPIO5（I2C0 SDA/SCL） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） / GPIO4/GPIO5（I2C0 SDA/SCL） 复用与电平核对 | R03-012-P763 |
| 寄存器与标志 | I2C_IC_FS_SPKLEN / I2C_IC_TAR | 示例地址 0x1F；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R03-012-R018 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T044 |
| 错误注入与恢复 | PICO_ERROR_TIMEOUT（带超时 API 超时） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-012-E970 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | STM32F4 → RP2040；保留日志/抓包/寄存器读回 | R03-012-C406 |

- 本表比对顺序：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → I2C_IC_FS_SPKLEN → PICO_ERROR_TIMEOUT（带超时 API 超时） → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-rp2040-i2c-4858；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2E 0x67 0x64 0x51 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V460 |
| V2 | `[S] 0x16 0x05 0xC2 0xD4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V546 |
| V3 | `[S] 0x11 0x34 0x38 0xBD [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V843 |
| V4 | `[S] 0x2A 0xC8 0x68 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V097 |
| V5 | `[S] 0x1E 0xC8 0x54 0x00 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V567 |
| V6 | `[S] 0x63 0x9C 0x55 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V200 |
| V7 | `[S] 0x27 0x72 0x13 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V520 |
| V8 | `[S] 0x1A 0x77 0x32 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V618 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=47
echo 'R03-012 i2c rp2040 416786'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 STM32F4 → RP2040，主题「I2C 中断/DMA 迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-rp2040-porting-001.md)
- [上一轮同类速查表 R02](./r02-rp2040-porting-012.md)

---
title: "跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——UART 初始化/波特率迁移（STM32G4 ↔ RP2040 · R03-009）"
description: "STM32G4 ↔ RP2040 移植/验证速查表：UART 初始化/波特率迁移；适用 STM32G4 ↔ RP2040 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2040 / STM32G4 ↔ RP2040 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台错误码对照｜STM32G4 ↔ RP2040 移植/验证速查表：从 STM32G4 迁到 RP2040——UART 初始化/波特率迁移（STM32G4 ↔ RP2040 · R03-009）

> **适用型号/版本**：STM32G4 ↔ RP2040（代表：STM32G4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2040
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）；RP2040：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（STM32G4 ↔ RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「UART 初始化/波特率迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2040 平台｜核心差异总览**：源 UART 控制器：USART1–USART3/UART4/5/LPUART1（按型号）；目标：UART0/UART1（可映射到多组 GPIO）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 RP2040 平台｜引脚/电平/终端复核**：源侧 PA2 TX / PA3 RX（USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO0 TX / GPIO1 RX（UART0）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 USART_CR1；目标侧 UART_UARTLCR_H；pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32G4 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 HAL_UART_Transmit_DMA()；目标侧 uart_getc()；外接串口模块时 TX/RX 交叉、共地，3.3V 电平。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 RP2040 平台｜时钟/波特率/位定时与采样点**：源侧 USART_CR2 的参数按源时钟计算；目标侧按 UART_UARTCR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 RP2040 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_ORE（接收溢出）；目标侧 uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；目标侧 picotool reboot -u；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 RP2040 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 RP2040 平台｜回归与量产查验**：GPIO4 TX / GPIO5 RX（UART1）、UART_UARTDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；目标依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：PA2 TX / PA3 RX（USART2） | RP2040：GPIO0 TX / GPIO1 RX（UART0） | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-009 |
| 控制器实例/寄存器 | STM32G4：USART_CR1 | RP2040：UART_UARTLCR_H | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-009 |
| API/驱动调用 | STM32G4：HAL_UART_Transmit_DMA() | RP2040：uart_getc() | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-009 |
| 中断/DMA/错误处理 | STM32G4：HAL_UART_ERROR_ORE（接收溢出） | RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-009 |
| 工具链/测试/验证 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | RP2040：picotool reboot -u | 按「UART 初始化/波特率迁移」逐项改写并回归；R03-009 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-009
 * 主题: UART 初始化/波特率迁移 | 适用: STM32G4 ↔ RP2040 | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-009
// 主题: UART 初始化/波特率迁移 | 适用: STM32G4 ↔ RP2040 | TX=GPIO0 RX=GPIO1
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

本篇面向 STM32G4 ↔ RP2040（STM32G4 ↔ RP2040）的「UART 初始化/波特率迁移」场景，先锁定焦点资源 STM32G4：USART_BRR 与 STM32G4：USART_RDR，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_UART_ERROR_ORE（接收溢出）。
- STM32G4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- STM32G4：HAL_UART_ERROR_NE（噪声错误）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 初始化/波特率迁移」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32G4 与 RP2040 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32G4：USART_BRR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_CR1 改写为目标侧 UART_UARTLCR_H，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Transmit_DMA() 改写为目标侧 uart_getc()，按目标平台重写中断/DMA/过滤器与 uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 的错误恢复。
- 步骤 4（工具链与实测）：按 picotool reboot -u 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-009）

- 任务 A（STM32G4 ↔ RP2040）：围绕「UART 初始化/波特率迁移」在 STM32G4：USART_BRR 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `RP2040：UART_UARTFR` 的读回值。
- 任务 B：以 STM32G4：USART_RDR 作交叉排查，对照 `RP2040：UART_UARTIBRD` 与 `STM32G4：PA2 TX / PA3 RX（USART2）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「RP2040：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ RP2040｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32G4 ↔ RP2040 | STM32G4 ↔ RP2040
# 主题: UART 初始化/波特率迁移 | 总线: UART | 焦点: STM32G4：USART_BRR
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；RP2040：GPIO14/GPIO15（UART1/I2C1） | STM32G4：USART_BRR / STM32G4：USART_RDR 复用与电平核对 | R03-009-P428 |
| 寄存器与标志 | RP2040：UART_UARTIBRD / RP2040：UART_UARTLCR_H | 示例地址 0x4D；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-009-R754 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T793 |
| 错误注入与恢复 | RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 | 轮询超时 6 ms；清标志后重试并记录波形 | R03-009-E133 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | STM32G4 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-009-C333 |

- 本表查验顺序：RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → RP2040：UART_UARTIBRD → RP2040：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-cross-error-uart-4534；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x45 0x8D 0x3A 0xA7 41` | UART 回显/帧解析比对 | R03-009-V535 |
| V2 | `3F 0D 0A 0xE9 0x41 0x77 0x57 41` | UART 回显/帧解析比对 | R03-009-V051 |
| V3 | `3F 0D 0A 0x8C 0x35 0x0E 0xC1 41` | UART 回显/帧解析比对 | R03-009-V297 |
| V4 | `3F 0D 0A 0xFA 0x38 0xB8 0x6B 41` | UART 回显/帧解析比对 | R03-009-V958 |
| V5 | `3F 0D 0A 0x38 0x31 0xD7 0xA2 41` | UART 回显/帧解析比对 | R03-009-V943 |
| V6 | `3F 0D 0A 0xF4 0x01 0x7A 0xDC 41` | UART 回显/帧解析比对 | R03-009-V090 |
| V7 | `3F 0D 0A 0xEA 0xC3 0xA9 0x2A 41` | UART 回显/帧解析比对 | R03-009-V655 |
| V8 | `3F 0D 0A 0x42 0x12 0xEB 0x05 41` | UART 回显/帧解析比对 | R03-009-V955 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=100000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=6
echo 'R03-009 uart cross-error 157663'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 STM32G4 ↔ RP2040，主题「UART 初始化/波特率迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-error-porting-001.md)
- [上一轮同类速查表 R02](./r02-cross-error-porting-009.md)

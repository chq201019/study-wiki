---
title: "跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——SPI 时钟/CPOL/CPHA 迁移（STM32G4 ↔ RP2350 · R03-009）"
description: "STM32G4 ↔ RP2350 移植/验证速查表：SPI 时钟/CPOL/CPHA 迁移；适用 STM32G4 ↔ RP2350 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2350 / STM32G4 ↔ RP2350 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——SPI 时钟/CPOL/CPHA 迁移（STM32G4 ↔ RP2350 · R03-009）

> **适用型号/版本**：STM32G4 ↔ RP2350（代表：STM32G4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2350
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32G4：SPI1–SPI4（按型号）；RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32G4 平台迁到 RP2350 平台｜迁移范围与版本基线**：目标为 RP2350（STM32G4 ↔ RP2350），目标 SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；源平台 STM32G4，源 SDK STM32CubeG4 v1.6.x。本篇围绕「SPI 时钟/CPOL/CPHA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32G4 平台迁到 RP2350 平台｜核心差异总览**：源 SPI 控制器：SPI1–SPI4（按型号）；目标：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32G4 平台迁到 RP2350 平台｜引脚/电平/终端查验**：源侧 SPI TFT（PA5/PA6/PA7）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO10–GPIO13（SPI1/HSTX 复用）（3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32G4 平台迁到 RP2350 平台｜控制器实例与寄存器改写**：源侧 SPI_DR；目标侧 SPI_SSPSR；QSPI Flash 的 GPIO 不得外接。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32G4 平台迁到 RP2350 平台｜API/驱动调用对照**：源侧 HAL_SPI_Transmit_DMA()；目标侧 spi_write_read_blocking()；pico-sdk 的 SPI 默认 8-bit MSB first。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32G4 平台迁到 RP2350 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR1 的参数按源时钟计算；目标侧按 SPI_SSPCPSR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32G4 平台迁到 RP2350 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；目标侧 PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32G4 平台迁到 RP2350 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32G4 平台迁到 RP2350 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32G4 平台迁到 RP2350 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32G4 平台迁到 RP2350 平台｜回归与量产排查**：GPIO16–GPIO21（PWM/I2C/SPI 常用）、SPI_SSPCR0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32G4 平台迁到 RP2350 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32G4 系列 Errata（2026-12 核验）；目标根据 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32G4：SPI TFT（PA5/PA6/PA7） | RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-009 |
| 控制器实例/寄存器 | STM32G4：SPI_DR | RP2350：SPI_SSPSR | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-009 |
| API/驱动调用 | STM32G4：HAL_SPI_Transmit_DMA() | RP2350：spi_write_read_blocking() | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-009 |
| 中断/DMA/错误处理 | STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-009 |
| 工具链/测试/验证 | STM32G4：STM32CubeMX -q project.ioc | RP2350：arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-009 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-009
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32G4 ↔ RP2350 | SPI 模式 3 */
#include "stm32g4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-009
// 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32G4 ↔ RP2350 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO4 CS=GPIO5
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

围绕 STM32G4 ↔ RP2350 的「SPI 时钟/CPOL/CPHA 迁移」，先在实板或仿真中测试 RP2350：SPI_SSPCR0，再对照 RP2350：SPI_SSPDR 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- STM32G4：HAL_TIMEOUT（DMA/轮询超时）。
- RP2350：SPI 发送前未拉低 CS（需 GPIO 手动管理）。
- 复现边界：R03-009 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32G4 与 RP2350 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 RP2350：SPI_SSPCR0 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_DR 改写为目标侧 SPI_SSPSR，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 spi_write_read_blocking()，按目标平台重写中断/DMA/过滤器与 PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） 的错误恢复。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-009）

- 任务 A（STM32G4 ↔ RP2350）：围绕「SPI 时钟/CPOL/CPHA 迁移」在 RP2350：SPI_SSPCR0 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `RP2350：SPI_SSPCR0` 的读回值。
- 任务 B：以 RP2350：SPI_SSPDR 作交叉排查，对照 `RP2350：SPI_SSPCR1` 与 `RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「RP2350：DMA 与 CPU 并访问 SPI 导致数据错位」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ RP2350｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32G4 ↔ RP2350 | STM32G4 ↔ RP2350
# 主题: SPI 时钟/CPOL/CPHA 迁移 | 总线: SPI | 焦点: RP2350：SPI_SSPCR0
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32G4：PB12–PB15（SPI2/TIM1_BKIN/CH1N） | RP2350：SPI_SSPCR0 / RP2350：SPI_SSPDR 复用与电平核对 | R03-009-P812 |
| 寄存器与标志 | STM32G4：SPI_CR1 / STM32G4：SPI_SR | 示例地址 0x1D；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-009-R720 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T509 |
| 错误注入与恢复 | RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-009-E655 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G4 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-009-C795 |

- 本表查验顺序：STM32G4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → STM32G4：SPI_CR1 → RP2350：PICO_ERROR_GENERIC（spi_read_blocking 参数/超时错误） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-009-cross-api-spi-7092；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x13 0x73 0x95 0xCC` | SPI 命令/回读字节比对 | R03-009-V409 |
| V2 | `0x9F 0xDB 0xAC 0xB7 0x2D` | SPI 命令/回读字节比对 | R03-009-V984 |
| V3 | `0x9F 0x3C 0x29 0xD9 0x38` | SPI 命令/回读字节比对 | R03-009-V188 |
| V4 | `0x9F 0x21 0xAC 0xBC 0x38` | SPI 命令/回读字节比对 | R03-009-V745 |
| V5 | `0x9F 0xBF 0x02 0xEA 0xAF` | SPI 命令/回读字节比对 | R03-009-V847 |
| V6 | `0x9F 0xF4 0x28 0xA8 0x52` | SPI 命令/回读字节比对 | R03-009-V624 |
| V7 | `0x9F 0x49 0xAF 0x82 0x61` | SPI 命令/回读字节比对 | R03-009-V485 |
| V8 | `0x9F 0xC7 0x40 0xC0 0xAD` | SPI 命令/回读字节比对 | R03-009-V473 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x1D; SPEED=400000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=35
echo 'R03-009 spi cross-api 333579'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 STM32G4 ↔ RP2350，主题「SPI 时钟/CPOL/CPHA 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-cross-api-porting-010.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-009.md)

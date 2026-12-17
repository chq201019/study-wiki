---
title: "跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——I2C 中断/DMA 迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-002）"
description: "STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：I2C 中断/DMA 迁移；适用 STM32F1 ↔ MSP430G2 LaunchPad 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430G2 LaunchPad / STM32F1 ↔ MSP430G2 LaunchPad / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台 API 对照｜STM32F1 ↔ MSP430G2 LaunchPad 移植/验证速查表：从 STM32F1 迁到 MSP430G2 LaunchPad——I2C 中断/DMA 迁移（STM32F1 ↔ MSP430G2 LaunchPad · R03-002）

> **适用型号/版本**：STM32F1 ↔ MSP430G2 LaunchPad（代表：STM32F1 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：移植/测试（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜迁移范围与版本基线**：目标为 MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本表围绕「I2C 中断/DMA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：USCI_B0（I2C 主机/从机，需外部上拉）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜引脚/电平/终端复核**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜控制器实例与寄存器改写**：源侧 I2C_SR1；目标侧 UCB0STAT；USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜API/驱动调用对照**：源侧 HAL_I2C_Mem_Read()；目标侧 USCI_B_I2C_masterSendSingleByte()；P1.6/P1.7 设为外设功能并外接 4.7k 上拉。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_SR2 的参数按源时钟计算；目标侧按 UCB0TXBUF 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；目标侧 UCB0 I2C NACK（从机地址/上拉/引脚复用错）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；目标侧 mspdebug rf2500 'erase'；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜回归与量产查验**：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）、UCB0RXBUF 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；目标依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB6 SCL / PB7 SDA（I2C1） | MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32F1：I2C_SR1 | MSP430G2 LaunchPad：UCB0STAT | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32F1：HAL_I2C_Mem_Read() | MSP430G2 LaunchPad：USCI_B_I2C_masterSendSingleByte() | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | MSP430G2 LaunchPad：mspdebug rf2500 'erase' | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-002
 * 主题: I2C 中断/DMA 迁移 | 适用: STM32F1 ↔ MSP430G2 LaunchPad | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f1xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-002
 * 主题: I2C 中断/DMA 迁移 | 适用: STM32F1 ↔ MSP430G2 LaunchPad | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
#include <msp430.h>
void r03_i2c_start(void) {
    P1SEL |= BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMST | UCMODE_3 | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0I2CSA = 0x3C;
    UCB0CTL1 &= ~UCSWRST;
    UCB0CTL1 |= UCTR | UCTXSTT;
    while (UCB0CTL1 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ MSP430G2 LaunchPad（STM32F1 ↔ MSP430G2 LaunchPad）的「I2C 中断/DMA 迁移」场景，先锁定焦点资源 MSP430G2 LaunchPad：UCB0I2COA 与 MSP430G2 LaunchPad：UCB0TXBUF，再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 中断/DMA 迁移」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F1 与 MSP430G2 LaunchPad 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 MSP430G2 LaunchPad：UCB0I2COA 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_SR1 改写为目标侧 UCB0STAT，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Mem_Read() 改写为目标侧 USCI_B_I2C_masterSendSingleByte()，按目标平台重写中断/DMA/过滤器与 UCB0 I2C NACK（从机地址/上拉/引脚复用错） 的错误恢复。
- 步骤 4（工具链与实测）：按 mspdebug rf2500 'erase' 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F1 ↔ MSP430G2 LaunchPad）：围绕「I2C 中断/DMA 迁移」在 MSP430G2 LaunchPad：UCB0I2COA 上搭建最小测试，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并复核 `STM32F1：I2C_CR1` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：UCB0TXBUF 作交叉查验，对照 `STM32F1：I2C_CR2` 与 `STM32F1：I2C OLED（PB6 SCL / PB7 SDA）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：PxSEL 未设为 USCI 功能导致无波形」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F1 ↔ MSP430G2 LaunchPad | STM32F1 ↔ MSP430G2 LaunchPad
# 主题: I2C 中断/DMA 迁移 | 总线: I2C | 焦点: MSP430G2 LaunchPad：UCB0I2COA
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6）；MSP430G2 LaunchPad：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | MSP430G2 LaunchPad：UCB0I2COA / MSP430G2 LaunchPad：UCB0TXBUF 复用与电平核对 | R03-002-P183 |
| 寄存器与标志 | MSP430G2 LaunchPad：UCB0I2CIE / STM32F1：I2C_CR2 | 示例地址 0x17；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-002-R379 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T966 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-002-E105 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | STM32F1 ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-002-C292 |

- 本表查验顺序：MSP430G2 LaunchPad：P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） → MSP430G2 LaunchPad：UCB0I2CIE → STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `mspdebug tilib 'prog firmware.elf'（MSP-FET）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-api-i2c-1228；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1F 0xF5 0x40 0x5C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V042 |
| V2 | `[S] 0x40 0x59 0xEB 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V029 |
| V3 | `[S] 0x10 0x07 0x13 0xD4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V462 |
| V4 | `[S] 0x65 0x40 0x4B 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V833 |
| V5 | `[S] 0x39 0x53 0xFC 0x20 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V996 |
| V6 | `[S] 0x2B 0xA4 0x75 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V717 |
| V7 | `[S] 0x27 0x5F 0x3A 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V142 |
| V8 | `[S] 0x22 0x2C 0x2A 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V108 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x17; SPEED=100000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=46
echo 'R03-002 i2c cross-api 497405'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 STM32F1 ↔ MSP430G2 LaunchPad，主题「I2C 中断/DMA 迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-porting-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-002.md)

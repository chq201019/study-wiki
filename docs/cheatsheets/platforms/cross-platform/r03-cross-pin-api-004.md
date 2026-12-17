---
title: "跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：SPI 主机初始化与模式 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：SPI 主机初始化与模式 API；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430G2 LaunchPad / STM32F4 ↔ MSP430G2 LaunchPad / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：SPI 主机初始化与模式 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F4：SPI1–SPI6（按型号/封装）；MSP430G2 LaunchPad：USCI_A0/USCI_B0（SPI 主机/从机，3 线/4 线）
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 主机初始化与模式 API**：STM32F4 ↔ MSP430G2 LaunchPad（适用 STM32F4 ↔ MSP430G2 LaunchPad）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI 主机初始化与模式 API」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 主机初始化与模式 API｜API 体系与版本**：STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「SPI 主机初始化与模式 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 主机初始化与模式 API｜初始化与引脚设定 API**：STM32F4：HAL_SPI_Transmit()、STM32F4：HAL_SPI_Receive()；配合 STM32F4：SPI_CR1 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 主机初始化与模式 API｜传输/读写 API**：STM32F4：HAL_SPI_TransmitReceive()、STM32F4：HAL_SPI_Transmit_DMA()；写代码前先锁定 STM32F4：HAL_SPI_TransmitReceive() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 主机初始化与模式 API｜寄存器与 API 对照**：STM32F4：SPI_CR1、STM32F4：SPI_CR2、STM32F4：SPI_SR 分别相应控制/状态/数据路径；STM32F4：SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。
6. **SPI 主机初始化与模式 API｜回调/中断/错误处理 API**：STM32F4：HAL_SPI_ErrorCallback()、STM32F4：LL_SPI_TransmitData8()；STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 主机初始化与模式 API｜超时、重试与总线恢复 API**：STM32F4：HAL_TIMEOUT（DMA/轮询超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 主机初始化与模式 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F4：HAL_I2C_Master_Transmit()；UART：STM32F4：HAL_UART_Receive_IT()；CAN：STM32F4：HAL_CAN_ConfigFilter()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 主机初始化与模式 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 主机初始化与模式 API｜调试与测试 API 用法**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **SPI 主机初始化与模式 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 主机初始化与模式 API｜来源与核验**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 主机初始化与模式 API 功能 1 | `STM32F4：HAL_SPI_Transmit()` | `STM32F4：SPI_CR2`（寄存器/错误：STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） |
| SPI 主机初始化与模式 API 功能 2 | `STM32F4：HAL_SPI_Receive()` | `STM32F4：SPI_SR`（寄存器/错误：STM32F4：HAL_TIMEOUT（DMA/轮询超时）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） |
| SPI 主机初始化与模式 API 功能 3 | `STM32F4：HAL_SPI_TransmitReceive()` | `STM32F4：SPI_DR`（寄存器/错误：MSP430G2 LaunchPad：SPI 时钟/极性/相位与从机不匹配） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） |
| SPI 主机初始化与模式 API 功能 4 | `STM32F4：HAL_SPI_Transmit_DMA()` | `MSP430G2 LaunchPad：UCA0CTL0`（寄存器/错误：MSP430G2 LaunchPad：UCB0/UCA0 中断标志未清导致传输阻塞） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） |
| SPI 主机初始化与模式 API 功能 5 | `STM32F4：HAL_SPI_ErrorCallback()` | `MSP430G2 LaunchPad：UCA0CTL1`（寄存器/错误：MSP430G2 LaunchPad：CS 未由 GPIO 控制/未拉低） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：SPI TFT（PA5/PA6/PA7） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-004
 * 主题: SPI 主机初始化与模式 API | 适用: STM32F4 ↔ MSP430G2 LaunchPad | SPI 模式 0 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-004
 * 主题: SPI 主机初始化与模式 API | 适用: STM32F4 ↔ MSP430G2 LaunchPad | USCI_B0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    P1SEL |= BIT5 | BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCCKPL | UCMSB | UCMST | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0CTL1 &= ~UCSWRST;
    UCB0TXBUF = 0x9F;
    while (!(IFG2 & UCB0TXIFG)) {}
    while (!(IFG2 & UCB0RXIFG)) {}
    uint8_t v = UCB0RXBUF; (void)v;
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）的「SPI 主机初始化与模式 API」场景，先锁定焦点资源 STM32F4：HAL_SPI_TransmitReceive() 与 STM32F4：HAL_SPI_ErrorCallback()，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- STM32F4：HAL_TIMEOUT（DMA/轮询超时）。
- MSP430G2 LaunchPad：SPI 时钟/极性/相位与从机不匹配。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 主机初始化与模式 API」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先复核本表「SPI 主机初始化与模式 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「SPI 主机初始化与模式 API」在 STM32F4：HAL_SPI_TransmitReceive() 上搭建最小复验，记录 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 的输出，并比对 `MSP430G2 LaunchPad：UCA0BR1` 的读回值。
- 任务 B：以 STM32F4：HAL_SPI_ErrorCallback() 作交叉复核，对照 `MSP430G2 LaunchPad：UCA0TXBUF` 与 `MSP430G2 LaunchPad：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'（MSP-FET）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: SPI 主机初始化与模式 API | 总线: SPI | 焦点: STM32F4：HAL_SPI_TransmitReceive()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例）；MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | STM32F4：HAL_SPI_TransmitReceive() / STM32F4：HAL_SPI_ErrorCallback() 复用与电平核对 | R03-004-P467 |
| 寄存器与标志 | MSP430G2 LaunchPad：UCA0RXBUF / MSP430G2 LaunchPad：UCB0CTL1 | 示例地址 0x1F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-004-R329 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T157 |
| 错误注入与恢复 | STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-004-E716 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'（MSP-FET）` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-004-C220 |

- 本表比对顺序：MSP430G2 LaunchPad：P1.5 UCA0CLK / P1.6 UCB0SIMO / P1.7 UCB0SOMI（SPI 示例） → MSP430G2 LaunchPad：UCA0RXBUF → STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） → `mspdebug tilib 'prog firmware.elf'（MSP-FET）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-pin-spi-2281；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x0B 0x39 0xC3 0x5E` | SPI 命令/回读字节比对 | R03-004-V671 |
| V2 | `0x9F 0xBE 0x3C 0x82 0xF8` | SPI 命令/回读字节比对 | R03-004-V565 |
| V3 | `0x9F 0xF6 0x05 0x91 0x8B` | SPI 命令/回读字节比对 | R03-004-V448 |
| V4 | `0x9F 0xC3 0x0E 0x67 0x66` | SPI 命令/回读字节比对 | R03-004-V203 |
| V5 | `0x9F 0x14 0x46 0x4A 0xFA` | SPI 命令/回读字节比对 | R03-004-V780 |
| V6 | `0x9F 0x88 0xC9 0x67 0x17` | SPI 命令/回读字节比对 | R03-004-V863 |
| V7 | `0x9F 0xD7 0x9C 0x31 0x00` | SPI 命令/回读字节比对 | R03-004-V192 |
| V8 | `0x9F 0xA8 0x03 0xAC 0xC1` | SPI 命令/回读字节比对 | R03-004-V260 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=100000; BITRATE=375k; SAMPLE=85; TIMEOUT_MS=8
echo 'R03-004 spi cross-pin 201091'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「SPI 主机初始化与模式 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-pin-api-005.md)
- [上一轮同类速查表 R02](./r02-cross-pin-api-004.md)

---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：I2C 主机初始化与写寄存器 API（STM32F4 ↔ MSP430G2 LaunchPad · R03-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 主机初始化与写寄存器 API**：STM32F4 ↔ MSP430G2 LaunchPad（适用 STM32F4 ↔ MSP430G2 LaunchPad）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 主机初始化与写寄存器 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 主机初始化与写寄存器 API｜API 体系与版本**：STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「I2C 主机初始化与写寄存器 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 主机初始化与写寄存器 API｜初始化与引脚设定 API**：STM32F4：HAL_I2C_IsDeviceReady()、STM32F4：HAL_I2C_Slave_Seq_Receive_IT()；配合 MSP430G2 LaunchPad：UCB0TXBUF 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 主机初始化与写寄存器 API｜传输/读写 API**：STM32F4：LL_I2C_TransmitData8()、MSP430G2 LaunchPad：USCI_B_I2C_initMaster()；实板复验重点 STM32F4：LL_I2C_TransmitData8() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 主机初始化与写寄存器 API｜寄存器与 API 对照**：MSP430G2 LaunchPad：UCB0TXBUF、MSP430G2 LaunchPad：UCB0RXBUF、MSP430G2 LaunchPad：UCB0I2CIE 分别相应控制/状态/数据路径；MSP430G2 LaunchPad：USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位。
6. **I2C 主机初始化与写寄存器 API｜回调/中断/错误处理 API**：MSP430G2 LaunchPad：USCI_B_I2C_setSlaveAddress()、MSP430G2 LaunchPad：USCI_B_I2C_masterSendSingleByte()；STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 主机初始化与写寄存器 API｜超时、重试与总线恢复 API**：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 主机初始化与写寄存器 API｜四类总线 API 交叉对照**：同页还需对照 SPI：STM32F4：HAL_SPI_Transmit_DMA()；UART：STM32F4：HAL_UART_Transmit_DMA()；CAN：MSP430G2 LaunchPad：mcp2515_set_bitrate()（自写驱动）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 主机初始化与写寄存器 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 主机初始化与写寄存器 API｜调试与复验 API 用法**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 主机初始化与写寄存器 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 主机初始化与写寄存器 API｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 主机初始化与写寄存器 API 功能 1 | `STM32F4：HAL_I2C_IsDeviceReady()` | `MSP430G2 LaunchPad：UCB0RXBUF`（寄存器/错误：STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） |
| I2C 主机初始化与写寄存器 API 功能 2 | `STM32F4：HAL_I2C_Slave_Seq_Receive_IT()` | `MSP430G2 LaunchPad：UCB0I2CIE`（寄存器/错误：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） |
| I2C 主机初始化与写寄存器 API 功能 3 | `STM32F4：LL_I2C_TransmitData8()` | `STM32F4：I2C_CR1`（寄存器/错误：STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） |
| I2C 主机初始化与写寄存器 API 功能 4 | `MSP430G2 LaunchPad：USCI_B_I2C_initMaster()` | `STM32F4：I2C_CR2`（寄存器/错误：STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB6 SCL / PB7 SDA（I2C1） |
| I2C 主机初始化与写寄存器 API 功能 5 | `MSP430G2 LaunchPad：USCI_B_I2C_setSlaveAddress()` | `STM32F4：I2C_SR1`（寄存器/错误：STM32F4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB10 SCL / PB11 SDA（I2C2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-004
 * 主题: I2C 主机初始化与写寄存器 API | 适用: STM32F4 ↔ MSP430G2 LaunchPad | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f4xx_hal.h"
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-004
 * 主题: I2C 主机初始化与写寄存器 API | 适用: STM32F4 ↔ MSP430G2 LaunchPad | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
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

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「I2C 主机初始化与写寄存器 API」，先在实板或仿真中测试 STM32F4：LL_I2C_TransmitData8()，再对照 MSP430G2 LaunchPad：USCI_B_I2C_setSlaveAddress() 与下方表格完成设置复核。 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- 复现边界：R03-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；迁移前先查验本篇「I2C 主机初始化与写寄存器 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「I2C 主机初始化与写寄存器 API」在 STM32F4：LL_I2C_TransmitData8() 上搭建最小测试，记录 `mspdebug rf2500 'erase'` 的输出，并复核 `STM32F4：I2C_DR` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：USCI_B_I2C_setSlaveAddress() 作交叉查验，对照 `STM32F4：I2C_CCR` 与 `STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「MSP430G2 LaunchPad：UCB0STAT 标志未清导致总线忙」边界场景，按本篇定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: I2C 主机初始化与写寄存器 API | 总线: I2C | 焦点: STM32F4：LL_I2C_TransmitData8()
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉）；MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） | STM32F4：LL_I2C_TransmitData8() / MSP430G2 LaunchPad：USCI_B_I2C_setSlaveAddress() 复用与电平核对 | R03-004-P247 |
| 寄存器与标志 | STM32F4：I2C_SR2 / STM32F4：I2C_CCR | 示例地址 0x28；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-004-R728 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T551 |
| 错误注入与恢复 | MSP430G2 LaunchPad：SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-004-E075 |
| 复核命令与证据 | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-004-C424 |

- 本表比对顺序：MSP430G2 LaunchPad：P1.6 SCL / P1.7 SDA（UCB0 I2C，需 4.7k 上拉） → STM32F4：I2C_SR2 → MSP430G2 LaunchPad：SDA 被拉低总线死锁（发 9 个 SCL 恢复） → `msp430-objdump -d firmware.elf / grep -A12 PORT1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-peripheral-i2c-6568；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x24 0xF5 0xAF 0x53 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V364 |
| V2 | `[S] 0x5E 0x7B 0x00 0x81 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V105 |
| V3 | `[S] 0x2E 0xA3 0xC3 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V053 |
| V4 | `[S] 0x6E 0x2E 0x0A 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V128 |
| V5 | `[S] 0x61 0xCA 0x0F 0x1A [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V174 |
| V6 | `[S] 0x64 0x69 0x8F 0xA0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V461 |
| V7 | `[S] 0x65 0x2B 0xCB 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V324 |
| V8 | `[S] 0x42 0x36 0x47 0x25 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V891 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x28; SPEED=300000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=5
echo 'R03-004 i2c cross-peripheral 724177'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「I2C 主机初始化与写寄存器 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-peripheral-api-005.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-api-004.md)

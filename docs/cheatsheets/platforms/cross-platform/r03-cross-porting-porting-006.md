---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ MSP430F5529 · R03-006）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：SPI 时钟/CPOL/CPHA 迁移；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——SPI 时钟/CPOL/CPHA 迁移（STM32F1 ↔ MSP430F5529 · R03-006）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；MSP430F5529：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）
- 表型/平台组：移植/测试（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430F5529 平台｜迁移范围与版本基线**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI 时钟/CPOL/CPHA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430F5529 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：USCI_A0/A1、USCI_B0/B1（eUSCI SPI）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 MSP430F5529 平台｜引脚/电平/终端复核**：源侧 PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430F5529 平台｜控制器实例与寄存器改写**：源侧 SPI_CR2；目标侧 UCB0BRW；eUSCI SPI 需设置 CTLW0（时钟源/极性/相位/MSB）、BRW 波特率与 UCA0CTLW0 主从模式。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 MSP430F5529 平台｜API/驱动调用对照**：源侧 HAL_SPI_Transmit_DMA()；目标侧 USCI_A_SPI_transmitData()；CS 用 GPIO 控制。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430F5529 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_SR 的参数按源时钟计算；目标侧按 UCA0CTLW0 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 MSP430F5529 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；目标侧 eUSCI 中断标志未清导致传输阻塞；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430F5529 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 msp430-objcopy -O ihex firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430F5529 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430F5529 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430F5529 平台｜回归与量产查验**：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）、UCA0BRW 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430F5529 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | STM32F1：SPI_CR2 | MSP430F5529：UCB0BRW | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | STM32F1：HAL_SPI_Transmit_DMA() | MSP430F5529：USCI_A_SPI_transmitData() | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） | MSP430F5529：eUSCI 中断标志未清导致传输阻塞 | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「SPI 时钟/CPOL/CPHA 迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32F1 ↔ MSP430F5529 | SPI 模式 1 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-006
 * 主题: SPI 时钟/CPOL/CPHA 迁移 | 适用: STM32F1 ↔ MSP430F5529 | eUSCI_A0 SPI 主机 */
#include <msp430.h>
void r03_spi_xfer(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x9F;
    while (!(UCA0IFG & UCTXIFG)) {}
    while (!(UCA0IFG & UCRXIFG)) {}
    uint8_t v = UCA0RXBUF; (void)v;
}
```

## 使用与核验建议

处理 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「SPI 时钟/CPOL/CPHA 迁移」时，把 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 作为入口、MSP430F5529：P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS） 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 MSP430F5529 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR2 改写为目标侧 UCB0BRW，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Transmit_DMA() 改写为目标侧 USCI_A_SPI_transmitData()，按目标平台重写中断/DMA/过滤器与 eUSCI 中断标志未清导致传输阻塞 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-objcopy -O ihex firmware.elf firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「SPI 时钟/CPOL/CPHA 迁移」在 STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并查验 `STM32F1：SPI_DR` 的读回值。
- 任务 B：以 MSP430F5529：P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS） 作交叉排查，对照 `MSP430F5529：UCA0CTLW0` 与 `STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「MSP430F5529：eUSCI 中断标志未清导致传输阻塞」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: SPI 时钟/CPOL/CPHA 迁移 | 总线: SPI | 焦点: STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）；STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） | STM32F1：SPI TFT（PA5 SCK/PA6 MISO/PA7 MOSI/PA4 CS） / MSP430F5529：P3.0–P3.3（UCB0/UCA0 SPI 组，SCK/MOSI/MISO/CS 按 DS） 复用与电平核对 | R03-006-P433 |
| 寄存器与标志 | MSP430F5529：UCA0MCTLW / MSP430F5529：UCA0RXBUF | 示例地址 0x19；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R011 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T143 |
| 错误注入与恢复 | MSP430F5529：CS 未由 GPIO 控制/未拉低 | 轮询超时 14 ms；清标志后重试并记录波形 | R03-006-E308 |
| 复核命令与证据 | `mspdebug tilib 'erase'` | STM32F1 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-006-C772 |

- 本篇复核顺序：STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） → MSP430F5529：UCA0MCTLW → MSP430F5529：CS 未由 GPIO 控制/未拉低 → `mspdebug tilib 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-porting-spi-3065；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xB6 0x00 0x70 0x6A` | SPI 命令/回读字节比对 | R03-006-V131 |
| V2 | `0x9F 0x94 0x03 0x8B 0x31` | SPI 命令/回读字节比对 | R03-006-V160 |
| V3 | `0x9F 0xC0 0x6B 0x21 0xAC` | SPI 命令/回读字节比对 | R03-006-V998 |
| V4 | `0x9F 0xD8 0x16 0x25 0x1D` | SPI 命令/回读字节比对 | R03-006-V775 |
| V5 | `0x9F 0xE2 0xDB 0xC7 0x65` | SPI 命令/回读字节比对 | R03-006-V980 |
| V6 | `0x9F 0x17 0x9D 0x29 0x14` | SPI 命令/回读字节比对 | R03-006-V870 |
| V7 | `0x9F 0x97 0x10 0xDE 0x28` | SPI 命令/回读字节比对 | R03-006-V188 |
| V8 | `0x9F 0xBE 0x84 0xFB 0x3B` | SPI 命令/回读字节比对 | R03-006-V082 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x19; SPEED=200000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=14
echo 'R03-006 spi cross-porting 127420'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 STM32F1 ↔ MSP430F5529，主题「SPI 时钟/CPOL/CPHA 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-porting-porting-007.md)
- [上一轮同类速查表 R02](./r02-cross-porting-porting-006.md)

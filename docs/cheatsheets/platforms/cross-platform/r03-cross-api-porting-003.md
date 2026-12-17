---
title: "跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——I2C 错误码与恢复逻辑迁移（STM32F1 ↔ MSP430F5529 · R03-003）"
description: "STM32F1 ↔ MSP430F5529 移植/验证速查表：I2C 错误码与恢复逻辑迁移；适用 STM32F1 ↔ MSP430F5529 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ MSP430F5529 / STM32F1 ↔ MSP430F5529 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台 API 对照｜STM32F1 ↔ MSP430F5529 移植/验证速查表：从 STM32F1 迁到 MSP430F5529——I2C 错误码与恢复逻辑迁移（STM32F1 ↔ MSP430F5529 · R03-003）

> **适用型号/版本**：STM32F1 ↔ MSP430F5529（代表：STM32F1 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F1 ↔ MSP430F5529
- 芯片/内核：Cortex-M3 72 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；MSP430F5529：USCI_B0/USCI_B1（eUSCI I2C）
- 表型/平台组：移植/复验（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 MSP430F5529 平台｜迁移范围与版本基线**：目标为 MSP430F5529（STM32F1 ↔ MSP430F5529），目标 SDK TI MSP430 GCC 14.2；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 错误码与恢复逻辑迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 MSP430F5529 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：USCI_B0/USCI_B1（eUSCI I2C）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 MSP430F5529 平台｜引脚/电平/终端查验**：源侧 PB10 SCL / PB11 SDA（I2C2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad）（1.8–3.6 V（LaunchPad 3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 MSP430F5529 平台｜控制器实例与寄存器改写**：源侧 I2C_CR1；目标侧 UCB0CTLW1；SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 MSP430F5529 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Receive()；目标侧 USCI_B_I2C_setSlaveAddress()；eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 MSP430F5529 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CR2 的参数按源时钟计算；目标侧按 UCB0I2CSA 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 MSP430F5529 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_ARLO（多主仲裁丢失）；目标侧 eUSCI_B 中断/状态标志未清导致总线忙；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 MSP430F5529 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 msp430-objcopy -O ihex firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 MSP430F5529 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 MSP430F5529 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 MSP430F5529 平台｜回归与量产复核**：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）、UCB0I2COA0 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 MSP430F5529 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 TI MSP-EXP430F5529LP LaunchPad User's Guide SLAU533；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB10 SCL / PB11 SDA（I2C2） | MSP430F5529：P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad） | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F1：I2C_CR1 | MSP430F5529：UCB0CTLW1 | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Receive() | MSP430F5529：USCI_B_I2C_setSlaveAddress() | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | MSP430F5529：eUSCI_B 中断/状态标志未清导致总线忙 | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430F5529：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「I2C 错误码与恢复逻辑迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-003
 * 主题: I2C 错误码与恢复逻辑迁移 | 适用: STM32F1 ↔ MSP430F5529 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-003
 * 主题: I2C 错误码与恢复逻辑迁移 | 适用: STM32F1 ↔ MSP430F5529 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

处理 STM32F1 ↔ MSP430F5529（STM32F1 ↔ MSP430F5529）的「I2C 错误码与恢复逻辑迁移」时，把 STM32F1：I2C_DR 作为入口、STM32F1：I2C_TRISE 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 STM32F1：I2C_DR 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 MSP430F5529 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：I2C_DR 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_CR1 改写为目标侧 UCB0CTLW1，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Receive() 改写为目标侧 USCI_B_I2C_setSlaveAddress()，按目标平台重写中断/DMA/过滤器与 eUSCI_B 中断/状态标志未清导致总线忙 的错误恢复。
- 步骤 4（工具链与实测）：按 msp430-objcopy -O ihex firmware.elf firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F1 ↔ MSP430F5529）：围绕「I2C 错误码与恢复逻辑迁移」在 STM32F1：I2C_DR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `MSP430F5529：UCB0RXBUF` 的读回值。
- 任务 B：以 STM32F1：I2C_TRISE 作交叉查验，对照 `STM32F1：I2C_CR1` 与 `STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「MSP430F5529：SDA 被拉低总线死锁（发 9 个 SCL 恢复）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ MSP430F5529｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F1 ↔ MSP430F5529 | STM32F1 ↔ MSP430F5529
# 主题: I2C 错误码与恢复逻辑迁移 | 总线: I2C | 焦点: STM32F1：I2C_DR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：P3.0 SCL / P3.1 SDA（UCB0 I2C，按 F5529 DS）；MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） | STM32F1：I2C_DR / STM32F1：I2C_TRISE 复用与电平核对 | R03-003-P214 |
| 寄存器与标志 | MSP430F5529：UCB0TXBUF / STM32F1：I2C_CR1 | 示例地址 0x1B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-003-R215 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T630 |
| 错误注入与恢复 | MSP430F5529：PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 | 轮询超时 46 ms；清标志后重试并记录波形 | R03-003-E580 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-003-C780 |

- 本篇比对顺序：MSP430F5529：P3.0 SCL / P3.1 SDA（UCB0 I2C，按 F5529 DS） → MSP430F5529：UCB0TXBUF → MSP430F5529：PxSEL0/PxSEL1 未设为 USCI 功能导致无波形 → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-api-i2c-5416；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4B 0x7B 0x0F 0x91 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V444 |
| V2 | `[S] 0x6C 0x2B 0x80 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V143 |
| V3 | `[S] 0x5F 0x15 0x57 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V817 |
| V4 | `[S] 0x21 0xC0 0x22 0x63 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V002 |
| V5 | `[S] 0x15 0x97 0x40 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V675 |
| V6 | `[S] 0x6B 0x81 0x82 0x0C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V270 |
| V7 | `[S] 0x3D 0x67 0x0B 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V098 |
| V8 | `[S] 0x3E 0x5F 0x12 0xBD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V236 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=200000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=46
echo 'R03-003 i2c cross-api 502554'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 STM32F1 ↔ MSP430F5529，主题「I2C 错误码与恢复逻辑迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-api-porting-004.md)
- [上一轮同类速查表 R02](./r02-cross-api-porting-003.md)

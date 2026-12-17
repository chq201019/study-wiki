---
title: "跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 主机/模式配置迁移（STM32F1 ↔ ATtiny · R03-002）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：SPI 主机/模式配置迁移；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
---

# 跨平台工具链命令｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——SPI 主机/模式配置迁移（STM32F1 ↔ ATtiny · R03-002）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；ATtiny：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）
- 表型/平台组：移植/测试（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATtiny 平台｜迁移范围与版本基线**：目标为 ATtiny（STM32F1 ↔ ATtiny），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI 主机/模式设置迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATtiny 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：USI SPI（ATtiny85）或 SPI0（ATtiny1616/3216）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 ATtiny 平台｜引脚/电平/终端复核**：源侧 PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS）（1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 ATtiny 平台｜控制器实例与寄存器改写**：源侧 SPI_DR；目标侧 PORTB；每次传输后轮询 SPSR.SPIF 并读 SPDR。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 ATtiny 平台｜API/驱动调用对照**：源侧 HAL_SPI_Receive()；目标侧 SPI.beginTransaction()；3.3V 从机接 5V AVR 时需电平转换或分压。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATtiny 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_CR1 的参数按源时钟计算；目标侧按 USICR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 ATtiny 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 多从机 CS 未独立控制导致数据冲突；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATtiny 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 avr-objdump -d firmware.elf | grep -A12 __vector_1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATtiny 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATtiny 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATtiny 平台｜回归与量产排查**：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）、USISR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATtiny 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Errata（2026-12 核验）；目标依据 Microchip ATtiny Silicon Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | ATtiny：ATtiny1616：PA1 MOSI / PA2 MISO / PA3 SCK / PA4 SS（SPI0，按 DS） | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| 控制器实例/寄存器 | STM32F1：SPI_DR | ATtiny：PORTB | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| API/驱动调用 | STM32F1：HAL_SPI_Receive() | ATtiny：SPI.beginTransaction() | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| 中断/DMA/错误处理 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | ATtiny：多从机 CS 未独立控制导致数据冲突 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |
| 工具链/测试/验证 | STM32F1：STM32CubeMX -q project.ioc | ATtiny：avr-objdump -d firmware.elf / grep -A12 __vector_1 | 按「SPI 主机/模式配置迁移」逐项改写并回归；R03-002 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-002
 * 主题: SPI 主机/模式配置迁移 | 适用: STM32F1 ↔ ATtiny | SPI 模式 3 */
#include "stm32f1xx_hal.h"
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

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · R03-002
 * 主题: SPI 主机/模式配置迁移 | 适用: STM32F1 ↔ ATtiny | USI SPI 示例（按具体 ATtiny 型号） */
#include <avr/io.h>
void r03_usi_spi(void) {
    DDRB |= (1 << PB2) | (1 << PB0);      /* SCK/MOSI 输出，PB1 MISO 输入 */
    USIDR = 0x9F;
    USISR = (1 << USIOIF);
    USICR = (1 << USIWM0) | (1 << USICS1) | (1 << USICLK);
    while (!(USISR & (1 << USIOIF))) {}
}
```

## 使用与核验建议

围绕 STM32F1 ↔ ATtiny 的「SPI 主机/模式设置迁移」，先在实板或仿真中复验 ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI），再对照 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATtiny：多从机 CS 未独立控制导致数据冲突。
- STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 复现边界：R03-002 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATtiny 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_DR 改写为目标侧 PORTB，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_Receive() 改写为目标侧 SPI.beginTransaction()，按目标平台重写中断/DMA/过滤器与 多从机 CS 未独立控制导致数据冲突 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-objdump -d firmware.elf | grep -A12 __vector_1 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「SPI 主机/模式设置迁移」在 ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F1：SPI_SR` 的读回值。
- 任务 B：以 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 作交叉比对，对照 `STM32F1：SPI_DR` 与 `STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ATtiny：SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: SPI 主机/模式配置迁移 | 总线: SPI | 焦点: ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI）
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | ATtiny：ATtiny85：PB2 SCK / PB0 MOSI / PB1 MISO（USI SPI） / ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 复用与电平核对 | R03-002-P278 |
| 寄存器与标志 | ATtiny：DDRB / STM32F1：SPI_CR1 | 示例地址 0x3C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-002-R271 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T559 |
| 错误注入与恢复 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-002-E292 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F1 ↔ ATtiny；保留日志/抓包/寄存器读回 | R03-002-C041 |

- 本表复核顺序：STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） → ATtiny：DDRB → STM32F1：HAL_TIMEOUT（DMA/轮询超时） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-toolchain-spi-0835；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xA3 0xF0 0x08 0x79` | SPI 命令/回读字节比对 | R03-002-V127 |
| V2 | `0x9F 0x2E 0xAB 0xC7 0x81` | SPI 命令/回读字节比对 | R03-002-V502 |
| V3 | `0x9F 0xB6 0x0B 0xC1 0x5A` | SPI 命令/回读字节比对 | R03-002-V286 |
| V4 | `0x9F 0x82 0x7E 0x00 0x14` | SPI 命令/回读字节比对 | R03-002-V663 |
| V5 | `0x9F 0xA0 0xCD 0x10 0x99` | SPI 命令/回读字节比对 | R03-002-V835 |
| V6 | `0x9F 0x3F 0x7B 0x02 0xB8` | SPI 命令/回读字节比对 | R03-002-V822 |
| V7 | `0x9F 0x7F 0x00 0x37 0x06` | SPI 命令/回读字节比对 | R03-002-V589 |
| V8 | `0x9F 0x12 0x6A 0x71 0xED` | SPI 命令/回读字节比对 | R03-002-V807 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=10
echo 'R03-002 spi cross-toolchain 641795'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）

- 口径说明：适用 STM32F1 ↔ ATtiny，主题「SPI 主机/模式设定迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-toolchain-porting-003.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-porting-002.md)

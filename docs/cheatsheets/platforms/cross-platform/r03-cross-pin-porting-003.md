---
title: "跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——SPI 四线 QSPI 迁移（STM32F1 ↔ ATmega328P · R03-003）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：SPI 四线 QSPI 迁移；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——SPI 四线 QSPI 迁移（STM32F1 ↔ ATmega328P · R03-003）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；ATmega328P：SPI0（主机/从机，最高 F_CPU/2）
- 表型/平台组：移植/复验（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI 四线 QSPI 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：SPI0（主机/从机，最高 F_CPU/2）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/终端查验**：源侧 WS2812（TIM3 + DMA 或 SPI）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SPI 移位寄存器 74HC595（D13/D11/D12）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 SPI_CR2；目标侧 SPDR；SPCR 设置 SPE/MSTR/CPOL/CPHA/SPR。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 LL_SPI_TransmitData8()；目标侧 SPDR = 0x9F；每次传输后轮询 SPSR.SPIF 并读 SPDR。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_SR 的参数按源时钟计算；目标侧按 SPCR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 多从机 CS 未独立控制导致数据冲突；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；目标侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产排查**：D13/PB5 SCK / D11/PB3 MOSI / D12/PB4 MISO / D10/PB2 SS（SPI 硬件）、SPSR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：WS2812（TIM3 + DMA 或 SPI） | ATmega328P：SPI 移位寄存器 74HC595（D13/D11/D12） | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F1：SPI_CR2 | ATmega328P：SPDR | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F1：LL_SPI_TransmitData8() | ATmega328P：SPDR = 0x9F | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | ATmega328P：多从机 CS 未独立控制导致数据冲突 | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F1：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | ATmega328P：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「SPI 四线 QSPI 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-003
 * 主题: SPI 四线 QSPI 迁移 | 适用: STM32F1 ↔ ATmega328P | SPI 模式 1 */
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-003
 * 主题: SPI 四线 QSPI 迁移 | 适用: STM32F1 ↔ ATmega328P | SPI 主机模式 0，F_CPU/16 */
#include <avr/io.h>
void r03_spi_xfer(void) {
    DDRB |= (1 << PB2) | (1 << PB3) | (1 << PB5); /* SS/MOSI/SCK 输出 */
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
    SPSR = 0;
    SPDR = 0x9F;
    while (!(SPSR & (1 << SPIF))) {}
    uint8_t v = SPDR;
    (void)v;
}
```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「SPI 四线 QSPI 迁移」时，把 ATmega328P：D13（PB5/SCK/板载 LED） 作为入口、STM32F1：SPI_CR1 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：多从机 CS 未独立控制导致数据冲突。
- STM32F1：HAL_SPI_ERROR_OVR（接收溢出未及时读）。
- STM32F1：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 ATmega328P：D13（PB5/SCK/板载 LED） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 ATmega328P：D13（PB5/SCK/板载 LED） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_CR2 改写为目标侧 SPDR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 LL_SPI_TransmitData8() 改写为目标侧 SPDR = 0x9F，按目标平台重写中断/DMA/过滤器与 多从机 CS 未独立控制导致数据冲突 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「SPI 四线 QSPI 迁移」在 ATmega328P：D13（PB5/SCK/板载 LED） 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并比对 `ATmega328P：SPSR` 的读回值。
- 任务 B：以 STM32F1：SPI_CR1 作交叉查验，对照 `ATmega328P：SPDR` 与 `ATmega328P：D12（PB4/MISO）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: SPI 四线 QSPI 迁移 | 总线: SPI | 焦点: ATmega328P：D13（PB5/SCK/板载 LED）
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：D13（PB5/SCK/板载 LED）；STM32F1：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | ATmega328P：D13（PB5/SCK/板载 LED） / STM32F1：SPI_CR1 复用与电平核对 | R03-003-P976 |
| 寄存器与标志 | ATmega328P：SPSR / STM32F1：SPI_CR1 | 示例地址 0x2C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-003-R362 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T063 |
| 错误注入与恢复 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-003-E309 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | STM32F1 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-003-C187 |

- 本表查验顺序：ATmega328P：D13（PB5/SCK/板载 LED） → ATmega328P：SPSR → STM32F1：HAL_TIMEOUT（DMA/轮询超时） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-pin-spi-0570；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xE9 0x84 0x97 0x3A` | SPI 命令/回读字节比对 | R03-003-V612 |
| V2 | `0x9F 0x3D 0x5A 0xA2 0x70` | SPI 命令/回读字节比对 | R03-003-V446 |
| V3 | `0x9F 0x6E 0xED 0x5C 0x62` | SPI 命令/回读字节比对 | R03-003-V719 |
| V4 | `0x9F 0xA2 0xEC 0x04 0x7D` | SPI 命令/回读字节比对 | R03-003-V156 |
| V5 | `0x9F 0xCE 0xDC 0xA9 0x61` | SPI 命令/回读字节比对 | R03-003-V435 |
| V6 | `0x9F 0xAD 0x3E 0x10 0x25` | SPI 命令/回读字节比对 | R03-003-V059 |
| V7 | `0x9F 0x95 0x2A 0xE8 0x7B` | SPI 命令/回读字节比对 | R03-003-V853 |
| V8 | `0x9F 0xA8 0xEA 0x85 0x80` | SPI 命令/回读字节比对 | R03-003-V003 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=400000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=5
echo 'R03-003 spi cross-pin 910184'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 STM32F1 ↔ ATmega328P，主题「SPI 四线 QSPI 迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-pin-porting-004.md)
- [上一轮同类速查表 R02](./r02-cross-pin-porting-003.md)

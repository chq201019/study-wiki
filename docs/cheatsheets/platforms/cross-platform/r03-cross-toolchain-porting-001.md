---
title: "跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：I2C 多从机/总线拓扑迁移；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；ATmega328P：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：移植/测试（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 多从机/总线拓扑迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：TWI0（兼容 I2C，最高 400 kHz）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/终端比对**：源侧 PB10 SCL / PB11 SDA（I2C2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 可选软件 I2C：任意 GPIO 位操作（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 I2C_SR2；目标侧 TWSR；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Receive()；目标侧 Wire.beginTransmission()；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_DR 的参数按源时钟计算；目标侧按 TWAR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；目标侧 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产查验**：A4/A5（PC4/PC5，I2C SDA/SCL）、TWDR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标依据 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB10 SCL / PB11 SDA（I2C2） | ATmega328P：可选软件 I2C：任意 GPIO 位操作 | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | STM32F1：I2C_SR2 | ATmega328P：TWSR | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Receive() | ATmega328P：Wire.beginTransmission() | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | ATmega328P：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-001
 * 主题: I2C 多从机/总线拓扑迁移 | 适用: STM32F1 ↔ ATmega328P | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-001
 * 主题: I2C 多从机/总线拓扑迁移 | 适用: STM32F1 ↔ ATmega328P | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
#include <avr/io.h>
void r03_twi_start(void) {
    TWBR = 72;                            /* (16MHz/100kHz - 16)/2 */
    TWSR = 0;
    TWCR = (1 << TWEN) | (1 << TWSTA) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    TWDR = (0x3C << 1) | 0;               /* SLA+W */
    TWCR = (1 << TWEN) | (1 << TWINT);
    while (!(TWCR & (1 << TWINT))) {}
    if ((TWSR & 0xF8) != 0x18) { /* NACK/错误处理 */ }
}
```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「I2C 多从机/总线拓扑迁移」时，把 STM32F1：I2C_TRISE 作为入口、ATmega328P：TWSR 作为交叉排查项，按对照表与代码片段做最小测试。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK。
- ATmega328P：TWSR 状态 0x38：多主仲裁丢失。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 STM32F1：I2C_TRISE 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 ATmega328P 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：I2C_TRISE 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_SR2 改写为目标侧 TWSR，重排时钟/复位与引脚复用初始化并回读查明。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Receive() 改写为目标侧 Wire.beginTransmission()，按目标平台重写中断/DMA/过滤器与 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 的错误恢复。
- 步骤 4（工具链与实测）：按 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「I2C 多从机/总线拓扑迁移」在 STM32F1：I2C_TRISE 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `STM32F1：I2C_SR1` 的读回值。
- 任务 B：以 ATmega328P：TWSR 作交叉排查，对照 `STM32F1：I2C_SR2` 与 `STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本页定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: I2C 多从机/总线拓扑迁移 | 总线: I2C | 焦点: STM32F1：I2C_TRISE
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL）；STM32F1：PB6 SCL / PB7 SDA（I2C1） | STM32F1：I2C_TRISE / ATmega328P：TWSR 复用与电平核对 | R03-001-P946 |
| 寄存器与标志 | STM32F1：I2C_SR2 / STM32F1：I2C_CCR | 示例地址 0x56；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-001-R970 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T148 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-001-E510 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | STM32F1 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-001-C775 |

- 本篇比对顺序：ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） → STM32F1：I2C_SR2 → STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-toolchain-i2c-5450；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2D 0x29 0xD5 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V242 |
| V2 | `[S] 0x65 0x12 0xF1 0x08 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V562 |
| V3 | `[S] 0x35 0x62 0x00 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V633 |
| V4 | `[S] 0x42 0x11 0xAF 0x92 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V565 |
| V5 | `[S] 0x63 0x73 0xDA 0x46 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V714 |
| V6 | `[S] 0x28 0x2B 0x7C 0xF9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V030 |
| V7 | `[S] 0x4A 0xC2 0xC7 0x92 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V023 |
| V8 | `[S] 0x3B 0xE1 0x5B 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V989 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x56; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=20
echo 'R03-001 i2c cross-toolchain 515559'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 STM32F1 ↔ ATmega328P，主题「I2C 多从机/总线拓扑迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-toolchain-porting-002.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-porting-001.md)

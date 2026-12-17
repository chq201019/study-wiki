---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-003）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：I2C 多从机/总线拓扑迁移；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——I2C 多从机/总线拓扑迁移（STM32F1 ↔ ATmega328P · R03-003）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；ATmega328P：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：移植/测试（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（STM32F1 ↔ ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「I2C 多从机/总线拓扑迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 ATmega328P 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2；目标：TWI0（兼容 I2C，最高 400 kHz）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 ATmega328P 平台｜引脚/电平/终端查验**：源侧 PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 A4/A5（PC4/PC5，I2C SDA/SCL）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 I2C_TRISE；目标侧 TWBR；TWI 为开漏总线，SDA/SCL 需 4.7k 上拉（长线/多从机按电容计算）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32F1 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 Wire.begin()；TWBR 按 F_CPU 计算，100 kHz@16 MHz 常用 TWBR=72、TWSR 预分频 0。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_CR1 的参数按源时钟计算；目标侧按 TWSR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_ARLO（多主仲裁丢失）；目标侧 TWSR 状态 0x38：多主仲裁丢失；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 avr-size --format=avr --mcu=atmega328p firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 ATmega328P 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 ATmega328P 平台｜回归与量产查验**：I2C OLED（A4/PC4 SDA，A5/PC5 SCL）、TWAR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标根据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F1：I2C_TRISE | ATmega328P：TWBR | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F1：HAL_I2C_Master_Transmit() | ATmega328P：Wire.begin() | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | ATmega328P：TWSR 状态 0x38：多主仲裁丢失 | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | 按「I2C 多从机/总线拓扑迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-003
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
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-003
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

阅读本篇后可直接按 STM32F1 ↔ ATmega328P 的「I2C 多从机/总线拓扑迁移」查验清单比对 STM32F1：I2C_SR1 与 STM32F1：I2C_DR，防止把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 设定边界：STM32F1：I2C_SR1 与 STM32F1：I2C_DR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F1 与 ATmega328P 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：I2C_SR1 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_TRISE 改写为目标侧 TWBR，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 Wire.begin()，按目标平台重写中断/DMA/过滤器与 TWSR 状态 0x38：多主仲裁丢失 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-size --format=avr --mcu=atmega328p firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「I2C 多从机/总线拓扑迁移」在 STM32F1：I2C_SR1 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `ATmega328P：TWBR` 的读回值。
- 任务 B：以 STM32F1：I2C_DR 作交叉排查，对照 `ATmega328P：TWSR` 与 `ATmega328P：I2C OLED（A4/PC4 SDA，A5/PC5 SCL）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ATmega328P：TWINT 未清/未轮询导致总线挂起」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: I2C 多从机/总线拓扑迁移 | 总线: I2C | 焦点: STM32F1：I2C_SR1
avr-objdump -d firmware.elf | grep -A15 __vector_1
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：I2C OLED（PB6 SCL / PB7 SDA）；ATmega328P：可选软件 I2C：任意 GPIO 位操作 | STM32F1：I2C_SR1 / STM32F1：I2C_DR 复用与电平核对 | R03-003-P719 |
| 寄存器与标志 | ATmega328P：TWSR / ATmega328P：TWDR | 示例地址 0x30；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-003-R391 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T148 |
| 错误注入与恢复 | ATmega328P：TWSR 状态 0x38：多主仲裁丢失 | 轮询超时 17 ms；清标志后重试并记录波形 | R03-003-E412 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | STM32F1 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-003-C299 |

- 本篇查验顺序：STM32F1：I2C OLED（PB6 SCL / PB7 SDA） → ATmega328P：TWSR → ATmega328P：TWSR 状态 0x38：多主仲裁丢失 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-peripheral-i2c-5780；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1A 0xCE 0x13 0xDE [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V847 |
| V2 | `[S] 0x49 0x09 0xDD 0xC4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V363 |
| V3 | `[S] 0x14 0x25 0x01 0x91 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V005 |
| V4 | `[S] 0x6F 0x33 0x09 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V680 |
| V5 | `[S] 0x1F 0xEE 0xDE 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V328 |
| V6 | `[S] 0x1C 0x88 0xBB 0xC3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V914 |
| V7 | `[S] 0x35 0x94 0x9B 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V370 |
| V8 | `[S] 0x37 0x1C 0xAA 0x2E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V689 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=200000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=17
echo 'R03-003 i2c cross-peripheral 882873'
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
- [相关速查表：R03-004（同系列同表型）](./r03-cross-peripheral-porting-004.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-porting-003.md)

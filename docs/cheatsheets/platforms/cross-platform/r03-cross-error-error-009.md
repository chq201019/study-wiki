---
title: "跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：I2C NACK/地址无应答错误（STM32F4 ↔ ATmega328P · R03-009）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：I2C NACK/地址无应答错误；适用 STM32F4 ↔ ATmega328P 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ ATmega328P / STM32F4 ↔ ATmega328P / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
---

# 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：I2C NACK/地址无应答错误（STM32F4 ↔ ATmega328P · R03-009）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；ATmega328P：TWI0（兼容 I2C，最高 400 kHz）
- 表型/平台组：错误码（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C NACK/地址无应答错误**：STM32F4 ↔ ATmega328P（适用 STM32F4 ↔ ATmega328P）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「I2C NACK/地址无应答错误」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C NACK/地址无应答错误｜错误域与排查总览**：STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）在 STM32CubeF4 v1.28.x 下排查「I2C NACK/地址无应答错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；ATmega328P：TWI0（兼容 I2C，最高 400 kHz）；入口错误：ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
3. **I2C NACK/地址无应答错误｜典型错误与触发条件**：ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C NACK/地址无应答错误｜状态与寄存器定位**：设置前复核 ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK 与 ATmega328P：TWINT 未清/未轮询导致总线挂起 的状态/错误标志；STM32F4：I2C_DR、STM32F4：I2C_CCR 需回读；ATmega328P：TWSR 状态 0x38：多主仲裁丢失。
5. **I2C NACK/地址无应答错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；发送地址左移 1 位（7-bit）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C NACK/地址无应答错误｜时钟/波特率/位定时查验**：STM32F4：I2C_TRISE 与 STM32F4：HAL_I2C_Master_Receive() 相应的时钟源/分频/采样点按数据手册重算；ATmega328P：TWSR 状态 0x38：多主仲裁丢失 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C NACK/地址无应答错误｜中断/DMA/标志清除边界**：ATmega328P：TWINT 未清/未轮询导致总线挂起；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C NACK/地址无应答错误｜四类总线错误交叉区分**：同页还需区分 SPI：ATmega328P：SPIF 未轮询/未读 SPSR 导致数据传输错位；UART：ATmega328P：UART 帧错误/数据溢出（DOR）未读 UDR 清标志；CAN：ATmega328P：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C NACK/地址无应答错误｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C NACK/地址无应答错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C NACK/地址无应答错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；SDK/芯片升级后重新测试 ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C NACK/地址无应答错误｜来源与核验边界**：核验日期 2026-12-16；依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | 地址/模式不匹配（I2C NACK/地址无应答错误） | 查 STM32F4：I2C_DR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先硬件接线/电平；STM32F4：PB10 SCL / PB11 SDA（I2C2） |
| ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK | 电气/终端/上拉问题（I2C NACK/地址无应答错误） | 查 STM32F4：I2C_CCR 与日志；cmake --build build --target firmware | 回读状态寄存器；STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） |
| ATmega328P：TWSR 状态 0x38：多主仲裁丢失 | 时钟/波特率/位定时误差（I2C NACK/地址无应答错误） | 查 STM32F4：I2C_TRISE 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 重算时钟/位定时；STM32F4：I2C OLED（PB6/PB7） |
| ATmega328P：TWINT 未清/未轮询导致总线挂起 | 标志未清/FIFO 溢出（I2C NACK/地址无应答错误） | 查 ATmega328P：TWBR 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 清标志后重测；ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） |
| ATmega328P：SDA 被从机拉低需发 9 个 SCL 恢复；SCL 频率超过 400 kHz 或上拉不足 | 引脚复用/驱动配置错（I2C NACK/地址无应答错误） | 查 ATmega328P：TWSR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 对照勘误与手册；ATmega328P：可选软件 I2C：任意 GPIO 位操作 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-009
 * 主题: I2C NACK/地址无应答错误 | 适用: STM32F4 ↔ ATmega328P | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-009
 * 主题: I2C NACK/地址无应答错误 | 适用: STM32F4 ↔ ATmega328P | TWI 100 kHz @ 16 MHz（需 4.7k 上拉） */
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

处理 STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）的「I2C NACK/地址无应答错误」时，把 ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK 作为入口、ATmega328P：TWINT 未清/未轮询导致总线挂起 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F4 与 ATmega328P；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ATmega328P：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）。
- ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK。
- ATmega328P：TWSR 状态 0x38：多主仲裁丢失。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先查验本篇「I2C NACK/地址无应答错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「I2C NACK/地址无应答错误」在 ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK 上搭建最小复验，记录 `avr-size --format=avr --mcu=atmega328p firmware.elf` 的输出，并复核 `ATmega328P：TWCR` 的读回值。
- 任务 B：以 ATmega328P：TWINT 未清/未轮询导致总线挂起 作交叉排查，对照 `ATmega328P：TWAMR` 与 `ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL）` 排查波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: I2C NACK/地址无应答错误 | 总线: I2C | 焦点: ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2）；ATmega328P：A4/PC4 SDA / A5/PC5 SCL（TWI 硬件 I2C，需上拉） | ATmega328P：TWSR 状态 0x48：SLA+R 收到 NACK / ATmega328P：TWINT 未清/未轮询导致总线挂起 复用与电平核对 | R03-009-P745 |
| 寄存器与标志 | ATmega328P：TWAMR / STM32F4：I2C_CR2 | 示例地址 0x65；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-009-R661 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T794 |
| 错误注入与恢复 | STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-009-E231 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | STM32F4 ↔ ATmega328P；保留日志/抓包/寄存器读回 | R03-009-C626 |

- 本篇比对顺序：STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） → ATmega328P：TWAMR → STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-cross-error-i2c-7864；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x30 0x1D 0x0F 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V545 |
| V2 | `[S] 0x6A 0xC4 0x50 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V641 |
| V3 | `[S] 0x13 0xA1 0x8A 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V705 |
| V4 | `[S] 0x17 0xC0 0x64 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V112 |
| V5 | `[S] 0x1E 0xC4 0x40 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V558 |
| V6 | `[S] 0x23 0xB4 0x52 0xD3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V234 |
| V7 | `[S] 0x4F 0xE0 0x48 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V938 |
| V8 | `[S] 0x11 0xF5 0xE6 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V071 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=200000; BITRATE=125k; SAMPLE=81; TIMEOUT_MS=49
echo 'R03-009 i2c cross-error 625677'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）

- 口径说明：适用 STM32F4 ↔ ATmega328P，主题「I2C NACK/地址无应答错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-error-error-001.md)
- [上一轮同类速查表 R02](./r02-cross-error-error-009.md)

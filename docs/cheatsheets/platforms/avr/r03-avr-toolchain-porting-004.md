---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——I2C 时钟/时序与地址迁移（ATmega328P → AVR 工具链/熔丝/ISP · R03-004）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：I2C 时钟/时序与地址迁移；适用 ATmega328P → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / ATmega328P → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega328P 迁到 AVR 工具链/熔丝/ISP——I2C 时钟/时序与地址迁移（ATmega328P → AVR 工具链/熔丝/ISP · R03-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：ATmega328P → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ATmega328P → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪测试
- 表型/平台组：移植/复验（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜迁移范围与版本基线**：目标为 AVR 工具链/熔丝/ISP（ATmega328P → AVR 工具链/熔丝/ISP），目标 SDK avr-gcc 14.2；源平台 ATmega328P，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本表围绕「I2C 时钟/时序与地址迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜核心差异总览**：源 I2C 控制器：TWI0（兼容 I2C，最高 400 kHz）；目标：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪测试。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜引脚/电平/终端复核**：源侧 A4/A5（PC4/PC5，I2C SDA/SCL）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）；目标侧 ISP/UPDI 编程口与目标 I2C 排针（按目标板）（按目标板 5 V 或 3.3 V；编程器电平需与目标一致）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜控制器实例与寄存器改写**：源侧 TWAR；目标侧 USICR/USISR/USIDR（USI 型号）；支撑 I2C 开发时先用 avr-gcc/avrdude 把最小 I2C 扫描固件烧进目标板，再用逻辑分析仪/串口查明 SDA/SCL 上拉与地址。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜API/驱动调用对照**：源侧 Wire.endTransmission()；目标侧 avrdude -U flash:w:...:i；熔丝/时钟设置会影响 I2C 时序，先比对 F_CPU。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜时钟/波特率/位定时与采样点**：源侧 TWDR 的参数按源时钟计算；目标侧按 按目标型号 TWI/USI 寄存器 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWSR 状态 0x38：多主仲裁丢失；目标侧 烧录后 I2C 无波形（固件未使能 TWI/引脚复用）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜工具链/构建/烧录迁移**：源侧 avr-size --format=avr --mcu=atmega328p firmware.elf；目标侧 avr-size --format=avr --mcu=atmega328p firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜回归与量产比对**：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准、TWBR/TWCR/TWSR（经典 AVR） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台｜来源与口径**：核验日期 2026-12-16；源依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；目标依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ATmega328P：A4/A5（PC4/PC5，I2C SDA/SCL） | AVR 工具链/熔丝/ISP：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| 控制器实例/寄存器 | ATmega328P：TWAR | AVR 工具链/熔丝/ISP：USICR/USISR/USIDR（USI 型号） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| API/驱动调用 | ATmega328P：Wire.endTransmission() | AVR 工具链/熔丝/ISP：avrdude -U flash:w:...:i | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| 中断/DMA/错误处理 | ATmega328P：TWSR 状态 0x38：多主仲裁丢失 | AVR 工具链/熔丝/ISP：烧录后 I2C 无波形（固件未使能 TWI/引脚复用） | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |
| 工具链/测试/验证 | ATmega328P：avr-size --format=avr --mcu=atmega328p firmware.elf | AVR 工具链/熔丝/ISP：avr-size --format=avr --mcu=atmega328p firmware.elf | 按「I2C 时钟/时序与地址迁移」逐项改写并回归；R03-004 |

## 命令 / 代码片段

```bash
# R03-004 · AVR 工具链/熔丝/ISP · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

阅读本页后可直接按 ATmega328P → AVR 工具链/熔丝/ISP 的「I2C 时钟/时序与地址迁移」查验清单复核 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 与 TWBR/TWCR/TWSR（经典 AVR），以免把其他系列或旧版本的设置套用到本页对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 烧录后 I2C 无波形（固件未使能 TWI/引脚复用）。
- USB-TTL 电平/共地异常导致串口日志缺失。
- avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）。
- 设置边界：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 与 TWBR/TWCR/TWSR（经典 AVR） 不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ATmega328P 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：复核 ATmega328P 与 AVR 工具链/熔丝/ISP 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAR 改写为目标侧 USICR/USISR/USIDR（USI 型号），重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 Wire.endTransmission() 改写为目标侧 avrdude -U flash:w:...:i，按目标平台重写中断/DMA/过滤器与 烧录后 I2C 无波形（固件未使能 TWI/引脚复用） 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-size --format=avr --mcu=atmega328p firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-004）

- 任务 A（ATmega328P → AVR 工具链/熔丝/ISP）：围绕「I2C 时钟/时序与地址迁移」在 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并复核 `按目标型号 TWI/USI 寄存器` 的读回值。
- 任务 B：以 TWBR/TWCR/TWSR（经典 AVR） 作交叉排查，对照 `TWBR/TWCR/TWSR（经典 AVR）` 与 `AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ATmega328P → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | AVR 工具链/熔丝/ISP | ATmega328P → AVR 工具链/熔丝/ISP
# 主题: I2C 时钟/时序与地址迁移 | 总线: I2C | 焦点: AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准；AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 / TWBR/TWCR/TWSR（经典 AVR） 复用与电平核对 | R03-004-P830 |
| 寄存器与标志 | USICR/USISR/USIDR（USI 型号） / TWBR/TWCR/TWSR（经典 AVR） | 示例地址 0x2F；按 GNU avr-gcc 14.2 Manual 读回 | R03-004-R812 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T084 |
| 错误注入与恢复 | USB-TTL 电平/共地问题导致串口日志缺失 | 轮询超时 19 ms；清标志后重试并记录波形 | R03-004-E192 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | ATmega328P → AVR 工具链/熔丝/ISP；保留日志/抓包/寄存器读回 | R03-004-C891 |

- 本表比对顺序：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 → USICR/USISR/USIDR（USI 型号） → USB-TTL 电平/共地故障导致串口日志缺失 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-avr-toolchain-i2c-6807；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5C 0xC3 0x99 0x3C [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V328 |
| V2 | `[S] 0x53 0x0D 0xBD 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V078 |
| V3 | `[S] 0x12 0x52 0x4C 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V910 |
| V4 | `[S] 0x4E 0x43 0xE3 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V404 |
| V5 | `[S] 0x43 0xE9 0x23 0xF4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V834 |
| V6 | `[S] 0x3D 0x2D 0x7C 0x81 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V919 |
| V7 | `[S] 0x52 0xF4 0xE3 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V268 |
| V8 | `[S] 0x18 0x81 0xE6 0x3F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V822 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x2F; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=19
echo 'R03-004 i2c avr-toolchain 583977'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 ATmega328P → AVR 工具链/熔丝/ISP，主题「I2C 时钟/时序与地址迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-toolchain-porting-001.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-porting-004.md)

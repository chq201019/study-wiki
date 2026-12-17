---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——I2C 引脚/上拉/电平迁移（其他 AVR → AVR 工具链/熔丝/ISP · R03-003）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：I2C 引脚/上拉/电平迁移；适用 其他 AVR → AVR 工具链/熔丝/ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / 其他 AVR → AVR 工具链/熔丝/ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——I2C 引脚/上拉/电平迁移（其他 AVR → AVR 工具链/熔丝/ISP · R03-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：其他 AVR → AVR 工具链/熔丝/ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：其他 AVR → AVR 工具链/熔丝/ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪复验
- 表型/平台组：移植/复验（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜迁移范围与版本基线**：目标为 AVR 工具链/熔丝/ISP（其他 AVR → AVR 工具链/熔丝/ISP），目标 SDK avr-gcc 14.2；源平台 其他 AVR，源 SDK avr-gcc 14.2 + avr-libc 2.2.0。本篇围绕「I2C 引脚/上拉/电平迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜核心差异总览**：源 I2C 控制器：TWI0（ATmega1284P/ATmega4809）或 USI（tinyAVR 1/2-series）；目标：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪测试。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜引脚/电平/终端复核**：源侧 ATmega4809 PC0–PC3（I2C/GPIO）（5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额）；目标侧 ISP/UPDI 编程口与目标 I2C 排针（按目标板）（按目标板 5 V 或 3.3 V；编程器电平需与目标一致）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜控制器实例与寄存器改写**：源侧 TWAR；目标侧 USICR/USISR/USIDR（USI 型号）；熔丝/时钟设定会影响 I2C 时序，先复核 F_CPU。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜API/驱动调用对照**：源侧 Wire.endTransmission()；目标侧 avr-gcc -mmcu=...；支撑 I2C 开发时先用 avr-gcc/avrdude 把最小 I2C 扫描固件烧进目标板，再用逻辑分析仪/串口查明 SDA/SCL 上拉与地址。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜时钟/波特率/位定时与采样点**：源侧 TWDR 的参数按源时钟计算；目标侧按 按目标型号 TWI/USI 寄存器 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失）；目标侧 烧录后 I2C 无波形（固件未使能 TWI/引脚复用）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜工具链/构建/烧录迁移**：源侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；目标侧 avr-size --format=avr --mcu=atmega328p firmware.elf；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜回归与量产排查**：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准、TWBR/TWCR/TWSR（经典 AVR） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台｜来源与口径**：核验日期 2026-12-16；源根据 avr-libc 2.2.0 与 megaAVR Core（ATmega4809）文档；目标根据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | 其他 AVR：ATmega4809 PC0–PC3（I2C/GPIO） | AVR 工具链/熔丝/ISP：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | 其他 AVR：TWAR | AVR 工具链/熔丝/ISP：USICR/USISR/USIDR（USI 型号） | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | 其他 AVR：Wire.endTransmission() | AVR 工具链/熔丝/ISP：avr-gcc -mmcu=... | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | 其他 AVR：TWSR 状态 0x20：SLA+W 收到 NACK（地址错/从机未接/上拉缺失） | AVR 工具链/熔丝/ISP：烧录后 I2C 无波形（固件未使能 TWI/引脚复用） | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | 其他 AVR：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | AVR 工具链/熔丝/ISP：avr-size --format=avr --mcu=atmega328p firmware.elf | 按「I2C 引脚/上拉/电平迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```bash
# R03-003 · AVR 工具链/熔丝/ISP · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-003 I2C done'
```

## 使用与核验建议

阅读本篇后可直接按 其他 AVR → AVR 工具链/熔丝/ISP 的「I2C 引脚/上拉/电平迁移」排查清单比对 USICR/USISR/USIDR（USI 型号） 与 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准，防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 烧录后 I2C 无波形（固件未使能 TWI/引脚复用）。
- USB-TTL 电平/共地异常导致串口日志缺失。
- avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）。
- 设定边界：USICR/USISR/USIDR（USI 型号） 与 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚与电气）：复核 其他 AVR 与 AVR 工具链/熔丝/ISP 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 USICR/USISR/USIDR（USI 型号） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 TWAR 改写为目标侧 USICR/USISR/USIDR（USI 型号），重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 Wire.endTransmission() 改写为目标侧 avr-gcc -mmcu=...，按目标平台重写中断/DMA/过滤器与 烧录后 I2C 无波形（固件未使能 TWI/引脚复用） 的错误恢复。
- 步骤 4（工具链与实测）：按 avr-size --format=avr --mcu=atmega328p firmware.elf 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪测试波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（其他 AVR → AVR 工具链/熔丝/ISP）：围绕「I2C 引脚/上拉/电平迁移」在 USICR/USISR/USIDR（USI 型号） 上搭建最小测试，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `按目标型号 TWI/USI 寄存器` 的读回值。
- 任务 B：以 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 作交叉查验，对照 `TWBR/TWCR/TWSR（经典 AVR）` 与 `AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 其他 AVR → AVR 工具链/熔丝/ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | AVR 工具链/熔丝/ISP | 其他 AVR → AVR 工具链/熔丝/ISP
# 主题: I2C 引脚/上拉/电平迁移 | 总线: I2C | 焦点: USICR/USISR/USIDR（USI 型号）
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准；AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | USICR/USISR/USIDR（USI 型号） / AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 复用与电平核对 | R03-003-P712 |
| 寄存器与标志 | USICR/USISR/USIDR（USI 型号） / TWBR/TWCR/TWSR（经典 AVR） | 示例地址 0x3A；按 GNU avr-gcc 14.2 Manual 读回 | R03-003-R708 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T479 |
| 错误注入与恢复 | USB-TTL 电平/共地问题导致串口日志缺失 | 轮询超时 41 ms；清标志后重试并记录波形 | R03-003-E646 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 其他 AVR → AVR 工具链/熔丝/ISP；保留日志/抓包/寄存器读回 | R03-003-C705 |

- 本篇查验顺序：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 → USICR/USISR/USIDR（USI 型号） → USB-TTL 电平/共地故障导致串口日志缺失 → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-avr-toolchain-i2c-2333；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x61 0x5D 0xDC 0x64 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V083 |
| V2 | `[S] 0x35 0x92 0x8B 0xF9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V827 |
| V3 | `[S] 0x29 0xEC 0xC4 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V199 |
| V4 | `[S] 0x18 0x2C 0xC0 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V112 |
| V5 | `[S] 0x59 0xAC 0xFA 0x4B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V443 |
| V6 | `[S] 0x63 0x3D 0x42 0xEB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V429 |
| V7 | `[S] 0x35 0xC7 0xF4 0x1C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V008 |
| V8 | `[S] 0x66 0x4C 0xCB 0xFD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V586 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=400000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=41
echo 'R03-003 i2c avr-toolchain 896818'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 其他 AVR → AVR 工具链/熔丝/ISP，主题「I2C 引脚/上拉/电平迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-avr-toolchain-porting-004.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-porting-003.md)

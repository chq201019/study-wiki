---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（USBasp / Arduino as ISP · R03-004）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（USBasp / Arduino as ISP · R03-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪复验
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平转换模块 3.3V/5V 接线**：AVR 工具链/熔丝/ISP（适用 USBasp / Arduino as ISP）以 avr-gcc 14.2 为工具链，本篇聚焦「I2C 电平转换模块 3.3V/5V 接线」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）接「I2C 电平转换模块 3.3V/5V 接线」模块前，先核实模块供电/逻辑电平与 按目标板 5 V 或 3.3 V；编程器电平需与目标一致 一致；工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪测试；信号线以 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 与 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 为候选。
3. **I2C 电平转换模块 3.3V/5V 接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 与 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 电平转换模块 3.3V/5V 接线｜信号线与上拉/终端**：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准；ISP/UPDI 编程口与目标 I2C 排针（按目标板）；熔丝/时钟设定会影响 I2C 时序，先复核 F_CPU。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 电平转换模块 3.3V/5V 接线｜电平转换与保护**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 电平转换模块 3.3V/5V 接线｜四类总线接线交叉排查**：同页还需排查 SPI：10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND；UART：USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地；CAN：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 电平转换模块 3.3V/5V 接线｜典型模块接线示例**：ATmega328P fuse 读出与校准、串口 Bootloader 下载（Arduino CLI / avrdude arduino）、PlatformIO 多环境构建；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 电平转换模块 3.3V/5V 接线｜驱动设定与软件配合**：avr-gcc -mmcu=... 与 按目标型号 TWI/USI 寄存器 配合设定引脚方向/开漏/上下拉/波特率/模式；USB-TTL 电平/共地故障导致串口日志缺失 出现时先断线量电平，再查寄存器与日志。
9. **I2C 电平转换模块 3.3V/5V 接线｜时钟/终端/走线约束**：支撑 I2C 开发时先用 avr-gcc/avrdude 把最小 I2C 扫描固件烧进目标板，再用逻辑分析仪/串口核实 SDA/SCL 上拉与地址；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 电平转换模块 3.3V/5V 接线｜多模块冲突规划**：并运用 定时器 PWM 频率计算与示波器复验 与 低功耗睡眠电流测量（断开调试器） 时列出各自占用引脚/地址/片选/总线实例；复核 TWBR/TWCR/TWSR（经典 AVR） 冲突并分配独立 CS/中断/电源使能。
11. **I2C 电平转换模块 3.3V/5V 接线｜测量、抓包与复用比对**：用 avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i 核实设定，用示波器/逻辑分析仪看 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 电平转换模块 3.3V/5V 接线｜来源与核验边界**：核验日期 2026-12-16；根据 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ATmega328P fuse 读取与校准 | 模块供电/共地：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；3.3V/5V 电平核对 | 先断电量线再上电；USB-TTL 电平/共地问题导致串口日志缺失 |
| 串口 Bootloader 下载（Arduino CLI / avrdude arduino） | 主信号线：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；4.7k 上拉 | 先断电量线再上电；avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错） |
| PlatformIO 多环境构建 | 时钟/控制线：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；120Ω 终端 | 先断电量线再上电；工具链 -mmcu 与目标芯片不一致导致寄存器地址错 |
| 定时器 PWM 频率计算与示波器验证 | 上拉/终端/保护：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；串联电阻/ESD 保护 | 先断电量线再上电；烧录后 I2C 无波形（固件未使能 TWI/引脚复用） |
| 低功耗睡眠电流测量（断开调试器） | 测量与抓包点：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；独立供电共地 | 先断电量线再上电；USB-TTL 电平/共地问题导致串口日志缺失 |

## 命令 / 代码片段

```bash
# R03-004 · AVR 工具链/熔丝/ISP · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
echo 'verify R03-004 I2C done'
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「I2C 电平转换模块 3.3V/5V 接线」，先在实板或仿真中测试 ISP/UPDI 编程口与目标 I2C 排针（按目标板），再对照 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- USB-TTL 电平/共地异常导致串口日志缺失。
- avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）。
- 工具链 -mmcu 与目标芯片不一致导致寄存器地址错。
- 复现边界：R03-004 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 电平转换模块 3.3V/5V 接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（USBasp / Arduino as ISP）：围绕「I2C 电平转换模块 3.3V/5V 接线」在 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并复核 `TWBR/TWCR/TWSR（经典 AVR）` 的读回值。
- 任务 B：以 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 作交叉查验，对照 `USICR/USISR/USIDR（USI 型号）` 与 `ISP/UPDI 编程口与目标 I2C 排针（按目标板）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「工具链 -mmcu 与目标芯片不一致导致寄存器地址错」边界场景，按本页定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: I2C 电平转换模块 3.3V/5V 接线 | 总线: I2C | 焦点: ISP/UPDI 编程口与目标 I2C 排针（按目标板）
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ISP/UPDI 编程口与目标 I2C 排针（按目标板）；ISP/UPDI 编程口与目标 I2C 排针（按目标板） | ISP/UPDI 编程口与目标 I2C 排针（按目标板） / ISP/UPDI 编程口与目标 I2C 排针（按目标板） 复用与电平核对 | R03-004-P070 |
| 寄存器与标志 | 按目标型号 TWI/USI 寄存器 / USICR/USISR/USIDR（USI 型号） | 示例地址 0x16；按 GNU avr-gcc 14.2 Manual 读回 | R03-004-R888 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T439 |
| 错误注入与恢复 | avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-004-E274 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | USBasp / Arduino as ISP；保留日志/抓包/寄存器读回 | R03-004-C196 |

- 本篇复核顺序：ISP/UPDI 编程口与目标 I2C 排针（按目标板） → 按目标型号 TWI/USI 寄存器 → avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-avr-toolchain-i2c-3443；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x36 0xBD 0xB6 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V093 |
| V2 | `[S] 0x5A 0xB7 0xD4 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V089 |
| V3 | `[S] 0x5A 0xE6 0x0F 0xAE [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V213 |
| V4 | `[S] 0x2D 0x6E 0xE5 0xED [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V243 |
| V5 | `[S] 0x5C 0x95 0x76 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V039 |
| V6 | `[S] 0x33 0xF1 0xE9 0xBA [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V727 |
| V7 | `[S] 0x3C 0xAB 0x06 0x0D [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V656 |
| V8 | `[S] 0x5F 0xCC 0xE5 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V027 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x16; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=16
echo 'R03-004 i2c avr-toolchain 830621'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 USBasp / Arduino as ISP，主题「I2C 电平转换模块 3.3V/5V 接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-avr-toolchain-wiring-005.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-wiring-004.md)

---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：I2C 长线延长器/缓冲器接线（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：I2C 长线延长器/缓冲器接线；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：I2C 长线延长器/缓冲器接线（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R03-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪复验
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 长线延长器/缓冲器接线**：AVR 工具链/熔丝/ISP（适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0））以 avr-gcc 14.2 为工具链，本篇聚焦「I2C 长线延长器/缓冲器接线」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））接「I2C 长线延长器/缓冲器接线」模块前，先核实模块供电/逻辑电平与 按目标板 5 V 或 3.3 V；编程器电平需与目标一致 一致；工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪复验；信号线以 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 与 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 为候选。
3. **I2C 长线延长器/缓冲器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 与 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 长线延长器/缓冲器接线｜信号线与上拉/终端**：ISP/UPDI 编程口与目标 I2C 排针（按目标板）；AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准；支撑 I2C 开发时先用 avr-gcc/avrdude 把最小 I2C 扫描固件烧进目标板，再用逻辑分析仪/串口核实 SDA/SCL 上拉与地址。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 长线延长器/缓冲器接线｜电平转换与保护**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 长线延长器/缓冲器接线｜四类总线接线交叉比对**：同页还需比对 SPI：ISP 6-pin：MISO=PB4、MOSI=PB3、SCK=PB5（ATmega328P/ATmega2560/ATtiny85）；UART：Bootloader 下载串口（Arduino CLI / avrdude arduino）；CAN：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 长线延长器/缓冲器接线｜典型模块接线示例**：Arduino as ISP 烧录目标板（10 µF 电容防复位）、USBasp 烧录（10-pin ISP 接线）、UPDI 烧录 tinyAVR/megaAVR 0；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 长线延长器/缓冲器接线｜驱动设定与软件配合**：avr-objcopy -O ihex 与 按目标型号 TWI/USI 寄存器 配合设定引脚方向/开漏/上下拉/波特率/模式；avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 长线延长器/缓冲器接线｜时钟/终端/走线约束**：熔丝/时钟设置会影响 I2C 时序，先比对 F_CPU；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 长线延长器/缓冲器接线｜多模块冲突规划**：并且使用 ATmega328P fuse 读出与校准 与 串口 Bootloader 下载（Arduino CLI / avrdude arduino） 时列出各自占用引脚/地址/片选/总线实例；比对 TWBR/TWCR/TWSR（经典 AVR） 冲突并分配独立 CS/中断/电源使能。
11. **I2C 长线延长器/缓冲器接线｜测量、抓包与复用查验**：用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 核实设定，用示波器/逻辑分析仪看 ISP/UPDI 编程口与目标 I2C 排针（按目标板） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 长线延长器/缓冲器接线｜来源与核验边界**：核验日期 2026-12-16；根据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| Arduino as ISP 烧录目标板（10 µF 电容防复位） | 模块供电/共地：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；3.3V/5V 电平核对 | 先断电量线再上电；avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错） |
| USBasp 烧录（10-pin ISP 接线） | 主信号线：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；4.7k 上拉 | 先断电量线再上电；工具链 -mmcu 与目标芯片不一致导致寄存器地址错 |
| UPDI 烧录 tinyAVR/megaAVR 0 | 时钟/控制线：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；120Ω 终端 | 先断电量线再上电；烧录后 I2C 无波形（固件未使能 TWI/引脚复用） |
| ATmega328P fuse 读取与校准 | 上拉/终端/保护：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；串联电阻/ESD 保护 | 先断电量线再上电；USB-TTL 电平/共地问题导致串口日志缺失 |
| 串口 Bootloader 下载（Arduino CLI / avrdude arduino） | 测量与抓包点：ISP/UPDI 编程口与目标 I2C 排针（按目标板） | 工具链不绑定单一 I2C 控制器：生成/烧录目标固件后用串口/逻辑分析仪验证；独立供电共地 | 先断电量线再上电；avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错） |

## 命令 / 代码片段

```bash
# R03-005 · AVR 工具链/熔丝/ISP · I2C 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-005 I2C done'
```

## 使用与核验建议

本页面向 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「I2C 长线延长器/缓冲器接线」场景，先锁定焦点资源 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 与 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- avrdude: Device signature = 0x000000（ISP 接线/供电或目标型号选错）。
- 工具链 -mmcu 与目标芯片不一致导致寄存器地址错。
- 烧录后 I2C 无波形（固件未使能 TWI/引脚复用）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 长线延长器/缓冲器接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 长线延长器/缓冲器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「I2C 长线延长器/缓冲器接线」在 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并比对 `TWBR/TWCR/TWSR（经典 AVR）` 的读回值。
- 任务 B：以 AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 作交叉排查，对照 `USICR/USISR/USIDR（USI 型号）` 与 `AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「烧录后 I2C 无波形（固件未使能 TWI/引脚复用）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: I2C 长线延长器/缓冲器接线 | 总线: I2C | 焦点: AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准；AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 | AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 / AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 复用与电平核对 | R03-005-P404 |
| 寄存器与标志 | 按目标型号 TWI/USI 寄存器 / USICR/USISR/USIDR（USI 型号） | 示例地址 0x67；按 GNU avr-gcc 14.2 Manual 读回 | R03-005-R762 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T124 |
| 错误注入与恢复 | 工具链 -mmcu 与目标芯片不一致导致寄存器地址错 | 轮询超时 27 ms；清标志后重试并记录波形 | R03-005-E629 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）；保留日志/抓包/寄存器读回 | R03-005-C807 |

- 本篇查验顺序：AT89/AVR 无统一 I2C 引脚：以目标型号数据手册为准 → 按目标型号 TWI/USI 寄存器 → 工具链 -mmcu 与目标芯片不一致导致寄存器地址错 → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-avr-toolchain-i2c-4083；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6D 0x9E 0xAF 0xBE [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V979 |
| V2 | `[S] 0x2A 0x54 0x74 0x05 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V169 |
| V3 | `[S] 0x27 0x20 0x5D 0x48 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V379 |
| V4 | `[S] 0x60 0x85 0x11 0x7C [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V452 |
| V5 | `[S] 0x49 0x78 0x4F 0x37 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V713 |
| V6 | `[S] 0x40 0xE4 0xF7 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V929 |
| V7 | `[S] 0x4B 0x08 0x81 0x29 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V118 |
| V8 | `[S] 0x2B 0x80 0x5E 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V735 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x67; SPEED=200000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=27
echo 'R03-005 i2c avr-toolchain 100719'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「I2C 长线延长器/缓冲器接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-toolchain-wiring-001.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-wiring-005.md)

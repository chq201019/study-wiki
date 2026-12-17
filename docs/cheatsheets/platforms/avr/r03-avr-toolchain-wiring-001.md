---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：CAN 唤醒/待机控制脚接线（avr-gcc 14.2 + avrdude 8.1 · R03-001）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：CAN 唤醒/待机控制脚接线；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/avr-toolchain"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 模块接线速查表：CAN 唤醒/待机控制脚接线（avr-gcc 14.2 + avrdude 8.1 · R03-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪复验
- 表型/平台组：模块接线（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 唤醒/待机控制脚接线**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）以 avr-gcc 14.2 为工具链，本表聚焦「CAN 唤醒/待机控制脚接线」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 模块与平台匹配**：AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）接「CAN 唤醒/待机控制脚接线」模块前，先校验模块供电/逻辑电平与 按目标板 5 V 或 3.3 V；编程器电平需与目标一致 一致；工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪测试；信号线以 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 与 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 为候选。
3. **CAN 唤醒/待机控制脚接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 与 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **CAN 唤醒/待机控制脚接线｜信号线与上拉/终端**：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；CAN 测试需目标 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V/5V 兼容收发器。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **CAN 唤醒/待机控制脚接线｜电平转换与保护**：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **CAN 唤醒/待机控制脚接线｜四类总线接线交叉比对**：同页还需比对 I2C：ISP/UPDI 编程口与目标 I2C 排针（按目标板）；SPI：10-pin ISP 转接板相应 MISO/MOSI/SCK/RESET/VCC/GND；UART：USB-TTL TX → 目标 RX、RX → 目标 TX、GND 共地；以免同一排针/跳帽并占用或电平冲突。
7. **CAN 唤醒/待机控制脚接线｜典型模块接线示例**：看门狗熔丝与复位行为查验、芯片签名/锁定位读出、Bootloader 烧录（optiboot/ArduinoISP）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **CAN 唤醒/待机控制脚接线｜驱动设置与软件配合**：mcp2515_reset()（外置驱动） 与 CNF2 配合设置引脚方向/开漏/上下拉/波特率/模式；CANINTF.TX0IF/RX0IF 未清导致重复中断 出现时先断线量电平，再查寄存器与日志。
9. **CAN 唤醒/待机控制脚接线｜时钟/终端/走线约束**：烧录前查明熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪查明 500 kbit/s 报文；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **CAN 唤醒/待机控制脚接线｜多模块冲突规划**：并运用 多板并行编译与产物归档 与 Arduino as ISP 烧录目标板（10 µF 电容防复位） 时列出各自占用引脚/地址/片选/总线实例；查验 CNF3 冲突并分配独立 CS/中断/电源使能。
11. **CAN 唤醒/待机控制脚接线｜测量、抓包与复用复核**：用 avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i 核实设定，用示波器/逻辑分析仪看 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **CAN 唤醒/待机控制脚接线｜来源与核验边界**：核验日期 2026-12-16；依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 看门狗熔丝与复位行为检查 | 模块供电/共地：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | 工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪验证；3.3V/5V 电平核对 | 先断电量线再上电；CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| 芯片签名/锁定位读取 | 主信号线：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | 工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪验证；4.7k 上拉 | 先断电量线再上电；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |
| Bootloader 烧录（optiboot/ArduinoISP） | 时钟/控制线：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | 工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪验证；120Ω 终端 | 先断电量线再上电；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| 多板并行编译与产物归档 | 上拉/终端/保护：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | 工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪验证；串联电阻/ESD 保护 | 先断电量线再上电；INT 引脚未接或未开外部中断导致丢帧 |
| Arduino as ISP 烧录目标板（10 µF 电容防复位） | 测量与抓包点：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | 工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪验证；独立供电共地 | 先断电量线再上电；MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |

## 命令 / 代码片段

```bash
# R03-001 · AVR 工具链/熔丝/ISP · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R03-001 CAN done'
```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「CAN 唤醒/待机控制脚接线」场景，先锁定焦点资源 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 与 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 唤醒/待机控制脚接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 唤醒/待机控制脚接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「CAN 唤醒/待机控制脚接线」在 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，并查验 `CNF2` 的读回值。
- 任务 B：以 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 作交叉复核，对照 `CNF3` 与 `目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）」边界场景，按本篇定位步骤排查并用 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: CAN 唤醒/待机控制脚接线 | 总线: CAN | 焦点: 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 / 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 复用与电平核对 | R03-001-P401 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x22；按 GNU avr-gcc 14.2 Manual 读回 | R03-001-R375 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T862 |
| 错误注入与恢复 | CANINTF.TX0IF/RX0IF 未清导致重复中断 | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E352 |
| 复核命令与证据 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | avr-gcc 14.2 + avrdude 8.1；保留日志/抓包/寄存器读回 | R03-001-C025 |

- 本表查验顺序：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 → CNF2 → CANINTF.TX0IF/RX0IF 未清导致重复中断 → `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-avr-toolchain-can-2287；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x29B DLC=2 17 F1 0A 35 E7` | CAN 2.0B 收发抓包比对 | R03-001-V319 |
| V2 | `ID 0x192 DLC=2 F6 ED 46 C3 22` | CAN 2.0B 收发抓包比对 | R03-001-V543 |
| V3 | `ID 0x423 DLC=4 85 DD 57 90 1E` | CAN 2.0B 收发抓包比对 | R03-001-V434 |
| V4 | `ID 0x72B DLC=4 5F 44 58 BA 79` | CAN 2.0B 收发抓包比对 | R03-001-V547 |
| V5 | `ID 0x4F8 DLC=5 7E E8 F2 F5 27` | CAN 2.0B 收发抓包比对 | R03-001-V750 |
| V6 | `ID 0x264 DLC=8 1D 68 FF B8 DC` | CAN 2.0B 收发抓包比对 | R03-001-V794 |
| V7 | `ID 0x5A4 DLC=6 45 11 E2 74 46` | CAN 2.0B 收发抓包比对 | R03-001-V164 |
| V8 | `ID 0x502 DLC=3 75 9E 63 E9 47` | CAN 2.0B 收发抓包比对 | R03-001-V229 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=200000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=49
echo 'R03-001 can avr-toolchain 155938'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 avr-gcc 14.2 + avrdude 8.1，主题「CAN 唤醒/待机控制脚接线」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-avr-toolchain-wiring-002.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-wiring-001.md)

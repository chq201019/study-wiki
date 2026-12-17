---
title: "AVR 工具链/熔丝/ISP API 对照速查表：CAN 报文发送 API（PlatformIO 6.x · R03-003）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：CAN 报文发送 API；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/avr-toolchain"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "avr-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：CAN 报文发送 API（PlatformIO 6.x · R03-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪复验
- 表型/平台组：API 对照（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 报文发送 API**：AVR 工具链/熔丝/ISP（适用 PlatformIO 6.x）以 avr-gcc 14.2 为工具链，本篇聚焦「CAN 报文发送 API」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 报文发送 API｜API 体系与版本**：AVR 工具链/熔丝/ISP（PlatformIO 6.x）使用 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；GNU avr-gcc 14.2 Manual。本篇聚焦「CAN 报文发送 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 报文发送 API｜初始化与引脚设定 API**：mcp2515_readMessage()（外置驱动）、SPI.begin()；配合 CNF3 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 报文发送 API｜传输/读写 API**：SPI.transfer()、mcp2515_reset()（外置驱动）；评审与测试时重点看 SPI.transfer() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 报文发送 API｜寄存器与 API 对照**：CNF3、TXB0CTRL、RXB0CTRL 分别相应控制/状态/数据路径；烧录前查明熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪查明 500 kbit/s 报文。
6. **CAN 报文发送 API｜回调/中断/错误处理 API**：mcp2515_setBitrate()（外置驱动）、mcp2515_sendMessage()（外置驱动）；EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 报文发送 API｜超时、重试与总线恢复 API**：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **CAN 报文发送 API｜四类总线 API 交叉对照**：同页还需对照 I2C：avrdude -U flash:w:...:i；SPI：SPI.transfer()；UART：Serial.write()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 报文发送 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 报文发送 API｜调试与复验 API 用法**：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h；avrdude -c usbasp -p m328p -U flash:r:backup.hex:i；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 报文发送 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 报文发送 API｜来源与核验**：核验日期 2026-12-16；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 报文发送 API 功能 1 | `mcp2515_readMessage()（外置驱动）` | `TXB0CTRL`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 报文发送 API 功能 2 | `SPI.begin()` | `RXB0CTRL`（寄存器/错误：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 报文发送 API 功能 3 | `SPI.transfer()` | `CANINTF`（寄存器/错误：INT 引脚未接或未开外部中断导致丢帧） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 报文发送 API 功能 4 | `mcp2515_reset()（外置驱动）` | `CANCTRL`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 报文发送 API 功能 5 | `mcp2515_setBitrate()（外置驱动）` | `CNF1`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

```bash
# R03-003 · AVR 工具链/熔丝/ISP · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R03-003 CAN done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「CAN 报文发送 API」时，把 SPI.transfer() 作为入口、mcp2515_setBitrate()（外置驱动） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）。
- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 SPI.transfer() 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 报文发送 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（PlatformIO 6.x）：围绕「CAN 报文发送 API」在 SPI.transfer() 上搭建最小复验，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并查验 `CNF3` 的读回值。
- 任务 B：以 mcp2515_setBitrate()（外置驱动） 作交叉排查，对照 `TXB0CTRL` 与 `目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: CAN 报文发送 API | 总线: CAN | 焦点: SPI.transfer()
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | SPI.transfer() / mcp2515_setBitrate()（外置驱动） 复用与电平核对 | R03-003-P919 |
| 寄存器与标志 | CNF3 / RXB0CTRL | 示例地址 0x62；按 GNU avr-gcc 14.2 Manual 读回 | R03-003-R304 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T491 |
| 错误注入与恢复 | EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-003-E389 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | PlatformIO 6.x；保留日志/抓包/寄存器读回 | R03-003-C507 |

- 本篇查验顺序：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 → CNF3 → EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-avr-toolchain-can-8890；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x792 DLC=2 04 F1 3B E1 72` | CAN 2.0B 收发抓包比对 | R03-003-V510 |
| V2 | `ID 0x49B DLC=4 C8 64 FA 2C 29` | CAN 2.0B 收发抓包比对 | R03-003-V796 |
| V3 | `ID 0x7E7 DLC=4 0F 19 32 D6 7D` | CAN 2.0B 收发抓包比对 | R03-003-V856 |
| V4 | `ID 0x319 DLC=7 48 75 4E 2A B5` | CAN 2.0B 收发抓包比对 | R03-003-V652 |
| V5 | `ID 0x2A3 DLC=2 B3 3C 35 70 9B` | CAN 2.0B 收发抓包比对 | R03-003-V744 |
| V6 | `ID 0x5A6 DLC=4 12 AE C3 86 54` | CAN 2.0B 收发抓包比对 | R03-003-V251 |
| V7 | `ID 0x258 DLC=1 E2 78 B5 35 AD` | CAN 2.0B 收发抓包比对 | R03-003-V292 |
| V8 | `ID 0x767 DLC=7 79 45 0B B7 76` | CAN 2.0B 收发抓包比对 | R03-003-V246 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x62; SPEED=100000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=34
echo 'R03-003 can avr-toolchain 422451'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 PlatformIO 6.x，主题「CAN 报文发送 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-avr-toolchain-api-004.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-api-003.md)

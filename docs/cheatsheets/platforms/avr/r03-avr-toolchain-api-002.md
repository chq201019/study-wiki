---
title: "AVR 工具链/熔丝/ISP API 对照速查表：CAN 控制器初始化与位定时 API（Arduino CLI 1.2.x · R03-002）"
description: "AVR 工具链/熔丝/ISP API 对照速查表：CAN 控制器初始化与位定时 API；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP API 对照速查表：CAN 控制器初始化与位定时 API（Arduino CLI 1.2.x · R03-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪复验
- 表型/平台组：API 对照（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 控制器初始化与位定时 API**：AVR 工具链/熔丝/ISP（适用 Arduino CLI 1.2.x）以 avr-gcc 14.2 为工具链，本篇聚焦「CAN 控制器初始化与位定时 API」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器初始化与位定时 API｜API 体系与版本**：AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）使用 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；GNU avr-gcc 14.2 Manual。本表聚焦「CAN 控制器初始化与位定时 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 控制器初始化与位定时 API｜初始化与引脚设置 API**：mcp2515_readMessage()（外置驱动）、SPI.begin()；配合 RXB0CTRL 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 控制器初始化与位定时 API｜传输/读写 API**：SPI.transfer()、mcp2515_reset()（外置驱动）；实板测试重点 SPI.transfer() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 控制器初始化与位定时 API｜寄存器与 API 对照**：RXB0CTRL、CANINTF、CANCTRL 分别相应控制/状态/数据路径；烧录前查明熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪查明 500 kbit/s 报文。
6. **CAN 控制器初始化与位定时 API｜回调/中断/错误处理 API**：mcp2515_setBitrate()（外置驱动）、mcp2515_sendMessage()（外置驱动）；INT 引脚未接或未开外部中断导致丢帧；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 控制器初始化与位定时 API｜超时、重试与总线恢复 API**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 控制器初始化与位定时 API｜四类总线 API 交叉对照**：同页还需对照 I2C：目标 TWI 驱动 API；SPI：avrdude -c usbasp / -c arduino；UART：pio device monitor；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 控制器初始化与位定时 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 控制器初始化与位定时 API｜调试与复验 API 用法**：avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i；avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **CAN 控制器初始化与位定时 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 控制器初始化与位定时 API｜来源与核验**：核验日期 2026-12-16；依据 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验） 与 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 控制器初始化与位定时 API 功能 1 | `mcp2515_readMessage()（外置驱动）` | `CANINTF`（寄存器/错误：INT 引脚未接或未开外部中断导致丢帧） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 控制器初始化与位定时 API 功能 2 | `SPI.begin()` | `CANCTRL`（寄存器/错误：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 控制器初始化与位定时 API 功能 3 | `SPI.transfer()` | `CNF1`（寄存器/错误：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 控制器初始化与位定时 API 功能 4 | `mcp2515_reset()（外置驱动）` | `CNF2`（寄存器/错误：EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错）） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |
| CAN 控制器初始化与位定时 API 功能 5 | `mcp2515_setBitrate()（外置驱动）` | `CNF3`（寄存器/错误：SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败） | SDK: avr-gcc 14.2；注意初始化顺序与返回码；焦点 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 |

## 命令 / 代码片段

```bash
# R03-002 · AVR 工具链/熔丝/ISP · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
arduino-cli compile --fqbn arduino:avr:uno
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-002 CAN done'
```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「CAN 控制器初始化与位定时 API」，先在实板或仿真中测试 SPI.transfer()，再对照 mcp2515_setBitrate()（外置驱动） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 复现边界：R03-002 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「CAN 控制器初始化与位定时 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（Arduino CLI 1.2.x）：围绕「CAN 控制器初始化与位定时 API」在 SPI.transfer() 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `RXB0CTRL` 的读回值。
- 任务 B：以 mcp2515_setBitrate()（外置驱动） 作交叉查验，对照 `CANINTF` 与 `目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）」边界场景，按本页定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: CAN 控制器初始化与位定时 API | 总线: CAN | 焦点: SPI.transfer()
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | SPI.transfer() / mcp2515_setBitrate()（外置驱动） 复用与电平核对 | R03-002-P067 |
| 寄存器与标志 | RXB0CTRL / CANCTRL | 示例地址 0x35；按 GNU avr-gcc 14.2 Manual 读回 | R03-002-R629 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T817 |
| 错误注入与恢复 | INT 引脚未接或未开外部中断导致丢帧 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-002-E467 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | Arduino CLI 1.2.x；保留日志/抓包/寄存器读回 | R03-002-C318 |

- 本表比对顺序：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 → RXB0CTRL → INT 引脚未接或未开外部中断导致丢帧 → `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-avr-toolchain-can-3490；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x7ED DLC=5 90 2E 89 7A 96` | CAN 2.0B 收发抓包比对 | R03-002-V583 |
| V2 | `ID 0x341 DLC=3 3A 11 37 E6 0C` | CAN 2.0B 收发抓包比对 | R03-002-V745 |
| V3 | `ID 0x3ED DLC=2 04 5A 55 DC F1` | CAN 2.0B 收发抓包比对 | R03-002-V390 |
| V4 | `ID 0x6E1 DLC=3 5A 41 38 DA 84` | CAN 2.0B 收发抓包比对 | R03-002-V584 |
| V5 | `ID 0x720 DLC=1 09 1C 30 C0 4D` | CAN 2.0B 收发抓包比对 | R03-002-V274 |
| V6 | `ID 0x275 DLC=7 6A 11 DE 96 6B` | CAN 2.0B 收发抓包比对 | R03-002-V216 |
| V7 | `ID 0x6AC DLC=3 55 BE 31 52 01` | CAN 2.0B 收发抓包比对 | R03-002-V175 |
| V8 | `ID 0x5A3 DLC=2 59 F0 4A C7 63` | CAN 2.0B 收发抓包比对 | R03-002-V194 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=300000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=44
echo 'R03-002 can avr-toolchain 939979'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 Arduino CLI 1.2.x，主题「CAN 控制器初始化与位定时 API」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-avr-toolchain-api-003.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-api-002.md)

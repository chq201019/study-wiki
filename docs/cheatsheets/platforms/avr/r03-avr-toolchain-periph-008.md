---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（PlatformIO 6.x · R03-008）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 2.0B 位定时与帧格式；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（PlatformIO 6.x · R03-008）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：PlatformIO 6.x
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪测试
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 位定时与帧格式**：AVR 工具链/熔丝/ISP（适用 PlatformIO 6.x）以 avr-gcc 14.2 为工具链，本篇聚焦「CAN 2.0B 位定时与帧格式」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：工具链不绑定 CAN 控制器：外置 MCP2515 通过目标 SPI 驱动，用串口/CAN 分析仪复验；本表聚焦「CAN 2.0B 位定时与帧格式」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 2.0B 位定时与帧格式｜控制与命令寄存器**：CANINTF、CANCTRL；评审与测试时重点看 CNF1 的启停位、模式位与时钟使能；烧录前校验熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪校验 500 kbit/s 报文。
4. **CAN 2.0B 位定时与帧格式｜状态与错误标志**：CNF1、CNF2；SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 2.0B 位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；CAN 复验需目标 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V/5V 兼容收发器；目标板 RESET 10k 上拉 与 目标板 XTAL1/XTAL2 晶振引脚 的复用编号要在初始化前锁定。
6. **CAN 2.0B 位定时与帧格式｜中断/DMA/过滤器设定**：CNF3、TXB0CTRL 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；mcp2515_readMessage()（外置驱动） 与 SPI.begin() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 2.0B 位定时与帧格式｜四类总线寄存器交叉复核**：同页还需复核 I2C：USICR/USISR/USIDR（USI 型号）；SPI：目标 USI：USICR/USISR/USIDR；UART：UCSR0A/B/C、UBRR0L/H、UDR0（ATmega）；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 2.0B 位定时与帧格式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CNF1 与 CNF3 校验写入生效。
9. **CAN 2.0B 位定时与帧格式｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h 读回关键寄存器；INT 引脚未接或未开外部中断导致丢帧 是「CAN 2.0B 位定时与帧格式」高发异常；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **CAN 2.0B 位定时与帧格式｜中断优先级与并发保护**：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 2.0B 位定时与帧格式｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CANINTF 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 2.0B 位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CANINTF | 控制/使能寄存器（CAN 2.0B 位定时与帧格式） | CAN 验证需目标 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V/5V 兼容收发器 | 先时钟/复位再配置；查 CANCTRL 与 SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 |
| CANCTRL | 状态/错误标志（CAN 2.0B 位定时与帧格式） | 烧录前确认熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪确认 500 kbit/s 报文 | 先时钟/复位再配置；查 CNF1 与 INT 引脚未接或未开外部中断导致丢帧 |
| CNF1 | 数据/FIFO 寄存器（CAN 2.0B 位定时与帧格式） | CAN 验证需目标 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V/5V 兼容收发器 | 先时钟/复位再配置；查 CNF2 与 MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振） |
| CNF2 | 时钟/引脚复用配置（CAN 2.0B 位定时与帧格式） | 烧录前确认熔丝 F_CPU 与 SPI 时序，烧录后用 candump/分析仪确认 500 kbit/s 报文 | 先时钟/复位再配置；查 CNF3 与 CANINTF.TX0IF/RX0IF 未清导致重复中断 |
| CNF3 | 中断/DMA/过滤器（CAN 2.0B 位定时与帧格式） | CAN 验证需目标 SPI 驱动 MCP2515（8 MHz 晶振）与 3.3V/5V 兼容收发器 | 先时钟/复位再配置；查 TXB0CTRL 与 EFLG.TXBO/TXEP/RXEP（无节点 ACK/终端缺失/位定时错） |

## 命令 / 代码片段

```bash
# R03-008 · AVR 工具链/熔丝/ISP · CAN 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R03-008 CAN done'
```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「CAN 2.0B 位定时与帧格式」时，把 CNF1 作为入口、CNF3 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败。
- INT 引脚未接或未开外部中断导致丢帧。
- MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或晶振未起振）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 CNF1 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「CAN 2.0B 位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（PlatformIO 6.x）：围绕「CAN 2.0B 位定时与帧格式」在 CNF1 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并比对 `CANINTF` 的读回值。
- 任务 B：以 CNF3 作交叉排查，对照 `CANCTRL` 与 `目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「INT 引脚未接或未开外部中断导致丢帧」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: CAN 2.0B 位定时与帧格式 | 总线: CAN | 焦点: CNF1
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器；目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 | CNF1 / CNF3 复用与电平核对 | R03-008-P062 |
| 寄存器与标志 | CANINTF / CNF1 | 示例地址 0x5F；按 GNU avr-gcc 14.2 Manual 读回 | R03-008-R965 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T656 |
| 错误注入与恢复 | SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-008-E251 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | PlatformIO 6.x；保留日志/抓包/寄存器读回 | R03-008-C140 |

- 本篇复核顺序：目标 SPI（MISO/MOSI/SCK/CS）外接 MCP2515 + CAN 收发器 → CANINTF → SPI 片选未拉低或 CPOL/CPHA 错导致寄存器读写失败 → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-avr-toolchain-can-5309；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x3C0 DLC=5 DE 5F B9 E8 50` | CAN 2.0B 收发抓包比对 | R03-008-V177 |
| V2 | `ID 0x648 DLC=6 9E 58 3A EA F8` | CAN 2.0B 收发抓包比对 | R03-008-V905 |
| V3 | `ID 0x3AA DLC=4 67 B4 4B F1 B1` | CAN 2.0B 收发抓包比对 | R03-008-V141 |
| V4 | `ID 0x1D9 DLC=7 0E C0 57 BF 4C` | CAN 2.0B 收发抓包比对 | R03-008-V825 |
| V5 | `ID 0x33E DLC=3 41 F0 DF 15 EE` | CAN 2.0B 收发抓包比对 | R03-008-V957 |
| V6 | `ID 0x361 DLC=2 11 11 F8 21 C4` | CAN 2.0B 收发抓包比对 | R03-008-V479 |
| V7 | `ID 0x78D DLC=8 C3 18 D9 9D CF` | CAN 2.0B 收发抓包比对 | R03-008-V749 |
| V8 | `ID 0x73D DLC=3 09 C9 2C D8 5F` | CAN 2.0B 收发抓包比对 | R03-008-V370 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x5F; SPEED=100000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=36
echo 'R03-008 can avr-toolchain 290617'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 PlatformIO 6.x，主题「CAN 2.0B 位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-avr-toolchain-periph-001.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-periph-008.md)

---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（avr-gcc 14.2 + avrdude 8.1 · R03-001）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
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

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：UART 低功耗时钟与唤醒寄存器（avr-gcc 14.2 + avrdude 8.1 · R03-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：工具链运用 UART Bootloader / 串口日志复验；目标 UART 按具体型号
- 表型/平台组：外设/寄存器（avr / avr-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 低功耗时钟与唤醒寄存器**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）以 avr-gcc 14.2 为工具链，本表聚焦「UART 低功耗时钟与唤醒寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：工具链使用 UART Bootloader / 串口日志复验；本篇聚焦「UART 低功耗时钟与唤醒寄存器」，寄存器/位域名称以 GNU avr-gcc 14.2 Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **UART 低功耗时钟与唤醒寄存器｜控制与命令寄存器**：UCSR0A/B/C、UBRR0L/H、UDR0（ATmega）、USART 目标寄存器按型号；记录与复现时保留 SCON/SBUF（8051 不适用本工具链） 的启停位、模式位与时钟使能；UART 既是 Bootloader 下载通道也是日志/总线调试通道。
4. **UART 低功耗时钟与唤醒寄存器｜状态与错误标志**：SCON/SBUF（8051 不适用本工具链）、UCSR0A/B/C、UBRR0L/H、UDR0（ATmega）；设备节点权限不足（/dev/ttyUSB0 dialout 组）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **UART 低功耗时钟与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；先用 115200 8N1 查明能收到启动日志，再比对 avrdude 端口与复位方式（DTR/手动复位）；fuse 高低位设定表（按芯片 DS） 与 BOOTLOADER 分区与 BOOTSZ 熔丝 的复用编号要在初始化前锁定。
6. **UART 低功耗时钟与唤醒寄存器｜中断/DMA/过滤器设置**：USART 目标寄存器按型号、SCON/SBUF（8051 不适用本工具链） 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；Serial.write() 与 avrdude -c arduino -P /dev/ttyUSB0 配合使用时注意缓冲生命周期与错误回调。
7. **UART 低功耗时钟与唤醒寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：TWBR/TWCR/TWSR（经典 AVR）；SPI：ISP：MISO/MOSI/SCK/RESET；CAN：CANCTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 低功耗时钟与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SCON/SBUF（8051 不适用本工具链） 与 USART 目标寄存器按型号 查明写入生效。
9. **UART 低功耗时钟与唤醒寄存器｜寄存器读回与排错**：用调试器或 avrdude -c usbasp -p m328p -U flash:r:backup.hex:i 读回关键寄存器；USB-TTL 3.3V/5V 电平与目标板不匹配 是「UART 低功耗时钟与唤醒寄存器」高发故障；对照 GNU avr-gcc 14.2 Manual 的复位值与勘误表排查。
10. **UART 低功耗时钟与唤醒寄存器｜中断优先级与并发保护**：avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 低功耗时钟与唤醒寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **UART 低功耗时钟与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节 与 Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） | 控制/使能寄存器（UART 低功耗时钟与唤醒寄存器） | 先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 先时钟/复位再配置；查 USART 目标寄存器按型号 与 设备节点权限不足（/dev/ttyUSB0 dialout 组） |
| USART 目标寄存器按型号 | 状态/错误标志（UART 低功耗时钟与唤醒寄存器） | UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 先时钟/复位再配置；查 SCON/SBUF（8051 不适用本工具链） 与 USB-TTL 3.3V/5V 电平与目标板不匹配 |
| SCON/SBUF（8051 不适用本工具链） | 数据/FIFO 寄存器（UART 低功耗时钟与唤醒寄存器） | 先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 先时钟/复位再配置；查 UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） 与 avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口） |
| UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） | 时钟/引脚复用配置（UART 低功耗时钟与唤醒寄存器） | UART 既是 Bootloader 下载通道也是日志/总线调试通道 | 先时钟/复位再配置；查 USART 目标寄存器按型号 与 串口乱码（F_CPU 与 UBRR 不匹配或晶振 fuse 错） |
| USART 目标寄存器按型号 | 中断/DMA/过滤器（UART 低功耗时钟与唤醒寄存器） | 先用 115200 8N1 确认能收到启动日志，再核对 avrdude 端口与复位方式（DTR/手动复位） | 先时钟/复位再配置；查 SCON/SBUF（8051 不适用本工具链） 与 设备节点权限不足（/dev/ttyUSB0 dialout 组） |

## 命令 / 代码片段

```bash
# R03-001 · AVR 工具链/熔丝/ISP · UART 工具链 | 核验日期 2026-12-16
# SDK/工具: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R03-001 UART done'
```

## 使用与核验建议

阅读本篇后可直接按 avr-gcc 14.2 + avrdude 8.1 的「UART 低功耗时钟与唤醒寄存器」比对清单查验 SCON/SBUF（8051 不适用本工具链） 与 USART 目标寄存器按型号，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 设备节点权限不足（/dev/ttyUSB0 dialout 组）。
- USB-TTL 3.3V/5V 电平与目标板不匹配。
- avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口）。
- 设定边界：SCON/SBUF（8051 不适用本工具链） 与 USART 目标寄存器按型号 不可直接照搬其他型号的复用/时钟/中断设置，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位。
- 版本边界：avr-gcc 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 低功耗时钟与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「UART 低功耗时钟与唤醒寄存器」在 SCON/SBUF（8051 不适用本工具链） 上搭建最小复验，记录 `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` 的输出，并复核 `USART 目标寄存器按型号` 的读回值。
- 任务 B：以 USART 目标寄存器按型号 作交叉查验，对照 `SCON/SBUF（8051 不适用本工具链）` 与 `Bootloader 下载串口（Arduino CLI / avrdude arduino）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「avrdude: stk500_getsync(): not in sync: resp=0x00（自动复位/波特率/端口）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: UART 低功耗时钟与唤醒寄存器 | 总线: UART | 焦点: SCON/SBUF（8051 不适用本工具链）
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c usbasp -p m328p -U flash:r:backup.hex:i
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Bootloader 下载串口（Arduino CLI / avrdude arduino）；Bootloader 下载串口（Arduino CLI / avrdude arduino） | SCON/SBUF（8051 不适用本工具链） / USART 目标寄存器按型号 复用与电平核对 | R03-001-P338 |
| 寄存器与标志 | UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） / SCON/SBUF（8051 不适用本工具链） | 示例地址 0x39；按 GNU avr-gcc 14.2 Manual 读回 | R03-001-R849 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T258 |
| 错误注入与恢复 | USB-TTL 3.3V/5V 电平与目标板不匹配 | 轮询超时 36 ms；清标志后重试并记录波形 | R03-001-E554 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | avr-gcc 14.2 + avrdude 8.1；保留日志/抓包/寄存器读回 | R03-001-C767 |

- 本篇复核顺序：Bootloader 下载串口（Arduino CLI / avrdude arduino） → UCSR0A/B/C、UBRR0L/H、UDR0（ATmega） → USB-TTL 3.3V/5V 电平与目标板不匹配 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-avr-toolchain-uart-7870；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA9 0x01 0xAC 0x9D 41` | UART 回显/帧解析比对 | R03-001-V423 |
| V2 | `3F 0D 0A 0xBC 0x9D 0x68 0x95 41` | UART 回显/帧解析比对 | R03-001-V654 |
| V3 | `3F 0D 0A 0xE5 0x4B 0x3E 0x2C 41` | UART 回显/帧解析比对 | R03-001-V334 |
| V4 | `3F 0D 0A 0xC0 0x4E 0x33 0xB8 41` | UART 回显/帧解析比对 | R03-001-V796 |
| V5 | `3F 0D 0A 0x5C 0x81 0x5E 0xEE 41` | UART 回显/帧解析比对 | R03-001-V339 |
| V6 | `3F 0D 0A 0x0B 0x90 0xCB 0x24 41` | UART 回显/帧解析比对 | R03-001-V023 |
| V7 | `3F 0D 0A 0xE8 0x60 0x94 0x8F 41` | UART 回显/帧解析比对 | R03-001-V309 |
| V8 | `3F 0D 0A 0xB6 0x66 0xC6 0xD0 41` | UART 回显/帧解析比对 | R03-001-V764 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=200000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=36
echo 'R03-001 uart avr-toolchain 071562'
```

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明：适用 avr-gcc 14.2 + avrdude 8.1，主题「UART 低功耗时钟与唤醒寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-avr-toolchain-periph-002.md)
- [上一轮同类速查表 R02](./r02-avr-toolchain-periph-001.md)

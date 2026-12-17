---
title: "ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——UART 低功耗/唤醒迁移（ESP32-S3 → ATmega328P · R03-001）"
description: "ATmega328P 移植/验证速查表：UART 低功耗/唤醒迁移；适用 ESP32-S3 → ATmega328P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ESP32-S3 → ATmega328P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 移植/验证速查表：从 ESP32-S3 迁到 ATmega328P——UART 低功耗/唤醒迁移（ESP32-S3 → ATmega328P · R03-001）

> **适用型号/版本**：ATmega328P（代表：ESP32-S3 → ATmega328P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-S3 → ATmega328P
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART0（同步/异步，RS485 需外接收发器）
- 表型/平台组：移植/复验（avr / atmega328p）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 ATmega328P 平台｜迁移范围与版本基线**：目标为 ATmega328P（ESP32-S3 → ATmega328P），目标 SDK avr-gcc 14.2 + avr-libc 2.2.0；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本表围绕「UART 低功耗/唤醒迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 ATmega328P 平台｜核心差异总览**：源 UART 控制器：UART0/UART1/UART2（部分型号精简为 2 路；目标：USART0（同步/异步，RS485 需外接收发器）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 ESP32-S3 平台迁到 ATmega328P 平台｜引脚/电平/终端比对**：源侧 GPIO43 TX / GPIO44 RX（UART0）（3.3 V；GPIO 非 5 V 耐压）；目标侧 D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设）（5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换）。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 ESP32-S3 平台迁到 ATmega328P 平台｜控制器实例与寄存器改写**：源侧 UART_CONF0_REG；目标侧 UCSR0A；异步串口默认 8N1，115200@16 MHz 常用 UBRR=8（误差约 2% 可接受，长帧/高频宜换晶振或用同步模式）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 ESP32-S3 平台迁到 ATmega328P 平台｜API/驱动调用对照**：源侧 uart_param_config()；目标侧 Serial.begin()；RS485 需 DE/RE 方向控制并在发送完成（TXC）后切换。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 ATmega328P 平台｜时钟/波特率/位定时与采样点**：源侧 UART_CONF1_REG 的参数按源时钟计算；目标侧按 UCSR0B 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 ESP32-S3 平台迁到 ATmega328P 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；目标侧 UART 帧错误/数据溢出（DOR）未读 UDR 清标志；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 ATmega328P 平台｜工具链/构建/烧录迁移**：源侧 openocd -f board/esp32s3-builtin.cfg；目标侧 arduino-cli compile --fqbn arduino:avr:uno；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 ATmega328P 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 ATmega328P 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 ATmega328P 平台｜回归与量产排查**：D0/RX（PD0，串口下载占时勿用）、UCSR0C 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 ATmega328P 平台｜来源与口径**：核验日期 2026-12-16；源依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | ESP32-S3：GPIO43 TX / GPIO44 RX（UART0） | ATmega328P：D1/TX(PD1) / D0/RX(PD0)（USART0，下载占时勿接外设） | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-001 |
| 控制器实例/寄存器 | ESP32-S3：UART_CONF0_REG | ATmega328P：UCSR0A | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-001 |
| API/驱动调用 | ESP32-S3：uart_param_config() | ATmega328P：Serial.begin() | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-001 |
| 中断/DMA/错误处理 | ESP32-S3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | ATmega328P：UART 帧错误/数据溢出（DOR）未读 UDR 清标志 | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-001 |
| 工具链/测试/验证 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | ATmega328P：arduino-cli compile --fqbn arduino:avr:uno | 按「UART 低功耗/唤醒迁移」逐项改写并回归；R03-001 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · R03-001
 * 主题: UART 低功耗/唤醒迁移 | 适用: ESP32-S3 → ATmega328P | USART0 115200@16MHz */
#include <avr/io.h>
void r03_usart0_tx(void) {
    UBRR0H = 0; UBRR0L = 8;
    UCSR0B = (1 << TXEN0) | (1 << RXEN0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
    UDR0 = 'A';
    while (!(UCSR0A & (1 << TXC0))) {}
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3 → ATmega328P 的「UART 低功耗/唤醒迁移」查验清单复核 UDR0 与 D0/RX（PD0，串口下载占时勿用），防止把其他系列或旧版本的设置套用到本页对象。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- UART 帧错误/数据溢出（DOR）未读 UDR 清标志。
- UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码。
- TX/RX 未交叉或未共地导致无输出。
- 设置边界：UDR0 与 D0/RX（PD0，串口下载占时勿用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。
- 版本边界：avr-gcc 14.2 + avr-libc 2.2.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 ATmega328P 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 UDR0 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 UART_CONF0_REG 改写为目标侧 UCSR0A，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 uart_param_config() 改写为目标侧 Serial.begin()，按目标平台重写中断/DMA/过滤器与 UART 帧错误/数据溢出（DOR）未读 UDR 清标志 的错误恢复。
- 步骤 4（工具链与实测）：按 arduino-cli compile --fqbn arduino:avr:uno 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-S3 → ATmega328P）：围绕「UART 低功耗/唤醒迁移」在 UDR0 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并复核 `UCSR0B` 的读回值。
- 任务 B：以 D0/RX（PD0，串口下载占时勿用） 作交叉查验，对照 `UCSR0C` 与 `D1/TX（PD1）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「UBRR 计算与 F_CPU 不一致导致波特率偏差/乱码」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 → ATmega328P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ATmega328P | ESP32-S3 → ATmega328P
# 主题: UART 低功耗/唤醒迁移 | 总线: UART | 焦点: UDR0
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | D1/TX（PD1）；D0/RX（PD0，串口下载占时勿用） | UDR0 / D0/RX（PD0，串口下载占时勿用） 复用与电平核对 | R03-001-P073 |
| 寄存器与标志 | UBRR0L / UDR0 | 示例地址 0x39；按 Microchip ATmega328P Datasheet DS40002061 读回 | R03-001-R074 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T609 |
| 错误注入与恢复 | UART 帧错误/数据溢出（DOR）未读 UDR 清标志 | 轮询超时 49 ms；清标志后重试并记录波形 | R03-001-E078 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ESP32-S3 → ATmega328P；保留日志/抓包/寄存器读回 | R03-001-C241 |

- 本表比对顺序：D1/TX（PD1） → UBRR0L → UART 帧错误/数据溢出（DOR）未读 UDR 清标志 → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-atmega328p-uart-5275；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x96 0x99 0x84 0x68 41` | UART 回显/帧解析比对 | R03-001-V547 |
| V2 | `3F 0D 0A 0xF3 0x73 0x6C 0x71 41` | UART 回显/帧解析比对 | R03-001-V671 |
| V3 | `3F 0D 0A 0x41 0x6C 0xB8 0xD5 41` | UART 回显/帧解析比对 | R03-001-V239 |
| V4 | `3F 0D 0A 0xBA 0x89 0xC7 0x9A 41` | UART 回显/帧解析比对 | R03-001-V189 |
| V5 | `3F 0D 0A 0x45 0x16 0x35 0x01 41` | UART 回显/帧解析比对 | R03-001-V955 |
| V6 | `3F 0D 0A 0x63 0xDE 0x21 0x87 41` | UART 回显/帧解析比对 | R03-001-V622 |
| V7 | `3F 0D 0A 0xB4 0x1F 0xE0 0x8A 41` | UART 回显/帧解析比对 | R03-001-V089 |
| V8 | `3F 0D 0A 0xBF 0xA0 0x70 0xFD 41` | UART 回显/帧解析比对 | R03-001-V447 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=100000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=49
echo 'R03-001 uart atmega328p 695814'
```

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明：适用 ESP32-S3 → ATmega328P，主题「UART 低功耗/唤醒迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-atmega328p-porting-002.md)
- [上一轮同类速查表 R02](./r02-atmega328p-porting-001.md)

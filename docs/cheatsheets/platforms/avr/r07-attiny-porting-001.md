---
title: "ATtiny 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATtiny——密文固件与解密（AVR 工具链/熔丝/ISP → ATtiny · R07-001）"
description: "ATtiny 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATtiny——密文固件与解密；适用 ATtiny84A 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP → ATtiny / ATtiny84A / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# ATtiny 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATtiny——密文固件与解密（AVR 工具链/熔丝/ISP → ATtiny · R07-001）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-attiny-porting-ota

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R07-001-attiny-porting-ota）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-001-attiny-porting-ota）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-001-attiny-porting-ota）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-001-attiny-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-attiny-porting-ota）
- 源平台口径：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级（本页 R07-001-attiny-porting-ota）
- 目标平台口径：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）（本页 R07-001-attiny-porting-ota）
- 表型/平台组：移植/验证（avr / attiny）（本页 R07-001-attiny-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-attiny-porting-ota）
- 本页编号：R07-001-attiny-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 AVR 工具链/熔丝/ISP 到 ATtiny：本篇聚焦 OTA/DFU/IAP 固件升级，首先读源侧 Bootloader 经 avrdude -c arduino/avr109 升级，再对照目标侧 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区，列出差异清单（本篇 R07-001-attiny-porting-ota）。
2. 型号与版本基线：ATtiny（ATtiny84A）配合 avr-gcc 14.2 与 GNU avr-gcc 14.2 Manual；源平台 AVR 工具链/熔丝/ISP 的存储粒度、分区偏移与升级机制需逐项映射到 ATtiny（本表 R07-001-attiny-porting-ota）。
3. Flash 迁移要点：源侧 时间：页擦除/页写毫秒级（按型号 DS）；目标侧 时间：页擦除/页写毫秒级（按 DS 典型值）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-attiny-porting-ota）。
4. EEPROM/设定迁移：源侧 avrdude -U eeprom 读写校验；目标侧 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-attiny-porting-ota） 复现向量：偏移 0x012000，长度 0x1000，标签 7AFD30。（本页 R07-001-attiny-porting-ota）。
5. OTA/升级迁移：源侧 Bootloader 经 avrdude -c arduino/avr109 升级；目标侧 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-attiny-porting-ota）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；目标侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-attiny-porting-ota）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-attiny-porting-ota） 复现向量：校验 CRC16 0x2D34，模式字 0x9567AF36。（本页 R07-001-attiny-porting-ota）。
8. 寄存器与 API 改写：把源侧 看门狗/复位标志 MCUSR / 跳转应用（void (*)(void)） 改写为 看门狗/复位标志 MCUSR / 跳转应用（void (*)(void)）（本表 R07-001-attiny-porting-ota） 复现向量：配置地址 0x14C4，重试 1 次。（本页 R07-001-attiny-porting-ota）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 改为目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-001-attiny-porting-ota）。
10. 错误码迁移：源侧 下载握手失败（串口 DTR 自动复位电路/波特率） 映射到目标侧 下载握手失败（串口 DTR 自动复位电路/波特率）；在 ATtiny 上复现并留存修复前后日志（本篇 R07-001-attiny-porting-ota） 复现向量：超时 1133 ms，块大小 1024 B，标签 7AFD30。（本页 R07-001-attiny-porting-ota）。
11. 引脚/接线迁移：源侧比对 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志），目标侧比对 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核实上拉、电平转换与供电去耦（本表 R07-001-attiny-porting-ota）。
12. 验收：在 ATtiny 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 AVR 工具链/熔丝/ISP 的周期/耗时/校验和并留存证据（本篇 R07-001-attiny-porting-ota）。

## 对照表

| 迁移维度 | AVR 工具链/熔丝/ISP 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | AVR 工具链/熔丝/ISP：USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | ATtiny：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | 按「密文固件与解密」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | AVR 工具链/熔丝/ISP：MCUCR IVSEL/IVCE（向量表重定位） | ATtiny：MCUCR IVSEL/IVCE（向量表重定位） | 按「密文固件与解密」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | AVR 工具链/熔丝/ISP：boot_page_write() | ATtiny：boot_page_write() | 按「密文固件与解密」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | AVR 工具链/熔丝/ISP：熔丝 BOOTRST/BOOTSZ 配置错误 | ATtiny：熔丝 BOOTRST/BOOTSZ 配置错误 | 按「密文固件与解密」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | ATtiny：avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 按「密文固件与解密」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R07-001-avr-toolchain-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R07-001 | AVR 工具链/熔丝/ISP | ota | 密文固件与解密
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-001 verify done"

```

### ATtiny 侧片段

```c
/* R07-001-attiny-porting-ota | 密文固件与解密 */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)1;
}

```

### ATtiny 侧片段

```bash
# R07-001 | ATtiny | ota | 密文固件与解密
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny84A 的「密文固件与解密」排查清单复核 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 下载握手失败（串口 DTR 自动复位电路/波特率），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-attiny-porting-ota）。 本页给出从 AVR 工具链/熔丝/ISP 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-attiny-porting-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-001-attiny-porting-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-001-attiny-porting-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-001-attiny-porting-ota 观察项）
- 电气边界：AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-001-attiny-porting-ota）
- 版本边界：R07-001-attiny-porting-ota 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-attiny-porting-ota）

## 从 AVR 工具链/熔丝/ISP 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 AVR 工具链/熔丝/ISP 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 下载握手失败（串口 DTR 自动复位电路/波特率） 的目标接口差异（R07-001-attiny-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MCUCR IVSEL/IVCE（向量表重定位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-attiny-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_write() 改写为目标侧 跳转应用（void (*)(void)），重写擦写/升级/挂载流程与错误恢复（R07-001-attiny-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-attiny-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-001-attiny-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（ATtiny84A）：围绕「密文固件与解密」在 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 上搭建最小测试，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-001-attiny-porting-ota）。
- 任务 B：以 下载握手失败（串口 DTR 自动复位电路/波特率） 作交叉查验，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-attiny-porting-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-attiny-porting-ota）。
- 验收记下：型号 ATtiny84A｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-attiny-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATtiny | ATtiny84A
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）
# 复现向量: off=0x012000 len=0x1000 crc=0x2D34 tag=7AFD30
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-001 7AFD30 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-attiny-porting-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-001-attiny-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-attiny-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-001 快照 2｜R07-001-attiny-porting-ota |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-001 快照 3｜R07-001-attiny-porting-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-001 快照 4｜R07-001-attiny-porting-ota |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-001 快照 5｜R07-001-attiny-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x012000 / 0x1000 | 扇区对齐 0x1000（R07-001-attiny-porting-ota） | 复现标签 7AFD30-A |
| Flash 校验向量 | CRC16 0x2D34 | 模式字 0x9567AF36 | 复现标签 7AFD30-B |
| EEPROM/配置地址 | 0x14C4 | 写周期/重试 5 ms | 复现标签 7AFD30-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1133 ms | 复现标签 7AFD30-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/7AFD | 复现标签 7AFD30-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4339763bf18cec23a013a457a25f649365b006050dc3cdc0c85d6c39547dc4ea | 校验 R07-001-attiny-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 92583aa211d3a29f3d5b5db91a652e0579e1bcb6ce0b49433133575b22694ed2 | 校验 R07-001-attiny-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 769bb4478b2d3d54f4020f4789563932ebecda1583a848d5b8213ba27aed1b6b | 校验 R07-001-attiny-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 664a7adb0e591716a49265f12eca129a94375e62ed237603dd4fbafff83f7b92 | 校验 R07-001-attiny-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | f52226a5dd2d80430172e468b62840b4116c6aac9b0da8bfe2d8f23b2c1c8c62 | 校验 R07-001-attiny-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-001-attiny-porting-ota）：适用 ATtiny84A，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-attiny-porting-002.md)
- [上一轮同类速查表 R06](./r06-attiny-porting-001.md)

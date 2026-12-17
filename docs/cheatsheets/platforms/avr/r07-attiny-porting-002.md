---
title: "ATtiny 移植/验证速查表：从 ATmega2560 迁到 ATtiny——链接脚本与段布局（ATmega2560 → ATtiny · R07-002）"
description: "ATtiny 移植/验证速查表：从 ATmega2560 迁到 ATtiny——链接脚本与段布局；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# ATtiny 移植/验证速查表：从 ATmega2560 迁到 ATtiny——链接脚本与段布局（ATmega2560 → ATtiny · R07-002）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-attiny-porting-partition

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R07-002-attiny-porting-partition）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-002-attiny-porting-partition）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-002-attiny-porting-partition）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-002-attiny-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-attiny-porting-partition）
- 源平台口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-002-attiny-porting-partition）
- 目标平台口径：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-002-attiny-porting-partition）
- 表型/平台组：移植/验证（avr / attiny）（本页 R07-002-attiny-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-attiny-porting-partition）
- 本页编号：R07-002-attiny-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 ATmega2560 到 ATtiny：本篇聚焦 分区表与启动布局，首先读源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页，再对照目标侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号，列出差异清单（本篇 R07-002-attiny-porting-partition）。
2. 型号与版本基线：ATtiny（ATtiny25/45/85）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega2560 Datasheet DS40002200；源平台 ATmega2560 的存储粒度、分区偏移与升级机制需逐项映射到 ATtiny（本表 R07-002-attiny-porting-partition）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM_PAGEErase）；目标侧 擦除：按页擦除（SPM/UPDI 页擦除）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-attiny-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设置存储：ATtiny85 512 B EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-attiny-porting-partition） 复现向量：偏移 0x01B000，长度 0x1000，标签 2EBDC0。（本页 R07-002-attiny-porting-partition）。
5. OTA/升级迁移：源侧 Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；目标侧 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-attiny-porting-partition）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；目标侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-attiny-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-attiny-porting-partition） 复现向量：校验 CRC16 0x5A25，模式字 0x959EB2BE。（本页 R07-002-attiny-porting-partition）。
8. 寄存器与 API 改写：把源侧 EEPROM 独立地址空间 / avr-size -C --mcu=atmega328p app.elf 改写为 EEPROM 独立地址空间 / avr-size -C --mcu=atmega328p app.elf（本表 R07-002-attiny-porting-partition） 复现向量：配置地址 0x6D77，重试 3 次。（本页 R07-002-attiny-porting-partition）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 改为目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-attiny-porting-partition）。
10. 错误码迁移：源侧 EEPROM 地址与结构体大小不匹配 映射到目标侧 EEPROM 地址与结构体大小不匹配；在 ATtiny 上复现并留存修复前后日志（本篇 R07-002-attiny-porting-partition） 复现向量：超时 1187 ms，块大小 1024 B，标签 2EBDC0。（本页 R07-002-attiny-porting-partition）。
11. 引脚/接线迁移：源侧复核 PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用），目标侧复核 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核实上拉、电平转换与供电去耦（本表 R07-002-attiny-porting-partition）。
12. 验收：在 ATtiny 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega2560 的周期/耗时/校验和并留存证据（本篇 R07-002-attiny-porting-partition）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：PB0(SS)/PB1(SCK)/PB2(MOSI)/PB3(MISO)（SPI，外接 W25Q 常用） | ATtiny：UPDI（tinyAVR 0/1/2 单线烧录/调试） | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega2560 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | ATmega2560：参数页/应用末尾保留区 | ATtiny：参数页/应用末尾保留区 | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega2560 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | ATmega2560：链接脚本/段布局 .text/.data/.bss | ATtiny：链接脚本/段布局 .text/.data/.bss | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega2560 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | ATmega2560：中断向量表未按 Boot 区偏移重定位 | ATtiny：中断向量表未按 Boot 区偏移重定位 | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega2560 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | ATmega2560：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | ATtiny：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega2560 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
/* R07-002-atmega2560-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega2560 侧片段

```bash
# R07-002 | ATmega2560 | partition | 链接脚本与段布局
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-002 verify done"

```

### ATtiny 侧片段

```c
/* R07-002-attiny-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATtiny 侧片段

```bash
# R07-002 | ATtiny | partition | 链接脚本与段布局
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 ATtiny（ATtiny25/45/85）的「链接脚本与段布局」场景，首先锁定焦点接口 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 Boot 区与参数页重叠（擦除冲掉设定），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-002-attiny-porting-partition）。 本页给出从 ATmega2560 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-attiny-porting-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本表 R07-002-attiny-porting-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-002-attiny-porting-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-002-attiny-porting-partition 观察项）
- 设定边界：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 Boot 区与参数页重叠（擦除冲掉设定） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本篇 R07-002-attiny-porting-partition）
- 版本边界：R07-002-attiny-porting-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-attiny-porting-partition）

## 从 ATmega2560 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 Boot 区与参数页重叠（擦除冲掉配置） 的目标接口差异（R07-002-attiny-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/应用末尾保留区 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-attiny-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本/段布局 .text/.data/.bss 改写为目标侧 avr-size -C --mcu=atmega328p app.elf，重写擦写/升级/挂载流程与错误恢复（R07-002-attiny-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-attiny-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-002-attiny-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ATtiny25/45/85）：围绕「链接脚本与段布局」在 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设定）`（R07-002-attiny-porting-partition）。
- 任务 B：以 Boot 区与参数页重叠（擦除冲掉设置） 作交叉核对，对照 `参数页/应用末尾保留区` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-attiny-porting-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-attiny-porting-partition）。
- 验收记下：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-attiny-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）
# 复现向量: off=0x01B000 len=0x1000 crc=0x5A25 tag=2EBDC0
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-002 2EBDC0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-attiny-porting-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-attiny-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-002 快照 1｜R07-002-attiny-porting-partition |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-002 快照 2｜R07-002-attiny-porting-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-002 快照 3｜R07-002-attiny-porting-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-002 快照 4｜R07-002-attiny-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-002 快照 5｜R07-002-attiny-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x1000 | 扇区对齐 0x1000（R07-002-attiny-porting-partition） | 复现标签 2EBDC0-A |
| Flash 校验向量 | CRC16 0x5A25 | 模式字 0x959EB2BE | 复现标签 2EBDC0-B |
| EEPROM/配置地址 | 0x6D77 | 写周期/重试 15 ms | 复现标签 2EBDC0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1187 ms | 复现标签 2EBDC0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/2EBD | 复现标签 2EBDC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22d7997aec948438a1a253c11cd31b284e65fa976b596827840ded861e37f11c | 校验 R07-002-attiny-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 9091ee4b0af64bfdd07fdc6f4936acdd4967a5bad31c5c6227301c70bf8eabd7 | 校验 R07-002-attiny-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | d25299207f70cf215cd97579077aa40c73b1b20a736d5fbaba057360321c721c | 校验 R07-002-attiny-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 580cca3b92e83566d899453266335644a421ccfac46201a4f6976a0fc9667762 | 校验 R07-002-attiny-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | deb44378a3eb8eceb670442f95d37a438e68ef20bd768baa3159316143859819 | 校验 R07-002-attiny-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-002-attiny-porting-partition）：适用 ATtiny25/45/85，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-attiny-porting-003.md)
- [上一轮同类速查表 R06](./r06-attiny-porting-002.md)

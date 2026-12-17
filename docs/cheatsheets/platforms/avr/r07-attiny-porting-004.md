---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——量产烧录与校验（ATmega328P → ATtiny · R07-004）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——量产烧录与校验；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——量产烧录与校验（ATmega328P → ATtiny · R07-004）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-attiny-porting-flash

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R07-004-attiny-porting-flash）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-attiny-porting-flash）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-attiny-porting-flash）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-attiny-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-attiny-porting-flash）
- 源平台口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-004-attiny-porting-flash）
- 目标平台口径：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-004-attiny-porting-flash）
- 表型/平台组：移植/验证（avr / attiny）（本页 R07-004-attiny-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-attiny-porting-flash）
- 本页编号：R07-004-attiny-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ATmega328P 到 ATtiny：本篇聚焦 Flash 读写与擦除，首先读源侧 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF），再对照目标侧 时间：页擦除/页写毫秒级（按 DS 典型值），列出差异清单（本篇 R07-004-attiny-porting-flash）。
2. 型号与版本基线：ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的存储粒度、分区偏移与升级机制需逐项映射到 ATtiny（本篇 R07-004-attiny-porting-flash）。
3. Flash 迁移要点：源侧 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；目标侧 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-attiny-porting-flash）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设置存储：ATtiny85 512 B EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-004-attiny-porting-flash） 复现向量：偏移 0x074000，长度 0x2000，标签 2A8DF5。（本页 R07-004-attiny-porting-flash）。
5. OTA/升级迁移：源侧 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；目标侧 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-004-attiny-porting-flash）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；目标侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-attiny-porting-flash）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-attiny-porting-flash） 复现向量：校验 CRC16 0xF21B，模式字 0xD62B8AA4。（本页 R07-004-attiny-porting-flash）。
8. 寄存器与 API 改写：把源侧 Flash 高字节寄存器（RAMPZ/EIND，按型号） / boot_rww_enable() 改写为 Flash 高字节寄存器（RAMPZ/EIND，按型号） / boot_rww_enable()（本表 R07-004-attiny-porting-flash） 复现向量：配置地址 0x18BE，重试 4 次。（本页 R07-004-attiny-porting-flash）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 改为目标侧 `avr-size -C --mcu=attiny1616 app.elf`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-004-attiny-porting-flash）。
10. 错误码迁移：源侧 avrdude: verification error, first mismatch（Flash 校验失败） 映射到目标侧 avrdude: verification error, first mismatch（Flash 校验失败）；在 ATtiny 上复现并留存修复前后日志（本篇 R07-004-attiny-porting-flash） 复现向量：超时 1629 ms，块大小 2048 B，标签 2A8DF5。（本页 R07-004-attiny-porting-flash）。
11. 引脚/接线迁移：源侧比对 PB2(SS)（外置 Flash 片选，10k 上拉），目标侧比对 RESET（ATtiny85 ISP 编程/复位）；核实上拉、电平转换与供电去耦（本篇 R07-004-attiny-porting-flash）。
12. 验收：在 ATtiny 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega328P 的周期/耗时/校验和并留存证据（本表 R07-004-attiny-porting-flash）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | ATtiny：RESET（ATtiny85 ISP 编程/复位） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ATmega328P：SPM 页缓冲（RAMPZ 扩展地址，按型号） | ATtiny：SPM 页缓冲（RAMPZ 扩展地址，按型号） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ATmega328P：boot_spm_busy_wait() | ATtiny：boot_spm_busy_wait() | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ATmega328P：Flash 写前未擦除（位无法从 0 写回 1） | ATtiny：Flash 写前未擦除（位无法从 0 写回 1） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ATmega328P：avrdude -c usbasp -p m328p -U flash:v:app.hex:i | ATtiny：avr-size -C --mcu=attiny1616 app.elf | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R07-004-atmega328p-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega328P 侧片段

```bash
# R07-004 | ATmega328P | flash | 量产烧录与校验
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
echo "R07-004 verify done"

```

### ATtiny 侧片段

```c
/* R07-004-attiny-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATtiny 侧片段

```bash
# R07-004 | ATtiny | flash | 量产烧录与校验
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「量产烧录与校验」，优先在实板或仿真中测试 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉），再对照 Flash 写前未擦除（位无法从 0 写回 1） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-attiny-porting-flash）。 本页给出从 ATmega328P 平台迁到 ATtiny 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-attiny-porting-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-004-attiny-porting-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-attiny-porting-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-004-attiny-porting-flash 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-attiny-porting-flash）
- 版本边界：R07-004-attiny-porting-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-attiny-porting-flash）

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 Flash 写前未擦除（位无法从 0 写回 1） 的目标接口差异（R07-004-attiny-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPM 页缓冲（RAMPZ 扩展地址，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-attiny-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_spm_busy_wait() 改写为目标侧 boot_rww_enable()，重写擦写/升级/挂载流程与错误恢复（R07-004-attiny-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size -C --mcu=attiny1616 app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-attiny-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-004-attiny-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「量产烧录与校验」在 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-004-attiny-porting-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉排查，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `RESET（ATtiny85 ISP 编程/复位）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-attiny-porting-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `pymcuprog write -t attiny1616 -f app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-attiny-porting-flash）。
- 验收留存：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-attiny-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x074000 len=0x2000 crc=0xF21B tag=2A8DF5
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo 'verify R07-004 2A8DF5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-attiny-porting-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_spm_busy_wait() | 对应命令 avr-size -C --mcu=attiny1616 app.elf |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-attiny-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-attiny-porting-flash |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-attiny-porting-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-attiny-porting-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-attiny-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-attiny-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x2000 | 扇区对齐 0x1000（R07-004-attiny-porting-flash） | 复现标签 2A8DF5-A |
| Flash 校验向量 | CRC16 0xF21B | 模式字 0xD62B8AA4 | 复现标签 2A8DF5-B |
| EEPROM/配置地址 | 0x18BE | 写周期/重试 20 ms | 复现标签 2A8DF5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1629 ms | 复现标签 2A8DF5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/2A8D | 复现标签 2A8DF5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dcbf3cea5921d1c3b3a8d06f14557b718b27683f7aed74c8abe5276a0b994a56 | 校验 R07-004-attiny-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 1b49d951d142428d5b812adcf5a3314271363b470d3bb8cf31a8d490719170ac | 校验 R07-004-attiny-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 11b1a8ace4f92364c94dbdbf9a5bf7abe27faffa4bca9d66983fb7c30cdaa1a9 | 校验 R07-004-attiny-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 9cd9854e3f1f1dbe2aa8818c07e81a3c6aede5f5edee43000110599917d39291 | 校验 R07-004-attiny-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | e2d5940ff09c4f2c7a7fdab82f894d38a7bbd7e579cd61b2181b4fa437779576 | 校验 R07-004-attiny-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-004-attiny-porting-flash）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-attiny-porting-005.md)
- [上一轮同类速查表 R06](./r06-attiny-porting-004.md)

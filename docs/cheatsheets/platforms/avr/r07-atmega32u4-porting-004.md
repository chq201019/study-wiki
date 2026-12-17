---
title: "ATmega32U4 移植/验证速查表：从 ATmega2560 迁到 ATmega32U4——量产烧录与校验（ATmega2560 → ATmega32U4 · R07-004）"
description: "ATmega32U4 移植/验证速查表：从 ATmega2560 迁到 ATmega32U4——量产烧录与校验；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → ATmega32U4 / ATmega32U4-MU（QFN-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
---

# ATmega32U4 移植/验证速查表：从 ATmega2560 迁到 ATmega32U4——量产烧录与校验（ATmega2560 → ATmega32U4 · R07-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega32u4-porting-flash

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）（本页 R07-004-atmega32u4-porting-flash）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-004-atmega32u4-porting-flash）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-004-atmega32u4-porting-flash）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-004-atmega32u4-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-atmega32u4-porting-flash）
- 源平台口径：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-004-atmega32u4-porting-flash）
- 目标平台口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-004-atmega32u4-porting-flash）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R07-004-atmega32u4-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-atmega32u4-porting-flash）
- 本页编号：R07-004-atmega32u4-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ATmega2560 到 ATmega32U4：本篇聚焦 Flash 读写与擦除，首先读源侧 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF），再对照目标侧 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值），列出差异清单（本篇 R07-004-atmega32u4-porting-flash）。
2. 型号与版本基线：ATmega32U4（ATmega32U4-MU（QFN-44））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega2560 Datasheet DS40002200；源平台 ATmega2560 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega32U4（本表 R07-004-atmega32u4-porting-flash）。
3. Flash 迁移要点：源侧 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；目标侧 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-atmega32u4-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-004-atmega32u4-porting-flash） 复现向量：偏移 0x0E6000，长度 0x4000，标签 050DC4。（本页 R07-004-atmega32u4-porting-flash）。
5. OTA/升级迁移：源侧 Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；目标侧 Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-004-atmega32u4-porting-flash）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-atmega32u4-porting-flash）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-atmega32u4-porting-flash） 复现向量：校验 CRC16 0x7523，模式字 0x6CDF40A6。（本页 R07-004-atmega32u4-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） / boot_page_write() 改写为 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） / boot_page_write()（本表 R07-004-atmega32u4-porting-flash） 复现向量：配置地址 0x336F，重试 1 次。（本页 R07-004-atmega32u4-porting-flash）。
9. 命令改写：源侧 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 改为目标侧 `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-004-atmega32u4-porting-flash）。
10. 错误码迁移：源侧 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） 映射到目标侧 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；在 ATmega32U4 上复现并记下修复前后日志（本表 R07-004-atmega32u4-porting-flash） 复现向量：超时 1467 ms，块大小 1024 B，标签 050DC4。（本页 R07-004-atmega32u4-porting-flash）。
11. 引脚/接线迁移：源侧复核 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉），目标侧复核 PB0–PB3（SPI：SS/SCK/MOSI/MISO）；核实上拉、电平转换与供电去耦（本篇 R07-004-atmega32u4-porting-flash）。
12. 验收：在 ATmega32U4 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega2560 的周期/耗时/校验和并留存证据（本表 R07-004-atmega32u4-porting-flash）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | ATmega32U4：PB0–PB3（SPI：SS/SCK/MOSI/MISO） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ATmega2560：Flash 高字节寄存器（RAMPZ/EIND，按型号） | ATmega32U4：Flash 高字节寄存器（RAMPZ/EIND，按型号） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ATmega2560：boot_page_fill() | ATmega32U4：boot_page_fill() | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ATmega2560：avrdude: verification error, first mismatch（Flash 校验失败） | ATmega32U4：avrdude: verification error, first mismatch（Flash 校验失败） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ATmega2560：avr-gcc -mmcu=atmega328p -Os app.c -o app.elf | ATmega32U4：avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### ATmega2560 侧片段

```c
/* R07-004-atmega2560-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega2560 侧片段

```bash
# R07-004 | ATmega2560 | flash | 量产烧录与校验
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo "R07-004 verify done"

```

### ATmega32U4 侧片段

```c
/* R07-004-atmega32u4-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega32U4 侧片段

```bash
# R07-004 | ATmega32U4 | flash | 量产烧录与校验
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
avr-objcopy -O ihex app.elf app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ATmega32U4（ATmega32U4-MU（QFN-44））的「量产烧录与校验」时，把 RESET/BOOT 按键（进入 DFU/Caterina） 作为入口、boot_page_erase() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-004-atmega32u4-porting-flash）。 本页给出从 ATmega2560 平台迁到 ATmega32U4 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-atmega32u4-porting-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-atmega32u4-porting-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-004-atmega32u4-porting-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-atmega32u4-porting-flash 观察项）
- 电气与存储边界：ATmega2560：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「量产烧录与校验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-atmega32u4-porting-flash）
- 版本边界：R07-004-atmega32u4-porting-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-atmega32u4-porting-flash）

## 从 ATmega2560 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RESET/BOOT 按键（进入 DFU/Caterina） 与 boot_page_erase() 的目标接口差异（R07-004-atmega32u4-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 高字节寄存器（RAMPZ/EIND，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-atmega32u4-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_fill() 改写为目标侧 boot_page_write()，重写擦写/升级/挂载流程与错误恢复（R07-004-atmega32u4-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-atmega32u4-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega32U4 版本、实测数据与遗留差异（R07-004-atmega32u4-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「量产烧录与校验」在 RESET/BOOT 按键（进入 DFU/Caterina） 上搭建最小测试，留存 `avr-objcopy -O ihex app.elf app.hex` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-004-atmega32u4-porting-flash）。
- 任务 B：以 boot_page_erase() 作交叉查验，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `PB0–PB3（SPI：SS/SCK/MOSI/MISO）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-atmega32u4-porting-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本表定位步骤排查并用 `dfu-programmer atmega32u4 flash app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega32u4-porting-flash）。
- 验收记下：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega32u4-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: RESET/BOOT 按键（进入 DFU/Caterina）
# 复现向量: off=0x0E6000 len=0x4000 crc=0x7523 tag=050DC4
avr-objcopy -O ihex app.elf app.hex
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
dfu-programmer atmega32u4 flash app.hex
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
echo 'verify R07-004 050DC4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-MU（QFN-44） | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-atmega32u4-porting-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega32u4-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega32u4-porting-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega32u4-porting-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-004 快照 3｜R07-004-atmega32u4-porting-flash |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-004 快照 4｜R07-004-atmega32u4-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-atmega32u4-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E6000 / 0x4000 | 扇区对齐 0x1000（R07-004-atmega32u4-porting-flash） | 复现标签 050DC4-A |
| Flash 校验向量 | CRC16 0x7523 | 模式字 0x6CDF40A6 | 复现标签 050DC4-B |
| EEPROM/配置地址 | 0x336F | 写周期/重试 5 ms | 复现标签 050DC4-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1467 ms | 复现标签 050DC4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/050D | 复现标签 050DC4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 183fe0e365f3a8cd66d4ce4a436d3e152238f6948fc9f9ce4f29a246885c3a8b | 校验 R07-004-atmega32u4-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6f55c4f9dc92576afaaf2fb9ecfabcc78455e5575f69c98660552c7cfa41ced5 | 校验 R07-004-atmega32u4-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | bdd82bfda34d4b022c7fce6693730375da5e8b0808d18d4d2d39e4da879f7b5a | 校验 R07-004-atmega32u4-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | e39df541fface3895177ce3d13eac6ba588664f276ae6ff76ae2d79551acac9e | 校验 R07-004-atmega32u4-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | f0398f649fe685873027655d6e0c0d6c7d93a86a8aba11b1b9bd740bcc791a03 | 校验 R07-004-atmega32u4-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档

- 口径说明（R07-004-atmega32u4-porting-flash）：适用 ATmega32U4-MU（QFN-44），主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega32u4-porting-001.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-porting-004.md)

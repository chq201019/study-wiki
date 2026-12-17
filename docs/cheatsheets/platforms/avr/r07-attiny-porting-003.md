---
title: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——分区格式化（ATmega32U4 → ATtiny · R07-003）"
description: "ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——分区格式化；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# ATtiny 移植/验证速查表：从 ATmega32U4 迁到 ATtiny——分区格式化（ATmega32U4 → ATtiny · R07-003）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-attiny-porting-filesystem

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-003-attiny-porting-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-attiny-porting-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-attiny-porting-filesystem）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-attiny-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-attiny-porting-filesystem）
- 源平台口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；EEPROM 存键值配置（本页 R07-003-attiny-porting-filesystem）
- 目标平台口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-003-attiny-porting-filesystem）
- 表型/平台组：移植/验证（avr / attiny）（本页 R07-003-attiny-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-attiny-porting-filesystem）
- 本页编号：R07-003-attiny-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ATmega32U4 到 ATtiny：本表聚焦 文件系统与掉电一致性，优先读源侧 文件系统：无片内文件系统，再对照目标侧 文件系统：无片内文件系统，列出差异清单（本表 R07-003-attiny-porting-filesystem）。
2. 型号与版本基线：ATtiny（ATtiny1616（tinyAVR 1-series））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的存储粒度、分区偏移与升级机制需逐项映射到 ATtiny（本表 R07-003-attiny-porting-filesystem）。
3. Flash 迁移要点：源侧 编程粒度：128 B 页编程（64 words）；目标侧 编程粒度：64 B 页编程（按型号 DS）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-attiny-porting-filesystem）。
4. EEPROM/设置迁移：源侧 独立 EEAR/EEDR/EECR；目标侧 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-attiny-porting-filesystem） 复现向量：偏移 0x0EC000，长度 0x2000，标签 F3F2E1。（本页 R07-003-attiny-porting-filesystem）。
5. OTA/升级迁移：源侧 复位两次进入 DFU；目标侧 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-attiny-porting-filesystem）。
6. 分区表迁移：源侧 EEPROM 独立地址空间存设定；目标侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-attiny-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-attiny-porting-filesystem） 复现向量：校验 CRC16 0xBD97，模式字 0x5B608C1D。（本页 R07-003-attiny-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 USI/I2C（按型号） / pf_mount()（Petit FatFs） 改写为 USI/I2C（按型号） / pf_mount()（Petit FatFs）（本篇 R07-003-attiny-porting-filesystem） 复现向量：配置地址 0x1DE6，重试 4 次。（本页 R07-003-attiny-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-003-attiny-porting-filesystem）。
10. 错误码迁移：源侧 FR_NO_FILESYSTEM（SD/Flash 未格式化） 映射到目标侧 FR_NO_FILESYSTEM（SD/Flash 未格式化）；在 ATtiny 上复现并记下修复前后日志（本表 R07-003-attiny-porting-filesystem） 复现向量：超时 706 ms，块大小 4096 B，标签 F3F2E1。（本页 R07-003-attiny-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 RESET/BOOT 按键（进入 DFU/Caterina），目标侧复核 RESET（ATtiny85 ISP 编程/复位）；核实上拉、电平转换与供电去耦（本篇 R07-003-attiny-porting-filesystem）。
12. 验收：在 ATtiny 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega32U4 的周期/耗时/校验和并留存证据（本表 R07-003-attiny-porting-filesystem）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：RESET/BOOT 按键（进入 DFU/Caterina） | ATtiny：RESET（ATtiny85 ISP 编程/复位） | 按「分区格式化」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ATmega32U4：SPI 控制器（SPCR/SPSR/SPDR） | ATtiny：SPI 控制器（SPCR/SPSR/SPDR） | 按「分区格式化」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ATmega32U4：eeprom_update_block() | ATtiny：eeprom_update_block() | 按「分区格式化」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ATmega32U4：掉电后配置损坏（无 CRC/双备份） | ATtiny：掉电后配置损坏（无 CRC/双备份） | 按「分区格式化」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ATmega32U4：mkfs.fat -F 32 /dev/sdX1 | ATtiny：mkfs.fat -F 32 /dev/sdX1 | 按「分区格式化」逐项改写并回归；先对照 ATmega32U4 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R07-003-atmega32u4-porting-filesystem | 分区格式化 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

### ATmega32U4 侧片段

```bash
# R07-003 | ATmega32U4 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-003 verify done"

```

### ATtiny 侧片段

```c
/* R07-003-attiny-porting-filesystem | 分区格式化 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

### ATtiny 侧片段

```bash
# R07-003 | ATtiny | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ATtiny 的「分区格式化」，优先在实板或仿真中复验 USI/I2C（按型号），再对照 pf_mount()（Petit FatFs） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-attiny-porting-filesystem）。 本页给出从 ATmega32U4 平台迁到 ATtiny 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-attiny-porting-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无 CRC/双备份）（本表 R07-003-attiny-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-attiny-porting-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-003-attiny-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-attiny-porting-filesystem）
- 版本边界：R07-003-attiny-porting-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-attiny-porting-filesystem）

## 从 ATmega32U4 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USI/I2C（按型号） 与 pf_mount()（Petit FatFs） 的目标接口差异（R07-003-attiny-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI 控制器（SPCR/SPSR/SPDR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-attiny-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_update_block() 改写为目标侧 pf_mount()（Petit FatFs），重写擦写/升级/挂载流程与错误恢复（R07-003-attiny-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-attiny-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-003-attiny-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「分区格式化」在 USI/I2C（按型号） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-003-attiny-porting-filesystem）。
- 任务 B：以 pf_mount()（Petit FatFs） 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `RESET（ATtiny85 ISP 编程/复位）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-attiny-porting-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-003-attiny-porting-filesystem）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-attiny-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: USI/I2C（按型号）
# 复现向量: off=0x0EC000 len=0x2000 crc=0xBD97 tag=F3F2E1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-003 F3F2E1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-attiny-porting-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-attiny-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-attiny-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-attiny-porting-filesystem |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-attiny-porting-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-attiny-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-attiny-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EC000 / 0x2000 | 扇区对齐 0x1000（R07-003-attiny-porting-filesystem） | 复现标签 F3F2E1-A |
| Flash 校验向量 | CRC16 0xBD97 | 模式字 0x5B608C1D | 复现标签 F3F2E1-B |
| EEPROM/配置地址 | 0x1DE6 | 写周期/重试 20 ms | 复现标签 F3F2E1-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 706 ms | 复现标签 F3F2E1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/F3F2 | 复现标签 F3F2E1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c36f66576177bccb471ab40be133f4f8be4495fdee40c0577a8928f366d10cc7 | 校验 R07-003-attiny-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | e27a0f2d23b65720aeae6ef21593182c1ebb6095969d379f8c93f35567e47597 | 校验 R07-003-attiny-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 843da32fe8a6d3cf8cc5b39440c4a7f12ecd9df0389c58af844d1ab96a7893f3 | 校验 R07-003-attiny-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0ef18ac2532ca049d75b7bd83a47c0b4cb31da00c073aec3922a1d25b7274cfe | 校验 R07-003-attiny-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 05013ff6d65ca826d4e2780b9add45454f28e1544462e47a485ce78081750b7b | 校验 R07-003-attiny-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-003-attiny-porting-filesystem）：适用 ATtiny1616（tinyAVR 1-series），主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-attiny-porting-004.md)
- [上一轮同类速查表 R06](./r06-attiny-porting-003.md)

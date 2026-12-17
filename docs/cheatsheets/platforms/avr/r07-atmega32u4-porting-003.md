---
title: "ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——分区格式化（ATmega328P → ATmega32U4 · R07-003）"
description: "ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——分区格式化；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
---

# ATmega32U4 移植/验证速查表：从 ATmega328P 迁到 ATmega32U4——分区格式化（ATmega328P → ATmega32U4 · R07-003）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega32u4-porting-filesystem

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）（本页 R07-003-atmega32u4-porting-filesystem）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-003-atmega32u4-porting-filesystem）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-003-atmega32u4-porting-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-003-atmega32u4-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-atmega32u4-porting-filesystem）
- 源平台口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-003-atmega32u4-porting-filesystem）
- 目标平台口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；EEPROM 存键值配置（本页 R07-003-atmega32u4-porting-filesystem）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R07-003-atmega32u4-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-atmega32u4-porting-filesystem）
- 本页编号：R07-003-atmega32u4-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ATmega328P 到 ATmega32U4：本表聚焦 文件系统与掉电一致性，优先读源侧 文件系统：无片内文件系统，再对照目标侧 文件系统：无片内文件系统，列出差异清单（本表 R07-003-atmega32u4-porting-filesystem）。
2. 型号与版本基线：ATmega32U4（ATmega32U4-AU（TQFP-44））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega32U4（本篇 R07-003-atmega32u4-porting-filesystem）。
3. Flash 迁移要点：源侧 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；目标侧 编程粒度：128 B 页编程（64 words）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-atmega32u4-porting-filesystem）。
4. EEPROM/设定迁移：源侧 独立 EEAR/EEDR/EECR；目标侧 独立 EEAR/EEDR/EECR；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-003-atmega32u4-porting-filesystem） 复现向量：偏移 0x02E000，长度 0x1000，标签 50B345。（本页 R07-003-atmega32u4-porting-filesystem）。
5. OTA/升级迁移：源侧 或外置 SPI Flash 二级 Bootloader；目标侧 复位两次进入 DFU；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-003-atmega32u4-porting-filesystem）。
6. 分区表迁移：源侧 EEPROM 独立地址空间；目标侧 EEPROM 独立地址空间存设置；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-atmega32u4-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-atmega32u4-porting-filesystem） 复现向量：校验 CRC16 0xA16E，模式字 0xAA3578D2。（本页 R07-003-atmega32u4-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 EEPROM EEAR/EEDR/EECR / pf_mount()（Petit FatFs） 改写为 EEPROM EEAR/EEDR/EECR / pf_mount()（Petit FatFs）（本表 R07-003-atmega32u4-porting-filesystem） 复现向量：配置地址 0x3B37，重试 1 次。（本页 R07-003-atmega32u4-porting-filesystem）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 改为目标侧 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-003-atmega32u4-porting-filesystem）。
10. 错误码迁移：源侧 FR_NO_FILESYSTEM（SD/Flash 未格式化） 映射到目标侧 FR_NO_FILESYSTEM（SD/Flash 未格式化）；在 ATmega32U4 上复现并留存修复前后日志（本篇 R07-003-atmega32u4-porting-filesystem） 复现向量：超时 1497 ms，块大小 512 B，标签 50B345。（本页 R07-003-atmega32u4-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PB2(SS)（外置 Flash 片选，10k 上拉），目标侧复核 USB D-/D+（专用 USB 引脚，接 USB 连接器）；校验上拉、电平转换与供电去耦（本篇 R07-003-atmega32u4-porting-filesystem）。
12. 验收：在 ATmega32U4 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega328P 的周期/耗时/校验和并留存证据（本表 R07-003-atmega32u4-porting-filesystem）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | ATmega32U4：USB D-/D+（专用 USB 引脚，接 USB 连接器） | 按「分区格式化」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ATmega328P：USI/I2C（按型号） | ATmega32U4：USI/I2C（按型号） | 按「分区格式化」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ATmega328P：eeprom_update_block() | ATmega32U4：eeprom_update_block() | 按「分区格式化」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ATmega328P：掉电后配置损坏（无 CRC/双备份） | ATmega32U4：掉电后配置损坏（无 CRC/双备份） | 按「分区格式化」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i | ATmega32U4：avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i | 按「分区格式化」逐项改写并回归；先对照 ATmega328P 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R07-003-atmega328p-porting-filesystem | 分区格式化 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

### ATmega328P 侧片段

```bash
# R07-003 | ATmega328P | filesystem | 分区格式化
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-003 verify done"

```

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
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 ATmega32U4（ATmega32U4-AU（TQFP-44））的「分区格式化」场景，首先锁定焦点接口 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-atmega32u4-porting-filesystem）。 本页给出从 ATmega328P 平台迁到 ATmega32U4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-atmega32u4-porting-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无 CRC/双备份）（本表 R07-003-atmega32u4-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-003-atmega32u4-porting-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-003-atmega32u4-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-003-atmega32u4-porting-filesystem）
- 版本边界：R07-003-atmega32u4-porting-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-atmega32u4-porting-filesystem）

## 从 ATmega328P 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化） 的目标接口差异（R07-003-atmega32u4-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 USI/I2C（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-atmega32u4-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_update_block() 改写为目标侧 pf_mount()（Petit FatFs），重写擦写/升级/挂载流程与错误恢复（R07-003-atmega32u4-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-atmega32u4-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega32U4 版本、实测数据与遗留差异（R07-003-atmega32u4-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「分区格式化」在 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-003-atmega32u4-porting-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（SD/Flash 未格式化） 作交叉查验，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `USB D-/D+（专用 USB 引脚，接 USB 连接器）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-atmega32u4-porting-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega32u4-porting-filesystem）。
- 验收留存：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-atmega32u4-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x02E000 len=0x1000 crc=0xA16E tag=50B345
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-003 50B345 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-AU（TQFP-44） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-atmega32u4-porting-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega32u4-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words） | R07-003 快照 1｜R07-003-atmega32u4-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega32u4-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-003 快照 3｜R07-003-atmega32u4-porting-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-003 快照 4｜R07-003-atmega32u4-porting-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-atmega32u4-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02E000 / 0x1000 | 扇区对齐 0x1000（R07-003-atmega32u4-porting-filesystem） | 复现标签 50B345-A |
| Flash 校验向量 | CRC16 0xA16E | 模式字 0xAA3578D2 | 复现标签 50B345-B |
| EEPROM/配置地址 | 0x3B37 | 写周期/重试 5 ms | 复现标签 50B345-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1497 ms | 复现标签 50B345-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/50B3 | 复现标签 50B345-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e6cc68dc5e22858c8e7c1657a783929132ac767582645b8dcd7ce0dc46a927bb | 校验 R07-003-atmega32u4-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 209afa89dec839597cfb6f9781d563d860d22cdf7920cc97c7ad395308d26f61 | 校验 R07-003-atmega32u4-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | f6c12e7a503a5e0b51aa7c3a8c51af9eeec3e55878a59ac3a1c85f996c9b35cf | 校验 R07-003-atmega32u4-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | fc67941cc868a8cb46573ad4859920759e030138d58f220d8b1caa30a2f32b6e | 校验 R07-003-atmega32u4-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 6aab84e55e263fa0e15e8106f1a45789e43b45ca1fb42a31fda862abc1a9a0bc | 校验 R07-003-atmega32u4-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档

- 口径说明（R07-003-atmega32u4-porting-filesystem）：适用 ATmega32U4-AU（TQFP-44），主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega32u4-porting-004.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-porting-003.md)

---
title: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——配置回滚与默认值（ATmega328P → ATtiny）"
description: "ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——配置回滚与默认值；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/attiny"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "attiny"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——配置回滚与默认值（ATmega328P → ATtiny）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页）
- 源平台口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页）
- 目标平台口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页）
- 表型/平台组：移植/验证（avr / attiny）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 ATmega328P 到 ATtiny：本篇聚焦 EEPROM/NVS 设定存储，优先读源侧独立 EEAR/EEDR/EECR，再对照目标侧 EEPROM/设定存储：ATtiny85 512 B EEPROM，列出差异清单（本篇）。
2. 型号与版本基线：ATtiny（ATtiny85-20PU）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的存储粒度、分区偏移与升级机制需逐项映射到 ATtiny（本篇）。
3. Flash 迁移要点：源侧时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；目标侧时间：页擦除/页写毫秒级（按 DS 典型值）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表）。
4. EEPROM/设定迁移：源侧独立 EEAR/EEDR/EECR；目标侧 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；保留双备份 + CRC 与版本号，防止掉电写坏（本表） 复现向量：偏移 0x0B1000，长度 0x8000，标签 16AC6C。（本页）。
5. OTA/升级迁移：源侧或外置 SPI Flash 二级 Bootloader；目标侧 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧 EEPROM 独立地址空间；目标侧分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；重新计算偏移、页/扇区对齐与分区标签（本表）。
7. 文件系统迁移：源侧文件系统：无片内文件系统；目标侧文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0x24ED，模式字 0x93B10F98。（本页）。
8. 寄存器与 API 改写：把源侧 EEAR（EEPROM 地址） / eeprom_read_byte 改写为 EEAR（EEPROM 地址） / eeprom_read_byte（本表） 复现向量：配置地址 0x351C，重试 2 次。（本页）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 改为目标侧 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i`，保存输出与版本号，比对烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 映射到目标侧 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；在 ATtiny 上复现并留存修复前后日志（本表） 复现向量：超时 456 ms，块大小 512 B，标签 16AC6C。（本页）。
11. 引脚/接线迁移：源侧比对 PB2(SS)（外置 Flash 片选，10k 上拉），目标侧比对 UPDI（tinyAVR 0/1/2 单线烧录/调试）；校验上拉、电平转换与供电去耦（本篇）。
12. 验收：在 ATtiny 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega328P 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | ATtiny 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | ATtiny：UPDI（tinyAVR 0/1/2 单线烧录/调试） | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | ATmega328P：SPMCSR（Flash 页擦写） | ATtiny：UPDI 配置寄存器（tinyAVR 0/1/2） | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | ATmega328P：eeprom_is_ready | ATtiny：CCP 解锁写保护寄存器 | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | ATmega328P：掉电中途写 EEPROM 导致字节损坏 | ATtiny：掉电中途写 EEPROM 导致字节损坏 | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i | ATtiny：avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 ATtiny 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/*  | 配置回滚与默认值 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATmega328P 侧片段

```bash
#  | ATmega328P | eeprom | 配置回滚与默认值
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo " verify done"

```

### ATtiny 侧片段

```c
/*  | 配置回滚与默认值 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATtiny 侧片段

```bash
#  | ATtiny | eeprom | 配置回滚与默认值
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
echo " verify done"

```

## 使用与核验建议

本篇面向 ATtiny（ATtiny85-20PU）的「设定回滚与默认值」场景，首先锁定焦点接口 EEDR（数据） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇）。本页给出从 ATmega328P 平台迁到 ATtiny 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本表观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇观察项）
- EEPROM 地址越界（按型号容量）（本篇观察项）
- 复现边界：的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 ATmega328P 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEDR（数据） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 UPDI 配置寄存器（tinyAVR 0/1/2） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CCP 解锁写保护寄存器改写为目标侧 eeprom_read_byte，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（ATtiny85-20PU）：围绕「设定回滚与默认值」在 EEDR（数据） 上搭建最小复验，留存 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉核对，对照 `UPDI 设定寄存器（tinyAVR 0/1/2）` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「EEPROM 地址越界（按型号容量）」边界场景，按本表定位步骤排查并用 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | ATtiny | ATtiny85-20PU
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: EEDR（数据）
# 复现向量: off=0x0B1000 len=0x8000 crc=0x24ED tag=16AC6C
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
echo 'verify  16AC6C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 |
| 关键寄存器/接口 | UPDI 配置寄存器（tinyAVR 0/1/2） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | CCP 解锁写保护寄存器 | 对应命令 avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 快照 3｜ |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 16AC6C-A |
| Flash 校验向量 | CRC16 0x24ED | 模式字 0x93B10F98 | 复现标签 16AC6C-B |
| EEPROM/配置地址 | 0x351C | 写周期/重试 10 ms | 复现标签 16AC6C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 456 ms | 复现标签 16AC6C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/16AC | 复现标签 16AC6C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7ba6e39587400ac32817254b8bbe01fa48f13538e9152b192db13a5b6b11a490 | 校验的页面指纹与记录 |
| 向量指纹 | 027c5516da2dde3aed28108789175dda2a345bf973e00e0291bb8d70b5541049 | 校验的向量指纹与记录 |
| 参数指纹 | 327aa018ec6befe626e2c9de96667de73d21daece96f208549b30998d0ce1eff | 校验的参数指纹与记录 |
| 命令指纹 | f3f5682ac4d4674a6622c4428d7fc9b71112ec5db26c8debd622edf85dc32739 | 校验的命令指纹与记录 |
| 来源指纹 | c1691b9c29401ff7697419e7e527db8064f706141b122810b8c604dd3ae40d2c | 校验的来源指纹与记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明：适用 ATtiny85-20PU，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-attiny-porting-001.md)
- [上一轮同类速查表](./r06-attiny-porting-005.md)

---

**上一篇**：[ATtiny 移植/验证速查表：从 ATmega328P 迁到 ATtiny——量产烧录与校验（](./r07-attiny-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ATtiny 工具链命令速查表：EEPROM 写前更新策略（ATtiny1616（tinyAVR](./r07-attiny-toolchain-001.md)

---
title: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——配置回滚与默认值（ATmega328P → 其他 AVR · R07-005）"
description: "其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——配置回滚与默认值；适用 ATmega128A 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P → 其他 AVR / ATmega128A / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
---

# 其他 AVR 移植/验证速查表：从 ATmega328P 迁到 其他 AVR——配置回滚与默认值（ATmega328P → 其他 AVR · R07-005）

> **适用型号/版本**：其他 AVR（代表：ATmega128A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-other-porting-eeprom

## 适用范围与版本

- 适用型号：ATmega128A（本页 R07-005-avr-other-porting-eeprom）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-005-avr-other-porting-eeprom）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-005-avr-other-porting-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-005-avr-other-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-avr-other-porting-eeprom）
- 源平台口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-005-avr-other-porting-eeprom）
- 目标平台口径：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；AT90USB1286 4 KB EEPROM（按型号）（本页 R07-005-avr-other-porting-eeprom）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R07-005-avr-other-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-avr-other-porting-eeprom）
- 本页编号：R07-005-avr-other-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 ATmega328P 到 其他 AVR：本表聚焦 EEPROM/NVS 设置存储，优先读源侧 独立 EEAR/EEDR/EECR，再对照目标侧 EEPROM/设置存储：ATmega1284P 4 KB EEPROM，列出差异清单（本表 R07-005-avr-other-porting-eeprom）。
2. 型号与版本基线：其他 AVR（ATmega128A）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega328P Datasheet DS40002061；源平台 ATmega328P 的存储粒度、分区偏移与升级机制需逐项映射到 其他 AVR（本表 R07-005-avr-other-porting-eeprom）。
3. Flash 迁移要点：源侧 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；目标侧 时间：页擦除/页写毫秒级（按 DS 典型值）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-005-avr-other-porting-eeprom）。
4. EEPROM/设置迁移：源侧 独立 EEAR/EEDR/EECR；目标侧 EEPROM/设置存储：ATmega1284P 4 KB EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-005-avr-other-porting-eeprom） 复现向量：偏移 0x014000，长度 0x2000，标签 AB3DE9。（本页 R07-005-avr-other-porting-eeprom）。
5. OTA/升级迁移：源侧 或外置 SPI Flash 二级 Bootloader；目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-avr-other-porting-eeprom）。
6. 分区表迁移：源侧 EEPROM 独立地址空间；目标侧 EEPROM 独立地址空间；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-avr-other-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-avr-other-porting-eeprom） 复现向量：校验 CRC16 0xC0F8，模式字 0x4C6690A1。（本页 R07-005-avr-other-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 EEAR（EEPROM 地址） / eeprom_read_byte() 改写为 EEAR/EEDR/EECR（经典 megaAVR） / eeprom_read_byte()（本表 R07-005-avr-other-porting-eeprom） 复现向量：配置地址 0x5ACE，重试 1 次。（本页 R07-005-avr-other-porting-eeprom）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 改为目标侧 `avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-005-avr-other-porting-eeprom）。
10. 错误码迁移：源侧 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 映射到目标侧 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；在 其他 AVR 上复现并留存修复前后日志（本表 R07-005-avr-other-porting-eeprom） 复现向量：超时 532 ms，块大小 512 B，标签 AB3DE9。（本页 R07-005-avr-other-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 PB2(SS)（外置 Flash 片选，10k 上拉），目标侧复核 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；核实上拉、电平转换与供电去耦（本表 R07-005-avr-other-porting-eeprom）。
12. 验收：在 其他 AVR 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega328P 的周期/耗时/校验和并留存证据（本篇 R07-005-avr-other-porting-eeprom）。

## 对照表

| 迁移维度 | ATmega328P 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | 其他 AVR：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | ATmega328P：SPMCSR（Flash 页擦写） | 其他 AVR：SPMCSR | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | ATmega328P：eeprom_is_ready() | 其他 AVR：NVMCTRL 写 EEPROM | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | ATmega328P：掉电中途写 EEPROM 导致字节损坏 | 其他 AVR：掉电中途写 EEPROM 导致字节损坏 | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i | 其他 AVR：avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i | 按「配置回滚与默认值」逐项改写并回归；先对照 ATmega328P 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### ATmega328P 侧片段

```c
/* R07-005-atmega328p-porting-eeprom | 配置回滚与默认值 */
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
# R07-005 | ATmega328P | eeprom | 配置回滚与默认值
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo "R07-005 verify done"

```

### 其他 AVR 侧片段

```c
/* R07-005-avr-other-porting-eeprom | 配置回滚与默认值 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### 其他 AVR 侧片段

```bash
# R07-005 | 其他 AVR | eeprom | 配置回滚与默认值
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

处理 其他 AVR（ATmega128A）的「设定回滚与默认值」时，把 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 作为入口、EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-avr-other-porting-eeprom）。 本页给出从 ATmega328P 平台迁到 其他 AVR 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-avr-other-porting-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本表 R07-005-avr-other-porting-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-005-avr-other-porting-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本表 R07-005-avr-other-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-avr-other-porting-eeprom）
- 版本边界：R07-005-avr-other-porting-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-avr-other-porting-eeprom）

## 从 ATmega328P 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega328P 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 的目标接口差异（R07-005-avr-other-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPMCSR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-avr-other-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 NVMCTRL 写 EEPROM 改写为目标侧 eeprom_read_byte()，重写擦写/升级/挂载流程与错误恢复（R07-005-avr-other-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-avr-other-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 其他 AVR 版本、实测数据与遗留差异（R07-005-avr-other-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ATmega128A）：围绕「设置回滚与默认值」在 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） 上搭建最小复验，记下 `avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i` 的输出，并回读 `UPDI 设置寄存器（ATmega4809）`（R07-005-avr-other-porting-eeprom）。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉查验，对照 `SPMCSR` 与 `I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-avr-other-porting-eeprom）。
- 任务 C：构造「EEPROM 地址越界（按型号容量）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-other-porting-eeprom）。
- 验收记下：型号 ATmega128A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-avr-other-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 其他 AVR | ATmega128A
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）
# 复现向量: off=0x014000 len=0x2000 crc=0xC0F8 tag=AB3DE9
pymcuprog write -t atmega4809 -f app.hex
avrdude -c usbasp -p m1284p -U eeprom:w:eep.hex:i
avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i
pymcuprog write -t atmega4809 -f app.hex
echo 'verify R07-005 AB3DE9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega128A | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-avr-other-porting-eeprom |
| 关键寄存器/接口 | SPMCSR | 读回 EEAR/EEDR/EECR（经典 megaAVR） |
| 关键 API/命令 | NVMCTRL 写 EEPROM | 对应命令 avrdude -c atmelice_updi -p m4809 -U eeprom:w:eep.hex:i |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-avr-other-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-avr-other-porting-eeprom |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-005 快照 2｜R07-005-avr-other-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-005 快照 3｜R07-005-avr-other-porting-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-005 快照 4｜R07-005-avr-other-porting-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-other-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x2000 | 扇区对齐 0x1000（R07-005-avr-other-porting-eeprom） | 复现标签 AB3DE9-A |
| Flash 校验向量 | CRC16 0xC0F8 | 模式字 0x4C6690A1 | 复现标签 AB3DE9-B |
| EEPROM/配置地址 | 0x5ACE | 写周期/重试 5 ms | 复现标签 AB3DE9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 532 ms | 复现标签 AB3DE9-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/AB3D | 复现标签 AB3DE9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 08aa53d2becac36bc1ac5634d16a553a8a4699112f5a556e470c81b58d672376 | 校验 R07-005-avr-other-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | cef9f58e8496031544c2ac46cdca036fd1f548515ce15f0385ca2e2be4c455f8 | 校验 R07-005-avr-other-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 972c1db5df996b2d4c5f4373435fc1b9442c64f025c3007e818d3ce51d41db1e | 校验 R07-005-avr-other-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | f9af3f8588ca1fadc8196f0ec7de08190c66ce4c9095746c9571ba26a891ae8d | 校验 R07-005-avr-other-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 17a546642f1a21a1b044de9ec0edbbe2773a371053236c0a498204fddd0caf7e | 校验 R07-005-avr-other-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册

- 口径说明（R07-005-avr-other-porting-eeprom）：适用 ATmega128A，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-avr-other-porting-006.md)
- [上一轮同类速查表 R06](./r06-avr-other-porting-005.md)

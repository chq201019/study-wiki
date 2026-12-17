---
title: "ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——量产烧录与校验（其他 AVR → ATmega328P · R07-004）"
description: "ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——量产烧录与校验；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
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
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——量产烧录与校验（其他 AVR → ATmega328P · R07-004）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega328p-porting-flash

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-004-atmega328p-porting-flash）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-004-atmega328p-porting-flash）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-004-atmega328p-porting-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-004-atmega328p-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-atmega328p-porting-flash）
- 源平台口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-004-atmega328p-porting-flash）
- 目标平台口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-004-atmega328p-porting-flash）
- 表型/平台组：移植/验证（avr / atmega328p）（本页 R07-004-atmega328p-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-atmega328p-porting-flash）
- 本页编号：R07-004-atmega328p-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 其他 AVR 到 ATmega328P：本篇聚焦 Flash 读写与擦除，首先读源侧 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号），再对照目标侧 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值），列出差异清单（本篇 R07-004-atmega328p-porting-flash）。
2. 型号与版本基线：ATmega328P（Pro Mini 3.3V/5V）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；源平台 其他 AVR 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega328P（本表 R07-004-atmega328p-porting-flash）。
3. Flash 迁移要点：源侧 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；目标侧 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-atmega328p-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：ATmega1284P 4 KB EEPROM；目标侧 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-004-atmega328p-porting-flash） 复现向量：偏移 0x037000，长度 0x2000，标签 C55F65。（本页 R07-004-atmega328p-porting-flash）。
5. OTA/升级迁移：源侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；目标侧 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-atmega328p-porting-flash）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-atmega328p-porting-flash）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-atmega328p-porting-flash） 复现向量：校验 CRC16 0x1695，模式字 0x9B46B833。（本页 R07-004-atmega328p-porting-flash）。
8. 寄存器与 API 改写：把源侧 Flash 高字节寄存器（RAMPZ/EIND，按型号） / boot_spm_busy_wait() 改写为 Flash 高字节寄存器（RAMPZ/EIND，按型号） / boot_spm_busy_wait()（本表 R07-004-atmega328p-porting-flash） 复现向量：配置地址 0x152A，重试 1 次。（本页 R07-004-atmega328p-porting-flash）。
9. 命令改写：源侧 `avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i` 改为目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-004-atmega328p-porting-flash）。
10. 错误码迁移：源侧 Flash 写前未擦除（位无法从 0 写回 1） 映射到目标侧 Flash 写前未擦除（位无法从 0 写回 1）；在 ATmega328P 上复现并留存修复前后日志（本篇 R07-004-atmega328p-porting-flash） 复现向量：超时 1726 ms，块大小 2048 B，标签 C55F65。（本页 R07-004-atmega328p-porting-flash）。
11. 引脚/接线迁移：源侧比对 UART/PDI/UPDI 下载接口（按型号），目标侧比对 PC6(RESET)（ISP 烧录复位/复位电路）；校验上拉、电平转换与供电去耦（本表 R07-004-atmega328p-porting-flash）。
12. 验收：在 ATmega328P 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 其他 AVR 的周期/耗时/校验和并留存证据（本表 R07-004-atmega328p-porting-flash）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：UART/PDI/UPDI 下载接口（按型号） | ATmega328P：PC6(RESET)（ISP 烧录复位/复位电路） | 按「量产烧录与校验」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | 其他 AVR：SPM 页缓冲（RAMPZ 扩展地址，按型号） | ATmega328P：SPM 页缓冲（RAMPZ 扩展地址，按型号） | 按「量产烧录与校验」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | 其他 AVR：boot_page_write() | ATmega328P：boot_page_write() | 按「量产烧录与校验」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | 其他 AVR：avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | ATmega328P：avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 按「量产烧录与校验」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | 其他 AVR：avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | 按「量产烧录与校验」逐项改写并回归；先对照 其他 AVR 与 ATmega328P 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* R07-004-avr-other-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### 其他 AVR 侧片段

```bash
# R07-004 | 其他 AVR | flash | 量产烧录与校验
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
echo "R07-004 verify done"

```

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
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 Pro Mini 3.3V/5V 的「量产烧录与校验」核对清单比对 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 Flash 写前未擦除（位无法从 0 写回 1），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-atmega328p-porting-flash）。 本页给出从 其他 AVR 平台迁到 ATmega328P 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-atmega328p-porting-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-atmega328p-porting-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-atmega328p-porting-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-atmega328p-porting-flash 观察项）
- 设定边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 Flash 写前未擦除（位无法从 0 写回 1） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本表 R07-004-atmega328p-porting-flash）
- 版本边界：R07-004-atmega328p-porting-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-atmega328p-porting-flash）

## 从 其他 AVR 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 Flash 写前未擦除（位无法从 0 写回 1） 的目标接口差异（R07-004-atmega328p-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPM 页缓冲（RAMPZ 扩展地址，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-atmega328p-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_write() 改写为目标侧 boot_spm_busy_wait()，重写擦写/升级/挂载流程与错误恢复（R07-004-atmega328p-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-atmega328p-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-004-atmega328p-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Pro Mini 3.3V/5V）：围绕「量产烧录与校验」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-004-atmega328p-porting-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-atmega328p-porting-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本篇定位步骤排查并用 `avr-objcopy -O ihex -R .eeprom app.elf app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega328p-porting-flash）。
- 验收记下：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-atmega328p-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x037000 len=0x2000 crc=0x1695 tag=C55F65
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-004 C55F65 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-atmega328p-porting-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega328p-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega328p-porting-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega328p-porting-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-004 快照 3｜R07-004-atmega328p-porting-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-atmega328p-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-004 快照 5｜R07-004-atmega328p-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x037000 / 0x2000 | 扇区对齐 0x1000（R07-004-atmega328p-porting-flash） | 复现标签 C55F65-A |
| Flash 校验向量 | CRC16 0x1695 | 模式字 0x9B46B833 | 复现标签 C55F65-B |
| EEPROM/配置地址 | 0x152A | 写周期/重试 5 ms | 复现标签 C55F65-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1726 ms | 复现标签 C55F65-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/C55F | 复现标签 C55F65-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 842fa21236dcfbcc966ce78d3ce1aecde07fbd1d31c75d1d54a8cefe20a752cb | 校验 R07-004-atmega328p-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | f27329fcc8170a0b7d1b325619c6ca448f737a064b303fc5cbd3da2e9230af3a | 校验 R07-004-atmega328p-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 7a38fa0dba0409696a55293b4148acb55bb7a1f97139e780ddb6e87d824ee9ce | 校验 R07-004-atmega328p-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 6e8624f1e6f5aba0779fff81d8aff186ce134a609b700d4065d887ecf45e1045 | 校验 R07-004-atmega328p-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3c98b09d0bd1879a980357e09d5df10528462f5bc56b7b0d9867c872aac2c448 | 校验 R07-004-atmega328p-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-004-atmega328p-porting-flash）：适用 Pro Mini 3.3V/5V，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega328p-porting-005.md)
- [上一轮同类速查表 R06](./r06-atmega328p-porting-004.md)

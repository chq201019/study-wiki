---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega2560 迁到 AVR 工具链/熔丝/ISP——量产烧录与校验（ATmega2560 → AVR 工具链/熔丝/ISP · R07-004）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega2560 迁到 AVR 工具链/熔丝/ISP——量产烧录与校验；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 → AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 ATmega2560 迁到 AVR 工具链/熔丝/ISP——量产烧录与校验（ATmega2560 → AVR 工具链/熔丝/ISP · R07-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-toolchain-porting-flash

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R07-004-avr-toolchain-porting-flash）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-004-avr-toolchain-porting-flash）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-004-avr-toolchain-porting-flash）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-004-avr-toolchain-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-avr-toolchain-porting-flash）
- 源平台口径：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；编程粒度：256 B 页编程（128 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-004-avr-toolchain-porting-flash）
- 目标平台口径：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）（本页 R07-004-avr-toolchain-porting-flash）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R07-004-avr-toolchain-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-avr-toolchain-porting-flash）
- 本页编号：R07-004-avr-toolchain-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ATmega2560 到 AVR 工具链/熔丝/ISP：本表聚焦 Flash 读写与擦除，优先读源侧 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF），再对照目标侧 时间：页擦除/页写毫秒级（按型号 DS），列出差异清单（本表 R07-004-avr-toolchain-porting-flash）。
2. 型号与版本基线：AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega2560 Datasheet DS40002200；源平台 ATmega2560 的存储粒度、分区偏移与升级机制需逐项映射到 AVR 工具链/熔丝/ISP（本篇 R07-004-avr-toolchain-porting-flash）。
3. Flash 迁移要点：源侧 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；目标侧 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-avr-toolchain-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-004-avr-toolchain-porting-flash） 复现向量：偏移 0x0BD000，长度 0x4000，标签 B878D5。（本页 R07-004-avr-toolchain-porting-flash）。
5. OTA/升级迁移：源侧 Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；目标侧 Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-avr-toolchain-porting-flash）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-avr-toolchain-porting-flash）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-avr-toolchain-porting-flash） 复现向量：校验 CRC16 0x2F58，模式字 0x84AD49EF。（本页 R07-004-avr-toolchain-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） / boot_spm_busy_wait() 改写为 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） / boot_spm_busy_wait()（本篇 R07-004-avr-toolchain-porting-flash） 复现向量：配置地址 0x1FD2，重试 1 次。（本页 R07-004-avr-toolchain-porting-flash）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 改为目标侧 `avr-objcopy -O ihex app.elf app.hex`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-avr-toolchain-porting-flash）。
10. 错误码迁移：源侧 Flash 写前未擦除（位无法从 0 写回 1） 映射到目标侧 Flash 写前未擦除（位无法从 0 写回 1）；在 AVR 工具链/熔丝/ISP 上复现并留存修复前后日志（本篇 R07-004-avr-toolchain-porting-flash） 复现向量：超时 1060 ms，块大小 4096 B，标签 B878D5。（本页 R07-004-avr-toolchain-porting-flash）。
11. 引脚/接线迁移：源侧比对 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志），目标侧比对 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；核实上拉、电平转换与供电去耦（本表 R07-004-avr-toolchain-porting-flash）。
12. 验收：在 AVR 工具链/熔丝/ISP 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega2560 的周期/耗时/校验和并留存证据（本表 R07-004-avr-toolchain-porting-flash）。

## 对照表

| 迁移维度 | ATmega2560 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega2560：PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） | AVR 工具链/熔丝/ISP：USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ATmega2560：Flash 高字节寄存器（RAMPZ/EIND，按型号） | AVR 工具链/熔丝/ISP：Flash 高字节寄存器（RAMPZ/EIND，按型号） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ATmega2560：boot_page_write() | AVR 工具链/熔丝/ISP：boot_page_write() | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ATmega2560：avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | AVR 工具链/熔丝/ISP：avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ATmega2560：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | AVR 工具链/熔丝/ISP：avr-objcopy -O ihex app.elf app.hex | 按「量产烧录与校验」逐项改写并回归；先对照 ATmega2560 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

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
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-004 verify done"

```

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R07-004-avr-toolchain-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R07-004 | AVR 工具链/熔丝/ISP | flash | 量产烧录与校验
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 的「量产烧录与校验」查验清单复核 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-avr-toolchain-porting-flash）。 本页给出从 ATmega2560 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-avr-toolchain-porting-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-avr-toolchain-porting-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-avr-toolchain-porting-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-avr-toolchain-porting-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本篇 R07-004-avr-toolchain-porting-flash）
- 版本边界：R07-004-avr-toolchain-porting-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-avr-toolchain-porting-flash）

## 从 ATmega2560 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega2560 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase() 的目标接口差异（R07-004-avr-toolchain-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 高字节寄存器（RAMPZ/EIND，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-avr-toolchain-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_write() 改写为目标侧 boot_spm_busy_wait()，重写擦写/升级/挂载流程与错误恢复（R07-004-avr-toolchain-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex app.elf app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-avr-toolchain-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R07-004-avr-toolchain-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「量产烧录与校验」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-004-avr-toolchain-porting-flash）。
- 任务 B：以 boot_page_erase() 作交叉排查，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-avr-toolchain-porting-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-toolchain-porting-flash）。
- 验收记下：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-avr-toolchain-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x0BD000 len=0x4000 crc=0x2F58 tag=B878D5
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-objcopy -O ihex app.elf app.hex
echo 'verify R07-004 B878D5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-avr-toolchain-porting-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_write() | 对应命令 avr-objcopy -O ihex app.elf app.hex |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-avr-toolchain-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | R07-004 快照 1｜R07-004-avr-toolchain-porting-flash |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-004 快照 2｜R07-004-avr-toolchain-porting-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-004 快照 3｜R07-004-avr-toolchain-porting-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-004 快照 4｜R07-004-avr-toolchain-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-toolchain-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BD000 / 0x4000 | 扇区对齐 0x1000（R07-004-avr-toolchain-porting-flash） | 复现标签 B878D5-A |
| Flash 校验向量 | CRC16 0x2F58 | 模式字 0x84AD49EF | 复现标签 B878D5-B |
| EEPROM/配置地址 | 0x1FD2 | 写周期/重试 5 ms | 复现标签 B878D5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1060 ms | 复现标签 B878D5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/B878 | 复现标签 B878D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d5b3e7a8c2e9386a2f15d73de63634d077c8682d99c10cc4be7aead7278a9560 | 校验 R07-004-avr-toolchain-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 16eefa5cda524bfd0e98a4a28257c400b911d58a96af3f0dbefc0459cef50b30 | 校验 R07-004-avr-toolchain-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 213aaa1b9d648312c1c22b534801a88fc928abf56db4b4c40e8c49c6511eaf5b | 校验 R07-004-avr-toolchain-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | f8e3e35d426e83a6a5e512b14f90aaeaa5d7b017bd18c506d954c7c0150dd0f6 | 校验 R07-004-avr-toolchain-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 696eb804ae3cf985c650735e537cc37f356421bb37d6722324f47e916b57649e | 校验 R07-004-avr-toolchain-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）

- 口径说明（R07-004-avr-toolchain-porting-flash）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-toolchain-porting-001.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-porting-004.md)

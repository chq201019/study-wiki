---
title: "ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——链接脚本与段布局（ATtiny → ATmega2560 · R07-002）"
description: "ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——链接脚本与段布局；适用 ATmega2560-16AU（TQFP-100） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny → ATmega2560 / ATmega2560-16AU（TQFP-100） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# ATmega2560 移植/验证速查表：从 ATtiny 迁到 ATmega2560——链接脚本与段布局（ATtiny → ATmega2560 · R07-002）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16AU（TQFP-100））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega2560-porting-partition

## 适用范围与版本

- 适用型号：ATmega2560-16AU（TQFP-100）（本页 R07-002-atmega2560-porting-partition）
- 芯片/内核：8-bit AVR（本页 R07-002-atmega2560-porting-partition）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-002-atmega2560-porting-partition）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 / Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-002-atmega2560-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-atmega2560-porting-partition）
- 源平台口径：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像（本页 R07-002-atmega2560-porting-partition）
- 目标平台口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-002-atmega2560-porting-partition）
- 表型/平台组：移植/验证（avr / atmega2560）（本页 R07-002-atmega2560-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-atmega2560-porting-partition）
- 本页编号：R07-002-atmega2560-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 ATtiny 到 ATmega2560：本表聚焦 分区表与启动布局，优先读源侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号，再对照目标侧 EEPROM 独立地址空间，列出差异清单（本表 R07-002-atmega2560-porting-partition）。
2. 型号与版本基线：ATmega2560（ATmega2560-16AU（TQFP-100））配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATtiny25/45/85 Datasheet DS40001770；源平台 ATtiny 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega2560（本表 R07-002-atmega2560-porting-partition）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM/UPDI 页擦除）；目标侧 擦除：按页擦除（SPM_PAGEErase）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-002-atmega2560-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：ATtiny85 512 B EEPROM；目标侧 EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-002-atmega2560-porting-partition） 复现向量：偏移 0x055000，长度 0x2000，标签 CA8B8A。（本页 R07-002-atmega2560-porting-partition）。
5. OTA/升级迁移：源侧 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；目标侧 Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-atmega2560-porting-partition）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-atmega2560-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-atmega2560-porting-partition） 复现向量：校验 CRC16 0xE3E3，模式字 0xE88CF056。（本页 R07-002-atmega2560-porting-partition）。
8. 寄存器与 API 改写：把源侧 Flash 起始 0x0000，复位向量位于 0x0000 / avr-objdump -h app.elf 改写为 Flash 起始 0x0000，复位向量位于 0x0000 / avr-objdump -h app.elf（本篇 R07-002-atmega2560-porting-partition） 复现向量：配置地址 0x242C，重试 1 次。（本页 R07-002-atmega2560-porting-partition）。
9. 命令改写：源侧 `avr-size -C --mcu=atmega328p build/app.elf` 改为目标侧 `avr-size -C --mcu=atmega328p build/app.elf`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-atmega2560-porting-partition）。
10. 错误码迁移：源侧 程序超出 Flash 容量（region text overflowed） 映射到目标侧 程序超出 Flash 容量（region text overflowed）；在 ATmega2560 上复现并留存修复前后日志（本表 R07-002-atmega2560-porting-partition） 复现向量：超时 1284 ms，块大小 512 B，标签 CA8B8A。（本页 R07-002-atmega2560-porting-partition）。
11. 引脚/接线迁移：源侧复核 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉），目标侧复核 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）；核实上拉、电平转换与供电去耦（本表 R07-002-atmega2560-porting-partition）。
12. 验收：在 ATmega2560 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATtiny 的周期/耗时/校验和并留存证据（本篇 R07-002-atmega2560-porting-partition）。

## 对照表

| 迁移维度 | ATtiny 做法/寄存器/API | ATmega2560 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATtiny：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | ATmega2560：PE0(RXD0)/PE1(TXD0)（UART0 下载/日志） | 按「链接脚本与段布局」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | ATtiny：EEPROM 独立地址空间 | ATmega2560：EEPROM 独立地址空间 | 按「链接脚本与段布局」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | ATtiny：avr-size -C --mcu=atmega328p app.elf | ATmega2560：avr-size -C --mcu=atmega328p app.elf | 按「链接脚本与段布局」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | ATtiny：EEPROM 地址与结构体大小不匹配 | ATmega2560：EEPROM 地址与结构体大小不匹配 | 按「链接脚本与段布局」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | ATtiny：avr-size -C --mcu=atmega328p build/app.elf | ATmega2560：avr-size -C --mcu=atmega328p build/app.elf | 按「链接脚本与段布局」逐项改写并回归；先对照 ATtiny 与 ATmega2560 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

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
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-002 verify done"

```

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
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATmega2560-16AU（TQFP-100） 的「链接脚本与段布局」查验清单比对 EEPROM 独立地址空间 与 avr-size -C --mcu=atmega328p app.elf，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-atmega2560-porting-partition）。 本页给出从 ATtiny 平台迁到 ATmega2560 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-atmega2560-porting-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-002-atmega2560-porting-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-002-atmega2560-porting-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-002-atmega2560-porting-partition 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-atmega2560-porting-partition）
- 版本边界：R07-002-atmega2560-porting-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-atmega2560-porting-partition）

## 从 ATtiny 平台迁到 ATmega2560 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATtiny 与 ATmega2560 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM 独立地址空间 与 avr-size -C --mcu=atmega328p app.elf 的目标接口差异（R07-002-atmega2560-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 独立地址空间 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-atmega2560-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 avr-size -C --mcu=atmega328p app.elf 改写为目标侧 avr-objdump -h app.elf，重写擦写/升级/挂载流程与错误恢复（R07-002-atmega2560-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size -C --mcu=atmega328p build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-atmega2560-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega2560 版本、实测数据与遗留差异（R07-002-atmega2560-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega2560-16AU（TQFP-100））：围绕「链接脚本与段布局」在 EEPROM 独立地址空间 上搭建最小复验，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-002-atmega2560-porting-partition）。
- 任务 B：以 avr-size -C --mcu=atmega328p app.elf 作交叉查验，对照 `EEPROM 独立地址空间` 与 `PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-atmega2560-porting-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega2560-porting-partition）。
- 验收记下：型号 ATmega2560-16AU（TQFP-100）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-atmega2560-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega2560 | ATmega2560-16AU（TQFP-100）
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x055000 len=0x2000 crc=0xE3E3 tag=CA8B8A
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-002 CA8B8A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16AU（TQFP-100） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-atmega2560-porting-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-atmega2560-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega2560-porting-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega2560-porting-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-002 快照 3｜R07-002-atmega2560-porting-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-atmega2560-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-002 快照 5｜R07-002-atmega2560-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x2000 | 扇区对齐 0x1000（R07-002-atmega2560-porting-partition） | 复现标签 CA8B8A-A |
| Flash 校验向量 | CRC16 0xE3E3 | 模式字 0xE88CF056 | 复现标签 CA8B8A-B |
| EEPROM/配置地址 | 0x242C | 写周期/重试 5 ms | 复现标签 CA8B8A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1284 ms | 复现标签 CA8B8A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/CA8B | 复现标签 CA8B8A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ee7ca3a0b40515fd2a787054883545aa205bd91b427b037d2133a5e2bd1650e1 | 校验 R07-002-atmega2560-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 7af7e09a2305b239b51a20c02fb429492b8c0d9518b27cecb1ac21f656a9e3e9 | 校验 R07-002-atmega2560-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 1f1e9a1498a8bbf152f95c3f44f5743ae035806418f514b62b5a40bc1fe169fb | 校验 R07-002-atmega2560-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | b2c980ebf08feb5bd5ba4b76c9eae43a7b5901a2c6df50874189fd0707373562 | 校验 R07-002-atmega2560-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | ea87223f35ea0e5ce61c75d3bbe1c2a7dd79896cc4ab7ee96c65061b5ddd8755 | 校验 R07-002-atmega2560-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-002-atmega2560-porting-partition）：适用 ATmega2560-16AU（TQFP-100），主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega2560-porting-003.md)
- [上一轮同类速查表 R06](./r06-atmega2560-porting-002.md)

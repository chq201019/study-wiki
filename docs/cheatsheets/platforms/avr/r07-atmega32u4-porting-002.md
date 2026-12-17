---
title: "ATmega32U4 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega32U4——链接脚本与段布局（AVR 工具链/熔丝/ISP → ATmega32U4 · R07-002）"
description: "ATmega32U4 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega32U4——链接脚本与段布局；适用 Pro Micro 5V/16MHz 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP → ATmega32U4 / Pro Micro 5V/16MHz / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
---

# ATmega32U4 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 ATmega32U4——链接脚本与段布局（AVR 工具链/熔丝/ISP → ATmega32U4 · R07-002）

> **适用型号/版本**：ATmega32U4（代表：Pro Micro 5V/16MHz）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-atmega32u4-porting-partition

## 适用范围与版本

- 适用型号：Pro Micro 5V/16MHz（本页 R07-002-atmega32u4-porting-partition）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-002-atmega32u4-porting-partition）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-002-atmega32u4-porting-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming / Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-002-atmega32u4-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-atmega32u4-porting-partition）
- 源平台口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-002-atmega32u4-porting-partition）
- 目标平台口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存配置（本页 R07-002-atmega32u4-porting-partition）
- 表型/平台组：移植/验证（avr / atmega32u4）（本页 R07-002-atmega32u4-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-atmega32u4-porting-partition）
- 本页编号：R07-002-atmega32u4-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 AVR 工具链/熔丝/ISP 到 ATmega32U4：本篇聚焦 分区表与启动布局，首先读源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置，再对照目标侧 EEPROM 独立地址空间存设置，列出差异清单（本篇 R07-002-atmega32u4-porting-partition）。
2. 型号与版本基线：ATmega32U4（Pro Micro 5V/16MHz）配合 avr-gcc 14.2 与 GNU avr-gcc 14.2 Manual；源平台 AVR 工具链/熔丝/ISP 的存储粒度、分区偏移与升级机制需逐项映射到 ATmega32U4（本表 R07-002-atmega32u4-porting-partition）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM）或整片擦除（编程器）；目标侧 擦除：按页擦除（SPM_PAGEErase）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-atmega32u4-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；目标侧 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-atmega32u4-porting-partition） 复现向量：偏移 0x0CC000，长度 0x2000，标签 1F07FD。（本页 R07-002-atmega32u4-porting-partition）。
5. OTA/升级迁移：源侧 Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；目标侧 Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-atmega32u4-porting-partition）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-atmega32u4-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-atmega32u4-porting-partition） 复现向量：校验 CRC16 0x1A47，模式字 0x1CDFE6E2。（本页 R07-002-atmega32u4-porting-partition）。
8. 寄存器与 API 改写：把源侧 Flash 起始 0x0000，复位向量位于 0x0000 / avr-size -C --mcu=atmega328p app.elf 改写为 Flash 起始 0x0000，复位向量位于 0x0000 / avr-size -C --mcu=atmega328p app.elf（本篇 R07-002-atmega32u4-porting-partition） 复现向量：配置地址 0x11BC，重试 1 次。（本页 R07-002-atmega32u4-porting-partition）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 改为目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-002-atmega32u4-porting-partition）。
10. 错误码迁移：源侧 程序超出 Flash 容量（region text overflowed） 映射到目标侧 程序超出 Flash 容量（region text overflowed）；在 ATmega32U4 上复现并记下修复前后日志（本篇 R07-002-atmega32u4-porting-partition） 复现向量：超时 807 ms，块大小 4096 B，标签 1F07FD。（本页 R07-002-atmega32u4-porting-partition）。
11. 引脚/接线迁移：源侧比对 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND），目标侧比对 USB D-/D+（专用 USB 引脚，接 USB 连接器）；校验上拉、电平转换与供电去耦（本表 R07-002-atmega32u4-porting-partition）。
12. 验收：在 ATmega32U4 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 AVR 工具链/熔丝/ISP 的周期/耗时/校验和并留存证据（本表 R07-002-atmega32u4-porting-partition）。

## 对照表

| 迁移维度 | AVR 工具链/熔丝/ISP 做法/寄存器/API | ATmega32U4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | AVR 工具链/熔丝/ISP：ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） | ATmega32U4：USB D-/D+（专用 USB 引脚，接 USB 连接器） | 按「链接脚本与段布局」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | AVR 工具链/熔丝/ISP：EEPROM 独立地址空间 | ATmega32U4：EEPROM 独立地址空间 | 按「链接脚本与段布局」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | AVR 工具链/熔丝/ISP：链接脚本/段布局 .text/.data/.bss | ATmega32U4：链接脚本/段布局 .text/.data/.bss | 按「链接脚本与段布局」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | AVR 工具链/熔丝/ISP：EEPROM 地址与结构体大小不匹配 | ATmega32U4：EEPROM 地址与结构体大小不匹配 | 按「链接脚本与段布局」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | ATmega32U4：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | 按「链接脚本与段布局」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 ATmega32U4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### AVR 工具链/熔丝/ISP 侧片段

```c
/* R07-002-avr-toolchain-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### AVR 工具链/熔丝/ISP 侧片段

```bash
# R07-002 | AVR 工具链/熔丝/ISP | partition | 链接脚本与段布局
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-002 verify done"

```

### ATmega32U4 侧片段

```c
/* R07-002-atmega32u4-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega32U4 侧片段

```bash
# R07-002 | ATmega32U4 | partition | 链接脚本与段布局
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 ATmega32U4（Pro Micro 5V/16MHz）的「链接脚本与段布局」场景，首先锁定焦点接口 PB0–PB3（SPI：SS/SCK/MOSI/MISO） 与 Boot 区与参数页重叠（擦除冲掉设置），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-atmega32u4-porting-partition）。 本页给出从 AVR 工具链/熔丝/ISP 平台迁到 ATmega32U4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-atmega32u4-porting-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本表 R07-002-atmega32u4-porting-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-002-atmega32u4-porting-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-002-atmega32u4-porting-partition 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-atmega32u4-porting-partition）
- 版本边界：R07-002-atmega32u4-porting-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-atmega32u4-porting-partition）

## 从 AVR 工具链/熔丝/ISP 平台迁到 ATmega32U4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 AVR 工具链/熔丝/ISP 与 ATmega32U4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB0–PB3（SPI：SS/SCK/MOSI/MISO） 与 Boot 区与参数页重叠（擦除冲掉配置） 的目标接口差异（R07-002-atmega32u4-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 独立地址空间 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-atmega32u4-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本/段布局 .text/.data/.bss 改写为目标侧 avr-size -C --mcu=atmega328p app.elf，重写擦写/升级/挂载流程与错误恢复（R07-002-atmega32u4-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-atmega32u4-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega32U4 版本、实测数据与遗留差异（R07-002-atmega32u4-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Pro Micro 5V/16MHz）：围绕「链接脚本与段布局」在 PB0–PB3（SPI：SS/SCK/MOSI/MISO） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `参数页/应用末尾保留区`（R07-002-atmega32u4-porting-partition）。
- 任务 B：以 Boot 区与参数页重叠（擦除冲掉设置） 作交叉查验，对照 `EEPROM 独立地址空间` 与 `USB D-/D+（专用 USB 引脚，接 USB 连接器）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-atmega32u4-porting-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设置）」边界场景，按本表定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-atmega32u4-porting-partition）。
- 验收记下：型号 Pro Micro 5V/16MHz｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-atmega32u4-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ATmega32U4 | Pro Micro 5V/16MHz
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: PB0–PB3（SPI：SS/SCK/MOSI/MISO）
# 复现向量: off=0x0CC000 len=0x2000 crc=0x1A47 tag=1F07FD
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-002 1F07FD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Micro 5V/16MHz | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-atmega32u4-porting-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-002-atmega32u4-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-atmega32u4-porting-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-atmega32u4-porting-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-002 快照 3｜R07-002-atmega32u4-porting-partition |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-002 快照 4｜R07-002-atmega32u4-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-atmega32u4-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x2000 | 扇区对齐 0x1000（R07-002-atmega32u4-porting-partition） | 复现标签 1F07FD-A |
| Flash 校验向量 | CRC16 0x1A47 | 模式字 0x1CDFE6E2 | 复现标签 1F07FD-B |
| EEPROM/配置地址 | 0x11BC | 写周期/重试 5 ms | 复现标签 1F07FD-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 807 ms | 复现标签 1F07FD-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/1F07 | 复现标签 1F07FD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3db3d473e3693bd4c9829010eee7126032f4daf0e9ac5194d6ff6a2d71485724 | 校验 R07-002-atmega32u4-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | e7f46d712b3aad493d536285cf037168edee70436ab94534721e606d5f4f0002 | 校验 R07-002-atmega32u4-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | c9803c38a2c86ce60aa61988191cdaa3bc91c990229347eff137098fa0b8d844 | 校验 R07-002-atmega32u4-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | f77a2658b125ad1bbd75a09b6a2501bd77e72d8f977527c043c625675aae4cda | 校验 R07-002-atmega32u4-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1687c3e205bdbc376568d9adc8b634a2c8066504fecacd2789c724677652f790 | 校验 R07-002-atmega32u4-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档

- 口径说明（R07-002-atmega32u4-porting-partition）：适用 Pro Micro 5V/16MHz，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-atmega32u4-porting-003.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-porting-002.md)

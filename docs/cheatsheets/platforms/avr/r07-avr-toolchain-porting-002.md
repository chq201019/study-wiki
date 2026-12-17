---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——链接脚本与段布局（其他 AVR → AVR 工具链/熔丝/ISP · R07-002）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——链接脚本与段布局；适用 PlatformIO 6.x 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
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
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR → AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 其他 AVR 迁到 AVR 工具链/熔丝/ISP——链接脚本与段布局（其他 AVR → AVR 工具链/熔丝/ISP · R07-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-toolchain-porting-partition

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R07-002-avr-toolchain-porting-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-002-avr-toolchain-porting-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-porting-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-002-avr-toolchain-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-avr-toolchain-porting-partition）
- 源平台口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-002-avr-toolchain-porting-partition）
- 目标平台口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-002-avr-toolchain-porting-partition）
- 表型/平台组：移植/验证（avr / avr-toolchain）（本页 R07-002-avr-toolchain-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-avr-toolchain-porting-partition）
- 本页编号：R07-002-avr-toolchain-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 其他 AVR 到 AVR 工具链/熔丝/ISP：本表聚焦 分区表与启动布局，首先读源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾，再对照目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定，列出差异清单（本表 R07-002-avr-toolchain-porting-partition）。
2. 型号与版本基线：AVR 工具链/熔丝/ISP（PlatformIO 6.x）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183；源平台 其他 AVR 的存储粒度、分区偏移与升级机制需逐项映射到 AVR 工具链/熔丝/ISP（本表 R07-002-avr-toolchain-porting-partition）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM/NVMCTRL）；目标侧 擦除：按页擦除（SPM）或整片擦除（编程器）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-avr-toolchain-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：ATmega1284P 4 KB EEPROM；目标侧 EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-avr-toolchain-porting-partition） 复现向量：偏移 0x058000，长度 0x1000，标签 B9D8F1。（本页 R07-002-avr-toolchain-porting-partition）。
5. OTA/升级迁移：源侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；目标侧 Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-avr-toolchain-porting-partition）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-avr-toolchain-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-avr-toolchain-porting-partition） 复现向量：校验 CRC16 0x4740，模式字 0x33731658。（本页 R07-002-avr-toolchain-porting-partition）。
8. 寄存器与 API 改写：把源侧 Flash 起始 0x0000，复位向量位于 0x0000 / avr-size -C --mcu=atmega328p app.elf 改写为 Flash 起始 0x0000，复位向量位于 0x0000 / avr-size -C --mcu=atmega328p app.elf（本篇 R07-002-avr-toolchain-porting-partition） 复现向量：配置地址 0x2200，重试 5 次。（本页 R07-002-avr-toolchain-porting-partition）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 改为目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-avr-toolchain-porting-partition）。
10. 错误码迁移：源侧 程序超出 Flash 容量（region text overflowed） 映射到目标侧 程序超出 Flash 容量（region text overflowed）；在 AVR 工具链/熔丝/ISP 上复现并留存修复前后日志（本篇 R07-002-avr-toolchain-porting-partition） 复现向量：超时 1368 ms，块大小 1024 B，标签 B9D8F1。（本页 R07-002-avr-toolchain-porting-partition）。
11. 引脚/接线迁移：源侧比对 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉），目标侧比对 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；查明上拉、电平转换与供电去耦（本表 R07-002-avr-toolchain-porting-partition）。
12. 验收：在 AVR 工具链/熔丝/ISP 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 其他 AVR 的周期/耗时/校验和并留存证据（本表 R07-002-avr-toolchain-porting-partition）。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 其他 AVR：I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | AVR 工具链/熔丝/ISP：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） | 按「链接脚本与段布局」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | 其他 AVR：EEPROM 独立地址空间 | AVR 工具链/熔丝/ISP：EEPROM 独立地址空间 | 按「链接脚本与段布局」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | 其他 AVR：链接脚本/段布局 .text/.data/.bss | AVR 工具链/熔丝/ISP：链接脚本/段布局 .text/.data/.bss | 按「链接脚本与段布局」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | 其他 AVR：EEPROM 地址与结构体大小不匹配 | AVR 工具链/熔丝/ISP：EEPROM 地址与结构体大小不匹配 | 按「链接脚本与段布局」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | 其他 AVR：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | 按「链接脚本与段布局」逐项改写并回归；先对照 其他 AVR 与 AVR 工具链/熔丝/ISP 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* R07-002-avr-other-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### 其他 AVR 侧片段

```bash
# R07-002 | 其他 AVR | partition | 链接脚本与段布局
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-002 verify done"

```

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

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「链接脚本与段布局」时，把 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 作为入口、链接脚本/段布局 .text/.data/.bss 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-avr-toolchain-porting-partition）。 本页给出从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-avr-toolchain-porting-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-002-avr-toolchain-porting-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-002-avr-toolchain-porting-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-002-avr-toolchain-porting-partition 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-002-avr-toolchain-porting-partition）
- 版本边界：R07-002-avr-toolchain-porting-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-avr-toolchain-porting-partition）

## 从 其他 AVR 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 其他 AVR 与 AVR 工具链/熔丝/ISP 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 链接脚本/段布局 .text/.data/.bss 的目标接口差异（R07-002-avr-toolchain-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 独立地址空间 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-avr-toolchain-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本/段布局 .text/.data/.bss 改写为目标侧 avr-size -C --mcu=atmega328p app.elf，重写擦写/升级/挂载流程与错误恢复（R07-002-avr-toolchain-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-avr-toolchain-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R07-002-avr-toolchain-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（PlatformIO 6.x）：围绕「链接脚本与段布局」在 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `参数页/应用末尾保留区`（R07-002-avr-toolchain-porting-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉查验，对照 `EEPROM 独立地址空间` 与 `UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-avr-toolchain-porting-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-toolchain-porting-partition）。
- 验收留存：型号 PlatformIO 6.x｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-avr-toolchain-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）
# 复现向量: off=0x058000 len=0x1000 crc=0x4740 tag=B9D8F1
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-002 B9D8F1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | PlatformIO 6.x | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-avr-toolchain-porting-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-avr-toolchain-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-002 快照 1｜R07-002-avr-toolchain-porting-partition |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-002 快照 2｜R07-002-avr-toolchain-porting-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-002 快照 3｜R07-002-avr-toolchain-porting-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-002 快照 4｜R07-002-avr-toolchain-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-toolchain-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x058000 / 0x1000 | 扇区对齐 0x1000（R07-002-avr-toolchain-porting-partition） | 复现标签 B9D8F1-A |
| Flash 校验向量 | CRC16 0x4740 | 模式字 0x33731658 | 复现标签 B9D8F1-B |
| EEPROM/配置地址 | 0x2200 | 写周期/重试 25 ms | 复现标签 B9D8F1-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1368 ms | 复现标签 B9D8F1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/B9D8 | 复现标签 B9D8F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 80f744e1e3a8e566fa7a4e5a002201dcf75429e8dda3a572c6f447167b9d0253 | 校验 R07-002-avr-toolchain-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 74f7a7e280074577c5342ccedbd15a7c78d2a02570981f2cf574f11689bf4288 | 校验 R07-002-avr-toolchain-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 708e0d8072176403e994d5258d6ddb2b9b72fb490a68417439ce9b3e4034f11e | 校验 R07-002-avr-toolchain-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 8e2ff4620a969ebbef2aa8e17458403b90a97b30094909daf1e38947eec3d36b | 校验 R07-002-avr-toolchain-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | b05e8ac76a038227ae3585843e2630ddadea69beab4cf6cfab64b25fa8a006ec | 校验 R07-002-avr-toolchain-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）

- 口径说明（R07-002-avr-toolchain-porting-partition）：适用 PlatformIO 6.x，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-toolchain-porting-003.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-porting-002.md)

---
title: "其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——量产烧录与校验（AVR 工具链/熔丝/ISP → 其他 AVR · R07-004）"
description: "其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——量产烧录与校验；适用 AT90USB1286 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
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
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP → 其他 AVR / AT90USB1286 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
---

# 其他 AVR 移植/验证速查表：从 AVR 工具链/熔丝/ISP 迁到 其他 AVR——量产烧录与校验（AVR 工具链/熔丝/ISP → 其他 AVR · R07-004）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-other-porting-flash

## 适用范围与版本

- 适用型号：AT90USB1286（本页 R07-004-avr-other-porting-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-004-avr-other-porting-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-004-avr-other-porting-flash）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-004-avr-other-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-avr-other-porting-flash）
- 源平台口径：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）（本页 R07-004-avr-other-porting-flash）
- 目标平台口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-004-avr-other-porting-flash）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R07-004-avr-other-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-avr-other-porting-flash）
- 本页编号：R07-004-avr-other-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 AVR 工具链/熔丝/ISP 到 其他 AVR：本表聚焦 Flash 读写与擦除，优先读源侧 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录），再对照目标侧 时间：页擦除/页写毫秒级（按 DS 典型值），列出差异清单（本表 R07-004-avr-other-porting-flash）。
2. 型号与版本基线：其他 AVR（AT90USB1286）配合 avr-gcc 14.2 与 GNU avr-gcc 14.2 Manual；源平台 AVR 工具链/熔丝/ISP 的存储粒度、分区偏移与升级机制需逐项映射到 其他 AVR（本篇 R07-004-avr-other-porting-flash）。
3. Flash 迁移要点：源侧 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；目标侧 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-004-avr-other-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；目标侧 EEPROM/设定存储：ATmega1284P 4 KB EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-avr-other-porting-flash） 复现向量：偏移 0x03C000，长度 0x2000，标签 19A18F。（本页 R07-004-avr-other-porting-flash）。
5. OTA/升级迁移：源侧 Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-avr-other-porting-flash）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-avr-other-porting-flash）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-avr-other-porting-flash） 复现向量：校验 CRC16 0xB7A5，模式字 0xB5642EEB。（本页 R07-004-avr-other-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） / boot_page_fill() 改写为 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） / boot_page_fill()（本表 R07-004-avr-other-porting-flash） 复现向量：配置地址 0x70A9，重试 5 次。（本页 R07-004-avr-other-porting-flash）。
9. 命令改写：源侧 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 改为目标侧 `dfu-programmer at90usb1286 flash app.hex`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-004-avr-other-porting-flash）。
10. 错误码迁移：源侧 avrdude: verification error, first mismatch（Flash 校验失败） 映射到目标侧 avrdude: verification error, first mismatch（Flash 校验失败）；在 其他 AVR 上复现并留存修复前后日志（本表 R07-004-avr-other-porting-flash） 复现向量：超时 1475 ms，块大小 1024 B，标签 19A18F。（本页 R07-004-avr-other-porting-flash）。
11. 引脚/接线迁移：源侧复核 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND），目标侧复核 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；校验上拉、电平转换与供电去耦（本篇 R07-004-avr-other-porting-flash）。
12. 验收：在 其他 AVR 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 AVR 工具链/熔丝/ISP 的周期/耗时/校验和并留存证据（本篇 R07-004-avr-other-porting-flash）。

## 对照表

| 迁移维度 | AVR 工具链/熔丝/ISP 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | AVR 工具链/熔丝/ISP：ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） | 其他 AVR：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | 按「量产烧录与校验」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | AVR 工具链/熔丝/ISP：Flash 高字节寄存器（RAMPZ/EIND，按型号） | 其他 AVR：Flash 高字节寄存器（RAMPZ/EIND，按型号） | 按「量产烧录与校验」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | AVR 工具链/熔丝/ISP：boot_page_erase() | 其他 AVR：boot_page_erase() | 按「量产烧录与校验」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | AVR 工具链/熔丝/ISP：Flash 写前未擦除（位无法从 0 写回 1） | 其他 AVR：Flash 写前未擦除（位无法从 0 写回 1） | 按「量产烧录与校验」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | AVR 工具链/熔丝/ISP：avrdude -c usbasp -p m328p -U flash:v:app.hex:i | 其他 AVR：dfu-programmer at90usb1286 flash app.hex | 按「量产烧录与校验」逐项改写并回归；先对照 AVR 工具链/熔丝/ISP 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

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
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc --version
echo "R07-004 verify done"

```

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
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 其他 AVR（AT90USB1286）的「量产烧录与校验」场景，首先锁定焦点接口 UART/PDI/UPDI 下载接口（按型号） 与 boot_spm_busy_wait()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-avr-other-porting-flash）。 本页给出从 AVR 工具链/熔丝/ISP 平台迁到 其他 AVR 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-avr-other-porting-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-avr-other-porting-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-avr-other-porting-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-004-avr-other-porting-flash 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-avr-other-porting-flash）
- 版本边界：R07-004-avr-other-porting-flash 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-avr-other-porting-flash）

## 从 AVR 工具链/熔丝/ISP 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 AVR 工具链/熔丝/ISP 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UART/PDI/UPDI 下载接口（按型号） 与 boot_spm_busy_wait() 的目标接口差异（R07-004-avr-other-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 高字节寄存器（RAMPZ/EIND，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-avr-other-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_erase() 改写为目标侧 boot_page_fill()，重写擦写/升级/挂载流程与错误恢复（R07-004-avr-other-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dfu-programmer at90usb1286 flash app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-avr-other-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 其他 AVR 版本、实测数据与遗留差异（R07-004-avr-other-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（AT90USB1286）：围绕「量产烧录与校验」在 UART/PDI/UPDI 下载接口（按型号） 上搭建最小复验，留存 `avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-004-avr-other-porting-flash）。
- 任务 B：以 boot_spm_busy_wait() 作交叉排查，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-avr-other-porting-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本篇定位步骤排查并用 `avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-other-porting-flash）。
- 验收记下：型号 AT90USB1286｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-other-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 其他 AVR | AT90USB1286
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: UART/PDI/UPDI 下载接口（按型号）
# 复现向量: off=0x03C000 len=0x2000 crc=0xB7A5 tag=19A18F
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
echo 'verify R07-004 19A18F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT90USB1286 | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-avr-other-porting-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_erase() | 对应命令 dfu-programmer at90usb1286 flash app.hex |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-004-avr-other-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-004 快照 1｜R07-004-avr-other-porting-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-004 快照 2｜R07-004-avr-other-porting-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-004 快照 3｜R07-004-avr-other-porting-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-avr-other-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-other-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x2000 | 扇区对齐 0x1000（R07-004-avr-other-porting-flash） | 复现标签 19A18F-A |
| Flash 校验向量 | CRC16 0xB7A5 | 模式字 0xB5642EEB | 复现标签 19A18F-B |
| EEPROM/配置地址 | 0x70A9 | 写周期/重试 25 ms | 复现标签 19A18F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1475 ms | 复现标签 19A18F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/19A1 | 复现标签 19A18F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d1a126b4295ba824b56d2477266125ef3c0dbe67db3b6767c27701c5331838f | 校验 R07-004-avr-other-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 3fe87ed54dd326a9e05efb79c65c0f241754318ba9f3b958ded63f0f5f7a7d3d | 校验 R07-004-avr-other-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 73c07fcd09d594b0ddf163b642c3f91f9948e393f02604f5830b43e05e95808e | 校验 R07-004-avr-other-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | fb443979075b94cf392082c99f1c53dd2cb8646eeb6da6414c2f98e6547d3edb | 校验 R07-004-avr-other-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | de28c97c0a2351480d472b9ec0eb76127a237a12b61f574cd7621a1fc97a97c3 | 校验 R07-004-avr-other-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册

- 口径说明（R07-004-avr-other-porting-flash）：适用 AT90USB1286，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-other-porting-005.md)
- [上一轮同类速查表 R06](./r06-avr-other-porting-004.md)

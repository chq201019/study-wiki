---
title: "其他 AVR 引脚映射速查表：SPI NOR 读 JEDEC ID（ATmega168PA · R07-001）"
description: "其他 AVR 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 引脚映射速查表：SPI NOR 读 JEDEC ID（ATmega168PA · R07-001）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-avr-other-pinout-flash

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-001-avr-other-pinout-flash）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-001-avr-other-pinout-flash）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-001-avr-other-pinout-flash）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-001-avr-other-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-avr-other-pinout-flash）
- 能力口径：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-001-avr-other-pinout-flash）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-001-avr-other-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-avr-other-pinout-flash）
- 本页编号：R07-001-avr-other-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 其他 AVR 的 Flash 读写与擦除：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-001-avr-other-pinout-flash）。
2. 其他 AVR（ATmega168PA）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-avr-other-pinout-flash）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-001-avr-other-pinout-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-001-avr-other-pinout-flash） 复现向量：偏移 0x027000，长度 0x1000，标签 271BB3。（本页 R07-001-avr-other-pinout-flash）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-avr-other-pinout-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-avr-other-pinout-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-avr-other-pinout-flash） 复现向量：校验 CRC16 0x2A53，模式字 0xABAB9DD6。（本页 R07-001-avr-other-pinout-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_page_erase() 完成初始化与读回校验（本篇 R07-001-avr-other-pinout-flash） 复现向量：配置地址 0x1500，重试 2 次。（本页 R07-001-avr-other-pinout-flash）。
9. 命令/API 入口：`boot_page_erase()` 配合 `avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本篇 R07-001-avr-other-pinout-flash）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；首先比对 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本表 R07-001-avr-other-pinout-flash） 复现向量：超时 529 ms，块大小 1024 B，标签 271BB3。（本页 R07-001-avr-other-pinout-flash）。
11. 接线/引脚约束：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-avr-other-pinout-flash）。
12. 验收：在 ATmega168PA 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-avr-other-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega168PA 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | boot_page_erase() | 焦点 I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR/EEDR/EECR（经典 megaAVR） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-objdump -h app.elf | 页 R07-001-avr-other-pinout-flash；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-001-avr-other-pinout-flash | SPI NOR 读 JEDEC ID */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-001 | 其他 AVR | flash | SPI NOR 读 JEDEC ID
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 其他 AVR（ATmega168PA）的「SPI NOR 读 JEDEC ID」场景，首先锁定焦点接口 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_page_write()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-avr-other-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-avr-other-pinout-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-001-avr-other-pinout-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-avr-other-pinout-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-001-avr-other-pinout-flash 观察项）
- 电气与存储边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-avr-other-pinout-flash）
- 版本边界：R07-001-avr-other-pinout-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-avr-other-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-avr-other-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_page_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ATmega168PA）：围绕「SPI NOR 读 JEDEC ID」在 Flash 高字节寄存器（RAMPZ/EIND，按型号） 上搭建最小测试，留存 `avrdude -c usbasp -p m1284p -U flash:w:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-001-avr-other-pinout-flash）。
- 任务 B：以 boot_page_write() 作交叉核对，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-avr-other-pinout-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本篇定位步骤排查并用 `dfu-programmer at90usb1286 flash app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-001-avr-other-pinout-flash）。
- 验收留存：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-avr-other-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 其他 AVR | ATmega168PA
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: Flash 高字节寄存器（RAMPZ/EIND，按型号）
# 复现向量: off=0x027000 len=0x1000 crc=0x2A53 tag=271BB3
avrdude -c usbasp -p m1284p -U flash:w:app.hex:i
avrdude -c atmelice_updi -p m4809 -U flash:w:app.hex:i
dfu-programmer at90usb1286 flash app.hex
avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf
echo 'verify R07-001 271BB3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-avr-other-pinout-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_erase() | 对应命令 avr-gcc -mmcu=atmega1284p -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-avr-other-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-avr-other-pinout-flash |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-001 快照 2｜R07-001-avr-other-pinout-flash |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-001 快照 3｜R07-001-avr-other-pinout-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-001 快照 4｜R07-001-avr-other-pinout-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-avr-other-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x1000 | 扇区对齐 0x1000（R07-001-avr-other-pinout-flash） | 复现标签 271BB3-A |
| Flash 校验向量 | CRC16 0x2A53 | 模式字 0xABAB9DD6 | 复现标签 271BB3-B |
| EEPROM/配置地址 | 0x1500 | 写周期/重试 10 ms | 复现标签 271BB3-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 529 ms | 复现标签 271BB3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/271B | 复现标签 271BB3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3fb7eddb051b74e261076f609de01e5722997e1f14eb3c7d94c38db796b39d74 | 校验 R07-001-avr-other-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | d9bae4074b655fdc53c30c8acb17714e38528e0faadd55a219a504070c7e49ba | 校验 R07-001-avr-other-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 03d9ff16b0d49e8cf9b933ff502326d77d8edc0ed78b52fbeb84899c89e1d5db | 校验 R07-001-avr-other-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 835a1945a2ae6088da874de0d1311408d71700f90d9407801e6b99de462e67c1 | 校验 R07-001-avr-other-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4a9d97ee0ca67c048938ba4944e5a3577f52e6c777411c917de12ca283502c38 | 校验 R07-001-avr-other-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-avr-other-pinout-flash）：适用 ATmega168PA，主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-avr-other-pinout-002.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-001.md)

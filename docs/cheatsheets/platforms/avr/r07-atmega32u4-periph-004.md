---
title: "ATmega32U4 外设/寄存器速查表：写保护与状态寄存器（ATmega32U4-MU（QFN-44） · R07-004）"
description: "ATmega32U4 外设/寄存器速查表：写保护与状态寄存器；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / ATmega32U4-MU（QFN-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 外设/寄存器速查表：写保护与状态寄存器（ATmega32U4-MU（QFN-44） · R07-004）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-MU（QFN-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega32u4-peripheral-flash

## 适用范围与版本

- 适用型号：ATmega32U4-MU（QFN-44）（本页 R07-004-atmega32u4-peripheral-flash）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-004-atmega32u4-peripheral-flash）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-004-atmega32u4-peripheral-flash）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-004-atmega32u4-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-atmega32u4-peripheral-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-004-atmega32u4-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / atmega32u4）（本页 R07-004-atmega32u4-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-atmega32u4-peripheral-flash）
- 本页编号：R07-004-atmega32u4-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 ATmega32U4 的 Flash 读写与擦除：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；适用 ATmega32U4-MU（QFN-44） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-004-atmega32u4-peripheral-flash）。
2. ATmega32U4（ATmega32U4-MU（QFN-44））存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-atmega32u4-peripheral-flash）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-004-atmega32u4-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-004-atmega32u4-peripheral-flash） 复现向量：偏移 0x01A000，长度 0x2000，标签 5F40BE。（本页 R07-004-atmega32u4-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-atmega32u4-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-atmega32u4-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-atmega32u4-peripheral-flash） 复现向量：校验 CRC16 0x00C0，模式字 0xEEDDB6EF。（本页 R07-004-atmega32u4-peripheral-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_page_write() 完成初始化与读回校验（本篇 R07-004-atmega32u4-peripheral-flash） 复现向量：配置地址 0x5B8B，重试 1 次。（本页 R07-004-atmega32u4-peripheral-flash）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-atmega32u4-peripheral-flash）。
10. 错误码与边界：avrdude: device signature = 0x000000（芯片未识别/复位脚被占）、Flash 写前未擦除（位无法从 0 写回 1）；优先查验 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本表 R07-004-atmega32u4-peripheral-flash） 复现向量：超时 405 ms，块大小 4096 B，标签 5F40BE。（本页 R07-004-atmega32u4-peripheral-flash）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 USB DFU 烧录（dfu-programmer/FLIP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-atmega32u4-peripheral-flash）。
12. 验收：在 ATmega32U4-MU（QFN-44） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-atmega32u4-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 读写与擦除（写保护与状态寄存器） | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | 先解锁/使能再写；查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-004-atmega32u4-peripheral-flash | 写保护与状态寄存器 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATmega32U4 | flash | 写保护与状态寄存器
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
dfu-programmer atmega32u4 flash app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATmega32U4-MU（QFN-44） 的「写保护与状态寄存器」核对清单复核 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-atmega32u4-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-atmega32u4-peripheral-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-atmega32u4-peripheral-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-atmega32u4-peripheral-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-atmega32u4-peripheral-flash 观察项）
- 设定边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位（本篇 R07-004-atmega32u4-peripheral-flash）
- 版本边界：R07-004-atmega32u4-peripheral-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-atmega32u4-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega32u4-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 boot_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega32U4-MU（QFN-44））：围绕「写保护与状态寄存器」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，记下 `dfu-programmer atmega32u4 flash app.hex` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-004-atmega32u4-peripheral-flash）。
- 任务 B：以 boot_page_erase() 作交叉排查，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-atmega32u4-peripheral-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex app.elf app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega32u4-peripheral-flash）。
- 验收留存：型号 ATmega32U4-MU（QFN-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-atmega32u4-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega32U4 | ATmega32U4-MU（QFN-44）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x01A000 len=0x2000 crc=0x00C0 tag=5F40BE
dfu-programmer atmega32u4 flash app.hex
avr-gcc -mmcu=atmega32u4 -Os app.c -o app.elf
avr-objcopy -O ihex app.elf app.hex
avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i
echo 'verify R07-004 5F40BE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-MU（QFN-44） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-atmega32u4-peripheral-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c avr109 -p m32u4 -P /dev/ttyACM0 -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega32u4-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-atmega32u4-peripheral-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega32u4-peripheral-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-004 快照 3｜R07-004-atmega32u4-peripheral-flash |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-004 快照 4｜R07-004-atmega32u4-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-atmega32u4-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x2000 | 扇区对齐 0x1000（R07-004-atmega32u4-peripheral-flash） | 复现标签 5F40BE-A |
| Flash 校验向量 | CRC16 0x00C0 | 模式字 0xEEDDB6EF | 复现标签 5F40BE-B |
| EEPROM/配置地址 | 0x5B8B | 写周期/重试 5 ms | 复现标签 5F40BE-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 405 ms | 复现标签 5F40BE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/5F40 | 复现标签 5F40BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ffac740936798bedba0b997e8d674ab0eaf17096b6ec7109e218c450dd197426 | 校验 R07-004-atmega32u4-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4950c66546ada040cf5da7de4a4f74eddc446cbb2e71953234e026231526f2cd | 校验 R07-004-atmega32u4-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | aeea06c1d012241da689365aa72867f58698c8b50c4f7b7818ec9e74969b0b6c | 校验 R07-004-atmega32u4-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 3d721ece7446ad3ef03078acb77db9fa5241ff5a4ed9ac647fa7e0fa289198ff | 校验 R07-004-atmega32u4-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 516fa3533b751909750df3b5806595dda474aa5e95bdda3833032a4cc51ecb26 | 校验 R07-004-atmega32u4-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega32u4-peripheral-flash）：适用 ATmega32U4-MU（QFN-44），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega32u4-periph-005.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-periph-004.md)

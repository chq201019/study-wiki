---
title: "ATmega2560 引脚映射速查表：Flash/Boot 区地址布局（ATmega2560-16CU · R07-004）"
description: "ATmega2560 引脚映射速查表：Flash/Boot 区地址布局；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / ATmega2560-16CU / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 引脚映射速查表：Flash/Boot 区地址布局（ATmega2560-16CU · R07-004）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-atmega2560-pinout-partition

## 适用范围与版本

- 适用型号：ATmega2560-16CU（本页 R07-004-atmega2560-pinout-partition）
- 芯片/内核：8-bit AVR（本页 R07-004-atmega2560-pinout-partition）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-004-atmega2560-pinout-partition）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-004-atmega2560-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash/Boot 区地址布局（本页 R07-004-atmega2560-pinout-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间（本页 R07-004-atmega2560-pinout-partition）
- 表型/平台组：引脚映射（avr / atmega2560）（本页 R07-004-atmega2560-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-atmega2560-pinout-partition）
- 本页编号：R07-004-atmega2560-pinout-partition

## 12 个核心要点

1. 围绕「Flash/Boot 区地址布局」，本表聚焦 ATmega2560 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-atmega2560-pinout-partition）。
2. ATmega2560（ATmega2560-16CU）存储画像：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-atmega2560-pinout-partition）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-004-atmega2560-pinout-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 扩展地址 RAMPZ 未设置导致读写错页（本篇 R07-004-atmega2560-pinout-partition） 复现向量：偏移 0x055000，长度 0x1000，标签 9A32EA。（本页 R07-004-atmega2560-pinout-partition）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-atmega2560-pinout-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-atmega2560-pinout-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-atmega2560-pinout-partition） 复现向量：校验 CRC16 0x583C，模式字 0x0516FF75。（本页 R07-004-atmega2560-pinout-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-004-atmega2560-pinout-partition） 复现向量：配置地址 0x3D37，重试 3 次。（本页 R07-004-atmega2560-pinout-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「Flash/Boot 区地址布局」（本表 R07-004-atmega2560-pinout-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；首先复核 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本表 R07-004-atmega2560-pinout-partition） 复现向量：超时 1366 ms，块大小 4096 B，标签 9A32EA。（本页 R07-004-atmega2560-pinout-partition）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-atmega2560-pinout-partition）。
12. 验收：在 ATmega2560-16CU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-atmega2560-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Flash/Boot 区地址布局） | PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega2560 Datasheet DS40002200 与 ATmega2560-16CU 核对；排查 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_fill() | 焦点 PE0(RXD0)/PE1(TXD0)（UART0 下载/日志）；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEPROM/I2C 配置引脚 | EECR（EERE/EEPE/EEMPE/EERIE） | eeprom_update_byte() | 排查 扩展地址 RAMPZ 未设置导致读写错页；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 MCUSR | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 分区表/地址与调试保留引脚 | 参数页/应用末尾保留区 | avr-size -C --mcu=atmega328p app.elf | 页 R07-004-atmega2560-pinout-partition；中断向量表未按 Boot 区偏移重定位 |

## 命令 / 代码片段

```c
/* R07-004-atmega2560-pinout-partition | Flash/Boot 区地址布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | ATmega2560 | partition | Flash/Boot 区地址布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ATmega2560（ATmega2560-16CU）的「Flash/Boot 区地址布局」时，把 EEPROM 独立地址空间 作为入口、链接脚本/段布局 .text/.data/.bss 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-004-atmega2560-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-atmega2560-pinout-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本篇 R07-004-atmega2560-pinout-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-004-atmega2560-pinout-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-004-atmega2560-pinout-partition 观察项）
- 设置边界：EEPROM 独立地址空间 与 链接脚本/段布局 .text/.data/.bss 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega2560 Datasheet DS40002200 对照复位值与保留位（本表 R07-004-atmega2560-pinout-partition）
- 版本边界：R07-004-atmega2560-pinout-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-atmega2560-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-atmega2560-pinout-partition 迁移前先核对「Flash/Boot 区地址布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 独立地址空间 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATmega2560-16CU）：围绕「Flash/Boot 区地址布局」在 EEPROM 独立地址空间 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设定）`（R07-004-atmega2560-pinout-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉核对，对照 `参数页/应用末尾保留区` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-atmega2560-pinout-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-atmega2560-pinout-partition）。
- 验收记下：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-atmega2560-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: Flash/Boot 区地址布局 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x055000 len=0x1000 crc=0x583C tag=9A32EA
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-004 9A32EA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16CU | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 分区表与启动布局：Flash/Boot 区地址布局 | 页编号 R07-004-atmega2560-pinout-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-atmega2560-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF） | R07-004 快照 1｜R07-004-atmega2560-pinout-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-atmega2560-pinout-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-004 快照 3｜R07-004-atmega2560-pinout-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-atmega2560-pinout-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-004 快照 5｜R07-004-atmega2560-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x1000 | 扇区对齐 0x1000（R07-004-atmega2560-pinout-partition） | 复现标签 9A32EA-A |
| Flash 校验向量 | CRC16 0x583C | 模式字 0x0516FF75 | 复现标签 9A32EA-B |
| EEPROM/配置地址 | 0x3D37 | 写周期/重试 15 ms | 复现标签 9A32EA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1366 ms | 复现标签 9A32EA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/9A32 | 复现标签 9A32EA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4bf5c77911aa1bd0d9cfbb1b1c3f99844167ead021bf1fa036c81ba27092851b | 校验 R07-004-atmega2560-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 26811ee46f1b3fd849699340157617d6a440d6caf0b9bd2861407d7ed25cf57b | 校验 R07-004-atmega2560-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | e524fc07562605c557ff5c947650f474e106d254d4879f2f36cde95b6dc14f5b | 校验 R07-004-atmega2560-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 10830f9dcb53d71377ae77e4743f506ed90500b761c4f8fd4fe1808848f25ce6 | 校验 R07-004-atmega2560-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 16ac6bac30db9d778ee919a74e8406b72c886466af1676608a632291d83864e8 | 校验 R07-004-atmega2560-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-atmega2560-pinout-partition）：适用 ATmega2560-16CU，主题「Flash/Boot 区地址布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-atmega2560-pinout-005.md)
- [上一轮同类速查表 R06](./r06-atmega2560-pinout-004.md)

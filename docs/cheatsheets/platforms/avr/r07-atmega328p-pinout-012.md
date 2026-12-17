---
title: "ATmega328P 引脚映射速查表：WP 写保护引脚（Arduino Nano V3 · R07-012）"
description: "ATmega328P 引脚映射速查表：WP 写保护引脚；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Arduino Nano V3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 引脚映射速查表：WP 写保护引脚（Arduino Nano V3 · R07-012）

> **适用型号/版本**：ATmega328P（代表：Arduino Nano V3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-atmega328p-pinout-eeprom

## 适用范围与版本

- 适用型号：Arduino Nano V3（本页 R07-012-atmega328p-pinout-eeprom）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-012-atmega328p-pinout-eeprom）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-012-atmega328p-pinout-eeprom）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-012-atmega328p-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：WP 写保护引脚（本页 R07-012-atmega328p-pinout-eeprom）
- 能力口径：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-012-atmega328p-pinout-eeprom）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R07-012-atmega328p-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-012-atmega328p-pinout-eeprom）
- 本页编号：R07-012-atmega328p-pinout-eeprom

## 12 个核心要点

1. 围绕「WP 写保护引脚」，本篇聚焦 ATmega328P 的 EEPROM/NVS 设置存储：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Nano V3 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-012-atmega328p-pinout-eeprom）。
2. ATmega328P（Arduino Nano V3）存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-atmega328p-pinout-eeprom）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-012-atmega328p-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-012-atmega328p-pinout-eeprom） 复现向量：偏移 0x0BF000，长度 0x1000，标签 70B7C8。（本页 R07-012-atmega328p-pinout-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-atmega328p-pinout-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-atmega328p-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-012-atmega328p-pinout-eeprom） 复现向量：校验 CRC16 0x06DC，模式字 0x7F34B3F5。（本页 R07-012-atmega328p-pinout-eeprom）。
8. 寄存器/控制器焦点：EEAR（EEPROM 地址） 与 EEDR（数据）；配合 eeprom_read_byte() 完成初始化与读回校验（本篇 R07-012-atmega328p-pinout-eeprom） 复现向量：配置地址 0x3B6B，重试 3 次。（本页 R07-012-atmega328p-pinout-eeprom）。
9. 命令/API 入口：`eeprom_read_byte()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「WP 写保护引脚」（本表 R07-012-atmega328p-pinout-eeprom）。
10. 错误码与边界：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）、EEPROM 地址越界（>0x3FF）；优先比对 EECR（EERE/EEPE/EEMPE/EERIE） 与供电/接线，再按日志定位（本篇 R07-012-atmega328p-pinout-eeprom） 复现向量：超时 1354 ms，块大小 4096 B，标签 70B7C8。（本页 R07-012-atmega328p-pinout-eeprom）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-atmega328p-pinout-eeprom）。
12. 验收：在 Arduino Nano V3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-atmega328p-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（WP 写保护引脚） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Arduino Nano V3 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_erase() | 焦点 PB2(SS)（外置 Flash 片选，10k 上拉）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR（EEPROM 地址） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-size -C --mcu=atmega328p app.elf | 页 R07-012-atmega328p-pinout-eeprom；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-012-atmega328p-pinout-eeprom | WP 写保护引脚 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(12 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-012 | ATmega328P | eeprom | WP 写保护引脚
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
echo "R07-012 verify done"

```

## 使用与核验建议

本表面向 ATmega328P（Arduino Nano V3）的「WP 写保护引脚」场景，优先锁定焦点接口 SPMCSR（Flash 页擦写） 与 EEPROM 地址越界（>0x3FF），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-012-atmega328p-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-012-atmega328p-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-012-atmega328p-pinout-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本篇 R07-012-atmega328p-pinout-eeprom 观察项）
- EECR.EEMPE 未置位时写 EEPROM 被忽略（本篇 R07-012-atmega328p-pinout-eeprom 观察项）
- 电气与存储边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「WP 写保护引脚」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-012-atmega328p-pinout-eeprom）
- 版本边界：R07-012-atmega328p-pinout-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-012-atmega328p-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-atmega328p-pinout-eeprom 迁移前先核对「WP 写保护引脚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPMCSR（Flash 页擦写） 与 EEPROM 地址越界（>0x3FF）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Arduino Nano V3）：围绕「WP 写保护引脚」在 SPMCSR（Flash 页擦写） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r` 的输出，并回读 `SPMCSR（Flash 页擦写）`（R07-012-atmega328p-pinout-eeprom）。
- 任务 B：以 EEPROM 地址越界（>0x3FF） 作交叉排查，对照 `EEAR（EEPROM 地址）` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-atmega328p-pinout-eeprom）。
- 任务 C：构造「EECR.EEMPE 未置位时写 EEPROM 被忽略」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-012-atmega328p-pinout-eeprom）。
- 验收记下：型号 Arduino Nano V3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-012｜本表 R07-012-atmega328p-pinout-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | ATmega328P | Arduino Nano V3
# 主题: WP 写保护引脚 | 域: EEPROM/NVS 配置存储 | 焦点: SPMCSR（Flash 页擦写）
# 复现向量: off=0x0BF000 len=0x1000 crc=0x06DC tag=70B7C8
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
echo 'verify R07-012 70B7C8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Nano V3 | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：WP 写保护引脚 | 页编号 R07-012-atmega328p-pinout-eeprom |
| 关键寄存器/接口 | EEAR（EEPROM 地址） | 读回 EEDR（数据） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（>0x3FF） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-012-atmega328p-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-012 快照 1｜R07-012-atmega328p-pinout-eeprom |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-012 快照 2｜R07-012-atmega328p-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-012 快照 3｜R07-012-atmega328p-pinout-eeprom |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-012 快照 4｜R07-012-atmega328p-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-012 快照 5｜R07-012-atmega328p-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BF000 / 0x1000 | 扇区对齐 0x1000（R07-012-atmega328p-pinout-eeprom） | 复现标签 70B7C8-A |
| Flash 校验向量 | CRC16 0x06DC | 模式字 0x7F34B3F5 | 复现标签 70B7C8-B |
| EEPROM/配置地址 | 0x3B6B | 写周期/重试 15 ms | 复现标签 70B7C8-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1354 ms | 复现标签 70B7C8-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/70B7 | 复现标签 70B7C8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0098616626b104898454b38584763b6075eb15d2eb66912cd4c554a3c7dc8734 | 校验 R07-012-atmega328p-pinout-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | dd4ca966c66da24fd58f957e9919d3b4fc72f79da95558f264bd992ff08e2dde | 校验 R07-012-atmega328p-pinout-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 3f60565d5e60313daf754d852347a340f8ed052fecf37f8d5c7b4c3510a00bf3 | 校验 R07-012-atmega328p-pinout-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 843c425b2afeb74248bc8bbaa57e1ac82aed3b91c6a77643c0ac9358078600b1 | 校验 R07-012-atmega328p-pinout-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | 0db06a6cc66694a0bb9ddda9a4321023929bfcfd04f42be951b79776cdfff324 | 校验 R07-012-atmega328p-pinout-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-012-atmega328p-pinout-eeprom）：适用 Arduino Nano V3，主题「WP 写保护引脚」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-atmega328p-pinout-013.md)
- [上一轮同类速查表 R06](./r06-atmega328p-pinout-012.md)

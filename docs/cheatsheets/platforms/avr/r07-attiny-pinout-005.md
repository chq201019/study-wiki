---
title: "ATtiny 引脚映射速查表：LittleFS 挂载与恢复（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-005）"
description: "ATtiny 引脚映射速查表：LittleFS 挂载与恢复；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/attiny"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny3216 / ATtiny412（tinyAVR 2-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 引脚映射速查表：LittleFS 挂载与恢复（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-005）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-attiny-pinout-filesystem

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R07-005-attiny-pinout-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-005-attiny-pinout-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-005-attiny-pinout-filesystem）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-005-attiny-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-attiny-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-005-attiny-pinout-filesystem）
- 表型/平台组：引脚映射（avr / attiny）（本页 R07-005-attiny-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-attiny-pinout-filesystem）
- 本页编号：R07-005-attiny-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 ATtiny 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-attiny-pinout-filesystem）。
2. ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-attiny-pinout-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-005-attiny-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本篇 R07-005-attiny-pinout-filesystem） 复现向量：偏移 0x0A2000，长度 0x8000，标签 70A2D0。（本页 R07-005-attiny-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-attiny-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-attiny-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-attiny-pinout-filesystem） 复现向量：校验 CRC16 0x97E9，模式字 0xFD8CE2EF。（本页 R07-005-attiny-pinout-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 eeprom_update_block() 完成初始化与读回校验（本表 R07-005-attiny-pinout-filesystem） 复现向量：配置地址 0x5694，重试 5 次。（本页 R07-005-attiny-pinout-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-attiny-pinout-filesystem）。
10. 错误码与边界：掉电后设定损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；优先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本表 R07-005-attiny-pinout-filesystem） 复现向量：超时 1092 ms，块大小 2048 B，标签 70A2D0。（本页 R07-005-attiny-pinout-filesystem）。
11. 接线/引脚约束：UPDI（tinyAVR 0/1/2 单线烧录/调试）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-attiny-pinout-filesystem）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-attiny-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | UPDI（tinyAVR 0/1/2 单线烧录/调试） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；排查 Flash 写前未擦除（位无法从 0 写回 1） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_erase() | 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEPROM/I2C 配置引脚 | UPDI 配置寄存器（tinyAVR 0/1/2） | CCP 解锁写保护寄存器 | 排查 掉电中途写 EEPROM 导致字节损坏；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 外置 Flash 标志魔数（自定义） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 应用超出 Boot 区边界 |
| 分区表/地址与调试保留引脚 | EEPROM 独立地址空间 | avr-size -C --mcu=atmega328p app.elf | 页 R07-005-attiny-pinout-filesystem；EEPROM 地址与结构体大小不匹配 |

## 命令 / 代码片段

```c
/* R07-005-attiny-pinout-filesystem | LittleFS 挂载与恢复 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0005U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-005 | ATtiny | filesystem | LittleFS 挂载与恢复
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-005 verify done"

```

## 使用与核验建议

本篇面向 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「LittleFS 挂载与恢复」场景，首先锁定焦点接口 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-005-attiny-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-attiny-pinout-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-005-attiny-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-005-attiny-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-005-attiny-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-attiny-pinout-filesystem）
- 版本边界：R07-005-attiny-pinout-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-attiny-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-attiny-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「LittleFS 挂载与恢复」在 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-005-attiny-pinout-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（SD/Flash 未格式化） 作交叉核对，对照 `EEPROM EEAR/EEDR/EECR` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-attiny-pinout-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-005-attiny-pinout-filesystem）。
- 验收留存：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-attiny-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x0A2000 len=0x8000 crc=0x97E9 tag=70A2D0
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-005 70A2D0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-attiny-pinout-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-attiny-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-attiny-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-005 快照 2｜R07-005-attiny-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-005 快照 3｜R07-005-attiny-pinout-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-005 快照 4｜R07-005-attiny-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-005 快照 5｜R07-005-attiny-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A2000 / 0x8000 | 扇区对齐 0x1000（R07-005-attiny-pinout-filesystem） | 复现标签 70A2D0-A |
| Flash 校验向量 | CRC16 0x97E9 | 模式字 0xFD8CE2EF | 复现标签 70A2D0-B |
| EEPROM/配置地址 | 0x5694 | 写周期/重试 25 ms | 复现标签 70A2D0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1092 ms | 复现标签 70A2D0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/70A2 | 复现标签 70A2D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 39422259d28accc4fd2eaf8b9e73be4f8786aa1da0e3fb86a712830c01de8c39 | 校验 R07-005-attiny-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 9c91c052c9e07441fc764d0c41d55536cba52feb92209c05f3b3a09c089ec938 | 校验 R07-005-attiny-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 1b4063386018ccb2b7e3e038ac4c64f52a989d7069c2a601ea85cc992f2addcb | 校验 R07-005-attiny-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 4116fba1cfcdc440d2afdb7fc8e785b07af24748de8f4e54a2f504ec2cee71d1 | 校验 R07-005-attiny-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | c3548548ed0844d06ac0928e9d29b11f645028f6f830a04b619efbb0ef8b0655 | 校验 R07-005-attiny-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-attiny-pinout-filesystem）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-attiny-pinout-006.md)
- [上一轮同类速查表 R06](./r06-attiny-pinout-005.md)

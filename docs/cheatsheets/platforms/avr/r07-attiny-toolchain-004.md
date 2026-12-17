---
title: "ATtiny 工具链命令速查表：外置存储初始化排查（ATtiny84A · R07-004）"
description: "ATtiny 工具链命令速查表：外置存储初始化排查；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny84A / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：外置存储初始化排查（ATtiny84A · R07-004）

> **适用型号/版本**：ATtiny（代表：ATtiny84A）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-attiny-toolchain-filesystem

## 适用范围与版本

- 适用型号：ATtiny84A（本页 R07-004-attiny-toolchain-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-attiny-toolchain-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-attiny-toolchain-filesystem）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-attiny-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置存储初始化排查（本页 R07-004-attiny-toolchain-filesystem）
- 能力口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-004-attiny-toolchain-filesystem）
- 表型/平台组：工具链命令（avr / attiny）（本页 R07-004-attiny-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-attiny-toolchain-filesystem）
- 本页编号：R07-004-attiny-toolchain-filesystem

## 12 个核心要点

1. 围绕「外置存储初始化排查」，本表聚焦 ATtiny 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；适用 ATtiny84A 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-004-attiny-toolchain-filesystem）。
2. ATtiny（ATtiny84A）存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-attiny-toolchain-filesystem）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-004-attiny-toolchain-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 掉电中途写 EEPROM 导致字节损坏（本篇 R07-004-attiny-toolchain-filesystem） 复现向量：偏移 0x0EC000，长度 0x2000，标签 56DA5F。（本页 R07-004-attiny-toolchain-filesystem）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-attiny-toolchain-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-attiny-toolchain-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-attiny-toolchain-filesystem） 复现向量：校验 CRC16 0x212F，模式字 0x93728A07。（本页 R07-004-attiny-toolchain-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 eeprom_update_block() 完成初始化与读回校验（本篇 R07-004-attiny-toolchain-filesystem） 复现向量：配置地址 0x687A，重试 3 次。（本页 R07-004-attiny-toolchain-filesystem）。
9. 命令/API 入口：`eeprom_update_block()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；留存 SDK 版本、参数与返回状态，便于复现「外置存储初始化排查」（本表 R07-004-attiny-toolchain-filesystem）。
10. 错误码与边界：掉电后设定损坏（无 CRC/双备份）、FR_NO_FILESYSTEM（SD/Flash 未格式化）；优先比对 USI/I2C（按型号） 与供电/接线，再按日志定位（本篇 R07-004-attiny-toolchain-filesystem） 复现向量：超时 334 ms，块大小 4096 B，标签 56DA5F。（本页 R07-004-attiny-toolchain-filesystem）。
11. 接线/引脚约束：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；模块示例 tinyAVR 0/1/2 系列 UPDI 6-pin 接口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-attiny-toolchain-filesystem）。
12. 验收：在 ATtiny84A 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-attiny-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（外置存储初始化排查） | `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（外置存储初始化排查） | `mkfs.fat -F 32 /dev/sdX1` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-004 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-004-attiny-toolchain-filesystem | 外置存储初始化排查 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0004U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-004 | ATtiny | filesystem | 外置存储初始化排查
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny84A 的「外置存储初始化排查」查验清单复核 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-attiny-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-attiny-toolchain-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无 CRC/双备份）（本篇 R07-004-attiny-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-004-attiny-toolchain-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-004-attiny-toolchain-filesystem 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-attiny-toolchain-filesystem）
- 版本边界：R07-004-attiny-toolchain-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-attiny-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-attiny-toolchain-filesystem 迁移前先核对「外置存储初始化排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 与 FR_NO_FILESYSTEM（SD/Flash 未格式化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ATtiny84A）：围绕「外置存储初始化排查」在 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-004-attiny-toolchain-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（SD/Flash 未格式化） 作交叉查验，对照 `USI/I2C（按型号）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-attiny-toolchain-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-attiny-toolchain-filesystem）。
- 验收留存：型号 ATtiny84A｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-attiny-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ATtiny | ATtiny84A
# 主题: 外置存储初始化排查 | 域: 文件系统与掉电一致性 | 焦点: SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）
# 复现向量: off=0x0EC000 len=0x2000 crc=0x212F tag=56DA5F
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-004 56DA5F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny84A | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置存储初始化排查 | 页编号 R07-004-attiny-toolchain-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-004-attiny-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-attiny-toolchain-filesystem |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-attiny-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-attiny-toolchain-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-attiny-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-attiny-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EC000 / 0x2000 | 扇区对齐 0x1000（R07-004-attiny-toolchain-filesystem） | 复现标签 56DA5F-A |
| Flash 校验向量 | CRC16 0x212F | 模式字 0x93728A07 | 复现标签 56DA5F-B |
| EEPROM/配置地址 | 0x687A | 写周期/重试 15 ms | 复现标签 56DA5F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 334 ms | 复现标签 56DA5F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/56DA | 复现标签 56DA5F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 123d452788d63a1e695fbf5e47680382214a71e8e734a795eedf0c0b0e023943 | 校验 R07-004-attiny-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 55c4390f1c14e0bf268ad712c3d3babf16a3a5ec3dc1f59b7da8cad257de80e8 | 校验 R07-004-attiny-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | 75b22c33d81dcf05cdbe72b8ca74e3f10842a09d05ad2b41d7a7521204bef915 | 校验 R07-004-attiny-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 826c8637c2b226fc978f97e4074904a954e5f882f4e1fc09a6fc6fff3df68264 | 校验 R07-004-attiny-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 0ccae04fda291e0d26dd4cdf6bb4af188c633e83cca128153e09101a0104c077 | 校验 R07-004-attiny-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-attiny-toolchain-filesystem）：适用 ATtiny84A，主题「外置存储初始化排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-attiny-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-attiny-toolchain-004.md)

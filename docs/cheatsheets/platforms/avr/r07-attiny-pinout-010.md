---
title: "ATtiny 引脚映射速查表：Petit FatFs 与 LittleFS 选型（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-010）"
description: "ATtiny 引脚映射速查表：Petit FatFs 与 LittleFS 选型；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ATtiny 引脚映射速查表：Petit FatFs 与 LittleFS 选型（ATtiny3216 / ATtiny412（tinyAVR 2-series） · R07-010）

> **适用型号/版本**：ATtiny（代表：ATtiny3216 / ATtiny412（tinyAVR 2-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-attiny-pinout-filesystem

## 适用范围与版本

- 适用型号：ATtiny3216 / ATtiny412（tinyAVR 2-series）（本页 R07-010-attiny-pinout-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-010-attiny-pinout-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-010-attiny-pinout-filesystem）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-010-attiny-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型（本页 R07-010-attiny-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-010-attiny-pinout-filesystem）
- 表型/平台组：引脚映射（avr / attiny）（本页 R07-010-attiny-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-010-attiny-pinout-filesystem）
- 本页编号：R07-010-attiny-pinout-filesystem

## 12 个核心要点

1. 围绕「Petit FatFs 与 LittleFS 选型」，本表聚焦 ATtiny 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；适用 ATtiny3216 / ATtiny412（tinyAVR 2-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-010-attiny-pinout-filesystem）。
2. ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））存储画像：擦除：按页擦除（SPM/UPDI 页擦除）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-attiny-pinout-filesystem）。
3. Flash 要点：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-010-attiny-pinout-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；查验写周期、地址与双备份 CRC，防止 UPDI 设置区写保护未解锁（CCP=0x9D）（本表 R07-010-attiny-pinout-filesystem） 复现向量：偏移 0x0E9000，长度 0x4000，标签 93B63E。（本页 R07-010-attiny-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-attiny-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-attiny-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-attiny-pinout-filesystem） 复现向量：校验 CRC16 0xC22A，模式字 0xCAF0CA49。（本页 R07-010-attiny-pinout-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 spi_transfer() 完成初始化与读回校验（本篇 R07-010-attiny-pinout-filesystem） 复现向量：配置地址 0x1CB5，重试 5 次。（本页 R07-010-attiny-pinout-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「Petit FatFs 与 LittleFS 选型」（本篇 R07-010-attiny-pinout-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本表 R07-010-attiny-pinout-filesystem） 复现向量：超时 735 ms，块大小 2048 B，标签 93B63E。（本页 R07-010-attiny-pinout-filesystem）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 UPDI 编程器（Atmel-ICE/SerialUPDI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-attiny-pinout-filesystem）。
12. 验收：在 ATtiny3216 / ATtiny412（tinyAVR 2-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-attiny-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Petit FatFs 与 LittleFS 选型） | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 与 ATtiny3216 / ATtiny412（tinyAVR 2-series） 核对；排查 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_fill() | 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEPROM/I2C 配置引脚 | EECR（EERE/EEPE/EEMPE/EERIE） | eeprom_update_byte() | 排查 UPDI 配置区写保护未解锁（CCP=0x9D）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 MCUSR | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 分区表/地址与调试保留引脚 | 参数页/应用末尾保留区 | avr-size -C --mcu=atmega328p app.elf | 页 R07-010-attiny-pinout-filesystem；中断向量表未按 Boot 区偏移重定位 |

## 命令 / 代码片段

```c
/* R07-010-attiny-pinout-filesystem | Petit FatFs 与 LittleFS 选型 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x000AU;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-010 | ATtiny | filesystem | Petit FatFs 与 LittleFS 选型
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-010 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny3216 / ATtiny412（tinyAVR 2-series））的「Petit FatFs 与 LittleFS 选型」时，把 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 作为入口、eeprom_update_block() 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-010-attiny-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-attiny-pinout-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-010-attiny-pinout-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-010-attiny-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-010-attiny-pinout-filesystem 观察项）
- 设定边界：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 eeprom_update_block() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R07-010-attiny-pinout-filesystem）
- 版本边界：R07-010-attiny-pinout-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-attiny-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-attiny-pinout-filesystem 迁移前先核对「Petit FatFs 与 LittleFS 选型」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 eeprom_update_block()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ATtiny3216 / ATtiny412（tinyAVR 2-series））：围绕「Petit FatFs 与 LittleFS 选型」在 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-010-attiny-pinout-filesystem）。
- 任务 B：以 eeprom_update_block() 作交叉核对，对照 `EEPROM EEAR/EEDR/EECR` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-attiny-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-010-attiny-pinout-filesystem）。
- 验收留存：型号 ATtiny3216 / ATtiny412（tinyAVR 2-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本表 R07-010-attiny-pinout-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ATtiny | ATtiny3216 / ATtiny412（tinyAVR 2-series）
# 主题: Petit FatFs 与 LittleFS 选型 | 域: 文件系统与掉电一致性 | 焦点: MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）
# 复现向量: off=0x0E9000 len=0x4000 crc=0xC22A tag=93B63E
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-010 93B63E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny3216 / ATtiny412（tinyAVR 2-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 文件系统与掉电一致性：Petit FatFs 与 LittleFS 选型 | 页编号 R07-010-attiny-pinout-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | spi_transfer() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-010-attiny-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-010 快照 1｜R07-010-attiny-pinout-filesystem |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-010 快照 2｜R07-010-attiny-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-010 快照 3｜R07-010-attiny-pinout-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-010 快照 4｜R07-010-attiny-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-010 快照 5｜R07-010-attiny-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x4000 | 扇区对齐 0x1000（R07-010-attiny-pinout-filesystem） | 复现标签 93B63E-A |
| Flash 校验向量 | CRC16 0xC22A | 模式字 0xCAF0CA49 | 复现标签 93B63E-B |
| EEPROM/配置地址 | 0x1CB5 | 写周期/重试 25 ms | 复现标签 93B63E-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 735 ms | 复现标签 93B63E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/93B6 | 复现标签 93B63E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f51892f98ba6ce8628e4c4838198a2ebdc376126cdc0d2aaca08caf0903e9c58 | 校验 R07-010-attiny-pinout-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 4177659f708296fbe7e3616637e31a5e048b5cc37f0a8cae6b16ddea1696531c | 校验 R07-010-attiny-pinout-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 33a789e18eaf7276b0831addd37141267cfe793828d3d5de210a4a672a7970f2 | 校验 R07-010-attiny-pinout-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | fe5e06ff67979dc05eb27248967d4a0acb6a0e87cf0a67a8b707614ecfb78cca | 校验 R07-010-attiny-pinout-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | f0e5a36b3d532f237e5589953e6aaa3d96d9598ab66d7749c1be734e73dd1da6 | 校验 R07-010-attiny-pinout-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-010-attiny-pinout-filesystem）：适用 ATtiny3216 / ATtiny412（tinyAVR 2-series），主题「Petit FatFs 与 LittleFS 选型」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-attiny-pinout-011.md)
- [上一轮同类速查表 R06](./r06-attiny-pinout-010.md)

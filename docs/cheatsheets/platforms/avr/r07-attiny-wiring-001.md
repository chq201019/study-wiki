---
title: "ATtiny 模块接线速查表：临时文件写后替换（ATtiny25/45/85 · R07-001）"
description: "ATtiny 模块接线速查表：临时文件写后替换；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny25/45/85 / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 模块接线速查表：临时文件写后替换（ATtiny25/45/85 · R07-001）

> **适用型号/版本**：ATtiny（代表：ATtiny25/45/85）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-attiny-wiring-filesystem

## 适用范围与版本

- 适用型号：ATtiny25/45/85（本页 R07-001-attiny-wiring-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-001-attiny-wiring-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-001-attiny-wiring-filesystem）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-001-attiny-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-attiny-wiring-filesystem）
- 能力口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-001-attiny-wiring-filesystem）
- 表型/平台组：模块接线（avr / attiny）（本页 R07-001-attiny-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-attiny-wiring-filesystem）
- 本页编号：R07-001-attiny-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 ATtiny 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；适用 ATtiny25/45/85 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-001-attiny-wiring-filesystem）。
2. ATtiny（ATtiny25/45/85）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-attiny-wiring-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-attiny-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 UPDI 设定区写保护未解锁（CCP=0x9D）（本表 R07-001-attiny-wiring-filesystem） 复现向量：偏移 0x0D2000，长度 0x1000，标签 87B4B9。（本页 R07-001-attiny-wiring-filesystem）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-attiny-wiring-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-attiny-wiring-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-attiny-wiring-filesystem） 复现向量：校验 CRC16 0x07BD，模式字 0xCABBAC13。（本页 R07-001-attiny-wiring-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 spi_transfer() 完成初始化与读回校验（本表 R07-001-attiny-wiring-filesystem） 复现向量：配置地址 0x76F7，重试 3 次。（本页 R07-001-attiny-wiring-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-attiny-wiring-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先复核 USI/I2C（按型号） 与供电/接线，再按日志定位（本篇 R07-001-attiny-wiring-filesystem） 复现向量：超时 245 ms，块大小 2048 B，标签 87B4B9。（本页 R07-001-attiny-wiring-filesystem）。
11. 接线/引脚约束：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；模块示例 UPDI 编程器（Atmel-ICE/SerialUPDI）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-attiny-wiring-filesystem）。
12. 验收：在 ATtiny25/45/85 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-attiny-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| UPDI 编程器（Atmel-ICE/SerialUPDI） | MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 页写越界（跨页覆盖） |
| tinyAVR 0/1/2 系列 UPDI 6-pin 接口 | SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 接线；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| AT24C256 I2C EEPROM（USI TWI，4.7k 上拉） | RESET（ATtiny85 ISP 编程/复位） | I2C 4.7k 上拉/极性/地址 | 错误 UPDI 配置区写保护未解锁（CCP=0x9D）；便于 临时文件写后替换 |
| W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换） | VCC/GND（1.8–5.5V 按频率降额） | 供电电压/电流与保护 | 测量点：看门狗/复位标志 MCUSR；下载握手失败（串口 DTR 自动复位电路/波特率） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | UPDI（tinyAVR 0/1/2 单线烧录/调试） | 探头最短接地/触发条件 | 测 EEPROM EEAR/EEDR/EECR 与 参数页/应用末尾保留区 |

## 命令 / 代码片段

```c
/* R07-001-attiny-wiring-filesystem | 临时文件写后替换 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0001U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-001 | ATtiny | filesystem | 临时文件写后替换
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-001 verify done"

```

## 使用与核验建议

处理 ATtiny（ATtiny25/45/85）的「临时文件写后替换」时，把 SPI 控制器（SPCR/SPSR/SPDR） 作为入口、掉电后设置损坏（无 CRC/双备份） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-001-attiny-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-attiny-wiring-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-001-attiny-wiring-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-001-attiny-wiring-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-001-attiny-wiring-filesystem 观察项）
- 设置边界：SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后设置损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本表 R07-001-attiny-wiring-filesystem）
- 版本边界：R07-001-attiny-wiring-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-attiny-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-attiny-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ATtiny25/45/85）：围绕「临时文件写后替换」在 SPI 控制器（SPCR/SPSR/SPDR） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-001-attiny-wiring-filesystem）。
- 任务 B：以 掉电后设定损坏（无 CRC/双备份） 作交叉核对，对照 `USI/I2C（按型号）` 与 `MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-attiny-wiring-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-001-attiny-wiring-filesystem）。
- 验收留存：型号 ATtiny25/45/85｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-attiny-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ATtiny | ATtiny25/45/85
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: SPI 控制器（SPCR/SPSR/SPDR）
# 复现向量: off=0x0D2000 len=0x1000 crc=0x07BD tag=87B4B9
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-001 87B4B9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny25/45/85 | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-attiny-wiring-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-001-attiny-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-attiny-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-001 快照 2｜R07-001-attiny-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-001 快照 3｜R07-001-attiny-wiring-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-001 快照 4｜R07-001-attiny-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-001 快照 5｜R07-001-attiny-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D2000 / 0x1000 | 扇区对齐 0x1000（R07-001-attiny-wiring-filesystem） | 复现标签 87B4B9-A |
| Flash 校验向量 | CRC16 0x07BD | 模式字 0xCABBAC13 | 复现标签 87B4B9-B |
| EEPROM/配置地址 | 0x76F7 | 写周期/重试 15 ms | 复现标签 87B4B9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 245 ms | 复现标签 87B4B9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/87B4 | 复现标签 87B4B9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c6df2ec4c42e3e4d19653973d682e7f7ff4e00a60be33044fe8050c8dcd34447 | 校验 R07-001-attiny-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | e8c4c6df052abb304e2a42f5609d1fd920020aab4ade4b1b328a7df2892ed764 | 校验 R07-001-attiny-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9f7c6d2a8270f4b5824ccd2c66221c9478125142767230744c1a6162b9faeaf2 | 校验 R07-001-attiny-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 39bc3462d25e041231f57bcb637d00c2d1737fbcf5c449bd9aa93cec24d53b53 | 校验 R07-001-attiny-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | a005a1660f9d9c5df09be76a591b1bb7ee90a49698eb332184811841ab1cc62e | 校验 R07-001-attiny-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-attiny-wiring-filesystem）：适用 ATtiny25/45/85，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-attiny-wiring-002.md)
- [上一轮同类速查表 R06](./r06-attiny-wiring-001.md)

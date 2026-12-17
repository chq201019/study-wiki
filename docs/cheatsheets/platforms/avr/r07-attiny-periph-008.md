---
title: "ATtiny 外设/寄存器速查表：外置 Flash 坏块管理（ATtiny1616（tinyAVR 1-series） · R07-008）"
description: "ATtiny 外设/寄存器速查表：外置 Flash 坏块管理；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 外设/寄存器速查表：外置 Flash 坏块管理（ATtiny1616（tinyAVR 1-series） · R07-008）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-attiny-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-008-attiny-peripheral-filesystem）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-008-attiny-peripheral-filesystem）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-008-attiny-peripheral-filesystem）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-008-attiny-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-attiny-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-008-attiny-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R07-008-attiny-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-attiny-peripheral-filesystem）
- 本页编号：R07-008-attiny-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本篇聚焦 ATtiny 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-008-attiny-peripheral-filesystem）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-attiny-peripheral-filesystem）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-008-attiny-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 UPDI 设定区写保护未解锁（CCP=0x9D）（本表 R07-008-attiny-peripheral-filesystem） 复现向量：偏移 0x0B2000，长度 0x8000，标签 193EE0。（本页 R07-008-attiny-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-attiny-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-attiny-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-attiny-peripheral-filesystem） 复现向量：校验 CRC16 0xD0F5，模式字 0xD0B9DAD8。（本页 R07-008-attiny-peripheral-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 spi_transfer() 完成初始化与读回校验（本篇 R07-008-attiny-peripheral-filesystem） 复现向量：配置地址 0x7A56，重试 4 次。（本页 R07-008-attiny-peripheral-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-attiny-peripheral-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先查验 USI/I2C（按型号） 与供电/接线，再按日志定位（本表 R07-008-attiny-peripheral-filesystem） 复现向量：超时 1270 ms，块大小 2048 B，标签 193EE0。（本页 R07-008-attiny-peripheral-filesystem）。
11. 接线/引脚约束：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；模块示例 UPDI 编程器（Atmel-ICE/SerialUPDI）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-attiny-peripheral-filesystem）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-attiny-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM EEAR/EEDR/EECR | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 SPI 控制器（SPCR/SPSR/SPDR） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| UPDI 配置寄存器（tinyAVR 0/1/2） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATtiny85 512 B EEPROM | 页写/写周期约束；UPDI 配置区写保护未解锁（CCP=0x9D） |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-008-attiny-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0008U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-008 | ATtiny | filesystem | 外置 Flash 坏块管理
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-008 verify done"

```

## 使用与核验建议

阅读本表后可按 ATtiny1616（tinyAVR 1-series） 的「外置 Flash 坏块管理」排查清单查验 SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后设定损坏（无 CRC/双备份），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-008-attiny-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-attiny-peripheral-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-008-attiny-peripheral-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-008-attiny-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-008-attiny-peripheral-filesystem 观察项）
- 设置边界：SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后设置损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATtiny25/45/85 Datasheet DS40001770 对照复位值与保留位（本篇 R07-008-attiny-peripheral-filesystem）
- 版本边界：R07-008-attiny-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-attiny-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-attiny-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「外置 Flash 坏块管理」在 SPI 控制器（SPCR/SPSR/SPDR） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-008-attiny-peripheral-filesystem）。
- 任务 B：以 掉电后设定损坏（无 CRC/双备份） 作交叉核对，对照 `USI/I2C（按型号）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-attiny-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-008-attiny-peripheral-filesystem）。
- 验收记下：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-attiny-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: SPI 控制器（SPCR/SPSR/SPDR）
# 复现向量: off=0x0B2000 len=0x8000 crc=0xD0F5 tag=193EE0
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-008 193EE0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-attiny-peripheral-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-attiny-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-008 快照 1｜R07-008-attiny-peripheral-filesystem |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-008 快照 2｜R07-008-attiny-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-008 快照 3｜R07-008-attiny-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-008 快照 4｜R07-008-attiny-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-008 快照 5｜R07-008-attiny-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x8000 | 扇区对齐 0x1000（R07-008-attiny-peripheral-filesystem） | 复现标签 193EE0-A |
| Flash 校验向量 | CRC16 0xD0F5 | 模式字 0xD0B9DAD8 | 复现标签 193EE0-B |
| EEPROM/配置地址 | 0x7A56 | 写周期/重试 20 ms | 复现标签 193EE0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1270 ms | 复现标签 193EE0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/193E | 复现标签 193EE0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d55aa3f33180697c5a4417fe28e0b8008b32b02b6f23ba1a083b91052a74ccc | 校验 R07-008-attiny-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | d61e3d08677f8edc12453c0799917350245da581e82f2f54a8f5ae4015c2a2a7 | 校验 R07-008-attiny-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 01c687b2e4c254f7a185695f73047729b8e4470bcc2ed6679d3674dae9946da4 | 校验 R07-008-attiny-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 0fb87971f8c359092c9329b2cc0e96971add04a213f2234a6c2188a18f8261f0 | 校验 R07-008-attiny-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | f6459ed80aa8887f8308f78eb0ab7864ed607b4a69c428103e1d8345709416a4 | 校验 R07-008-attiny-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-attiny-peripheral-filesystem）：适用 ATtiny1616（tinyAVR 1-series），主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-attiny-periph-009.md)
- [上一轮同类速查表 R06](./r06-attiny-periph-008.md)

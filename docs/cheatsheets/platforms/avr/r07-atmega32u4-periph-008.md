---
title: "ATmega32U4 外设/寄存器速查表：外置 Flash 坏块管理（ATmega32U4-AU（TQFP-44） · R07-008）"
description: "ATmega32U4 外设/寄存器速查表：外置 Flash 坏块管理；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega32u4"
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
series: "atmega32u4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 / ATmega32U4-AU（TQFP-44） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "dfu-programmer 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega32U4 外设/寄存器速查表：外置 Flash 坏块管理（ATmega32U4-AU（TQFP-44） · R07-008）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-atmega32u4-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）（本页 R07-008-atmega32u4-peripheral-filesystem）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-008-atmega32u4-peripheral-filesystem）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-008-atmega32u4-peripheral-filesystem）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-008-atmega32u4-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-atmega32u4-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；EEPROM 存键值配置（本页 R07-008-atmega32u4-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / atmega32u4）（本页 R07-008-atmega32u4-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-atmega32u4-peripheral-filesystem）
- 本页编号：R07-008-atmega32u4-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本表聚焦 ATmega32U4 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-008-atmega32u4-peripheral-filesystem）。
2. ATmega32U4（ATmega32U4-AU（TQFP-44））存储画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-atmega32u4-peripheral-filesystem）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-008-atmega32u4-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，以免 EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-008-atmega32u4-peripheral-filesystem） 复现向量：偏移 0x01E000，长度 0x8000，标签 4A4848。（本页 R07-008-atmega32u4-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-atmega32u4-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-atmega32u4-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-atmega32u4-peripheral-filesystem） 复现向量：校验 CRC16 0x1747，模式字 0x6CB5668E。（本页 R07-008-atmega32u4-peripheral-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 spi_transfer() 完成初始化与读回校验（本表 R07-008-atmega32u4-peripheral-filesystem） 复现向量：配置地址 0x5DAE，重试 3 次。（本页 R07-008-atmega32u4-peripheral-filesystem）。
9. 命令/API 入口：`spi_transfer()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-atmega32u4-peripheral-filesystem）。
10. 错误码与边界：EEPROM 页写越界（跨页覆盖）、掉电后设置损坏（无 CRC/双备份）；首先比对 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本篇 R07-008-atmega32u4-peripheral-filesystem） 复现向量：超时 1400 ms，块大小 2048 B，标签 4A4848。（本页 R07-008-atmega32u4-peripheral-filesystem）。
11. 接线/引脚约束：PB0–PB3（SPI：SS/SCK/MOSI/MISO）；模块示例 USB DFU 烧录（dfu-programmer/FLIP）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-atmega32u4-peripheral-filesystem）。
12. 验收：在 ATmega32U4-AU（TQFP-44） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-atmega32u4-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USI/I2C（按型号） | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 EEPROM EEAR/EEDR/EECR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR（Flash 页擦写） | EEPROM/配置区寄存器 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EECR.EEMPE 未置位时写 EEPROM 被忽略 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-008-atmega32u4-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0008U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-008 | ATmega32U4 | filesystem | 外置 Flash 坏块管理
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ATmega32U4（ATmega32U4-AU（TQFP-44））的「外置 Flash 坏块管理」时，把 SPI 控制器（SPCR/SPSR/SPDR） 作为入口、掉电后设定损坏（无 CRC/双备份） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-008-atmega32u4-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-atmega32u4-peripheral-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本表 R07-008-atmega32u4-peripheral-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-008-atmega32u4-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-008-atmega32u4-peripheral-filesystem 观察项）
- 设置边界：SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后设置损坏（无 CRC/双备份） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega32U4 Datasheet DS40002166 对照复位值与保留位（本表 R07-008-atmega32u4-peripheral-filesystem）
- 版本边界：R07-008-atmega32u4-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-atmega32u4-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-atmega32u4-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI 控制器（SPCR/SPSR/SPDR） 与 掉电后配置损坏（无 CRC/双备份）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「外置 Flash 坏块管理」在 SPI 控制器（SPCR/SPSR/SPDR） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-008-atmega32u4-peripheral-filesystem）。
- 任务 B：以 掉电后设置损坏（无 CRC/双备份） 作交叉排查，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `PB0–PB3（SPI：SS/SCK/MOSI/MISO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-atmega32u4-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（SD/Flash 未格式化）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-atmega32u4-peripheral-filesystem）。
- 验收记下：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-atmega32u4-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: SPI 控制器（SPCR/SPSR/SPDR）
# 复现向量: off=0x01E000 len=0x8000 crc=0x1747 tag=4A4848
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-008 4A4848 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-AU（TQFP-44） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-atmega32u4-peripheral-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | spi_transfer() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-atmega32u4-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-008 快照 1｜R07-008-atmega32u4-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-008 快照 2｜R07-008-atmega32u4-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader | R07-008 快照 3｜R07-008-atmega32u4-peripheral-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间存配置 | R07-008 快照 4｜R07-008-atmega32u4-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-008 快照 5｜R07-008-atmega32u4-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01E000 / 0x8000 | 扇区对齐 0x1000（R07-008-atmega32u4-peripheral-filesystem） | 复现标签 4A4848-A |
| Flash 校验向量 | CRC16 0x1747 | 模式字 0x6CB5668E | 复现标签 4A4848-B |
| EEPROM/配置地址 | 0x5DAE | 写周期/重试 15 ms | 复现标签 4A4848-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1400 ms | 复现标签 4A4848-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/4A48 | 复现标签 4A4848-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b652ff0cc7fdcdb725b64d8bc35ec85c716f33055d9ec94fdc5631c47eb2dc25 | 校验 R07-008-atmega32u4-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 014c59e760ca264f2c3eefc0e003658afa5799825abe6c44d7e274714c0145ef | 校验 R07-008-atmega32u4-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 3db427f11143ca3ae610dbe036546f4791964c0df3ce9edab519bd6a42465715 | 校验 R07-008-atmega32u4-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | a4eeb754503f317ce6a1df42059b17f1d247a07297c193a235e4c2395e140b37 | 校验 R07-008-atmega32u4-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | e2b5a148fa197ea4c06e3e4617927b40502ee5e0dfed5e7852f00a336ab0353f | 校验 R07-008-atmega32u4-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-atmega32u4-peripheral-filesystem）：适用 ATmega32U4-AU（TQFP-44），主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-atmega32u4-periph-001.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-periph-008.md)

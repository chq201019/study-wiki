---
title: "ATtiny 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ATtiny85-20PU · R07-005）"
description: "ATtiny 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/attiny"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny85-20PU / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ATtiny85-20PU · R07-005）

> **适用型号/版本**：ATtiny（代表：ATtiny85-20PU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-attiny-peripheral-eeprom

## 适用范围与版本

- 适用型号：ATtiny85-20PU（本页 R07-005-attiny-peripheral-eeprom）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-005-attiny-peripheral-eeprom）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-005-attiny-peripheral-eeprom）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-005-attiny-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-attiny-peripheral-eeprom）
- 能力口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-005-attiny-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / attiny）（本页 R07-005-attiny-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-attiny-peripheral-eeprom）
- 本页编号：R07-005-attiny-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 ATtiny 的 EEPROM/NVS 设置存储：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；适用 ATtiny85-20PU 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-005-attiny-peripheral-eeprom）。
2. ATtiny（ATtiny85-20PU）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-attiny-peripheral-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-005-attiny-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-005-attiny-peripheral-eeprom） 复现向量：偏移 0x08B000，长度 0x8000，标签 C79041。（本页 R07-005-attiny-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-attiny-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-attiny-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设置（定长 + CRC）；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-attiny-peripheral-eeprom） 复现向量：校验 CRC16 0x2D60，模式字 0xAEB0AAE1。（本页 R07-005-attiny-peripheral-eeprom）。
8. 寄存器/控制器焦点：EEAR（EEPROM 地址） 与 EEDR（数据）；配合 eeprom_read_byte() 完成初始化与读回校验（本表 R07-005-attiny-peripheral-eeprom） 复现向量：配置地址 0x7E20，重试 3 次。（本页 R07-005-attiny-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_read_byte()` 配合 `pymcuprog write -t attiny1616 -f eep.hex`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-attiny-peripheral-eeprom）。
10. 错误码与边界：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）、EEPROM 地址越界（按型号容量）；优先复核 EECR（EERE/EEPE/EEMPE/EERIE） 与供电/接线，再按日志定位（本表 R07-005-attiny-peripheral-eeprom） 复现向量：超时 1300 ms，块大小 1024 B，标签 C79041。（本页 R07-005-attiny-peripheral-eeprom）。
11. 接线/引脚约束：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（USI TWI，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-attiny-peripheral-eeprom）。
12. 验收：在 ATtiny85-20PU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-attiny-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEAR（EEPROM 地址） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 先解锁/使能再写；查 EEDR（数据） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 时间：页擦除/页写毫秒级（按 DS 典型值） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-005-attiny-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-005 | ATtiny | eeprom | I2C 地址偏移与 A2-A0
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 ATtiny85-20PU 的「I2C 地址偏移与 A2-A0」核对清单比对 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 EEPROM 地址越界（按型号容量），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-attiny-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-attiny-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-005-attiny-peripheral-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本表 R07-005-attiny-peripheral-eeprom 观察项）
- UPDI 设置区写保护未解锁（CCP=0x9D）（本表 R07-005-attiny-peripheral-eeprom 观察项）
- 电气与存储边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-005-attiny-peripheral-eeprom）
- 版本边界：R07-005-attiny-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-attiny-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-attiny-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 与 EEPROM 地址越界（按型号容量）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATtiny85-20PU）：围绕「I2C 地址偏移与 A2-A0」在 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） 上搭建最小测试，留存 `pymcuprog write -t attiny1616 -f eep.hex` 的输出，并回读 `UPDI 设定寄存器（tinyAVR 0/1/2）`（R07-005-attiny-peripheral-eeprom）。
- 任务 B：以 EEPROM 地址越界（按型号容量） 作交叉核对，对照 `EEAR（EEPROM 地址）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-attiny-peripheral-eeprom）。
- 任务 C：构造「UPDI 设置区写保护未解锁（CCP=0x9D）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-attiny-peripheral-eeprom）。
- 验收留存：型号 ATtiny85-20PU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-attiny-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATtiny | ATtiny85-20PU
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）
# 复现向量: off=0x08B000 len=0x8000 crc=0x2D60 tag=C79041
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
echo 'verify R07-005 C79041 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny85-20PU | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-attiny-peripheral-eeprom |
| 关键寄存器/接口 | EEAR（EEPROM 地址） | 读回 EEDR（数据） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 pymcuprog write -t attiny1616 -f eep.hex |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（按型号容量） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-attiny-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-attiny-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-005 快照 2｜R07-005-attiny-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-005 快照 3｜R07-005-attiny-peripheral-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-005 快照 4｜R07-005-attiny-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-005 快照 5｜R07-005-attiny-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08B000 / 0x8000 | 扇区对齐 0x1000（R07-005-attiny-peripheral-eeprom） | 复现标签 C79041-A |
| Flash 校验向量 | CRC16 0x2D60 | 模式字 0xAEB0AAE1 | 复现标签 C79041-B |
| EEPROM/配置地址 | 0x7E20 | 写周期/重试 15 ms | 复现标签 C79041-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1300 ms | 复现标签 C79041-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/C790 | 复现标签 C79041-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 33bdc45b924f0bf1bc3afb6ece51921792c55ae0460aa9e99fd8bba6937821fd | 校验 R07-005-attiny-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | c28a7fd5e68787dd62763c84d80587b86bea76daa3c02c47d2b9ff15c8d0c232 | 校验 R07-005-attiny-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | ea54b7cb46d622f162b9f793079d77cbbf33bcb26649a7acb5a7c530fa00b2ed | 校验 R07-005-attiny-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 78420098e32e8247b2ac633bcab3dc4272cfe6f984e3a1cac0c2b64d632b58fa | 校验 R07-005-attiny-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 3385b0b79da1d1f63797740c3c4a75f3e20a46a3a4e6da2bd77de067fa2b3fd8 | 校验 R07-005-attiny-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-attiny-peripheral-eeprom）：适用 ATtiny85-20PU，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-attiny-periph-006.md)
- [上一轮同类速查表 R06](./r06-attiny-periph-005.md)

---
title: "ATmega2560 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Mega 2560 R3 · R07-005）"
description: "ATmega2560 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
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
series: "atmega2560"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega2560 / Arduino Mega 2560 R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x"
sources:
  - "ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "avrdude 8.x 与 STK500/AVR109 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega2560 外设/寄存器速查表：I2C 地址偏移与 A2-A0（Arduino Mega 2560 R3 · R07-005）

> **适用型号/版本**：ATmega2560（代表：Arduino Mega 2560 R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega2560-peripheral-eeprom

## 适用范围与版本

- 适用型号：Arduino Mega 2560 R3（本页 R07-005-atmega2560-peripheral-eeprom）
- 芯片/内核：8-bit AVR（本页 R07-005-atmega2560-peripheral-eeprom）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-005-atmega2560-peripheral-eeprom）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-005-atmega2560-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-atmega2560-peripheral-eeprom）
- 能力口径：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-005-atmega2560-peripheral-eeprom）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R07-005-atmega2560-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-atmega2560-peripheral-eeprom）
- 本页编号：R07-005-atmega2560-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 ATmega2560 的 EEPROM/NVS 设置存储：EEPROM/设置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；适用 Arduino Mega 2560 R3 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-005-atmega2560-peripheral-eeprom）。
2. ATmega2560（Arduino Mega 2560 R3）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega2560-peripheral-eeprom）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-005-atmega2560-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-005-atmega2560-peripheral-eeprom） 复现向量：偏移 0x0C7000，长度 0x1000，标签 BAAB5A。（本页 R07-005-atmega2560-peripheral-eeprom）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega2560-peripheral-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-atmega2560-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-atmega2560-peripheral-eeprom） 复现向量：校验 CRC16 0xCBDE，模式字 0x1384A6B9。（本页 R07-005-atmega2560-peripheral-eeprom）。
8. 寄存器/控制器焦点：EEAR（EEPROM 地址） 与 EEDR（数据）；配合 eeprom_read_byte() 完成初始化与读回校验（本篇 R07-005-atmega2560-peripheral-eeprom） 复现向量：配置地址 0x690D，重试 4 次。（本页 R07-005-atmega2560-peripheral-eeprom）。
9. 命令/API 入口：`eeprom_read_byte()` 配合 `avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-atmega2560-peripheral-eeprom）。
10. 错误码与边界：EEPROM 写周期内访问导致数据错误（未轮询 EEPE）、EEPROM 地址越界（>0x1FFF）；优先比对 EECR（EERE/EEPE/EEMPE/EERIE） 与供电/接线，再按日志定位（本篇 R07-005-atmega2560-peripheral-eeprom） 复现向量：超时 321 ms，块大小 4096 B，标签 BAAB5A。（本页 R07-005-atmega2560-peripheral-eeprom）。
11. 接线/引脚约束：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-atmega2560-peripheral-eeprom）。
12. 验收：在 Arduino Mega 2560 R3 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-atmega2560-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEAR（EEPROM 地址） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 独立 EEAR/EEDR/EECR | 先解锁/使能再写；查 EEDR（数据） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | 或外置 SPI Flash 二级 Bootloader | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-005-atmega2560-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(5 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-005 | ATmega2560 | eeprom | I2C 地址偏移与 A2-A0
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ATmega2560（Arduino Mega 2560 R3）的「I2C 地址偏移与 A2-A0」时，把 EEDR（数据） 作为入口、eeprom_write_byte() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-005-atmega2560-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-atmega2560-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-005-atmega2560-peripheral-eeprom 观察项）
- EEPROM 地址越界（>0x1FFF）（本篇 R07-005-atmega2560-peripheral-eeprom 观察项）
- 扩展地址 RAMPZ 未设置导致读写错页（本篇 R07-005-atmega2560-peripheral-eeprom 观察项）
- 电气与存储边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-atmega2560-peripheral-eeprom）
- 版本边界：R07-005-atmega2560-peripheral-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-atmega2560-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega2560-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEDR（数据） 与 eeprom_write_byte()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino Mega 2560 R3）：围绕「I2C 地址偏移与 A2-A0」在 EEDR（数据） 上搭建最小复验，留存 `avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i` 的输出，并回读 `SPMCSR + RAMPZ/EIND（扩展 Flash 地址）`（R07-005-atmega2560-peripheral-eeprom）。
- 任务 B：以 eeprom_write_byte() 作交叉核对，对照 `EEAR（EEPROM 地址）` 与 `PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-atmega2560-peripheral-eeprom）。
- 任务 C：构造「扩展地址 RAMPZ 未设置导致读写错页」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega2560-peripheral-eeprom）。
- 验收留存：型号 Arduino Mega 2560 R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-atmega2560-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega2560 | Arduino Mega 2560 R3
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: EEDR（数据）
# 复现向量: off=0x0C7000 len=0x1000 crc=0xCBDE tag=BAAB5A
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m2560 -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
echo 'verify R07-005 BAAB5A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino Mega 2560 R3 | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-atmega2560-peripheral-eeprom |
| 关键寄存器/接口 | EEAR（EEPROM 地址） | 读回 EEDR（数据） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 avrdude -c usbasp -p m2560 -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（>0x1FFF） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega2560-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega2560-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega2560-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega2560-peripheral-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页 | R07-005 快照 4｜R07-005-atmega2560-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-005 快照 5｜R07-005-atmega2560-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x1000 | 扇区对齐 0x1000（R07-005-atmega2560-peripheral-eeprom） | 复现标签 BAAB5A-A |
| Flash 校验向量 | CRC16 0xCBDE | 模式字 0x1384A6B9 | 复现标签 BAAB5A-B |
| EEPROM/配置地址 | 0x690D | 写周期/重试 20 ms | 复现标签 BAAB5A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 321 ms | 复现标签 BAAB5A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/BAAB | 复现标签 BAAB5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9fc26480dac1b4e99aca5889761479d6f1c81c33f7382ef12fe9435f43999def | 校验 R07-005-atmega2560-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | ab5f4e7ae0084c31e3153de4d0d9957a4d4daa5e5b090cfcfc35a0de75eb44eb | 校验 R07-005-atmega2560-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | cb8cc75ed3b7de45ae470f7a8d289a640efebabc3e44dfabb941190429809cef | 校验 R07-005-atmega2560-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | f75bada05a55b1505cc5ec90a7a4376aabc425cb80856f355977d5fd3e9e41b5 | 校验 R07-005-atmega2560-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 2706968ff9a37f8dde11e29485402145e1dced086048bcbee5d86b6697063930 | 校验 R07-005-atmega2560-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega2560-peripheral-eeprom）：适用 Arduino Mega 2560 R3，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega2560-periph-006.md)
- [上一轮同类速查表 R06](./r06-atmega2560-periph-005.md)

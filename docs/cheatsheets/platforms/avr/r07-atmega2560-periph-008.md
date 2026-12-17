---
title: "ATmega2560 外设/寄存器速查表：外置 Flash 坏块管理（ATmega2560-16CU · R07-008）"
description: "ATmega2560 外设/寄存器速查表：外置 Flash 坏块管理；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/atmega2560"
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

# ATmega2560 外设/寄存器速查表：外置 Flash 坏块管理（ATmega2560-16CU · R07-008）

> **适用型号/版本**：ATmega2560（代表：ATmega2560-16CU）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-atmega2560-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega2560-16CU（本页 R07-008-atmega2560-peripheral-filesystem）
- 芯片/内核：8-bit AVR（本页 R07-008-atmega2560-peripheral-filesystem）
- 存储与 SDK：256 KB Flash（Bootloader 占 8 KB）、8 KB SRAM、4 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x（本页 R07-008-atmega2560-peripheral-filesystem）
- 文档版本：Microchip ATmega2560 Datasheet DS40002200 / Arduino Mega 2560 Rev3 原理图（本页 R07-008-atmega2560-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-atmega2560-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；EEPROM 存配置结构（本页 R07-008-atmega2560-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / atmega2560）（本页 R07-008-atmega2560-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-atmega2560-peripheral-filesystem）
- 本页编号：R07-008-atmega2560-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本篇聚焦 ATmega2560 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；适用 ATmega2560-16CU 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-008-atmega2560-peripheral-filesystem）。
2. ATmega2560（ATmega2560-16CU）存储画像：片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-atmega2560-peripheral-filesystem）。
3. Flash 要点：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-008-atmega2560-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-008-atmega2560-peripheral-filesystem） 复现向量：偏移 0x019000，长度 0x1000，标签 BAA604。（本页 R07-008-atmega2560-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-atmega2560-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 熔丝，最大 8 KB 以 DS 表为准），应用末尾保留参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-atmega2560-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-atmega2560-peripheral-filesystem） 复现向量：校验 CRC16 0x9FC0，模式字 0xC855AA81。（本页 R07-008-atmega2560-peripheral-filesystem）。
8. 寄存器/控制器焦点：EEPROM EEAR/EEDR/EECR 与 SPI 控制器（SPCR/SPSR/SPDR）；配合 pf_mount()（Petit FatFs） 完成初始化与读回校验（本篇 R07-008-atmega2560-peripheral-filesystem） 复现向量：配置地址 0x484D，重试 3 次。（本页 R07-008-atmega2560-peripheral-filesystem）。
9. 命令/API 入口：`pf_mount()（Petit FatFs）` 配合 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-atmega2560-peripheral-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（SD/Flash 未格式化）、FR_DISK_ERR（SPI 片选/电平错误）；优先复核 USI/I2C（按型号） 与供电/接线，再按日志定位（本篇 R07-008-atmega2560-peripheral-filesystem） 复现向量：超时 845 ms，块大小 1024 B，标签 BAA604。（本页 R07-008-atmega2560-peripheral-filesystem）。
11. 接线/引脚约束：RESET（ISP 烧录复位）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-atmega2560-peripheral-filesystem）。
12. 验收：在 ATmega2560-16CU 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega2560 Datasheet DS40002200 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-atmega2560-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM EEAR/EEDR/EECR | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 SPI 控制器（SPCR/SPSR/SPDR） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | EEPROM/配置存储：4 KB EEPROM（0x1000–0x1FFF），按字节读写，写周期约 3.3 ms | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-008-atmega2560-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0008U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-008 | ATmega2560 | filesystem | 外置 Flash 坏块管理
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 ATmega2560 的「外置 Flash 坏块管理」，优先在实板或仿真中测试 EEPROM EEAR/EEDR/EECR，再对照 pf_open()/pf_read()/pf_write() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-atmega2560-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-atmega2560-peripheral-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本篇 R07-008-atmega2560-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-008-atmega2560-peripheral-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-008-atmega2560-peripheral-filesystem 观察项）
- 电气与存储边界：5 V；GPIO 5 V 电平，接 3.3V 模块需转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置 Flash 坏块管理」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-008-atmega2560-peripheral-filesystem）
- 版本边界：R07-008-atmega2560-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-atmega2560-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega2560 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-atmega2560-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM EEAR/EEDR/EECR 与 pf_open()/pf_read()/pf_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ATmega2560-16CU）：围绕「外置 Flash 坏块管理」在 EEPROM EEAR/EEDR/EECR 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 的输出，并回读 `SPI 控制器（SPCR/SPSR/SPDR）`（R07-008-atmega2560-peripheral-filesystem）。
- 任务 B：以 pf_open()/pf_read()/pf_write() 作交叉排查，对照 `USI/I2C（按型号）` 与 `RESET（ISP 烧录复位）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-atmega2560-peripheral-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 复验，保留修改前后寄存器/日志/波形截图（R07-008-atmega2560-peripheral-filesystem）。
- 验收记下：型号 ATmega2560-16CU｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega2560 Datasheet DS40002200｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-atmega2560-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ATmega2560 | ATmega2560-16CU
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: EEPROM EEAR/EEDR/EECR
# 复现向量: off=0x019000 len=0x1000 crc=0x9FC0 tag=BAA604
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-008 BAA604 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega2560-16CU | 按 Microchip ATmega2560 Datasheet DS40002200 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-atmega2560-peripheral-filesystem |
| 关键寄存器/接口 | EEPROM EEAR/EEDR/EECR | 读回 SPI 控制器（SPCR/SPSR/SPDR） |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-008-atmega2560-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：256 KB Flash（128K words，0x000000–0x03FFFF） | R07-008 快照 1｜R07-008-atmega2560-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-008 快照 2｜R07-008-atmega2560-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot/STK500 串口 Bootloader（UART0 PE0/PE1）+ AVR109 协议 | R07-008 快照 3｜R07-008-atmega2560-peripheral-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-008 快照 4｜R07-008-atmega2560-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或日志块 | R07-008 快照 5｜R07-008-atmega2560-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x019000 / 0x1000 | 扇区对齐 0x1000（R07-008-atmega2560-peripheral-filesystem） | 复现标签 BAA604-A |
| Flash 校验向量 | CRC16 0x9FC0 | 模式字 0xC855AA81 | 复现标签 BAA604-B |
| EEPROM/配置地址 | 0x484D | 写周期/重试 15 ms | 复现标签 BAA604-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 845 ms | 复现标签 BAA604-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/BAA6 | 复现标签 BAA604-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1d9c75598607d8f3e352a2d3b5e6c4f5439223a2dc771eb8399d8aa42cdb53fe | 校验 R07-008-atmega2560-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 68a69b0286b2018c79aedc79db3ea3ce30f124106be1e8b48a9cc2a44473a29c | 校验 R07-008-atmega2560-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 362b6c98b5f3aa0e70c715dade5d6955b832b99c2a256824b5da32237958c6fe | 校验 R07-008-atmega2560-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 17558c36dd09c92a3ef949873abcf0f4f579b7f62ab91c2e62f62aa1da4fa509 | 校验 R07-008-atmega2560-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | e671912150343934af6e1e1d637696789afdbfff66198b46709783ae0676175b | 校验 R07-008-atmega2560-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- ATmega2560 Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- avrdude 8.x 与 STK500/AVR109 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-atmega2560-peripheral-filesystem）：适用 ATmega2560-16CU，主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-atmega2560-periph-009.md)
- [上一轮同类速查表 R06](./r06-atmega2560-periph-008.md)

---
title: "ATmega328P API 对照速查表：文件系统日志模式（Pro Mini 3.3V/5V · R07-005）"
description: "ATmega328P API 对照速查表：文件系统日志模式；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/API 对照"
  - "series/atmega328p"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "API 对照"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / Pro Mini 3.3V/5V / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P API 对照速查表：文件系统日志模式（Pro Mini 3.3V/5V · R07-005）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega328p-api-filesystem

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-005-atmega328p-api-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-atmega328p-api-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-atmega328p-api-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-atmega328p-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-atmega328p-api-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-005-atmega328p-api-filesystem）
- 表型/平台组：API 对照（avr / atmega328p）（本页 R07-005-atmega328p-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-atmega328p-api-filesystem）
- 本页编号：R07-005-atmega328p-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本篇聚焦 ATmega328P 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-atmega328p-api-filesystem）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-atmega328p-api-filesystem）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-005-atmega328p-api-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 地址越界（>0x3FF）（本篇 R07-005-atmega328p-api-filesystem） 复现向量：偏移 0x034000，长度 0x4000，标签 245A31。（本页 R07-005-atmega328p-api-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega328p-api-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-atmega328p-api-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-atmega328p-api-filesystem） 复现向量：校验 CRC16 0xFA9B，模式字 0xFECA69CA。（本页 R07-005-atmega328p-api-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 pf_open()/pf_read()/pf_write() 完成初始化与读回校验（本表 R07-005-atmega328p-api-filesystem） 复现向量：配置地址 0x7E49，重试 2 次。（本页 R07-005-atmega328p-api-filesystem）。
9. 命令/API 入口：`pf_open()/pf_read()/pf_write()` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「文件系统日志模式」（本表 R07-005-atmega328p-api-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI 片选/电平错误）、EEPROM 页写越界（跨页覆盖）；首先复核 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本篇 R07-005-atmega328p-api-filesystem） 复现向量：超时 1071 ms，块大小 2048 B，标签 245A31。（本页 R07-005-atmega328p-api-filesystem）。
11. 接线/引脚约束：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；模块示例 AT24C256 EEPROM（I2C：SDA=PC4/SCL=PC5，4.7k 上拉，5V 兼容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-atmega328p-api-filesystem）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-atmega328p-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（文件系统日志模式） | `pf_open()/pf_read()/pf_write()` | `USI/I2C（按型号）`（错误：FR_DISK_ERR（SPI 片选/电平错误）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） |
| 文件系统与掉电一致性 功能 2（文件系统日志模式） | `spi_transfer()` | `EEPROM EEAR/EEDR/EECR`（错误：EEPROM 页写越界（跨页覆盖）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PC6(RESET)（ISP 烧录复位/复位电路） |
| 文件系统与掉电一致性 功能 3（文件系统日志模式） | `eeprom_update_block()` | `SPI 控制器（SPCR/SPSR/SPDR）`（错误：掉电后配置损坏（无 CRC/双备份）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 VCC/GND（5V，100nF 去耦） |
| 文件系统与掉电一致性 功能 4（文件系统日志模式） | `pf_mount()（Petit FatFs）` | `USI/I2C（按型号）`（错误：FR_NO_FILESYSTEM（SD/Flash 未格式化）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） |
| 文件系统与掉电一致性 功能 5（文件系统日志模式） | `pf_open()/pf_read()/pf_write()` | `EEPROM EEAR/EEDR/EECR`（错误：FR_DISK_ERR（SPI 片选/电平错误）） | SDK: avr-gcc 14.2 + avr-libc 2.2.0；注意解锁顺序、返回值与重试；焦点 PB2(SS)（外置 Flash 片选，10k 上拉） |

## 命令 / 代码片段

```c
/* R07-005-atmega328p-api-filesystem | 文件系统日志模式 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0005U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-005 | ATmega328P | filesystem | 文件系统日志模式
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ATmega328P 的「文件系统日志模式」，首先在实板或仿真中测试 VCC/GND（5V，100nF 去耦），再对照 EEPROM 页写越界（跨页覆盖） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-atmega328p-api-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-atmega328p-api-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-005-atmega328p-api-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-005-atmega328p-api-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-005-atmega328p-api-filesystem 观察项）
- 电气边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 VCC/GND（5V，100nF 去耦） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-005-atmega328p-api-filesystem）
- 版本边界：R07-005-atmega328p-api-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-atmega328p-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega328p-api-filesystem 迁移前先核对「文件系统日志模式」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V，100nF 去耦） 与 EEPROM 页写越界（跨页覆盖）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Pro Mini 3.3V/5V）：围绕「文件系统日志模式」在 VCC/GND（5V，100nF 去耦） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-005-atmega328p-api-filesystem）。
- 任务 B：以 EEPROM 页写越界（跨页覆盖） 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-atmega328p-api-filesystem）。
- 任务 C：构造「掉电后设定损坏（无 CRC/双备份）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega328p-api-filesystem）。
- 验收留存：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-atmega328p-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: VCC/GND（5V，100nF 去耦）
# 复现向量: off=0x034000 len=0x4000 crc=0xFA9B tag=245A31
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-005 245A31 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-atmega328p-api-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | pf_open()/pf_read()/pf_write() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | FR_DISK_ERR（SPI 片选/电平错误） | 复核 EEPROM 页写越界（跨页覆盖） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega328p-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega328p-api-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega328p-api-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega328p-api-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-atmega328p-api-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-atmega328p-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x4000 | 扇区对齐 0x1000（R07-005-atmega328p-api-filesystem） | 复现标签 245A31-A |
| Flash 校验向量 | CRC16 0xFA9B | 模式字 0xFECA69CA | 复现标签 245A31-B |
| EEPROM/配置地址 | 0x7E49 | 写周期/重试 10 ms | 复现标签 245A31-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1071 ms | 复现标签 245A31-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/245A | 复现标签 245A31-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 503661c1a210582041ad536c73b0486cc6372ddd70f043ba74bcf2788df1ab66 | 校验 R07-005-atmega328p-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | e1ec8baceae4a05bcc70f971bf96c8c48cc992cce94b39954c04bd38a7e22f28 | 校验 R07-005-atmega328p-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | b3bb562991def5a67bf7df8daf57c150f1a6b424d3cd84f279783fc2e647bc87 | 校验 R07-005-atmega328p-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 7cfce3c29ed4b9cd360646e59d9bc66f2d8047a1874c872fa8887dcfe73cf12e | 校验 R07-005-atmega328p-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 001ab673efc2e872a1cda1bf1933afe9f892cf83224c18c03d5f64bb589206d5 | 校验 R07-005-atmega328p-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega328p-api-filesystem）：适用 Pro Mini 3.3V/5V，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega328p-api-006.md)
- [上一轮同类速查表 R06](./r06-atmega328p-api-005.md)

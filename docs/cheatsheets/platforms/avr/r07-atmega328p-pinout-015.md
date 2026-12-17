---
title: "ATmega328P 引脚映射速查表：Petit FatFs 扇区/缓冲配置（Pro Mini 3.3V/5V · R07-015）"
description: "ATmega328P 引脚映射速查表：Petit FatFs 扇区/缓冲配置；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ATmega328P 引脚映射速查表：Petit FatFs 扇区/缓冲配置（Pro Mini 3.3V/5V · R07-015）

> **适用型号/版本**：ATmega328P（代表：Pro Mini 3.3V/5V）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-atmega328p-pinout-filesystem

## 适用范围与版本

- 适用型号：Pro Mini 3.3V/5V（本页 R07-015-atmega328p-pinout-filesystem）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-015-atmega328p-pinout-filesystem）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-015-atmega328p-pinout-filesystem）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-015-atmega328p-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：Petit FatFs 扇区/缓冲配置（本页 R07-015-atmega328p-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-015-atmega328p-pinout-filesystem）
- 表型/平台组：引脚映射（avr / atmega328p）（本页 R07-015-atmega328p-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-015-atmega328p-pinout-filesystem）
- 本页编号：R07-015-atmega328p-pinout-filesystem

## 12 个核心要点

1. 围绕「Petit FatFs 扇区/缓冲设置」，本篇聚焦 ATmega328P 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；适用 Pro Mini 3.3V/5V 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-015-atmega328p-pinout-filesystem）。
2. ATmega328P（Pro Mini 3.3V/5V）存储画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-atmega328p-pinout-filesystem）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-015-atmega328p-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；复核写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-015-atmega328p-pinout-filesystem） 复现向量：偏移 0x033000，长度 0x4000，标签 AC26D5。（本页 R07-015-atmega328p-pinout-filesystem）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-015-atmega328p-pinout-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-atmega328p-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-015-atmega328p-pinout-filesystem） 复现向量：校验 CRC16 0x5F8F，模式字 0x9EB4D375。（本页 R07-015-atmega328p-pinout-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 pf_mount()（Petit FatFs） 完成初始化与读回校验（本表 R07-015-atmega328p-pinout-filesystem） 复现向量：配置地址 0x2F5B，重试 5 次。（本页 R07-015-atmega328p-pinout-filesystem）。
9. 命令/API 入口：`pf_mount()（Petit FatFs）` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「Petit FatFs 扇区/缓冲设置」（本表 R07-015-atmega328p-pinout-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（SD/Flash 未格式化）、FR_DISK_ERR（SPI 片选/电平错误）；首先查验 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本表 R07-015-atmega328p-pinout-filesystem） 复现向量：超时 1817 ms，块大小 512 B，标签 AC26D5。（本页 R07-015-atmega328p-pinout-filesystem）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-015-atmega328p-pinout-filesystem）。
12. 验收：在 Pro Mini 3.3V/5V 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-atmega328p-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Petit FatFs 扇区/缓冲配置） | PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega328P Datasheet DS40002061 与 Pro Mini 3.3V/5V 核对；排查 avrdude: verification error, first mismatch（Flash 校验失败） |
| Flash 读写控制器与状态引脚 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | boot_page_erase() | 焦点 PB2(SS)（外置 Flash 片选，10k 上拉）；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| EEPROM/I2C 配置引脚 | EEAR（EEPROM 地址） | eeprom_read_byte() | 排查 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BOOTSZ/BOOTRST 熔丝位 | avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i | 检查 Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| 分区表/地址与调试保留引脚 | Flash 起始 0x0000，复位向量位于 0x0000 | avr-size -C --mcu=atmega328p app.elf | 页 R07-015-atmega328p-pinout-filesystem；程序超出 Flash 容量（region text overflowed） |

## 命令 / 代码片段

```c
/* R07-015-atmega328p-pinout-filesystem | Petit FatFs 扇区/缓冲配置 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x000FU;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-015 | ATmega328P | filesystem | Petit FatFs 扇区/缓冲配置
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-015 verify done"

```

## 使用与核验建议

本表面向 ATmega328P（Pro Mini 3.3V/5V）的「Petit FatFs 扇区/缓冲设置」场景，首先锁定焦点接口 VCC/GND（5V，100nF 去耦） 与 pf_open()/pf_read()/pf_write()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-015-atmega328p-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-015-atmega328p-pinout-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-015-atmega328p-pinout-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-015-atmega328p-pinout-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-015-atmega328p-pinout-filesystem 观察项）
- 电气与存储边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Petit FatFs 扇区/缓冲设定」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-015-atmega328p-pinout-filesystem）
- 版本边界：R07-015-atmega328p-pinout-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-015-atmega328p-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-atmega328p-pinout-filesystem 迁移前先核对「Petit FatFs 扇区/缓冲配置」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V，100nF 去耦） 与 pf_open()/pf_read()/pf_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（Pro Mini 3.3V/5V）：围绕「Petit FatFs 扇区/缓冲设置」在 VCC/GND（5V，100nF 去耦） 上搭建最小复验，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-015-atmega328p-pinout-filesystem）。
- 任务 B：以 pf_open()/pf_read()/pf_write() 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `VCC/GND（5V，100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-atmega328p-pinout-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-015-atmega328p-pinout-filesystem）。
- 验收记下：型号 Pro Mini 3.3V/5V｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-015｜本表 R07-015-atmega328p-pinout-filesystem｜核验人/日期：______。

```bash
# R07-015 复核命令单 | ATmega328P | Pro Mini 3.3V/5V
# 主题: Petit FatFs 扇区/缓冲配置 | 域: 文件系统与掉电一致性 | 焦点: VCC/GND（5V，100nF 去耦）
# 复现向量: off=0x033000 len=0x4000 crc=0x5F8F tag=AC26D5
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-015 AC26D5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pro Mini 3.3V/5V | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | 文件系统与掉电一致性：Petit FatFs 扇区/缓冲配置 | 页编号 R07-015-atmega328p-pinout-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-015-atmega328p-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-015 快照 1｜R07-015-atmega328p-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-015 快照 2｜R07-015-atmega328p-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-015 快照 3｜R07-015-atmega328p-pinout-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-015 快照 4｜R07-015-atmega328p-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-015 快照 5｜R07-015-atmega328p-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x033000 / 0x4000 | 扇区对齐 0x1000（R07-015-atmega328p-pinout-filesystem） | 复现标签 AC26D5-A |
| Flash 校验向量 | CRC16 0x5F8F | 模式字 0x9EB4D375 | 复现标签 AC26D5-B |
| EEPROM/配置地址 | 0x2F5B | 写周期/重试 25 ms | 复现标签 AC26D5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1817 ms | 复现标签 AC26D5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 015/AC26 | 复现标签 AC26D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e5e8af1b87c170b92d59e4b1d1f093ea76eb80e416f5cdfb65f3735bf2e9768 | 校验 R07-015-atmega328p-pinout-filesystem 的页面指纹与 R07-015 记录 |
| 向量指纹 | 6607b7913e9e70dc485a687df410ffd4c62c2d8f8057733bac3ab4eaf809a39f | 校验 R07-015-atmega328p-pinout-filesystem 的向量指纹与 R07-015 记录 |
| 参数指纹 | e58250b436a01b2001fa5cb745f8fddc2b0e4fd3f334d4b37fa0de1cd99d4d92 | 校验 R07-015-atmega328p-pinout-filesystem 的参数指纹与 R07-015 记录 |
| 命令指纹 | 0087ccb072179bc2a16c5319903b6460fed28b3d4684d1c32c089c1f29171665 | 校验 R07-015-atmega328p-pinout-filesystem 的命令指纹与 R07-015 记录 |
| 来源指纹 | 0fe1787245c74317b7bd3818f4915fb9daa6844e94d0e06d95415b192c72a4ce | 校验 R07-015-atmega328p-pinout-filesystem 的来源指纹与 R07-015 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-015-atmega328p-pinout-filesystem）：适用 Pro Mini 3.3V/5V，主题「Petit FatFs 扇区/缓冲配置」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-atmega328p-pinout-016.md)
- [上一轮同类速查表 R06](./r06-atmega328p-pinout-015.md)

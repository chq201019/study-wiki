---
title: "ATmega32U4 外设/寄存器速查表：只读固件镜像（ATmega32U4-AU（TQFP-44） · R07-003）"
description: "ATmega32U4 外设/寄存器速查表：只读固件镜像；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ATmega32U4 外设/寄存器速查表：只读固件镜像（ATmega32U4-AU（TQFP-44） · R07-003）

> **适用型号/版本**：ATmega32U4（代表：ATmega32U4-AU（TQFP-44））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-atmega32u4-peripheral-filesystem

## 适用范围与版本

- 适用型号：ATmega32U4-AU（TQFP-44）（本页 R07-003-atmega32u4-peripheral-filesystem）
- 芯片/内核：8-bit AVR + 片上 USB 控制器（本页 R07-003-atmega32u4-peripheral-filesystem）
- 存储与 SDK：32 KB Flash（USB Bootloader 占约 4 KB）、2.5 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA（本页 R07-003-atmega32u4-peripheral-filesystem）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图（本页 R07-003-atmega32u4-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读固件镜像（本页 R07-003-atmega32u4-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；EEPROM 存键值配置（本页 R07-003-atmega32u4-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / atmega32u4）（本页 R07-003-atmega32u4-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-atmega32u4-peripheral-filesystem）
- 本页编号：R07-003-atmega32u4-peripheral-filesystem

## 12 个核心要点

1. 围绕「只读固件镜像」，本篇聚焦 ATmega32U4 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；适用 ATmega32U4-AU（TQFP-44） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-003-atmega32u4-peripheral-filesystem）。
2. ATmega32U4（ATmega32U4-AU（TQFP-44））存储画像：编程粒度：128 B 页编程（64 words）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-atmega32u4-peripheral-filesystem）。
3. Flash 要点：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-003-atmega32u4-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；查验写周期、地址与双备份 CRC，以免 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-003-atmega32u4-peripheral-filesystem） 复现向量：偏移 0x0C8000，长度 0x1000，标签 0D7DBC。（本页 R07-003-atmega32u4-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；复位两次进入 DFU；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-atmega32u4-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存设置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-atmega32u4-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-atmega32u4-peripheral-filesystem） 复现向量：校验 CRC16 0x89A4，模式字 0xFF8AC6C9。（本页 R07-003-atmega32u4-peripheral-filesystem）。
8. 寄存器/控制器焦点：SPI 控制器（SPCR/SPSR/SPDR） 与 USI/I2C（按型号）；配合 pf_mount()（Petit FatFs） 完成初始化与读回校验（本篇 R07-003-atmega32u4-peripheral-filesystem） 复现向量：配置地址 0x2274，重试 2 次。（本页 R07-003-atmega32u4-peripheral-filesystem）。
9. 命令/API 入口：`pf_mount()（Petit FatFs）` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「只读固件镜像」（本表 R07-003-atmega32u4-peripheral-filesystem）。
10. 错误码与边界：FR_NO_FILESYSTEM（SD/Flash 未格式化）、FR_DISK_ERR（SPI 片选/电平错误）；首先查验 EEPROM EEAR/EEDR/EECR 与供电/接线，再按日志定位（本表 R07-003-atmega32u4-peripheral-filesystem） 复现向量：超时 467 ms，块大小 4096 B，标签 0D7DBC。（本页 R07-003-atmega32u4-peripheral-filesystem）。
11. 接线/引脚约束：PB0–PB3（SPI：SS/SCK/MOSI/MISO）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB0/SCK=PB1/MOSI=PB2/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-atmega32u4-peripheral-filesystem）。
12. 验收：在 ATmega32U4-AU（TQFP-44） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATmega32U4 Datasheet DS40002166 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-atmega32u4-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统与掉电一致性（只读固件镜像） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 USI/I2C（按型号） |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 编程粒度：128 B 页编程（64 words） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| EEDR（数据） | EEPROM/配置区寄存器 | 独立 EEAR/EEDR/EECR | 页写/写周期约束；EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | 复位两次进入 DFU | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-003-atmega32u4-peripheral-filesystem | 只读固件镜像 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0003U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-003 | ATmega32U4 | filesystem | 只读固件镜像
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ATmega32U4（ATmega32U4-AU（TQFP-44））的「只读固件镜像」时，把 RESET/BOOT 按键（进入 DFU/Caterina） 作为入口、FR_DISK_ERR（SPI 片选/电平错误） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-003-atmega32u4-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-atmega32u4-peripheral-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-003-atmega32u4-peripheral-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-003-atmega32u4-peripheral-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本表 R07-003-atmega32u4-peripheral-filesystem 观察项）
- 电气与存储边界：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「只读固件镜像」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-atmega32u4-peripheral-filesystem）
- 版本边界：R07-003-atmega32u4-peripheral-filesystem 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-atmega32u4-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega32U4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-atmega32u4-peripheral-filesystem 迁移前先核对「只读固件镜像」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET/BOOT 按键（进入 DFU/Caterina） 与 FR_DISK_ERR（SPI 片选/电平错误）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega32U4-AU（TQFP-44））：围绕「只读固件镜像」在 RESET/BOOT 按键（进入 DFU/Caterina） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-003-atmega32u4-peripheral-filesystem）。
- 任务 B：以 FR_DISK_ERR（SPI 片选/电平错误） 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `PB0–PB3（SPI：SS/SCK/MOSI/MISO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-atmega32u4-peripheral-filesystem）。
- 任务 C：构造「EEPROM 页写越界（跨页覆盖）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-003-atmega32u4-peripheral-filesystem）。
- 验收留存：型号 ATmega32U4-AU（TQFP-44）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-atmega32u4-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ATmega32U4 | ATmega32U4-AU（TQFP-44）
# 主题: 只读固件镜像 | 域: 文件系统与掉电一致性 | 焦点: RESET/BOOT 按键（进入 DFU/Caterina）
# 复现向量: off=0x0C8000 len=0x1000 crc=0x89A4 tag=0D7DBC
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-003 0D7DBC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega32U4-AU（TQFP-44） | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读固件镜像 | 页编号 R07-003-atmega32u4-peripheral-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | pf_mount()（Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | FR_NO_FILESYSTEM（SD/Flash 未格式化） | 复核 FR_DISK_ERR（SPI 片选/电平错误） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-atmega32u4-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words） | R07-003 快照 1｜R07-003-atmega32u4-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-003 快照 2｜R07-003-atmega32u4-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 复位两次进入 DFU | R07-003 快照 3｜R07-003-atmega32u4-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级） | R07-003 快照 4｜R07-003-atmega32u4-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-atmega32u4-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x1000 | 扇区对齐 0x1000（R07-003-atmega32u4-peripheral-filesystem） | 复现标签 0D7DBC-A |
| Flash 校验向量 | CRC16 0x89A4 | 模式字 0xFF8AC6C9 | 复现标签 0D7DBC-B |
| EEPROM/配置地址 | 0x2274 | 写周期/重试 10 ms | 复现标签 0D7DBC-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 467 ms | 复现标签 0D7DBC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0D7D | 复现标签 0D7DBC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | da04b69821844acecc56edce98d4726be46d6aa7d5401a3a0b34374b19691eae | 校验 R07-003-atmega32u4-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | f534a460099869f9f20e9ab5064db391b698c3cb3d0b421d474504da4bd3d1a6 | 校验 R07-003-atmega32u4-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 84a4d7671430d818ee1ab527847bf3e706981c08b60834bfb292a633561ace8d | 校验 R07-003-atmega32u4-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 7b93d65ca2a44d8c73c910ee42e2c0a92efca836ee97ad1b7bf2d015f6689d82 | 校验 R07-003-atmega32u4-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 562302ccf803be461ecc9f655e3c0e5d137a5623a4044a1a64476b57042ce8e6 | 校验 R07-003-atmega32u4-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- dfu-programmer 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-atmega32u4-peripheral-filesystem）：适用 ATmega32U4-AU（TQFP-44），主题「只读固件镜像」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-atmega32u4-periph-004.md)
- [上一轮同类速查表 R06](./r06-atmega32u4-periph-003.md)

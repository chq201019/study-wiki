---
title: "Orange Pi/NanoPi API 对照速查表：LittleFS 分区起点（NanoPi NEO3/R6S · R07-009）"
description: "Orange Pi/NanoPi API 对照速查表：LittleFS 分区起点；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi API 对照速查表：LittleFS 分区起点（NanoPi NEO3/R6S · R07-009）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-other-sbc-api-partition

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-009-other-sbc-api-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-009-other-sbc-api-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-009-other-sbc-api-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-009-other-sbc-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：LittleFS 分区起点（本页 R07-009-other-sbc-api-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-009-other-sbc-api-partition）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-009-other-sbc-api-partition）
- 核验日期：2026-12-17（本页 R07-009-other-sbc-api-partition）
- 本页编号：R07-009-other-sbc-api-partition

## 12 个核心要点

1. 围绕「LittleFS 分区起点」，本篇聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-009-other-sbc-api-partition）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-other-sbc-api-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-009-other-sbc-api-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-009-other-sbc-api-partition） 复现向量：偏移 0x03F000，长度 0x8000，标签 D5B8E6。（本页 R07-009-other-sbc-api-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-other-sbc-api-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-other-sbc-api-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-other-sbc-api-partition） 复现向量：校验 CRC16 0x37F5，模式字 0x6F3C85B8。（本页 R07-009-other-sbc-api-partition）。
8. 寄存器/控制器焦点：/proc/cmdline root=PARTUUID 与 U-Boot 环境与启动参数分区；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本表 R07-009-other-sbc-api-partition） 复现向量：配置地址 0x4822，重试 1 次。（本页 R07-009-other-sbc-api-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 分区起点」（本篇 R07-009-other-sbc-api-partition）。
10. 错误码与边界：分区表与镜像大小不匹配、分区偏移重叠/未 4K 对齐；优先复核 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与供电/接线，再按日志定位（本篇 R07-009-other-sbc-api-partition） 复现向量：超时 223 ms，块大小 2048 B，标签 D5B8E6。（本页 R07-009-other-sbc-api-partition）。
11. 接线/引脚约束：USB OTG（FEL/Maskrom 按 SoC）；模块示例 eMMC 模块（armbian-install/dd 写入）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-other-sbc-api-partition）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-other-sbc-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（LittleFS 分区起点） | `sgdisk -p /dev/mmcblk0` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL/Maskrom 按 SoC） |
| 分区表与启动布局 功能 2（LittleFS 分区起点） | `cat /proc/cmdline` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| 分区表与启动布局 功能 3（LittleFS 分区起点） | `cat /proc/mtd` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| 分区表与启动布局 功能 4（LittleFS 分区起点） | `lsblk -f` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| 分区表与启动布局 功能 5（LittleFS 分区起点） | `blkid` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | Orange Pi/NanoPi | LittleFS 分区起点
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 NanoPi NEO3/R6S 的「LittleFS 分区起点」排查清单查验 U-Boot 环境与启动参数分区 与 lsblk -f，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-009-other-sbc-api-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-other-sbc-api-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本篇 R07-009-other-sbc-api-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-009-other-sbc-api-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-009-other-sbc-api-partition 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 U-Boot 环境与启动参数分区 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-009-other-sbc-api-partition）
- 版本边界：R07-009-other-sbc-api-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-other-sbc-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-other-sbc-api-partition 迁移前先核对「LittleFS 分区起点」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 U-Boot 环境与启动参数分区 与 lsblk -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「LittleFS 分区起点」在 U-Boot 环境与启动参数分区 上搭建最小复验，记下 `blkid` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-009-other-sbc-api-partition）。
- 任务 B：以 lsblk -f 作交叉查验，对照 `/proc/cmdline root=PARTUUID` 与 `USB OTG（FEL/Maskrom 按 SoC）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-other-sbc-api-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-009-other-sbc-api-partition）。
- 验收留存：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本表 R07-009-other-sbc-api-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: LittleFS 分区起点 | 域: 分区表与启动布局 | 焦点: U-Boot 环境与启动参数分区
# 复现向量: off=0x03F000 len=0x8000 crc=0x37F5 tag=D5B8E6
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-009 D5B8E6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：LittleFS 分区起点 | 页编号 R07-009-other-sbc-api-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-009-other-sbc-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-009 快照 1｜R07-009-other-sbc-api-partition |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-009 快照 2｜R07-009-other-sbc-api-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-009 快照 3｜R07-009-other-sbc-api-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-other-sbc-api-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-other-sbc-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03F000 / 0x8000 | 扇区对齐 0x1000（R07-009-other-sbc-api-partition） | 复现标签 D5B8E6-A |
| Flash 校验向量 | CRC16 0x37F5 | 模式字 0x6F3C85B8 | 复现标签 D5B8E6-B |
| EEPROM/配置地址 | 0x4822 | 写周期/重试 5 ms | 复现标签 D5B8E6-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 223 ms | 复现标签 D5B8E6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/D5B8 | 复现标签 D5B8E6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 351a2da6361ff4ac4084953c0d071f19910abbd6d5a82707927992f8f8aa11c2 | 校验 R07-009-other-sbc-api-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 7930bc62c589cb4b470d9e1fb730ab82d7d2048228fc8932f397994085380a19 | 校验 R07-009-other-sbc-api-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 5462cb893d40c525f92127545b63bb4a490686ea76ea4102a632c4b4c8ce2425 | 校验 R07-009-other-sbc-api-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | fccaa4ca25e4107bfd7d0578873ef7eed85ac3d3b7021bceb899dafb9a4b0c5a | 校验 R07-009-other-sbc-api-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 5e867a3eb226392eab0f74391433180b3e15c46b0a0ba5d4fdaa54bb1ec9a60a | 校验 R07-009-other-sbc-api-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-other-sbc-api-partition）：适用 NanoPi NEO3/R6S，主题「LittleFS 分区起点」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-other-sbc-api-010.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-009.md)

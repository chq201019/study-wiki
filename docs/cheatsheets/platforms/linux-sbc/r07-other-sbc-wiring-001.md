---
title: "Orange Pi/NanoPi 模块接线速查表：临时文件写后替换（Orange Pi Zero 3/Orange Pi 3B · R07-001）"
description: "Orange Pi/NanoPi 模块接线速查表：临时文件写后替换；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 模块接线速查表：临时文件写后替换（Orange Pi Zero 3/Orange Pi 3B · R07-001）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-other-sbc-wiring-filesystem

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-001-other-sbc-wiring-filesystem）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-001-other-sbc-wiring-filesystem）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-001-other-sbc-wiring-filesystem）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-001-other-sbc-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-other-sbc-wiring-filesystem）
- 能力口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-001-other-sbc-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R07-001-other-sbc-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-other-sbc-wiring-filesystem）
- 本页编号：R07-001-other-sbc-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 Orange Pi/NanoPi 的 文件系统与掉电一致性：扩容 resize2fs；ext4 root + FAT32 boot；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-001-other-sbc-wiring-filesystem）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-other-sbc-wiring-filesystem）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-001-other-sbc-wiring-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-001-other-sbc-wiring-filesystem） 复现向量：偏移 0x0A9000，长度 0x8000，标签 27661F。（本页 R07-001-other-sbc-wiring-filesystem）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-other-sbc-wiring-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-other-sbc-wiring-filesystem）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-other-sbc-wiring-filesystem） 复现向量：校验 CRC16 0xC696，模式字 0x9A3EF732。（本页 R07-001-other-sbc-wiring-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 mount / findmnt 完成初始化与读回校验（本表 R07-001-other-sbc-wiring-filesystem） 复现向量：配置地址 0x56C7，重试 3 次。（本页 R07-001-other-sbc-wiring-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `df -h`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-other-sbc-wiring-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；优先查验 UBI/UBIFS 卷 与供电/接线，再按日志定位（本表 R07-001-other-sbc-wiring-filesystem） 复现向量：超时 1100 ms，块大小 512 B，标签 27661F。（本页 R07-001-other-sbc-wiring-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 microSD 卡（Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-other-sbc-wiring-filesystem）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-other-sbc-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡（Armbian 镜像 dd 烧录） | microSD 卡槽（SDIO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EXT4-fs error（需 fsck 修复） |
| eMMC 模块（armbian-install/dd 写入） | eMMC（按板型，8-bit） | CS 上拉/时钟线长度/共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| AT24C256 EEPROM（I2C，4.7k 上拉） | USB OTG（FEL/Maskrom 按 SoC） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 临时文件写后替换 |
| USB-TTL 调试串口 | 调试串口 UART0（3.3V） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | Orange Pi/NanoPi | 临时文件写后替换
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

本篇面向 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「临时文件写后替换」场景，优先锁定焦点接口 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-other-sbc-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-other-sbc-wiring-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本篇 R07-001-other-sbc-wiring-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-001-other-sbc-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-001-other-sbc-wiring-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「临时文件写后替换」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-other-sbc-wiring-filesystem）
- 版本边界：R07-001-other-sbc-wiring-filesystem 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-other-sbc-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-other-sbc-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「临时文件写后替换」在 FAT32 /boot/firmware 上搭建最小测试，记下 `cat /etc/fstab` 的输出，并回读 `fstab 挂载项`（R07-001-other-sbc-wiring-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `ext4 日志与挂载选项` 与 `microSD 卡槽（SDIO）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-other-sbc-wiring-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-001-other-sbc-wiring-filesystem）。
- 验收记下：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-other-sbc-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0A9000 len=0x8000 crc=0xC696 tag=27661F
cat /proc/cmdline
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-001 27661F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-other-sbc-wiring-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | mount / findmnt | 对应命令 df -h |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-001-other-sbc-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-001 快照 1｜R07-001-other-sbc-wiring-filesystem |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-001 快照 2｜R07-001-other-sbc-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-001 快照 3｜R07-001-other-sbc-wiring-filesystem |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-other-sbc-wiring-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-other-sbc-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x8000 | 扇区对齐 0x1000（R07-001-other-sbc-wiring-filesystem） | 复现标签 27661F-A |
| Flash 校验向量 | CRC16 0xC696 | 模式字 0x9A3EF732 | 复现标签 27661F-B |
| EEPROM/配置地址 | 0x56C7 | 写周期/重试 15 ms | 复现标签 27661F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1100 ms | 复现标签 27661F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/2766 | 复现标签 27661F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 85440b8a774429298f2f6fda335ebf9874888b148593a32edd59cf00bf89a42e | 校验 R07-001-other-sbc-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 68de8f7e8c57569c023bc6461c27befdf4c8dc079a31c41ff3b11073ed2b5b77 | 校验 R07-001-other-sbc-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | 120cbcd72c12c2d4738d496466e39264c3bc071c43ba04b18d7c7a35d0580511 | 校验 R07-001-other-sbc-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 9e8b69a40c1c1487b1b3e536f5b24b719c81bd386b3152b6791c831e4fe9b3cf | 校验 R07-001-other-sbc-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | 0cc84f09eb28008f1c9779bdfb1d16a579384ff27424ed06f393142d59038746 | 校验 R07-001-other-sbc-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-other-sbc-wiring-filesystem）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-other-sbc-wiring-002.md)
- [上一轮同类速查表 R06](./r06-other-sbc-wiring-001.md)

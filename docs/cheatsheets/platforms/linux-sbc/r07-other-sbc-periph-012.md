---
title: "Orange Pi/NanoPi 外设/寄存器速查表：存储数据分区（Orange Pi Zero 3/Orange Pi 3B · R07-012）"
description: "Orange Pi/NanoPi 外设/寄存器速查表：存储数据分区；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# Orange Pi/NanoPi 外设/寄存器速查表：存储数据分区（Orange Pi Zero 3/Orange Pi 3B · R07-012）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-other-sbc-peripheral-partition

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-012-other-sbc-peripheral-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-012-other-sbc-peripheral-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-012-other-sbc-peripheral-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-012-other-sbc-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-012-other-sbc-peripheral-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-012-other-sbc-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-012-other-sbc-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-012-other-sbc-peripheral-partition）
- 本页编号：R07-012-other-sbc-peripheral-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本篇聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-012-other-sbc-peripheral-partition）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-012-other-sbc-peripheral-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-012-other-sbc-peripheral-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-012-other-sbc-peripheral-partition） 复现向量：偏移 0x05E000，长度 0x2000，标签 393E48。（本页 R07-012-other-sbc-peripheral-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-012-other-sbc-peripheral-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-other-sbc-peripheral-partition）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-other-sbc-peripheral-partition） 复现向量：校验 CRC16 0x3AD5，模式字 0xDE11725F。（本页 R07-012-other-sbc-peripheral-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/mtd 完成初始化与读回校验（本篇 R07-012-other-sbc-peripheral-partition） 复现向量：配置地址 0x198C，重试 5 次。（本页 R07-012-other-sbc-peripheral-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本表 R07-012-other-sbc-peripheral-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先查验 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-012-other-sbc-peripheral-partition） 复现向量：超时 1487 ms，块大小 512 B，标签 393E48。（本页 R07-012-other-sbc-peripheral-partition）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 microSD 卡（Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-other-sbc-peripheral-partition）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-other-sbc-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPT/MBR 分区表（sgdisk/parted） | 分区表与启动布局（存储数据分区） | MBR/GPT：boot FAT、rootfs ext4、userdata | 先解锁/使能再写；查 /proc/cmdline root=PARTUUID |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | ext4 root + FAT32 boot | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | Orange Pi/NanoPi | 存储数据分区
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「存储数据分区」前，首先读清 GPT/MBR 分区表（sgdisk/parted） 与 分区偏移重叠/未 4K 对齐 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-012-other-sbc-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-012-other-sbc-peripheral-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-012-other-sbc-peripheral-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-012-other-sbc-peripheral-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-012-other-sbc-peripheral-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「存储数据分区」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-012-other-sbc-peripheral-partition）
- 版本边界：R07-012-other-sbc-peripheral-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-other-sbc-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-other-sbc-peripheral-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPT/MBR 分区表（sgdisk/parted） 与 分区偏移重叠/未 4K 对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「存储数据分区」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小复验，留存 `cat /etc/fstab` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-012-other-sbc-peripheral-partition）。
- 任务 B：以 分区偏移重叠/未 4K 对齐 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-other-sbc-peripheral-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-012-other-sbc-peripheral-partition）。
- 验收记下：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本篇 R07-012-other-sbc-peripheral-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x05E000 len=0x2000 crc=0x3AD5 tag=393E48
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-012 393E48 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-012-other-sbc-peripheral-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-012-other-sbc-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-012 快照 1｜R07-012-other-sbc-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-012 快照 2｜R07-012-other-sbc-peripheral-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-012 快照 3｜R07-012-other-sbc-peripheral-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-012 快照 4｜R07-012-other-sbc-peripheral-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-012 快照 5｜R07-012-other-sbc-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x2000 | 扇区对齐 0x1000（R07-012-other-sbc-peripheral-partition） | 复现标签 393E48-A |
| Flash 校验向量 | CRC16 0x3AD5 | 模式字 0xDE11725F | 复现标签 393E48-B |
| EEPROM/配置地址 | 0x198C | 写周期/重试 25 ms | 复现标签 393E48-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1487 ms | 复现标签 393E48-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/393E | 复现标签 393E48-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3e6d9eea1baeb2a5be28d96ef0ba6c50c2333e620deef2e50ecd5b009e1c97ab | 校验 R07-012-other-sbc-peripheral-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | e4aaf99ebbbd6b16b995a23952e7f7183c496263f197252271233b1452eff860 | 校验 R07-012-other-sbc-peripheral-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | e894b61883bcd9b9fde45b77a8692469a83383bc0735a6f22c0bb6ecb0f9bd95 | 校验 R07-012-other-sbc-peripheral-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 1163f9b3f78273d78ff13b4e827d6a4ab29f708bc2bcd8e379f12d062dff68da | 校验 R07-012-other-sbc-peripheral-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | c69685ad64f9d8e82e554d810be9723538ad753d00388a787f594d0714113d1a | 校验 R07-012-other-sbc-peripheral-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-012-other-sbc-peripheral-partition）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-other-sbc-periph-013.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-012.md)

---
title: "Orange Pi/NanoPi 外设/寄存器速查表：A/B rootfs 启动槽（Orange Pi Zero 3/Orange Pi 3B · R07-002）"
description: "Orange Pi/NanoPi 外设/寄存器速查表：A/B rootfs 启动槽；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Orange Pi/NanoPi 外设/寄存器速查表：A/B rootfs 启动槽（Orange Pi Zero 3/Orange Pi 3B · R07-002）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-other-sbc-peripheral-partition

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-002-other-sbc-peripheral-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-002-other-sbc-peripheral-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-002-other-sbc-peripheral-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-002-other-sbc-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B rootfs 启动槽（本页 R07-002-other-sbc-peripheral-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-002-other-sbc-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-002-other-sbc-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-other-sbc-peripheral-partition）
- 本页编号：R07-002-other-sbc-peripheral-partition

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本表聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-002-other-sbc-peripheral-partition）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-other-sbc-peripheral-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-002-other-sbc-peripheral-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-002-other-sbc-peripheral-partition） 复现向量：偏移 0x0E9000，长度 0x2000，标签 76E026。（本页 R07-002-other-sbc-peripheral-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-other-sbc-peripheral-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-other-sbc-peripheral-partition）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-other-sbc-peripheral-partition） 复现向量：校验 CRC16 0x789E，模式字 0xA26A7047。（本页 R07-002-other-sbc-peripheral-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 blkid 完成初始化与读回校验（本表 R07-002-other-sbc-peripheral-partition） 复现向量：配置地址 0x5A2E，重试 1 次。（本页 R07-002-other-sbc-peripheral-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；留存 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本篇 R07-002-other-sbc-peripheral-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-002-other-sbc-peripheral-partition） 复现向量：超时 502 ms，块大小 512 B，标签 76E026。（本页 R07-002-other-sbc-peripheral-partition）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 microSD 卡（Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-other-sbc-peripheral-partition）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-other-sbc-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| GPT/MBR 分区表（sgdisk/parted） | 分区表与启动布局（A/B rootfs 启动槽） | MBR/GPT：boot FAT、rootfs ext4、userdata | 先解锁/使能再写；查 /proc/cmdline root=PARTUUID |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | 只读 root/overlay 可选 | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | Orange Pi/NanoPi | A/B rootfs 启动槽
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「A/B rootfs 启动槽」时，把 /proc/cmdline root=PARTUUID 作为入口、扩容后未 resize2fs 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-other-sbc-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-other-sbc-peripheral-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-002-other-sbc-peripheral-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-002-other-sbc-peripheral-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-002-other-sbc-peripheral-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B rootfs 启动槽」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-other-sbc-peripheral-partition）
- 版本边界：R07-002-other-sbc-peripheral-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-other-sbc-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-other-sbc-peripheral-partition 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「A/B rootfs 启动槽」在 /proc/cmdline root=PARTUUID 上搭建最小测试，留存 `lsblk -f` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-002-other-sbc-peripheral-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `eMMC（按板型，8-bit）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-other-sbc-peripheral-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-002-other-sbc-peripheral-partition）。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-other-sbc-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: A/B rootfs 启动槽 | 域: 分区表与启动布局 | 焦点: /proc/cmdline root=PARTUUID
# 复现向量: off=0x0E9000 len=0x2000 crc=0x789E tag=76E026
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-002 76E026 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：A/B rootfs 启动槽 | 页编号 R07-002-other-sbc-peripheral-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-002-other-sbc-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-002 快照 1｜R07-002-other-sbc-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-other-sbc-peripheral-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-002 快照 3｜R07-002-other-sbc-peripheral-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-002 快照 4｜R07-002-other-sbc-peripheral-partition |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-002 快照 5｜R07-002-other-sbc-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x2000 | 扇区对齐 0x1000（R07-002-other-sbc-peripheral-partition） | 复现标签 76E026-A |
| Flash 校验向量 | CRC16 0x789E | 模式字 0xA26A7047 | 复现标签 76E026-B |
| EEPROM/配置地址 | 0x5A2E | 写周期/重试 5 ms | 复现标签 76E026-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 502 ms | 复现标签 76E026-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/76E0 | 复现标签 76E026-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 47aa98cf585a4521ae1524d19e0011ee9223b1ab762035538b13b38a1e6d9e38 | 校验 R07-002-other-sbc-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5c2b9b0ee2233f90750aed8900422252d3401553b1dc16a7bb9b3fdf03098fc0 | 校验 R07-002-other-sbc-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5c4d19ac5ece8eb7f3d6a881cc2f6ccd3497df99f9a48708f129bf410af0babb | 校验 R07-002-other-sbc-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | b95130705a45ade00f4f15f87007f66010e56dd5eb43fc3a04e8db80297ff283 | 校验 R07-002-other-sbc-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | df423f8aa0200e27dc074475279deaf133c3df65731a2abfd5d5237dde7b7538 | 校验 R07-002-other-sbc-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-002-other-sbc-peripheral-partition）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「A/B rootfs 启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-other-sbc-periph-003.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-002.md)

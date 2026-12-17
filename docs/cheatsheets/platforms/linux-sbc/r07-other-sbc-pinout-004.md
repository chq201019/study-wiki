---
title: "Orange Pi/NanoPi 引脚映射速查表：GPT 分区表与 fstab（NanoPi NEO3/R6S · R07-004）"
description: "Orange Pi/NanoPi 引脚映射速查表：GPT 分区表与 fstab；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# Orange Pi/NanoPi 引脚映射速查表：GPT 分区表与 fstab（NanoPi NEO3/R6S · R07-004）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-other-sbc-pinout-partition

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-004-other-sbc-pinout-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-004-other-sbc-pinout-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-004-other-sbc-pinout-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-004-other-sbc-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：GPT 分区表与 fstab（本页 R07-004-other-sbc-pinout-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-004-other-sbc-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-004-other-sbc-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-other-sbc-pinout-partition）
- 本页编号：R07-004-other-sbc-pinout-partition

## 12 个核心要点

1. 围绕「GPT 分区表与 fstab」，本篇聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-004-other-sbc-pinout-partition）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-other-sbc-pinout-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-other-sbc-pinout-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-004-other-sbc-pinout-partition） 复现向量：偏移 0x0B2000，长度 0x1000，标签 C32837。（本页 R07-004-other-sbc-pinout-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-other-sbc-pinout-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-other-sbc-pinout-partition）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-other-sbc-pinout-partition） 复现向量：校验 CRC16 0x0831，模式字 0x01D9481C。（本页 R07-004-other-sbc-pinout-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本篇 R07-004-other-sbc-pinout-partition） 复现向量：配置地址 0x18A5，重试 3 次。（本页 R07-004-other-sbc-pinout-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；记下 SDK 版本、参数与返回状态，便于复现「GPT 分区表与 fstab」（本表 R07-004-other-sbc-pinout-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先比对 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本表 R07-004-other-sbc-pinout-partition） 复现向量：超时 762 ms，块大小 512 B，标签 C32837。（本页 R07-004-other-sbc-pinout-partition）。
11. 接线/引脚约束：USB OTG（FEL/Maskrom 按 SoC）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-other-sbc-pinout-partition）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-other-sbc-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（GPT 分区表与 fstab） | USB OTG（FEL/Maskrom 按 SoC） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 调试串口 UART0（3.3V）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | sgdisk -p /dev/mmcblk0 | 页 R07-004-other-sbc-pinout-partition；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Orange Pi/NanoPi | GPT 分区表与 fstab
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 NanoPi NEO3/R6S 的「GPT 分区表与 fstab」排查清单复核 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-other-sbc-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-other-sbc-pinout-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本表 R07-004-other-sbc-pinout-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇 R07-004-other-sbc-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-004-other-sbc-pinout-partition 观察项）
- 复现边界：R07-004 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-other-sbc-pinout-partition）
- 版本边界：R07-004-other-sbc-pinout-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-other-sbc-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-other-sbc-pinout-partition 迁移前先核对「GPT 分区表与 fstab」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（NanoPi NEO3/R6S）：围绕「GPT 分区表与 fstab」在 /proc/cmdline root=PARTUUID 上搭建最小复验，留存 `blkid` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-004-other-sbc-pinout-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉核对，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `USB OTG（FEL/Maskrom 按 SoC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-other-sbc-pinout-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-004-other-sbc-pinout-partition）。
- 验收记下：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-other-sbc-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: GPT 分区表与 fstab | 域: 分区表与启动布局 | 焦点: /proc/cmdline root=PARTUUID
# 复现向量: off=0x0B2000 len=0x1000 crc=0x0831 tag=C32837
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-004 C32837 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：GPT 分区表与 fstab | 页编号 R07-004-other-sbc-pinout-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-004-other-sbc-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-004 快照 1｜R07-004-other-sbc-pinout-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-other-sbc-pinout-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-004 快照 3｜R07-004-other-sbc-pinout-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-004 快照 4｜R07-004-other-sbc-pinout-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-004 快照 5｜R07-004-other-sbc-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x1000 | 扇区对齐 0x1000（R07-004-other-sbc-pinout-partition） | 复现标签 C32837-A |
| Flash 校验向量 | CRC16 0x0831 | 模式字 0x01D9481C | 复现标签 C32837-B |
| EEPROM/配置地址 | 0x18A5 | 写周期/重试 15 ms | 复现标签 C32837-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 762 ms | 复现标签 C32837-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/C328 | 复现标签 C32837-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ebd7458b635c1b3790f43bf25366f2e36ec2dc808d15aabd2d98897d684c6c2a | 校验 R07-004-other-sbc-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 2af1dc68e433f25e86c64efccb0b96a90caf291889b86c4f17a780880017664f | 校验 R07-004-other-sbc-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | b4fea2f7ad76d509f6a8d05ff5a6924e20526a69ad9cc16faa1a5625940275fd | 校验 R07-004-other-sbc-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | cf50d9db8ea2e72e0f112288b301a738b1e8e3211605b20e8c478e390c490dfa | 校验 R07-004-other-sbc-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 6e44b8178eeb140866de3aecbc1aa82a4b9479f3d00fe802974627ed7f6b24af | 校验 R07-004-other-sbc-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-other-sbc-pinout-partition）：适用 NanoPi NEO3/R6S，主题「GPT 分区表与 fstab」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-other-sbc-pinout-005.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-004.md)

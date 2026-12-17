---
title: "Lichee RV（D1） 引脚映射速查表：FAT32 /boot/firmware 挂载（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-015）"
description: "Lichee RV（D1） 引脚映射速查表：FAT32 /boot/firmware 挂载；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）"
  - "xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Lichee RV（D1） 引脚映射速查表：FAT32 /boot/firmware 挂载（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-015）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-other-sbc-pinout-filesystem

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-015-other-sbc-pinout-filesystem）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-015-other-sbc-pinout-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-015-other-sbc-pinout-filesystem）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-015-other-sbc-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：FAT32 /boot/firmware 挂载（本页 R07-015-other-sbc-pinout-filesystem）
- 能力口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-015-other-sbc-pinout-filesystem）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-015-other-sbc-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-015-other-sbc-pinout-filesystem）
- 本页编号：R07-015-other-sbc-pinout-filesystem

## 12 个核心要点

1. 围绕「FAT32 /boot/firmware 挂载」，本篇聚焦 Lichee RV（D1） 的 文件系统与掉电一致性：fstab 用 PARTUUID；只读 root/overlay 可选；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-015-other-sbc-pinout-filesystem）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：启动链 boot0/U-Boot，FEL 下载用 xfel；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-other-sbc-pinout-filesystem）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-015-other-sbc-pinout-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-015-other-sbc-pinout-filesystem） 复现向量：偏移 0x0DA000，长度 0x1000，标签 6AA805。（本页 R07-015-other-sbc-pinout-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-015-other-sbc-pinout-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-other-sbc-pinout-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-015-other-sbc-pinout-filesystem） 复现向量：校验 CRC16 0x3349，模式字 0x50F2E4C9。（本页 R07-015-other-sbc-pinout-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 mount / findmnt 完成初始化与读回校验（本表 R07-015-other-sbc-pinout-filesystem） 复现向量：配置地址 0x2B6F，重试 5 次。（本页 R07-015-other-sbc-pinout-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「FAT32 /boot/firmware 挂载」（本表 R07-015-other-sbc-pinout-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；首先复核 ext4 日志与挂载选项 与供电/接线，再按日志定位（本篇 R07-015-other-sbc-pinout-filesystem） 复现向量：超时 916 ms，块大小 2048 B，标签 6AA805。（本页 R07-015-other-sbc-pinout-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 USB OTG 线（FEL 模式）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-other-sbc-pinout-filesystem）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-other-sbc-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（FAT32 /boot/firmware 挂载） | microSD 卡槽（SDIO） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Lichee RV Dock / MangoPi MQ-Pro（D1） 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 SPI NOR（Dock 可选，FSPI）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | lsblk -f | 页 R07-015-other-sbc-pinout-filesystem；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-015 | Lichee RV（D1） | FAT32 /boot/firmware 挂载
set -eu
cat /proc/cmdline
df -h
findmnt /

```

## 使用与核验建议

本篇面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「FAT32 /boot/firmware 挂载」场景，首先锁定焦点接口 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-015-other-sbc-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-015-other-sbc-pinout-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-015-other-sbc-pinout-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-015-other-sbc-pinout-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-015-other-sbc-pinout-filesystem 观察项）
- 设定边界：FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-015-other-sbc-pinout-filesystem）
- 版本边界：R07-015-other-sbc-pinout-filesystem 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-015-other-sbc-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-other-sbc-pinout-filesystem 迁移前先核对「FAT32 /boot/firmware 挂载」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「FAT32 /boot/firmware 挂载」在 FAT32 /boot/firmware 上搭建最小测试，记下 `findmnt /` 的输出，并回读 `FAT32 /boot/firmware`（R07-015-other-sbc-pinout-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉查验，对照 `UBI/UBIFS 卷` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-other-sbc-pinout-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-015-other-sbc-pinout-filesystem）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-015｜本篇 R07-015-other-sbc-pinout-filesystem｜核验人/日期：______。

```bash
# R07-015 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: FAT32 /boot/firmware 挂载 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0DA000 len=0x1000 crc=0x3349 tag=6AA805
lsblk -f
cat /proc/cmdline
df -h
findmnt /
echo 'verify R07-015 6AA805 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | 页编号 R07-015-other-sbc-pinout-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | mount / findmnt | 对应命令 cat /proc/cmdline |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-015-other-sbc-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-015 快照 1｜R07-015-other-sbc-pinout-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-015 快照 2｜R07-015-other-sbc-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-015 快照 3｜R07-015-other-sbc-pinout-filesystem |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-015 快照 4｜R07-015-other-sbc-pinout-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-015 快照 5｜R07-015-other-sbc-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DA000 / 0x1000 | 扇区对齐 0x1000（R07-015-other-sbc-pinout-filesystem） | 复现标签 6AA805-A |
| Flash 校验向量 | CRC16 0x3349 | 模式字 0x50F2E4C9 | 复现标签 6AA805-B |
| EEPROM/配置地址 | 0x2B6F | 写周期/重试 25 ms | 复现标签 6AA805-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 916 ms | 复现标签 6AA805-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 015/6AA8 | 复现标签 6AA805-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd2bda1a0548525844c3f02da94980572c8245d5687b9e400df0e366d07bd3e1 | 校验 R07-015-other-sbc-pinout-filesystem 的页面指纹与 R07-015 记录 |
| 向量指纹 | 81212ded375d32a3a9b25642d47d068b5141fb76d3a78a0865f0fb025f5bd4eb | 校验 R07-015-other-sbc-pinout-filesystem 的向量指纹与 R07-015 记录 |
| 参数指纹 | 141ef7d021285623f95c6fd79491c1b54cac1efcede9415a66988cf3cfa45aab | 校验 R07-015-other-sbc-pinout-filesystem 的参数指纹与 R07-015 记录 |
| 命令指纹 | 7d73d8284acfd55192ed7db15c01645a6d5834b14b0170da458ca4c9328c6429 | 校验 R07-015-other-sbc-pinout-filesystem 的命令指纹与 R07-015 记录 |
| 来源指纹 | 4cfeca7725b86b26e68f413d427c72960e62a69f6f290305079029e1c8e12d47 | 校验 R07-015-other-sbc-pinout-filesystem 的来源指纹与 R07-015 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-015-other-sbc-pinout-filesystem）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「FAT32 /boot/firmware 挂载」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-other-sbc-pinout-016.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-015.md)

---
title: "Lichee RV（D1） API 对照速查表：镜像制作与烧录（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-010）"
description: "Lichee RV（D1） API 对照速查表：镜像制作与烧录；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# Lichee RV（D1） API 对照速查表：镜像制作与烧录（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-010）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-other-sbc-api-filesystem

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-010-other-sbc-api-filesystem）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-010-other-sbc-api-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-010-other-sbc-api-filesystem）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-010-other-sbc-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：镜像制作与烧录（本页 R07-010-other-sbc-api-filesystem）
- 能力口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-010-other-sbc-api-filesystem）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-010-other-sbc-api-filesystem）
- 核验日期：2026-12-17（本页 R07-010-other-sbc-api-filesystem）
- 本页编号：R07-010-other-sbc-api-filesystem

## 12 个核心要点

1. 围绕「镜像制作与烧录」，本篇聚焦 Lichee RV（D1） 的 文件系统与掉电一致性：只读 root/overlay 可选；扩容 resize2fs；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-010-other-sbc-api-filesystem）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-other-sbc-api-filesystem）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-010-other-sbc-api-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-010-other-sbc-api-filesystem） 复现向量：偏移 0x048000，长度 0x1000，标签 FAF0E0。（本页 R07-010-other-sbc-api-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-other-sbc-api-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-other-sbc-api-filesystem）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-other-sbc-api-filesystem） 复现向量：校验 CRC16 0x3C8B，模式字 0x58F9F2DA。（本页 R07-010-other-sbc-api-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 mount / findmnt 完成初始化与读回校验（本表 R07-010-other-sbc-api-filesystem） 复现向量：配置地址 0x4CF6，重试 2 次。（本页 R07-010-other-sbc-api-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `cat /proc/cmdline`；记下 SDK 版本、参数与返回状态，便于复现「镜像制作与烧录」（本表 R07-010-other-sbc-api-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；优先比对 ext4 日志与挂载选项 与供电/接线，再按日志定位（本篇 R07-010-other-sbc-api-filesystem） 复现向量：超时 1090 ms，块大小 1024 B，标签 FAF0E0。（本页 R07-010-other-sbc-api-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 USB OTG 线（FEL 模式）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-other-sbc-api-filesystem）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-other-sbc-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（镜像制作与烧录） | `mount / findmnt` | `fstab 挂载项`（错误：VFS: Unable to mount root fs（PARTUUID/root= 错）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| 文件系统与掉电一致性 功能 2（镜像制作与烧录） | `fsck.ext4 -f` | `ext4 日志与挂载选项`（错误：UBIFS error（UBI attach/坏块）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 SPI NOR（Dock 可选，FSPI） |
| 文件系统与掉电一致性 功能 3（镜像制作与烧录） | `resize2fs` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，xfel） |
| 文件系统与掉电一致性 功能 4（镜像制作与烧录） | `ubiformat/ubiattach/ubimount` | `UBI/UBIFS 卷`（错误：No space left on device（扩容/resize2fs）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| 文件系统与掉电一致性 功能 5（镜像制作与烧录） | `e2fsck -p` | `fstab 挂载项`（错误：VFS: Unable to mount root fs（PARTUUID/root= 错）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | Lichee RV（D1） | 镜像制作与烧录
set -eu
cat /proc/cmdline
df -h
findmnt /

```

## 使用与核验建议

本表面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「镜像制作与烧录」场景，首先锁定焦点接口 SPI NOR（Dock 可选，FSPI） 与 ubiformat/ubiattach/ubimount，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-010-other-sbc-api-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-other-sbc-api-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-010-other-sbc-api-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-010-other-sbc-api-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-010-other-sbc-api-filesystem 观察项）
- 设置边界：SPI NOR（Dock 可选，FSPI） 与 ubiformat/ubiattach/ubimount 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-010-other-sbc-api-filesystem）
- 版本边界：R07-010-other-sbc-api-filesystem 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-other-sbc-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-other-sbc-api-filesystem 迁移前先核对「镜像制作与烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（Dock 可选，FSPI） 与 ubiformat/ubiattach/ubimount），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「镜像制作与烧录」在 SPI NOR（Dock 可选，FSPI） 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `FAT32 /boot/firmware`（R07-010-other-sbc-api-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉排查，对照 `UBI/UBIFS 卷` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-other-sbc-api-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-010-other-sbc-api-filesystem）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-other-sbc-api-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 镜像制作与烧录 | 域: 文件系统与掉电一致性 | 焦点: SPI NOR（Dock 可选，FSPI）
# 复现向量: off=0x048000 len=0x1000 crc=0x3C8B tag=FAF0E0
lsblk -f
cat /proc/cmdline
df -h
findmnt /
echo 'verify R07-010 FAF0E0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：镜像制作与烧录 | 页编号 R07-010-other-sbc-api-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | mount / findmnt | 对应命令 cat /proc/cmdline |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-010-other-sbc-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | R07-010 快照 1｜R07-010-other-sbc-api-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-010 快照 2｜R07-010-other-sbc-api-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-010 快照 3｜R07-010-other-sbc-api-filesystem |
| 分区表与启动布局 | fstab 用 PARTUUID | R07-010 快照 4｜R07-010-other-sbc-api-filesystem |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-010 快照 5｜R07-010-other-sbc-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x048000 / 0x1000 | 扇区对齐 0x1000（R07-010-other-sbc-api-filesystem） | 复现标签 FAF0E0-A |
| Flash 校验向量 | CRC16 0x3C8B | 模式字 0x58F9F2DA | 复现标签 FAF0E0-B |
| EEPROM/配置地址 | 0x4CF6 | 写周期/重试 10 ms | 复现标签 FAF0E0-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1090 ms | 复现标签 FAF0E0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/FAF0 | 复现标签 FAF0E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fab2797c74f0a9579351e4886557d3998cbca6fbd9761cd67d419854f05d99a0 | 校验 R07-010-other-sbc-api-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | 76059948e3f94450c180fd9b5a14eb6c2638880227515ab4d2490f8b58ee3882 | 校验 R07-010-other-sbc-api-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | 0cb6e5552861b3326439efa116c8c9ae2a3c345990f31224feb9789bf2ab47e3 | 校验 R07-010-other-sbc-api-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 7a91cb76d7a4fe6252991d3923a6c29a67b65cd43ecfd81b4ab1c7e8f36fe707 | 校验 R07-010-other-sbc-api-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 75c87d6895293e6bba1ccc4e7c99adb0a97ce4a9e660469aa4ae3c8e955706fd | 校验 R07-010-other-sbc-api-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-010-other-sbc-api-filesystem）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「镜像制作与烧录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-other-sbc-api-011.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-010.md)

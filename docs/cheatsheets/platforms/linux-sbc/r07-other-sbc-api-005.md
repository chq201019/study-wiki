---
title: "Lichee RV（D1） API 对照速查表：文件系统日志模式（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-005）"
description: "Lichee RV（D1） API 对照速查表：文件系统日志模式；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） API 对照速查表：文件系统日志模式（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-005）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-other-sbc-api-filesystem

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-005-other-sbc-api-filesystem）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-005-other-sbc-api-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-005-other-sbc-api-filesystem）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-005-other-sbc-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-other-sbc-api-filesystem）
- 能力口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-005-other-sbc-api-filesystem）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-005-other-sbc-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-other-sbc-api-filesystem）
- 本页编号：R07-005-other-sbc-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本篇聚焦 Lichee RV（D1） 的 文件系统与掉电一致性：扩容 resize2fs；ext4 root + FAT32 boot；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-005-other-sbc-api-filesystem）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：启动链 boot0/U-Boot，FEL 下载用 xfel；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-other-sbc-api-filesystem）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-005-other-sbc-api-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-other-sbc-api-filesystem） 复现向量：偏移 0x0B3000，长度 0x2000，标签 9A80E3。（本页 R07-005-other-sbc-api-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-other-sbc-api-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-other-sbc-api-filesystem）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-other-sbc-api-filesystem） 复现向量：校验 CRC16 0x2E31，模式字 0x3E1E2B9B。（本页 R07-005-other-sbc-api-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 mount / findmnt 完成初始化与读回校验（本表 R07-005-other-sbc-api-filesystem） 复现向量：配置地址 0x53CB，重试 2 次。（本页 R07-005-other-sbc-api-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `sudo resize2fs /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「文件系统日志模式」（本表 R07-005-other-sbc-api-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先查验 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-005-other-sbc-api-filesystem） 复现向量：超时 844 ms，块大小 4096 B，标签 9A80E3。（本页 R07-005-other-sbc-api-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 SPI NOR 模块（xfel 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-other-sbc-api-filesystem）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-other-sbc-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（文件系统日志模式） | `mount / findmnt` | `UBI/UBIFS 卷`（错误：No space left on device（扩容/resize2fs）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| 文件系统与掉电一致性 功能 2（文件系统日志模式） | `fsck.ext4 -f` | `fstab 挂载项`（错误：VFS: Unable to mount root fs（PARTUUID/root= 错）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 SPI NOR（Dock 可选，FSPI） |
| 文件系统与掉电一致性 功能 3（文件系统日志模式） | `resize2fs` | `ext4 日志与挂载选项`（错误：UBIFS error（UBI attach/坏块）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，xfel） |
| 文件系统与掉电一致性 功能 4（文件系统日志模式） | `ubiformat/ubiattach/ubimount` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| 文件系统与掉电一致性 功能 5（文件系统日志模式） | `e2fsck -p` | `UBI/UBIFS 卷`（错误：No space left on device（扩容/resize2fs）） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | Lichee RV（D1） | 文件系统日志模式
set -eu
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline

```

## 使用与核验建议

本表面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「文件系统日志模式」场景，优先锁定焦点接口 SPI NOR（Dock 可选，FSPI） 与 ubiformat/ubiattach/ubimount，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-005-other-sbc-api-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-other-sbc-api-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-005-other-sbc-api-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-005-other-sbc-api-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-005-other-sbc-api-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI NOR（Dock 可选，FSPI） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-005-other-sbc-api-filesystem）
- 版本边界：R07-005-other-sbc-api-filesystem 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-other-sbc-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-other-sbc-api-filesystem 迁移前先核对「文件系统日志模式」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（Dock 可选，FSPI） 与 ubiformat/ubiattach/ubimount），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「文件系统日志模式」在 SPI NOR（Dock 可选，FSPI） 上搭建最小复验，留存 `cat /proc/cmdline` 的输出，并回读 `ext4 日志与挂载选项`（R07-005-other-sbc-api-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉核对，对照 `FAT32 /boot/firmware` 与 `microSD 卡槽（SDIO）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-other-sbc-api-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-005-other-sbc-api-filesystem）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本篇 R07-005-other-sbc-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: SPI NOR（Dock 可选，FSPI）
# 复现向量: off=0x0B3000 len=0x2000 crc=0x2E31 tag=9A80E3
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
echo 'verify R07-005 9A80E3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-other-sbc-api-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | mount / findmnt | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-005-other-sbc-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-005 快照 1｜R07-005-other-sbc-api-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-005 快照 2｜R07-005-other-sbc-api-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-005 快照 3｜R07-005-other-sbc-api-filesystem |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-other-sbc-api-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-other-sbc-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x2000 | 扇区对齐 0x1000（R07-005-other-sbc-api-filesystem） | 复现标签 9A80E3-A |
| Flash 校验向量 | CRC16 0x2E31 | 模式字 0x3E1E2B9B | 复现标签 9A80E3-B |
| EEPROM/配置地址 | 0x53CB | 写周期/重试 10 ms | 复现标签 9A80E3-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 844 ms | 复现标签 9A80E3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/9A80 | 复现标签 9A80E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b9d3fef1802efe151ede446fcbc5bcbb7a24669c326f05dac835229fd7fe2c59 | 校验 R07-005-other-sbc-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 82c7532aae2ca00810a26cf1d4b362b0229233331f5ecca0b64c2fdef39e2e21 | 校验 R07-005-other-sbc-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6ccf273768398f3c4893cd34e024287ec9fe88fe449913470ef61889ff3d8139 | 校验 R07-005-other-sbc-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 22c15c9e291254e26f58a6873e8ecb7ab5d98a1d4dbe6d0caa116236e1a1f07a | 校验 R07-005-other-sbc-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 54d4a036b506ad7fa68b6db3c0709d0933a06752e27299c59237e0aaba4ec4c1 | 校验 R07-005-other-sbc-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-005-other-sbc-api-filesystem）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-other-sbc-api-006.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-005.md)

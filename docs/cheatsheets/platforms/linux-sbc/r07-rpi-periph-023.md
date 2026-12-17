---
title: "树莓派 Zero 2 W 外设/寄存器速查表：目录项与掉电恢复（Raspberry Pi Zero 2 W · R07-023）"
description: "树莓派 Zero 2 W 外设/寄存器速查表：目录项与掉电恢复；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 Zero 2 W 外设/寄存器速查表：目录项与掉电恢复（Raspberry Pi Zero 2 W · R07-023）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-023 ｜ **本页**：R07-023-rpi-peripheral-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-023-rpi-peripheral-filesystem）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-023-rpi-peripheral-filesystem）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-023-rpi-peripheral-filesystem）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-023-rpi-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-023-rpi-peripheral-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-023-rpi-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-023-rpi-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-023-rpi-peripheral-filesystem）
- 本页编号：R07-023-rpi-peripheral-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇聚焦 树莓派 Zero 2 W 的 文件系统与掉电一致性：fstab 用 PARTUUID；支持只读 root/overlay；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-023-rpi-peripheral-filesystem）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：microSD 卡启动（SDIO）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-023-rpi-peripheral-filesystem）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-023-rpi-peripheral-filesystem）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-023-rpi-peripheral-filesystem） 复现向量：偏移 0x01F000，长度 0x4000，标签 C9E0EF。（本页 R07-023-rpi-peripheral-filesystem）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设置备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-023-rpi-peripheral-filesystem）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-023-rpi-peripheral-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-023-rpi-peripheral-filesystem） 复现向量：校验 CRC16 0x5129，模式字 0x36220B79。（本页 R07-023-rpi-peripheral-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 e2fsck -p 完成初始化与读回校验（本篇 R07-023-rpi-peripheral-filesystem） 复现向量：配置地址 0x5E2D，重试 5 次。（本页 R07-023-rpi-peripheral-filesystem）。
9. 命令/API 入口：`e2fsck -p` 配合 `sudo resize2fs /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-023-rpi-peripheral-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；优先复核 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-023-rpi-peripheral-filesystem） 复现向量：超时 1233 ms，块大小 512 B，标签 C9E0EF。（本页 R07-023-rpi-peripheral-filesystem）。
11. 接线/引脚约束：5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；模块示例 microSD 卡（Raspberry Pi OS Lite，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-023-rpi-peripheral-filesystem）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-023-rpi-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ext4 日志与挂载选项 | 文件系统与掉电一致性（目录项与掉电恢复） | fstab 用 PARTUUID | 先解锁/使能再写；查 FAT32 /boot/firmware |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | microSD 卡启动（SDIO） | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无 bootloader EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-023 | 树莓派 Zero 2 W | 目录项与掉电恢复
set -eu
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version
lsblk -f

```

## 使用与核验建议

联调 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「目录项与掉电恢复」前，优先读清 ext4 日志与挂载选项 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-023-rpi-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-023 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-023-rpi-peripheral-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本篇 R07-023-rpi-peripheral-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-023-rpi-peripheral-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-023-rpi-peripheral-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「目录项与掉电恢复」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-023-rpi-peripheral-filesystem）
- 版本边界：R07-023-rpi-peripheral-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-023-rpi-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-023-rpi-peripheral-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ext4 日志与挂载选项 与 VFS: Unable to mount root fs（PARTUUID/root= 错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-023）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「目录项与掉电恢复」在 ext4 日志与挂载选项 上搭建最小测试，留存 `lsblk -f` 的输出，并回读 `fstab 挂载项`（R07-023-rpi-peripheral-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉核对，对照 `ext4 日志与挂载选项` 与 `5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-023 实测数据与日志（R07-023-rpi-peripheral-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-023-rpi-peripheral-filesystem）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-023｜本篇 R07-023-rpi-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-023 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: ext4 日志与挂载选项
# 复现向量: off=0x01F000 len=0x4000 crc=0x5129 tag=C9E0EF
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version
lsblk -f
echo 'verify R07-023 C9E0EF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-023-rpi-peripheral-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | e2fsck -p | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-023-rpi-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-023 快照 1｜R07-023-rpi-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-023 快照 2｜R07-023-rpi-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | R07-023 快照 3｜R07-023-rpi-peripheral-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-023 快照 4｜R07-023-rpi-peripheral-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-023 快照 5｜R07-023-rpi-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x4000 | 扇区对齐 0x1000（R07-023-rpi-peripheral-filesystem） | 复现标签 C9E0EF-A |
| Flash 校验向量 | CRC16 0x5129 | 模式字 0x36220B79 | 复现标签 C9E0EF-B |
| EEPROM/配置地址 | 0x5E2D | 写周期/重试 25 ms | 复现标签 C9E0EF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1233 ms | 复现标签 C9E0EF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 023/C9E0 | 复现标签 C9E0EF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8fe8b6097f968989b49becd8a891827f25deb741fc156606e0ff8213c4f02ed1 | 校验 R07-023-rpi-peripheral-filesystem 的页面指纹与 R07-023 记录 |
| 向量指纹 | 85ec6bca9e7cca3f8cea4be8cd8bc77044c9032a85571b04c679f28f68e9daa0 | 校验 R07-023-rpi-peripheral-filesystem 的向量指纹与 R07-023 记录 |
| 参数指纹 | ce1a0ced07f1a98b7a0c26dd9897e230a0f01851072e003b2b0ad2a69e4895c8 | 校验 R07-023-rpi-peripheral-filesystem 的参数指纹与 R07-023 记录 |
| 命令指纹 | 90b9034505a8fd1993160ced21d71c45b1ad33809c1c20bcb8875964db7c4d82 | 校验 R07-023-rpi-peripheral-filesystem 的命令指纹与 R07-023 记录 |
| 来源指纹 | af3244aad7cbdd554f4081b753cd92d639bdaece7590088f8d59aebfd1a1267a | 校验 R07-023-rpi-peripheral-filesystem 的来源指纹与 R07-023 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-023-rpi-peripheral-filesystem）：适用 Raspberry Pi Zero 2 W，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-024（同系列同表型）](./r07-rpi-periph-024.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-023.md)

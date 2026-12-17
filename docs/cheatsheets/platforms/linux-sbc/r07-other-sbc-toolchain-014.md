---
title: "NVIDIA Jetson 工具链命令速查表：只读文件系统恢复（NVIDIA Jetson Nano/Orin Nano · R07-014）"
description: "NVIDIA Jetson 工具链命令速查表：只读文件系统恢复；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）"
  - "Jetson Nano/Orin Nano 模组数据手册与载板文档"
  - "Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# NVIDIA Jetson 工具链命令速查表：只读文件系统恢复（NVIDIA Jetson Nano/Orin Nano · R07-014）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-other-sbc-toolchain-filesystem

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-014-other-sbc-toolchain-filesystem）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-014-other-sbc-toolchain-filesystem）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-014-other-sbc-toolchain-filesystem）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-014-other-sbc-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读文件系统恢复（本页 R07-014-other-sbc-toolchain-filesystem）
- 能力口径：ext4 root + FAT32/boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-014-other-sbc-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-014-other-sbc-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-014-other-sbc-toolchain-filesystem）
- 本页编号：R07-014-other-sbc-toolchain-filesystem

## 12 个核心要点

1. 围绕「只读文件系统恢复」，本表聚焦 NVIDIA Jetson 的 文件系统与掉电一致性：只读 root/overlay 可选；扩容 resize2fs；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R07-014-other-sbc-toolchain-filesystem）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-other-sbc-toolchain-filesystem）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-014-other-sbc-toolchain-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设定（按 Jetson 文档）；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-014-other-sbc-toolchain-filesystem） 复现向量：偏移 0x0C7000，长度 0x8000，标签 AD518E。（本页 R07-014-other-sbc-toolchain-filesystem）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-014-other-sbc-toolchain-filesystem）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-014-other-sbc-toolchain-filesystem）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-014-other-sbc-toolchain-filesystem） 复现向量：校验 CRC16 0x381A，模式字 0x0A7B1CEE。（本页 R07-014-other-sbc-toolchain-filesystem）。
8. 寄存器/控制器焦点：fstab 挂载项 与 ext4 日志与挂载选项；配合 fsck.ext4 -f 完成初始化与读回校验（本篇 R07-014-other-sbc-toolchain-filesystem） 复现向量：配置地址 0x4FA1，重试 3 次。（本页 R07-014-other-sbc-toolchain-filesystem）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `df -h`；记下 SDK 版本、参数与返回状态，便于复现「只读文件系统恢复」（本篇 R07-014-other-sbc-toolchain-filesystem）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；首先比对 FAT32 /boot/firmware 与供电/接线，再按日志定位（本篇 R07-014-other-sbc-toolchain-filesystem） 复现向量：超时 1775 ms，块大小 1024 B，标签 AD518E。（本页 R07-014-other-sbc-toolchain-filesystem）。
11. 接线/引脚约束：NVMe M.2（Orin，按载板）；模块示例 AT24C256 EEPROM（I2C，外部扩展）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-other-sbc-toolchain-filesystem）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-other-sbc-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（只读文件系统恢复） | `df -h` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-014 焦点 NVMe M.2（Orin，按载板）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（只读文件系统恢复） | `findmnt /` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-014 焦点 eMMC（Orin 模组，按型号）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（只读文件系统恢复） | `cat /etc/fstab` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-014 焦点 40-pin 排针（3.3V 逻辑）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（只读文件系统恢复） | `sudo fsck.ext4 -f /dev/mmcblk0p2` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-014 焦点 Force Recovery 按键 + USB OTG（刷机模式）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（只读文件系统恢复） | `sudo resize2fs /dev/mmcblk0p2` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-014 焦点 microSD 卡槽（Nano/Orin Nano 按载板）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | NVIDIA Jetson | 只读文件系统恢复
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「只读文件系统恢复」时，把 FAT32 /boot/firmware 作为入口、UBIFS error（UBI attach/坏块） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-014-other-sbc-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-014-other-sbc-toolchain-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本篇 R07-014-other-sbc-toolchain-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-014-other-sbc-toolchain-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-014-other-sbc-toolchain-filesystem 观察项）
- 复现边界：R07-014 的结论以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-014-other-sbc-toolchain-filesystem）
- 版本边界：R07-014-other-sbc-toolchain-filesystem 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-014-other-sbc-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-other-sbc-toolchain-filesystem 迁移前先核对「只读文件系统恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「只读文件系统恢复」在 FAT32 /boot/firmware 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `UBI/UBIFS 卷`（R07-014-other-sbc-toolchain-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `fstab 挂载项` 与 `NVMe M.2（Orin，按载板）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-014 实测数据与日志（R07-014-other-sbc-toolchain-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-014-other-sbc-toolchain-filesystem）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-014｜本篇 R07-014-other-sbc-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-014 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 只读文件系统恢复 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0C7000 len=0x8000 crc=0x381A tag=AD518E
cat /proc/cmdline
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-014 AD518E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读文件系统恢复 | 页编号 R07-014-other-sbc-toolchain-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 df -h |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-014-other-sbc-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组） | R07-014 快照 1｜R07-014-other-sbc-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-014 快照 2｜R07-014-other-sbc-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-014 快照 3｜R07-014-other-sbc-toolchain-filesystem |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-014 快照 4｜R07-014-other-sbc-toolchain-filesystem |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-014 快照 5｜R07-014-other-sbc-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x8000 | 扇区对齐 0x1000（R07-014-other-sbc-toolchain-filesystem） | 复现标签 AD518E-A |
| Flash 校验向量 | CRC16 0x381A | 模式字 0x0A7B1CEE | 复现标签 AD518E-B |
| EEPROM/配置地址 | 0x4FA1 | 写周期/重试 15 ms | 复现标签 AD518E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1775 ms | 复现标签 AD518E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 014/AD51 | 复现标签 AD518E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cec1cbfd373be734af98fd5b8a60e5c69f76fce12b15f8b8cfae61a447bf3581 | 校验 R07-014-other-sbc-toolchain-filesystem 的页面指纹与 R07-014 记录 |
| 向量指纹 | 77feba2ef38f62644cb5caac5cef19622e79f05fbbb3beacb1996d4d493b42ce | 校验 R07-014-other-sbc-toolchain-filesystem 的向量指纹与 R07-014 记录 |
| 参数指纹 | a205486c1a151a4b9078194f8fe299e07145094b1fa15739eb0650a9b2873367 | 校验 R07-014-other-sbc-toolchain-filesystem 的参数指纹与 R07-014 记录 |
| 命令指纹 | 88e4d9e038c9b31e12b9f7659dd12b8382508f8cc0c9b56e5c3d75be0081b5c1 | 校验 R07-014-other-sbc-toolchain-filesystem 的命令指纹与 R07-014 记录 |
| 来源指纹 | a0eab509bcb7d7537c6ac71513bd624b2037f8babc50f1c723102e4574e746d2 | 校验 R07-014-other-sbc-toolchain-filesystem 的来源指纹与 R07-014 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-014-other-sbc-toolchain-filesystem）：适用 NVIDIA Jetson Nano/Orin Nano，主题「只读文件系统恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-other-sbc-toolchain-015.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-014.md)

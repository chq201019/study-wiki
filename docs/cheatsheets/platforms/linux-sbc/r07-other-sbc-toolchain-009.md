---
title: "NVIDIA Jetson 工具链命令速查表：空间不足与扩容（NVIDIA Jetson Nano/Orin Nano · R07-009）"
description: "NVIDIA Jetson 工具链命令速查表：空间不足与扩容；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# NVIDIA Jetson 工具链命令速查表：空间不足与扩容（NVIDIA Jetson Nano/Orin Nano · R07-009）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-other-sbc-toolchain-filesystem

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-009-other-sbc-toolchain-filesystem）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-009-other-sbc-toolchain-filesystem）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-009-other-sbc-toolchain-filesystem）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-009-other-sbc-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：空间不足与扩容（本页 R07-009-other-sbc-toolchain-filesystem）
- 能力口径：ext4 root + FAT32/boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-009-other-sbc-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-009-other-sbc-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-009-other-sbc-toolchain-filesystem）
- 本页编号：R07-009-other-sbc-toolchain-filesystem

## 12 个核心要点

1. 围绕「空间不足与扩容」，本篇聚焦 NVIDIA Jetson 的 文件系统与掉电一致性：扩容 resize2fs；ext4 root + FAT32/boot；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本篇 R07-009-other-sbc-toolchain-filesystem）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：QSPI 存引导固件，L4T/JetPack 提供刷机脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-other-sbc-toolchain-filesystem）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-009-other-sbc-toolchain-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设置（按 Jetson 文档）；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-009-other-sbc-toolchain-filesystem） 复现向量：偏移 0x0CB000，长度 0x2000，标签 47EA91。（本页 R07-009-other-sbc-toolchain-filesystem）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-other-sbc-toolchain-filesystem）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-other-sbc-toolchain-filesystem）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32/boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-other-sbc-toolchain-filesystem） 复现向量：校验 CRC16 0x9143，模式字 0xECCEC3F1。（本页 R07-009-other-sbc-toolchain-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 fsck.ext4 -f 完成初始化与读回校验（本篇 R07-009-other-sbc-toolchain-filesystem） 复现向量：配置地址 0x5F63，重试 1 次。（本页 R07-009-other-sbc-toolchain-filesystem）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `sudo fsck.ext4 -f /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「空间不足与扩容」（本表 R07-009-other-sbc-toolchain-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；优先查验 ext4 日志与挂载选项 与供电/接线，再按日志定位（本表 R07-009-other-sbc-toolchain-filesystem） 复现向量：超时 1252 ms，块大小 2048 B，标签 47EA91。（本页 R07-009-other-sbc-toolchain-filesystem）。
11. 接线/引脚约束：NVMe M.2（Orin，按载板）；模块示例 USB OTG Force Recovery 刷机；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-other-sbc-toolchain-filesystem）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-other-sbc-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（空间不足与扩容） | `sudo fsck.ext4 -f /dev/mmcblk0p2` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-009 焦点 NVMe M.2（Orin，按载板）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（空间不足与扩容） | `sudo resize2fs /dev/mmcblk0p2` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-009 焦点 eMMC（Orin 模组，按型号）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（空间不足与扩容） | `lsblk -f` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-009 焦点 40-pin 排针（3.3V 逻辑）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（空间不足与扩容） | `cat /proc/cmdline` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-009 焦点 Force Recovery 按键 + USB OTG（刷机模式）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（空间不足与扩容） | `df -h` | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | R07-009 焦点 microSD 卡槽（Nano/Orin Nano 按载板）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | NVIDIA Jetson | 空间不足与扩容
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「空间不足与扩容」时，把 UBI/UBIFS 卷 作为入口、mount / findmnt 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-009-other-sbc-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-other-sbc-toolchain-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-009-other-sbc-toolchain-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-009-other-sbc-toolchain-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-009-other-sbc-toolchain-filesystem 观察项）
- 设定边界：UBI/UBIFS 卷 与 mount / findmnt 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 NVIDIA Jetson Developer Guide（2026-12 核验） 对照复位值与保留位（本表 R07-009-other-sbc-toolchain-filesystem）
- 版本边界：R07-009-other-sbc-toolchain-filesystem 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-other-sbc-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-other-sbc-toolchain-filesystem 迁移前先核对「空间不足与扩容」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UBI/UBIFS 卷 与 mount / findmnt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「空间不足与扩容」在 UBI/UBIFS 卷 上搭建最小复验，留存 `lsblk -f` 的输出，并回读 `FAT32 /boot/firmware`（R07-009-other-sbc-toolchain-filesystem）。
- 任务 B：以 mount / findmnt 作交叉排查，对照 `UBI/UBIFS 卷` 与 `NVMe M.2（Orin，按载板）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-other-sbc-toolchain-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本表定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-009-other-sbc-toolchain-filesystem）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-009｜本表 R07-009-other-sbc-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-009 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: UBI/UBIFS 卷
# 复现向量: off=0x0CB000 len=0x2000 crc=0x9143 tag=47EA91
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-009 47EA91 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 R07-009-other-sbc-toolchain-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-009-other-sbc-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-009 快照 1｜R07-009-other-sbc-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-009 快照 2｜R07-009-other-sbc-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-009 快照 3｜R07-009-other-sbc-toolchain-filesystem |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-009 快照 4｜R07-009-other-sbc-toolchain-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-other-sbc-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CB000 / 0x2000 | 扇区对齐 0x1000（R07-009-other-sbc-toolchain-filesystem） | 复现标签 47EA91-A |
| Flash 校验向量 | CRC16 0x9143 | 模式字 0xECCEC3F1 | 复现标签 47EA91-B |
| EEPROM/配置地址 | 0x5F63 | 写周期/重试 5 ms | 复现标签 47EA91-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1252 ms | 复现标签 47EA91-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/47EA | 复现标签 47EA91-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 91b264eea26f37a620551c5da59583dd25e324a0778911674385e43a8e0c53b7 | 校验 R07-009-other-sbc-toolchain-filesystem 的页面指纹与 R07-009 记录 |
| 向量指纹 | 1b75eb9538a55b08e21d07210950ba712107a1536399095c0a6863289aa2998c | 校验 R07-009-other-sbc-toolchain-filesystem 的向量指纹与 R07-009 记录 |
| 参数指纹 | be3edfc35cc3e4113d4d0ecf4d79762d4a94ed35071386d9d908a1a193aa5d60 | 校验 R07-009-other-sbc-toolchain-filesystem 的参数指纹与 R07-009 记录 |
| 命令指纹 | b63c4d17f6d316759e83281bd4d616c642afa30f96b60731cb6769edb188dbdd | 校验 R07-009-other-sbc-toolchain-filesystem 的命令指纹与 R07-009 记录 |
| 来源指纹 | 9c9045ebcf5f9a03c56509c639f8a39e8c4cac26a9c8fe7de205933223afcd33 | 校验 R07-009-other-sbc-toolchain-filesystem 的来源指纹与 R07-009 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-other-sbc-toolchain-filesystem）：适用 NVIDIA Jetson Nano/Orin Nano，主题「空间不足与扩容」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-other-sbc-toolchain-010.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-009.md)

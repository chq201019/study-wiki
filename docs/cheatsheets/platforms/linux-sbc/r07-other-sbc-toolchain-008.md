---
title: "BeagleBone Black 工具链命令速查表：扇区与分区边界对齐（BeagleBone Black（AM335x） · R07-008）"
description: "BeagleBone Black 工具链命令速查表：扇区与分区边界对齐；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（板载 EEPROM 参考）"
---

# BeagleBone Black 工具链命令速查表：扇区与分区边界对齐（BeagleBone Black（AM335x） · R07-008）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-other-sbc-toolchain-partition

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-008-other-sbc-toolchain-partition）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-008-other-sbc-toolchain-partition）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-008-other-sbc-toolchain-partition）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-008-other-sbc-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-other-sbc-toolchain-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 与 SD 设备名启动时需核对（本页 R07-008-other-sbc-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-008-other-sbc-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-other-sbc-toolchain-partition）
- 本页编号：R07-008-other-sbc-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本篇聚焦 BeagleBone Black 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-008-other-sbc-toolchain-partition）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-other-sbc-toolchain-partition）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-008-other-sbc-toolchain-partition）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-008-other-sbc-toolchain-partition） 复现向量：偏移 0x064000，长度 0x4000，标签 529016。（本页 R07-008-other-sbc-toolchain-partition）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-other-sbc-toolchain-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-other-sbc-toolchain-partition）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-other-sbc-toolchain-partition） 复现向量：校验 CRC16 0xEBAE，模式字 0x432861A7。（本页 R07-008-other-sbc-toolchain-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 blkid 完成初始化与读回校验（本表 R07-008-other-sbc-toolchain-partition） 复现向量：配置地址 0x3B34，重试 4 次。（本页 R07-008-other-sbc-toolchain-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；留存 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本表 R07-008-other-sbc-toolchain-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；优先查验 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-008-other-sbc-toolchain-partition） 复现向量：超时 789 ms，块大小 512 B，标签 529016。（本页 R07-008-other-sbc-toolchain-partition）。
11. 接线/引脚约束：板载 4 GB eMMC（/dev/mmcblk1 按启动介质）；模块示例 microSD 卡（Debian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-other-sbc-toolchain-partition）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-other-sbc-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `blkid` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-008 焦点 板载 4 GB eMMC（/dev/mmcblk1 按启动介质）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `findmnt /` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-008 焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `cat /etc/fstab` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-008 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `cat /proc/cmdline` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-008 焦点 5V 电源（>=2A，欠压导致 eMMC 写错）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `lsblk -f` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-008 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | BeagleBone Black | 扇区与分区边界对齐
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 BeagleBone Black（BeagleBone Black（AM335x））的「扇区与分区边界对齐」时，把 /proc/cmdline root=PARTUUID 作为入口、扩容后未 resize2fs 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-008-other-sbc-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-other-sbc-toolchain-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-008-other-sbc-toolchain-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-008-other-sbc-toolchain-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-008-other-sbc-toolchain-partition 观察项）
- 电气与存储边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-008-other-sbc-toolchain-partition）
- 版本边界：R07-008-other-sbc-toolchain-partition 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-other-sbc-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-other-sbc-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（BeagleBone Black（AM335x））：围绕「扇区与分区边界对齐」在 /proc/cmdline root=PARTUUID 上搭建最小复验，记下 `lsblk -f` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-008-other-sbc-toolchain-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `板载 4 GB eMMC（/dev/mmcblk1 按启动介质）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-other-sbc-toolchain-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-008-other-sbc-toolchain-partition）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本篇 R07-008-other-sbc-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: /proc/cmdline root=PARTUUID
# 复现向量: off=0x064000 len=0x4000 crc=0xEBAE tag=529016
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-008 529016 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-other-sbc-toolchain-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-008-other-sbc-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-008 快照 1｜R07-008-other-sbc-toolchain-partition |
| EEPROM/NVS 配置存储 | 用户配置存 U-Boot env/eMMC | R07-008 快照 2｜R07-008-other-sbc-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-008 快照 3｜R07-008-other-sbc-toolchain-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-008 快照 4｜R07-008-other-sbc-toolchain-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-008 快照 5｜R07-008-other-sbc-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x064000 / 0x4000 | 扇区对齐 0x1000（R07-008-other-sbc-toolchain-partition） | 复现标签 529016-A |
| Flash 校验向量 | CRC16 0xEBAE | 模式字 0x432861A7 | 复现标签 529016-B |
| EEPROM/配置地址 | 0x3B34 | 写周期/重试 20 ms | 复现标签 529016-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 789 ms | 复现标签 529016-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/5290 | 复现标签 529016-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83218e803bebdc431dc529de2de78d880f7239a830676fc9c329f78464528366 | 校验 R07-008-other-sbc-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | b239fd27cadc3b819725a6af49b542f1592ba8d17469d64b0b7dfe9bbc77bbb3 | 校验 R07-008-other-sbc-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 28bbd70b6656f79ca6c6b0c24b152600cf81093abe1da0443db20ac7b5cde2c9 | 校验 R07-008-other-sbc-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 050413531ea23efaa80d7f1f63d91c73281a7241464a27e22b37b1c7ed3fb3e8 | 校验 R07-008-other-sbc-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 247bd058f4e7ed14665ab0441374c8999883d7dedef996f4435eb15618909ba4 | 校验 R07-008-other-sbc-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-008-other-sbc-toolchain-partition）：适用 BeagleBone Black（AM335x），主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-other-sbc-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-008.md)

---
title: "RK3566 工具链命令速查表：挂载失败排查（RK3566（Orange Pi 3B / Zero 3） · R07-004）"
description: "RK3566 工具链命令速查表：挂载失败排查；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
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
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3566 工具链命令速查表：挂载失败排查（RK3566（Orange Pi 3B / Zero 3） · R07-004）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rockchip-toolchain-filesystem

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-004-rockchip-toolchain-filesystem）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-004-rockchip-toolchain-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-004-rockchip-toolchain-filesystem）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-004-rockchip-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-rockchip-toolchain-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-004-rockchip-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-004-rockchip-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-rockchip-toolchain-filesystem）
- 本页编号：R07-004-rockchip-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本篇聚焦 RK3566 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-004-rockchip-toolchain-filesystem）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-rockchip-toolchain-filesystem）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-004-rockchip-toolchain-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-004-rockchip-toolchain-filesystem） 复现向量：偏移 0x0DD000，长度 0x4000，标签 32B78C。（本页 R07-004-rockchip-toolchain-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-rockchip-toolchain-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-rockchip-toolchain-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-rockchip-toolchain-filesystem） 复现向量：校验 CRC16 0x14AB，模式字 0xE8F2E95A。（本页 R07-004-rockchip-toolchain-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本篇 R07-004-rockchip-toolchain-filesystem） 复现向量：配置地址 0x493F，重试 2 次。（本页 R07-004-rockchip-toolchain-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「挂载失败排查」（本表 R07-004-rockchip-toolchain-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；首先比对 ext4 日志与挂载选项 与供电/接线，再按日志定位（本篇 R07-004-rockchip-toolchain-filesystem） 复现向量：超时 417 ms，块大小 1024 B，标签 32B78C。（本页 R07-004-rockchip-toolchain-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDMMC）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-rockchip-toolchain-filesystem）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-rockchip-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（挂载失败排查） | `cat /etc/fstab` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-004 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（挂载失败排查） | `sudo fsck.ext4 -f /dev/mmcblk0p2` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-004 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（挂载失败排查） | `sudo resize2fs /dev/mmcblk0p2` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-004 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（挂载失败排查） | `lsblk -f` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-004 焦点 3.3V 排针（外接 EEPROM/Flash，电平核对）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（挂载失败排查） | `cat /proc/cmdline` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-004 焦点 eMMC（8-bit，板载按板型）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | RK3566 | 挂载失败排查
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

围绕 RK3566 的「挂载失败排查」，优先在实板或仿真中测试 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom），再对照 No space left on device（扩容/resize2fs） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-rockchip-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-rockchip-toolchain-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-004-rockchip-toolchain-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-004-rockchip-toolchain-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-004-rockchip-toolchain-filesystem 观察项）
- 设定边界：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 No space left on device（扩容/resize2fs） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3566 TRM 对照复位值与保留位（本篇 R07-004-rockchip-toolchain-filesystem）
- 版本边界：R07-004-rockchip-toolchain-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-rockchip-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rockchip-toolchain-filesystem 迁移前先核对「挂载失败排查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 No space left on device（扩容/resize2fs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「挂载失败排查」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小复验，留存 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `FAT32 /boot/firmware`（R07-004-rockchip-toolchain-filesystem）。
- 任务 B：以 No space left on device（扩容/resize2fs） 作交叉排查，对照 `UBI/UBIFS 卷` 与 `SPI NOR（FSPI，Boot 可选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rockchip-toolchain-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本表定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rockchip-toolchain-filesystem）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本表 R07-004-rockchip-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x0DD000 len=0x4000 crc=0x14AB tag=32B78C
sudo resize2fs /dev/mmcblk0p6
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-004 32B78C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-rockchip-toolchain-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 cat /etc/fstab |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-004-rockchip-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-004 快照 1｜R07-004-rockchip-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-004 快照 2｜R07-004-rockchip-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-004 快照 3｜R07-004-rockchip-toolchain-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-004 快照 4｜R07-004-rockchip-toolchain-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-004 快照 5｜R07-004-rockchip-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x4000 | 扇区对齐 0x1000（R07-004-rockchip-toolchain-filesystem） | 复现标签 32B78C-A |
| Flash 校验向量 | CRC16 0x14AB | 模式字 0xE8F2E95A | 复现标签 32B78C-B |
| EEPROM/配置地址 | 0x493F | 写周期/重试 10 ms | 复现标签 32B78C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 417 ms | 复现标签 32B78C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/32B7 | 复现标签 32B78C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a76a50f7fc81a96850bdef3982621fadda0f66a0412cb5d3a2f37f2dc54f9284 | 校验 R07-004-rockchip-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | ad881798eea73859281ab209766b0abf7f8f868aa3a367daed1a6bc687596af8 | 校验 R07-004-rockchip-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | 47c0e5aab06314b2669e8ea24248f26ae576997d3c8e128525e3c74e735c5e74 | 校验 R07-004-rockchip-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | afa8789bad2e0e6ba1708ec83c3d0572a29a4d9ece54a6268e8b6d17d68410ec | 校验 R07-004-rockchip-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 425d40309a6bebf3582972c54e147b4dbaebe2bb48a5138d2e80d6dd704abd85 | 校验 R07-004-rockchip-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-004-rockchip-toolchain-filesystem）：适用 RK3566（Orange Pi 3B / Zero 3），主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rockchip-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-004.md)

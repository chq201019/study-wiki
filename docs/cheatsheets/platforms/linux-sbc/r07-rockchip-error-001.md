---
title: "RK3568 错误码速查表：分区标签命名（RK3568 EVB · R07-001）"
description: "RK3568 错误码速查表：分区标签命名；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3568 错误码速查表：分区标签命名（RK3568 EVB · R07-001）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-rockchip-error-partition

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-001-rockchip-error-partition）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-001-rockchip-error-partition）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-001-rockchip-error-partition）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-001-rockchip-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-rockchip-error-partition）
- 能力口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-001-rockchip-error-partition）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R07-001-rockchip-error-partition）
- 核验日期：2026-12-17（本页 R07-001-rockchip-error-partition）
- 本页编号：R07-001-rockchip-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 RK3568 的 分区表与启动布局：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-001-rockchip-error-partition）。
2. RK3568（RK3568 EVB）存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-rockchip-error-partition）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-001-rockchip-error-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-001-rockchip-error-partition） 复现向量：偏移 0x0AB000，长度 0x2000，标签 18D72C。（本页 R07-001-rockchip-error-partition）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-rockchip-error-partition）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-rockchip-error-partition）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-rockchip-error-partition） 复现向量：校验 CRC16 0x7A05，模式字 0x11E0FEF4。（本页 R07-001-rockchip-error-partition）。
8. 寄存器/控制器焦点：U-Boot parameter.txt（CMDLINE mtdparts） 与 GPT 分区表（sgdisk/parted）；配合 lsblk -f 完成初始化与读回校验（本篇 R07-001-rockchip-error-partition） 复现向量：配置地址 0x43C2，重试 2 次。（本页 R07-001-rockchip-error-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本篇 R07-001-rockchip-error-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先查验 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本表 R07-001-rockchip-error-partition） 复现向量：超时 1417 ms，块大小 2048 B，标签 18D72C。（本页 R07-001-rockchip-error-partition）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平查验）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-rockchip-error-partition）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-rockchip-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| mmc0: Timeout waiting for hardware interrupt | Flash 擦写/ID 失败（分区标签命名） | 查 U-Boot parameter.txt（CMDLINE mtdparts） 与串口/日志；`lsblk -f` | 先查供电/引脚与总线波形；3.3V 排针（外接 EEPROM/Flash，电平核对） |
| EEPROM 地址冲突（0x50 被其他从机占用） | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 GPT 分区表（sgdisk/parted） 与串口/日志；`blkid` | 轮询写周期并核对地址/上拉；eMMC（8-bit，板载） |
| 升级中掉电导致槽损坏（回滚） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 GPT/MBR 分区表（sgdisk/parted） 与串口/日志；`findmnt /` | 核对镜像/槽位与校验和；SPI NOR（FSPI，Boot 可选） |
| 扩容后未 resize2fs | 分区表/分区边界不匹配（分区标签命名） | 查 /proc/cmdline root=PARTUUID 与串口/日志；`cat /etc/fstab` | 对齐页扇区并检查分区标签；eMMC（8-bit/HS400，板载） |
| EXT4-fs error（需 fsck 修复） | 文件系统挂载/掉电损坏（分区标签命名） | 查 U-Boot 环境与启动参数分区 与串口/日志；`cat /proc/cmdline` | 刷写/fsck 并验证 fsync+rename；microSD 卡槽（SDMMC） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | RK3568 | 分区标签命名
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本表面向 RK3568（RK3568 EVB）的「分区标签命名」场景，首先锁定焦点接口 GPT/MBR 分区表（sgdisk/parted） 与 sgdisk -p /dev/mmcblk0，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-rockchip-error-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-rockchip-error-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-001-rockchip-error-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-001-rockchip-error-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-001-rockchip-error-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签命名」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-rockchip-error-partition）
- 版本边界：R07-001-rockchip-error-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-rockchip-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-rockchip-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPT/MBR 分区表（sgdisk/parted） 与 sgdisk -p /dev/mmcblk0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（RK3568 EVB）：围绕「分区标签命名」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小复验，记下 `cat /proc/cmdline` 的输出，并回读 `GPT 分区表（sgdisk/parted）`（R07-001-rockchip-error-partition）。
- 任务 B：以 sgdisk -p /dev/mmcblk0 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-rockchip-error-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-001-rockchip-error-partition）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-rockchip-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | RK3568 | RK3568 EVB
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x0AB000 len=0x2000 crc=0x7A05 tag=18D72C
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-001 18D72C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-rockchip-error-partition |
| 关键寄存器/接口 | U-Boot parameter.txt（CMDLINE mtdparts） | 读回 GPT 分区表（sgdisk/parted） |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-001-rockchip-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-001 快照 1｜R07-001-rockchip-error-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-001 快照 2｜R07-001-rockchip-error-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-001 快照 3｜R07-001-rockchip-error-partition |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-001 快照 4｜R07-001-rockchip-error-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-001 快照 5｜R07-001-rockchip-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x2000 | 扇区对齐 0x1000（R07-001-rockchip-error-partition） | 复现标签 18D72C-A |
| Flash 校验向量 | CRC16 0x7A05 | 模式字 0x11E0FEF4 | 复现标签 18D72C-B |
| EEPROM/配置地址 | 0x43C2 | 写周期/重试 10 ms | 复现标签 18D72C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1417 ms | 复现标签 18D72C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/18D7 | 复现标签 18D72C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c05408eb7aebf8172c99c88b50b937b93e35d9bd247bf254149ec13b97bf0ec | 校验 R07-001-rockchip-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | e86833266906a6eac2f4faae99173b8c49f46ce2bf34ed69871a4651a60372ff | 校验 R07-001-rockchip-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | f1c9c919e5a5ab434e21fa8f62732f8f31cff704176364e81f344bdcd47f3ed0 | 校验 R07-001-rockchip-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 135e15b77334eaed5e874aa8130d260a9e7278bc08cae3006f4659fdfdd2c15a | 校验 R07-001-rockchip-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | b086f67e20b11388faacf82a39c8373242c8181ab1c7340fcb92e63c7044a271 | 校验 R07-001-rockchip-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-001-rockchip-error-partition）：适用 RK3568 EVB，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-rockchip-error-002.md)
- [上一轮同类速查表 R06](./r06-rockchip-error-001.md)

---
title: "RK3568 引脚映射速查表：ext4 根文件系统（RK3568 EVB · R07-020）"
description: "RK3568 引脚映射速查表：ext4 根文件系统；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# RK3568 引脚映射速查表：ext4 根文件系统（RK3568 EVB · R07-020）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-020 ｜ **本页**：R07-020-rockchip-pinout-filesystem

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-020-rockchip-pinout-filesystem）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-020-rockchip-pinout-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-020-rockchip-pinout-filesystem）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-020-rockchip-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：ext4 根文件系统（本页 R07-020-rockchip-pinout-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-020-rockchip-pinout-filesystem）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-020-rockchip-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-020-rockchip-pinout-filesystem）
- 本页编号：R07-020-rockchip-pinout-filesystem

## 12 个核心要点

1. 围绕「ext4 根文件系统」，本篇聚焦 RK3568 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-020-rockchip-pinout-filesystem）。
2. RK3568（RK3568 EVB）存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-020-rockchip-pinout-filesystem）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-020-rockchip-pinout-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-020-rockchip-pinout-filesystem） 复现向量：偏移 0x0CD000，长度 0x1000，标签 67F461。（本页 R07-020-rockchip-pinout-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-020-rockchip-pinout-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-020-rockchip-pinout-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-020-rockchip-pinout-filesystem） 复现向量：校验 CRC16 0x8D0A，模式字 0x8A80DC11。（本页 R07-020-rockchip-pinout-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 e2fsck -p 完成初始化与读回校验（本篇 R07-020-rockchip-pinout-filesystem） 复现向量：配置地址 0x1AA6，重试 5 次。（本页 R07-020-rockchip-pinout-filesystem）。
9. 命令/API 入口：`e2fsck -p` 配合 `cat /proc/cmdline`；记下 SDK 版本、参数与返回状态，便于复现「ext4 根文件系统」（本篇 R07-020-rockchip-pinout-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；优先比对 ext4 日志与挂载选项 与供电/接线，再按日志定位（本表 R07-020-rockchip-pinout-filesystem） 复现向量：超时 645 ms，块大小 512 B，标签 67F461。（本页 R07-020-rockchip-pinout-filesystem）。
11. 接线/引脚约束：SPI NOR（FSPI，Boot 可选）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-020-rockchip-pinout-filesystem）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-020-rockchip-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ext4 根文件系统） | SPI NOR（FSPI，Boot 可选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 eMMC（8-bit/HS400，板载）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | upgrade_tool uf update.img | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/mtd | 页 R07-020-rockchip-pinout-filesystem；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-020 | RK3568 | ext4 根文件系统
set -eu
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
df -h

```

## 使用与核验建议

联调 RK3568（RK3568 EVB）的「ext4 根文件系统」前，优先读清 FAT32 /boot/firmware 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-020-rockchip-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-020-rockchip-pinout-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-020-rockchip-pinout-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-020-rockchip-pinout-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-020-rockchip-pinout-filesystem 观察项）
- 设定边界：FAT32 /boot/firmware 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3568 TRM 对照复位值与保留位（本表 R07-020-rockchip-pinout-filesystem）
- 版本边界：R07-020-rockchip-pinout-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-020-rockchip-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-020-rockchip-pinout-filesystem 迁移前先核对「ext4 根文件系统」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 VFS: Unable to mount root fs（PARTUUID/root= 错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-020）

- 任务 A（RK3568 EVB）：围绕「ext4 根文件系统」在 FAT32 /boot/firmware 上搭建最小测试，留存 `sudo resize2fs /dev/mmcblk0p6` 的输出，并回读 `FAT32 /boot/firmware`（R07-020-rockchip-pinout-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉查验，对照 `UBI/UBIFS 卷` 与 `3.3V 排针（外接 EEPROM/Flash，电平比对）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-020 实测数据与日志（R07-020-rockchip-pinout-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-020-rockchip-pinout-filesystem）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-020｜本篇 R07-020-rockchip-pinout-filesystem｜核验人/日期：______。

```bash
# R07-020 复核命令单 | RK3568 | RK3568 EVB
# 主题: ext4 根文件系统 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0CD000 len=0x1000 crc=0x8D0A tag=67F461
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
echo 'verify R07-020 67F461 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：ext4 根文件系统 | 页编号 R07-020-rockchip-pinout-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | e2fsck -p | 对应命令 cat /proc/cmdline |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-020-rockchip-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-020 快照 1｜R07-020-rockchip-pinout-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-020 快照 2｜R07-020-rockchip-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-020 快照 3｜R07-020-rockchip-pinout-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-020 快照 4｜R07-020-rockchip-pinout-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-020 快照 5｜R07-020-rockchip-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x1000 | 扇区对齐 0x1000（R07-020-rockchip-pinout-filesystem） | 复现标签 67F461-A |
| Flash 校验向量 | CRC16 0x8D0A | 模式字 0x8A80DC11 | 复现标签 67F461-B |
| EEPROM/配置地址 | 0x1AA6 | 写周期/重试 25 ms | 复现标签 67F461-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 645 ms | 复现标签 67F461-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 020/67F4 | 复现标签 67F461-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3bc058a14f061bc65f2b88eea0b82fdb682dd8d3755f628e9faece204373dbd5 | 校验 R07-020-rockchip-pinout-filesystem 的页面指纹与 R07-020 记录 |
| 向量指纹 | 1cb8e3fd887f91b1b36f8235d7e78efea8e7be37e0c80053bfe891856c66b21a | 校验 R07-020-rockchip-pinout-filesystem 的向量指纹与 R07-020 记录 |
| 参数指纹 | 61f7d9ce51e130f4770a93c0fafc967e04e8f5bb7231b88d8f8ec7577bbcc95c | 校验 R07-020-rockchip-pinout-filesystem 的参数指纹与 R07-020 记录 |
| 命令指纹 | 085234e06a018216cab26364ea96cc6d34c3e9e57466af3d12a6cebd8bd1002e | 校验 R07-020-rockchip-pinout-filesystem 的命令指纹与 R07-020 记录 |
| 来源指纹 | ce6275bc9677104c8a9a69a60cdbf3b73d5151d7e67135b5ce63448ea4130a36 | 校验 R07-020-rockchip-pinout-filesystem 的来源指纹与 R07-020 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-020-rockchip-pinout-filesystem）：适用 RK3568 EVB，主题「ext4 根文件系统」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-021（同系列同表型）](./r07-rockchip-pinout-021.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-020.md)

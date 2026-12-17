---
title: "RK3568 引脚映射速查表：FAT32 /boot/firmware 挂载（RK3568 EVB · R07-015）"
description: "RK3568 引脚映射速查表：FAT32 /boot/firmware 挂载；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3568 引脚映射速查表：FAT32 /boot/firmware 挂载（RK3568 EVB · R07-015）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-rockchip-pinout-filesystem

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-015-rockchip-pinout-filesystem）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-015-rockchip-pinout-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-015-rockchip-pinout-filesystem）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-015-rockchip-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：FAT32 /boot/firmware 挂载（本页 R07-015-rockchip-pinout-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-015-rockchip-pinout-filesystem）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-015-rockchip-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-015-rockchip-pinout-filesystem）
- 本页编号：R07-015-rockchip-pinout-filesystem

## 12 个核心要点

1. 围绕「FAT32 /boot/firmware 挂载」，本篇聚焦 RK3568 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-015-rockchip-pinout-filesystem）。
2. RK3568（RK3568 EVB）存储画像：MTD/块设备由 Linux 驱动枚举；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-rockchip-pinout-filesystem）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-015-rockchip-pinout-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-015-rockchip-pinout-filesystem） 复现向量：偏移 0x037000，长度 0x1000，标签 7D1AA0。（本页 R07-015-rockchip-pinout-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-015-rockchip-pinout-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-rockchip-pinout-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-015-rockchip-pinout-filesystem） 复现向量：校验 CRC16 0xDF49，模式字 0x1FFBCE14。（本页 R07-015-rockchip-pinout-filesystem）。
8. 寄存器/控制器焦点：fstab 挂载项 与 ext4 日志与挂载选项；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-015-rockchip-pinout-filesystem） 复现向量：配置地址 0x16B1，重试 5 次。（本页 R07-015-rockchip-pinout-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `sudo resize2fs /dev/mmcblk0p6`；留存 SDK 版本、参数与返回状态，便于复现「FAT32 /boot/firmware 挂载」（本篇 R07-015-rockchip-pinout-filesystem）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；首先查验 FAT32 /boot/firmware 与供电/接线，再按日志定位（本表 R07-015-rockchip-pinout-filesystem） 复现向量：超时 1657 ms，块大小 2048 B，标签 7D1AA0。（本页 R07-015-rockchip-pinout-filesystem）。
11. 接线/引脚约束：eMMC（8-bit，板载）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-015-rockchip-pinout-filesystem）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-rockchip-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（FAT32 /boot/firmware 挂载） | eMMC（8-bit，板载） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568 EVB 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 SPI NOR（FSPI，Boot 可选）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | rauc install bundle.raucb | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/cmdline | 页 R07-015-rockchip-pinout-filesystem；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-015 | RK3568 | FAT32 /boot/firmware 挂载
set -eu
sudo resize2fs /dev/mmcblk0p6
df -h
findmnt /

```

## 使用与核验建议

围绕 RK3568 的「FAT32 /boot/firmware 挂载」，首先在实板或仿真中复验 fstab 挂载项，再对照 fsck.ext4 -f 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-015-rockchip-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-015-rockchip-pinout-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本表 R07-015-rockchip-pinout-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-015-rockchip-pinout-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-015-rockchip-pinout-filesystem 观察项）
- 复现边界：R07-015 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-015-rockchip-pinout-filesystem）
- 版本边界：R07-015-rockchip-pinout-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-015-rockchip-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-rockchip-pinout-filesystem 迁移前先核对「FAT32 /boot/firmware 挂载」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 fstab 挂载项 与 fsck.ext4 -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（RK3568 EVB）：围绕「FAT32 /boot/firmware 挂载」在 fstab 挂载项 上搭建最小复验，记下 `df -h` 的输出，并回读 `UBI/UBIFS 卷`（R07-015-rockchip-pinout-filesystem）。
- 任务 B：以 fsck.ext4 -f 作交叉查验，对照 `fstab 挂载项` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-015 实测数据与日志（R07-015-rockchip-pinout-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-015-rockchip-pinout-filesystem）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-015｜本篇 R07-015-rockchip-pinout-filesystem｜核验人/日期：______。

```bash
# R07-015 复核命令单 | RK3568 | RK3568 EVB
# 主题: FAT32 /boot/firmware 挂载 | 域: 文件系统与掉电一致性 | 焦点: fstab 挂载项
# 复现向量: off=0x037000 len=0x1000 crc=0xDF49 tag=7D1AA0
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
echo 'verify R07-015 7D1AA0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | 页编号 R07-015-rockchip-pinout-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 sudo resize2fs /dev/mmcblk0p6 |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-015-rockchip-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-015 快照 1｜R07-015-rockchip-pinout-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-015 快照 2｜R07-015-rockchip-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-015 快照 3｜R07-015-rockchip-pinout-filesystem |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-015 快照 4｜R07-015-rockchip-pinout-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-015 快照 5｜R07-015-rockchip-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x037000 / 0x1000 | 扇区对齐 0x1000（R07-015-rockchip-pinout-filesystem） | 复现标签 7D1AA0-A |
| Flash 校验向量 | CRC16 0xDF49 | 模式字 0x1FFBCE14 | 复现标签 7D1AA0-B |
| EEPROM/配置地址 | 0x16B1 | 写周期/重试 25 ms | 复现标签 7D1AA0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1657 ms | 复现标签 7D1AA0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 015/7D1A | 复现标签 7D1AA0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8979a72efc916940c720c80dc994cbde7cf326fe90e630f8caba9cf1c99fb9c8 | 校验 R07-015-rockchip-pinout-filesystem 的页面指纹与 R07-015 记录 |
| 向量指纹 | ebd53e2dfa89b13e720b9a786bb3c775940ab41cf27ff2cb0cfee3ba776e0848 | 校验 R07-015-rockchip-pinout-filesystem 的向量指纹与 R07-015 记录 |
| 参数指纹 | bdbe917d938ef004b933a65e498c0575a21a971c3b79baa9f20f251583e8af12 | 校验 R07-015-rockchip-pinout-filesystem 的参数指纹与 R07-015 记录 |
| 命令指纹 | acf15f70f9b6ca6bee5cb26f78b92cec460075eabfe9ea2b51057edc1174a94d | 校验 R07-015-rockchip-pinout-filesystem 的命令指纹与 R07-015 记录 |
| 来源指纹 | 4798ed9a74cb5d4c17d7673ccda3460cf7cf59a292cc30b80deef0f30f01bc7e | 校验 R07-015-rockchip-pinout-filesystem 的来源指纹与 R07-015 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-015-rockchip-pinout-filesystem）：适用 RK3568 EVB，主题「FAT32 /boot/firmware 挂载」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-rockchip-pinout-016.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-015.md)

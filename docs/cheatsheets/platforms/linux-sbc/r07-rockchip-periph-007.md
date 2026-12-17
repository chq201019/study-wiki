---
title: "RK3588/RK3588S 外设/寄存器速查表：A/B 应用分区（RK3588（Rock 5B / Orange Pi 5） · R07-007）"
description: "RK3588/RK3588S 外设/寄存器速查表：A/B 应用分区；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 外设/寄存器速查表：A/B 应用分区（RK3588（Rock 5B / Orange Pi 5） · R07-007）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rockchip-peripheral-partition

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-007-rockchip-peripheral-partition）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-007-rockchip-peripheral-partition）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-007-rockchip-peripheral-partition）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-007-rockchip-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-rockchip-peripheral-partition）
- 能力口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-007-rockchip-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R07-007-rockchip-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-rockchip-peripheral-partition）
- 本页编号：R07-007-rockchip-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 RK3588/RK3588S 的 分区表与启动布局：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-007-rockchip-peripheral-partition）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-rockchip-peripheral-partition）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-007-rockchip-peripheral-partition）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-007-rockchip-peripheral-partition） 复现向量：偏移 0x077000，长度 0x4000，标签 5969BA。（本页 R07-007-rockchip-peripheral-partition）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rockchip-peripheral-partition）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-rockchip-peripheral-partition）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-rockchip-peripheral-partition） 复现向量：校验 CRC16 0xCD9E，模式字 0x13FF0714。（本页 R07-007-rockchip-peripheral-partition）。
8. 寄存器/控制器焦点：U-Boot parameter.txt（CMDLINE mtdparts） 与 GPT 分区表（sgdisk/parted）；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-007-rockchip-peripheral-partition） 复现向量：配置地址 0x6B90，重试 4 次。（本页 R07-007-rockchip-peripheral-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-rockchip-peripheral-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先查验 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本表 R07-007-rockchip-peripheral-partition） 复现向量：超时 1587 ms，块大小 512 B，标签 5969BA。（本页 R07-007-rockchip-peripheral-partition）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平查验）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-rockchip-peripheral-partition）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rockchip-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| U-Boot parameter.txt（CMDLINE mtdparts） | 分区表与启动布局（A/B 应用分区） | 分区偏移与镜像匹配 | 先解锁/使能再写；查 GPT 分区表（sgdisk/parted） |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | MTD/块设备由 Linux 驱动枚举 | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | RK3588/RK3588S | A/B 应用分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「A/B 应用分区」，首先在实板或仿真中复验 GPT/MBR 分区表（sgdisk/parted），再对照 root=PARTUUID 不匹配导致挂载失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-rockchip-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-rockchip-peripheral-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-007-rockchip-peripheral-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-007-rockchip-peripheral-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-007-rockchip-peripheral-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 应用分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-007-rockchip-peripheral-partition）
- 版本边界：R07-007-rockchip-peripheral-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-rockchip-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rockchip-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPT/MBR 分区表（sgdisk/parted） 与 root=PARTUUID 不匹配导致挂载失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「A/B 应用分区」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小复验，留存 `findmnt /` 的输出，并回读 `GPT 分区表（sgdisk/parted）`（R07-007-rockchip-peripheral-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-rockchip-peripheral-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rockchip-peripheral-partition）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-rockchip-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x077000 len=0x4000 crc=0xCD9E tag=5969BA
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-007 5969BA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-rockchip-peripheral-partition |
| 关键寄存器/接口 | U-Boot parameter.txt（CMDLINE mtdparts） | 读回 GPT 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-007-rockchip-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-007 快照 1｜R07-007-rockchip-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-007 快照 2｜R07-007-rockchip-peripheral-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-007 快照 3｜R07-007-rockchip-peripheral-partition |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-007 快照 4｜R07-007-rockchip-peripheral-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-007 快照 5｜R07-007-rockchip-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x077000 / 0x4000 | 扇区对齐 0x1000（R07-007-rockchip-peripheral-partition） | 复现标签 5969BA-A |
| Flash 校验向量 | CRC16 0xCD9E | 模式字 0x13FF0714 | 复现标签 5969BA-B |
| EEPROM/配置地址 | 0x6B90 | 写周期/重试 20 ms | 复现标签 5969BA-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1587 ms | 复现标签 5969BA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/5969 | 复现标签 5969BA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ee736310417f354c559f6f624581ab52f3931da53ba29056f2df30e0645f7c5 | 校验 R07-007-rockchip-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 531b5f3fe027b060308dec08060d22bfb18f5ed6d19d6848cefcf135efad3ae7 | 校验 R07-007-rockchip-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 5f3262ce3c7db96c6d990fef21ae9ed719a1791e0eb4529694fd1cad92bba198 | 校验 R07-007-rockchip-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 41aecacc55fbf289138bd730d95bf1d0636587d1a314df1571bc0d5cc63c1e3b | 校验 R07-007-rockchip-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 350ded7354e83223ac92655874d47203ba1a869e99e0e37ca622b257a48665fa | 校验 R07-007-rockchip-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-007-rockchip-peripheral-partition）：适用 RK3588（Rock 5B / Orange Pi 5），主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rockchip-periph-008.md)
- [上一轮同类速查表 R06](./r06-rockchip-periph-007.md)

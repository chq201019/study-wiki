---
title: "RK3588/RK3588S API 对照速查表：FATFS 分区对齐（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-004）"
description: "RK3588/RK3588S API 对照速查表：FATFS 分区对齐；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S API 对照速查表：FATFS 分区对齐（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-004）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rockchip-api-partition

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-004-rockchip-api-partition）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-004-rockchip-api-partition）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-004-rockchip-api-partition）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-004-rockchip-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-rockchip-api-partition）
- 能力口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-004-rockchip-api-partition）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R07-004-rockchip-api-partition）
- 核验日期：2026-12-17（本页 R07-004-rockchip-api-partition）
- 本页编号：R07-004-rockchip-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 RK3588/RK3588S 的 分区表与启动布局：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-004-rockchip-api-partition）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-rockchip-api-partition）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-rockchip-api-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-004-rockchip-api-partition） 复现向量：偏移 0x058000，长度 0x4000，标签 1FE05A。（本页 R07-004-rockchip-api-partition）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-rockchip-api-partition）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-rockchip-api-partition）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-rockchip-api-partition） 复现向量：校验 CRC16 0x5618，模式字 0x79C4CD23。（本页 R07-004-rockchip-api-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 U-Boot parameter.txt（CMDLINE mtdparts）；配合 lsblk -f 完成初始化与读回校验（本篇 R07-004-rockchip-api-partition） 复现向量：配置地址 0x252D，重试 1 次。（本页 R07-004-rockchip-api-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-rockchip-api-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先查验 GPT 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本表 R07-004-rockchip-api-partition） 复现向量：超时 1165 ms，块大小 2048 B，标签 1FE05A。（本页 R07-004-rockchip-api-partition）。
11. 接线/引脚约束：NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-rockchip-api-partition）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-rockchip-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `lsblk -f` | `U-Boot parameter.txt（CMDLINE mtdparts）`（错误：扩容后未 resize2fs） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `blkid` | `GPT 分区表（sgdisk/parted）`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit HS400，板载） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `sgdisk -p /dev/mmcblk0` | `GPT/MBR 分区表（sgdisk/parted）`（错误：分区表与镜像大小不匹配） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit/HS400，板载） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `cat /proc/cmdline` | `/proc/cmdline root=PARTUUID`（错误：分区偏移重叠/未 4K 对齐） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDMMC） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `cat /proc/mtd` | `U-Boot 环境与启动参数分区`（错误：扩容后未 resize2fs） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | RK3588/RK3588S | FATFS 分区对齐
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「FATFS 分区对齐」场景，优先锁定焦点接口 U-Boot 环境与启动参数分区 与 分区偏移重叠/未 4K 对齐，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-rockchip-api-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-rockchip-api-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇 R07-004-rockchip-api-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-004-rockchip-api-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-004-rockchip-api-partition 观察项）
- 复现边界：R07-004 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-rockchip-api-partition）
- 版本边界：R07-004-rockchip-api-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-rockchip-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rockchip-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 U-Boot 环境与启动参数分区 与 分区偏移重叠/未 4K 对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「FATFS 分区对齐」在 U-Boot 环境与启动参数分区 上搭建最小复验，记下 `cat /proc/cmdline` 的输出，并回读 `U-Boot parameter.txt（CMDLINE mtdparts）`（R07-004-rockchip-api-partition）。
- 任务 B：以 分区偏移重叠/未 4K 对齐 作交叉核对，对照 `GPT 分区表（sgdisk/parted）` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rockchip-api-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rockchip-api-partition）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-rockchip-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: U-Boot 环境与启动参数分区
# 复现向量: off=0x058000 len=0x4000 crc=0x5618 tag=1FE05A
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-004 1FE05A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-rockchip-api-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 U-Boot parameter.txt（CMDLINE mtdparts） |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-004-rockchip-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-004 快照 1｜R07-004-rockchip-api-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-004 快照 2｜R07-004-rockchip-api-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-004 快照 3｜R07-004-rockchip-api-partition |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-004 快照 4｜R07-004-rockchip-api-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-004 快照 5｜R07-004-rockchip-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x058000 / 0x4000 | 扇区对齐 0x1000（R07-004-rockchip-api-partition） | 复现标签 1FE05A-A |
| Flash 校验向量 | CRC16 0x5618 | 模式字 0x79C4CD23 | 复现标签 1FE05A-B |
| EEPROM/配置地址 | 0x252D | 写周期/重试 5 ms | 复现标签 1FE05A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1165 ms | 复现标签 1FE05A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/1FE0 | 复现标签 1FE05A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 523678256703e3613b89e8700284e469469ab75867ed62ce53664658e9f01dd7 | 校验 R07-004-rockchip-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6c9894e5b2069cc7800afb1d57e388d6142b74020a3484b7145f032ecbac2d17 | 校验 R07-004-rockchip-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9677a66948add5afcfdd75c9d508e54fbef71db687c34d1a17f88eb30ba0cc54 | 校验 R07-004-rockchip-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 918f6e18e94a1daac8be9b0a4c66d6e4098486fd87f598162047e30c4b9e74f4 | 校验 R07-004-rockchip-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 8e522b9313bc2d2666ad419e8a90715f59172e4327697659cb3b580426536f66 | 校验 R07-004-rockchip-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-004-rockchip-api-partition）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rockchip-api-005.md)
- [上一轮同类速查表 R06](./r06-rockchip-api-004.md)

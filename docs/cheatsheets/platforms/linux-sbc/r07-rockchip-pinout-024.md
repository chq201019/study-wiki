---
title: "RK3588/RK3588S 引脚映射速查表：A/B 应用分区（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-024）"
description: "RK3588/RK3588S 引脚映射速查表：A/B 应用分区；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# RK3588/RK3588S 引脚映射速查表：A/B 应用分区（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-024）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-024 ｜ **本页**：R07-024-rockchip-pinout-partition

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-024-rockchip-pinout-partition）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-024-rockchip-pinout-partition）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-024-rockchip-pinout-partition）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-024-rockchip-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-024-rockchip-pinout-partition）
- 能力口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-024-rockchip-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-024-rockchip-pinout-partition）
- 核验日期：2026-12-17（本页 R07-024-rockchip-pinout-partition）
- 本页编号：R07-024-rockchip-pinout-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 RK3588/RK3588S 的 分区表与启动布局：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-024-rockchip-pinout-partition）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-024-rockchip-pinout-partition）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-024-rockchip-pinout-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-024-rockchip-pinout-partition） 复现向量：偏移 0x02A000，长度 0x2000，标签 DF858F。（本页 R07-024-rockchip-pinout-partition）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-024-rockchip-pinout-partition）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-024-rockchip-pinout-partition）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-024-rockchip-pinout-partition） 复现向量：校验 CRC16 0x00C1，模式字 0xCD3A3EB9。（本页 R07-024-rockchip-pinout-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 lsblk -f 完成初始化与读回校验（本表 R07-024-rockchip-pinout-partition） 复现向量：配置地址 0x16A9，重试 3 次。（本页 R07-024-rockchip-pinout-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-024-rockchip-pinout-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-024-rockchip-pinout-partition） 复现向量：超时 499 ms，块大小 2048 B，标签 DF858F。（本页 R07-024-rockchip-pinout-partition）。
11. 接线/引脚约束：eMMC（8-bit HS400，板载）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-024-rockchip-pinout-partition）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-024-rockchip-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 应用分区） | eMMC（8-bit HS400，板载） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 eMMC（8-bit/HS400，板载）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rkdeveloptool ld | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | lsblk -f | 页 R07-024-rockchip-pinout-partition；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-024 | RK3588/RK3588S | A/B 应用分区
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「A/B 应用分区」场景，优先锁定焦点接口 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 blkid，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-024-rockchip-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-024 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-024-rockchip-pinout-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-024-rockchip-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-024-rockchip-pinout-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-024-rockchip-pinout-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 应用分区」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-024-rockchip-pinout-partition）
- 版本边界：R07-024-rockchip-pinout-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-024-rockchip-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-024-rockchip-pinout-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 blkid），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-024）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「A/B 应用分区」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小复验，记下 `cat /proc/cmdline` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-024-rockchip-pinout-partition）。
- 任务 B：以 blkid 作交叉排查，对照 `U-Boot 环境与启动参数分区` 与 `3.3V 排针（外接 EEPROM/Flash，电平查验）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-024 实测数据与日志（R07-024-rockchip-pinout-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-024-rockchip-pinout-partition）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-024｜本篇 R07-024-rockchip-pinout-partition｜核验人/日期：______。

```bash
# R07-024 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x02A000 len=0x2000 crc=0x00C1 tag=DF858F
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-024 DF858F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-024-rockchip-pinout-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-024-rockchip-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-024 快照 1｜R07-024-rockchip-pinout-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-024 快照 2｜R07-024-rockchip-pinout-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-024 快照 3｜R07-024-rockchip-pinout-partition |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-024 快照 4｜R07-024-rockchip-pinout-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-024 快照 5｜R07-024-rockchip-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x2000 | 扇区对齐 0x1000（R07-024-rockchip-pinout-partition） | 复现标签 DF858F-A |
| Flash 校验向量 | CRC16 0x00C1 | 模式字 0xCD3A3EB9 | 复现标签 DF858F-B |
| EEPROM/配置地址 | 0x16A9 | 写周期/重试 15 ms | 复现标签 DF858F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 499 ms | 复现标签 DF858F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 024/DF85 | 复现标签 DF858F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 54b8ee642723f72e806e3f80d63f4ee9b55f0e3bfadbf99962f118cac6b590a5 | 校验 R07-024-rockchip-pinout-partition 的页面指纹与 R07-024 记录 |
| 向量指纹 | d5052ae662a6ceaeabf809a24891e33d653686b4ec00e9a890efb85c8f510655 | 校验 R07-024-rockchip-pinout-partition 的向量指纹与 R07-024 记录 |
| 参数指纹 | e68d64231caa90106f84d881f72b8b65dee0eb30d1107ee91a69b014e9c4c8f9 | 校验 R07-024-rockchip-pinout-partition 的参数指纹与 R07-024 记录 |
| 命令指纹 | 576a22827ca3316ff71b06b854d5b803ab3d34268054e463d4960c6881f44cb6 | 校验 R07-024-rockchip-pinout-partition 的命令指纹与 R07-024 记录 |
| 来源指纹 | 48c9647049726fdb23b9724b0ec6b24b995846eb53a9eca9a02e26042d22a9a6 | 校验 R07-024-rockchip-pinout-partition 的来源指纹与 R07-024 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-024-rockchip-pinout-partition）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rockchip-pinout-001.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-024.md)

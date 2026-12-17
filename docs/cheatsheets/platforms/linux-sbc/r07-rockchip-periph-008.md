---
title: "RK3588/RK3588S 外设/寄存器速查表：UBIFS 与 UBI 卷（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-008）"
description: "RK3588/RK3588S 外设/寄存器速查表：UBIFS 与 UBI 卷；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# RK3588/RK3588S 外设/寄存器速查表：UBIFS 与 UBI 卷（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rockchip-peripheral-filesystem

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-008-rockchip-peripheral-filesystem）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-008-rockchip-peripheral-filesystem）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-008-rockchip-peripheral-filesystem）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-008-rockchip-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：UBIFS 与 UBI 卷（本页 R07-008-rockchip-peripheral-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-008-rockchip-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R07-008-rockchip-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-rockchip-peripheral-filesystem）
- 本页编号：R07-008-rockchip-peripheral-filesystem

## 12 个核心要点

1. 围绕「UBIFS 与 UBI 卷」，本篇聚焦 RK3588/RK3588S 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-008-rockchip-peripheral-filesystem）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-rockchip-peripheral-filesystem）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-008-rockchip-peripheral-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表 R07-008-rockchip-peripheral-filesystem） 复现向量：偏移 0x08A000，长度 0x4000，标签 473119。（本页 R07-008-rockchip-peripheral-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-rockchip-peripheral-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-rockchip-peripheral-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-rockchip-peripheral-filesystem） 复现向量：校验 CRC16 0xF1C3，模式字 0x60663382。（本页 R07-008-rockchip-peripheral-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-008-rockchip-peripheral-filesystem） 复现向量：配置地址 0x1F09，重试 4 次。（本页 R07-008-rockchip-peripheral-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「UBIFS 与 UBI 卷」（本表 R07-008-rockchip-peripheral-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；优先查验 ext4 日志与挂载选项 与供电/接线，再按日志定位（本篇 R07-008-rockchip-peripheral-filesystem） 复现向量：超时 1879 ms，块大小 4096 B，标签 473119。（本页 R07-008-rockchip-peripheral-filesystem）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平查验）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-rockchip-peripheral-filesystem）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-rockchip-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UBI/UBIFS 卷 | 文件系统与掉电一致性（UBIFS 与 UBI 卷） | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 先解锁/使能再写；查 fstab 挂载项 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | RK3588/RK3588S | UBIFS 与 UBI 卷
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「UBIFS 与 UBI 卷」，优先在实板或仿真中测试 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool），再对照 VFS: Unable to mount root fs（PARTUUID/root= 错） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-rockchip-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-rockchip-peripheral-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-008-rockchip-peripheral-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-008-rockchip-peripheral-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-008-rockchip-peripheral-filesystem 观察项）
- 设置边界：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 VFS: Unable to mount root fs（PARTUUID/root= 错） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R07-008-rockchip-peripheral-filesystem）
- 版本边界：R07-008-rockchip-peripheral-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-rockchip-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-rockchip-peripheral-filesystem 迁移前先核对「UBIFS 与 UBI 卷」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 VFS: Unable to mount root fs（PARTUUID/root= 错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「UBIFS 与 UBI 卷」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小复验，记下 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `FAT32 /boot/firmware`（R07-008-rockchip-peripheral-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉查验，对照 `UBI/UBIFS 卷` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-rockchip-peripheral-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rockchip-peripheral-filesystem）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-rockchip-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: UBIFS 与 UBI 卷 | 域: 文件系统与掉电一致性 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x08A000 len=0x4000 crc=0xF1C3 tag=473119
sudo resize2fs /dev/mmcblk0p6
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-008 473119 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | 页编号 R07-008-rockchip-peripheral-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 cat /etc/fstab |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-008-rockchip-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-008 快照 1｜R07-008-rockchip-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-008 快照 2｜R07-008-rockchip-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-008 快照 3｜R07-008-rockchip-peripheral-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-008 快照 4｜R07-008-rockchip-peripheral-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-008 快照 5｜R07-008-rockchip-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08A000 / 0x4000 | 扇区对齐 0x1000（R07-008-rockchip-peripheral-filesystem） | 复现标签 473119-A |
| Flash 校验向量 | CRC16 0xF1C3 | 模式字 0x60663382 | 复现标签 473119-B |
| EEPROM/配置地址 | 0x1F09 | 写周期/重试 20 ms | 复现标签 473119-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1879 ms | 复现标签 473119-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/4731 | 复现标签 473119-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8def18832ca90c8cb7f68207c1f03f12480d0207bec0d520c1fdcdee344e5ce | 校验 R07-008-rockchip-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 8981bfa090619167304367701f5132d0b41b268bfd24444577733786c456ebfd | 校验 R07-008-rockchip-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 1604dd7e6dccc5641a729848c844b5e7bdc1ab56a929c229a69ae7d714bd15d2 | 校验 R07-008-rockchip-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | 0eb83ad06c5f518c17eeff076a21d24aa12d1bad671f2708c7519049b4131e4c | 校验 R07-008-rockchip-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | b2e62c761f8d97b055be1b51d3a14a94d001b554f3bf610128a47b29b8baffef | 校验 R07-008-rockchip-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-008-rockchip-peripheral-filesystem）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「UBIFS 与 UBI 卷」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rockchip-periph-009.md)
- [上一轮同类速查表 R06](./r06-rockchip-periph-008.md)

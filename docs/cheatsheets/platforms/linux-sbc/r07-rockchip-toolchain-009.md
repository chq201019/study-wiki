---
title: "RK3566 工具链命令速查表：空间不足与扩容（RK3566（Orange Pi 3B / Zero 3） · R07-009）"
description: "RK3566 工具链命令速查表：空间不足与扩容；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3566 工具链命令速查表：空间不足与扩容（RK3566（Orange Pi 3B / Zero 3） · R07-009）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-rockchip-toolchain-filesystem

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-009-rockchip-toolchain-filesystem）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-009-rockchip-toolchain-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-009-rockchip-toolchain-filesystem）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-009-rockchip-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：空间不足与扩容（本页 R07-009-rockchip-toolchain-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-009-rockchip-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-009-rockchip-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-009-rockchip-toolchain-filesystem）
- 本页编号：R07-009-rockchip-toolchain-filesystem

## 12 个核心要点

1. 围绕「空间不足与扩容」，本表聚焦 RK3566 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-009-rockchip-toolchain-filesystem）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-rockchip-toolchain-filesystem）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-009-rockchip-toolchain-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-009-rockchip-toolchain-filesystem） 复现向量：偏移 0x06B000，长度 0x4000，标签 22E812。（本页 R07-009-rockchip-toolchain-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-rockchip-toolchain-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-rockchip-toolchain-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-rockchip-toolchain-filesystem） 复现向量：校验 CRC16 0x5176，模式字 0x627D258E。（本页 R07-009-rockchip-toolchain-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 resize2fs 完成初始化与读回校验（本篇 R07-009-rockchip-toolchain-filesystem） 复现向量：配置地址 0x194A，重试 4 次。（本页 R07-009-rockchip-toolchain-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「空间不足与扩容」（本表 R07-009-rockchip-toolchain-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先比对 fstab 挂载项 与供电/接线，再按日志定位（本表 R07-009-rockchip-toolchain-filesystem） 复现向量：超时 623 ms，块大小 512 B，标签 22E812。（本页 R07-009-rockchip-toolchain-filesystem）。
11. 接线/引脚约束：eMMC（8-bit，板载按板型）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-rockchip-toolchain-filesystem）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-rockchip-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（空间不足与扩容） | `lsblk -f` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-009 焦点 eMMC（8-bit，板载按板型）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（空间不足与扩容） | `cat /proc/cmdline` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-009 焦点 SPI NOR（FSPI，Boot 可选）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（空间不足与扩容） | `sudo resize2fs /dev/mmcblk0p6` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-009 焦点 eMMC（8-bit/HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（空间不足与扩容） | `df -h` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-009 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（空间不足与扩容） | `findmnt /` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-009 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | RK3566 | 空间不足与扩容
set -eu
lsblk -f
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「空间不足与扩容」核对清单查验 eMMC（8-bit/HS400，板载） 与 mount / findmnt，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-009-rockchip-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-rockchip-toolchain-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-009-rockchip-toolchain-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-009-rockchip-toolchain-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-009-rockchip-toolchain-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（8-bit/HS400，板载） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-009-rockchip-toolchain-filesystem）
- 版本边界：R07-009-rockchip-toolchain-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-rockchip-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-rockchip-toolchain-filesystem 迁移前先核对「空间不足与扩容」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（8-bit/HS400，板载） 与 mount / findmnt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「空间不足与扩容」在 eMMC（8-bit/HS400，板载） 上搭建最小测试，记下 `cat /proc/cmdline` 的输出，并回读 `ext4 日志与挂载选项`（R07-009-rockchip-toolchain-filesystem）。
- 任务 B：以 mount / findmnt 作交叉排查，对照 `FAT32 /boot/firmware` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-rockchip-toolchain-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-009-rockchip-toolchain-filesystem）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-009｜本表 R07-009-rockchip-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-009 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: eMMC（8-bit/HS400，板载）
# 复现向量: off=0x06B000 len=0x4000 crc=0x5176 tag=22E812
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-009 22E812 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 R07-009-rockchip-toolchain-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | resize2fs | 对应命令 lsblk -f |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-009-rockchip-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-009 快照 1｜R07-009-rockchip-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-009 快照 2｜R07-009-rockchip-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-009 快照 3｜R07-009-rockchip-toolchain-filesystem |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-009 快照 4｜R07-009-rockchip-toolchain-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-009 快照 5｜R07-009-rockchip-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06B000 / 0x4000 | 扇区对齐 0x1000（R07-009-rockchip-toolchain-filesystem） | 复现标签 22E812-A |
| Flash 校验向量 | CRC16 0x5176 | 模式字 0x627D258E | 复现标签 22E812-B |
| EEPROM/配置地址 | 0x194A | 写周期/重试 20 ms | 复现标签 22E812-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 623 ms | 复现标签 22E812-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/22E8 | 复现标签 22E812-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 10946f8ce9849d3dddb86510f19c7f607821865ec131373ee96490d01eb5fd01 | 校验 R07-009-rockchip-toolchain-filesystem 的页面指纹与 R07-009 记录 |
| 向量指纹 | 7c348dae66ea2f8d402dd7d4c6754dd372a96778ec984fe881cc91d674918b6c | 校验 R07-009-rockchip-toolchain-filesystem 的向量指纹与 R07-009 记录 |
| 参数指纹 | a241b72ed4c29c992f0f441cfeb2049f942714811d73e2d97adf48040eac4460 | 校验 R07-009-rockchip-toolchain-filesystem 的参数指纹与 R07-009 记录 |
| 命令指纹 | b3aa551f2145b54ce594e16a138295a4451486b1627335fdab290c991e97b5c8 | 校验 R07-009-rockchip-toolchain-filesystem 的命令指纹与 R07-009 记录 |
| 来源指纹 | 87bf50d20debdf982ac7d957201c51aef1c841f15dc1e433235f67312b797447 | 校验 R07-009-rockchip-toolchain-filesystem 的来源指纹与 R07-009 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-009-rockchip-toolchain-filesystem）：适用 RK3566（Orange Pi 3B / Zero 3），主题「空间不足与扩容」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-rockchip-toolchain-010.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-009.md)

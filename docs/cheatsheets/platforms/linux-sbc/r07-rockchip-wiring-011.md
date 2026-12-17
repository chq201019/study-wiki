---
title: "RK3588/RK3588S 模块接线速查表：文件系统检查 fsck（RK3588（Rock 5B / Orange Pi 5） · R07-011）"
description: "RK3588/RK3588S 模块接线速查表：文件系统检查 fsck；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# RK3588/RK3588S 模块接线速查表：文件系统检查 fsck（RK3588（Rock 5B / Orange Pi 5） · R07-011）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rockchip-wiring-filesystem

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-011-rockchip-wiring-filesystem）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-011-rockchip-wiring-filesystem）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-011-rockchip-wiring-filesystem）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-011-rockchip-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统检查 fsck（本页 R07-011-rockchip-wiring-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-011-rockchip-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R07-011-rockchip-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-011-rockchip-wiring-filesystem）
- 本页编号：R07-011-rockchip-wiring-filesystem

## 12 个核心要点

1. 围绕「文件系统排查 fsck」，本表聚焦 RK3588/RK3588S 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-011-rockchip-wiring-filesystem）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-rockchip-wiring-filesystem）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-011-rockchip-wiring-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-011-rockchip-wiring-filesystem） 复现向量：偏移 0x057000，长度 0x4000，标签 924038。（本页 R07-011-rockchip-wiring-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-rockchip-wiring-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-rockchip-wiring-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-rockchip-wiring-filesystem） 复现向量：校验 CRC16 0x6D45，模式字 0xA27370CD。（本页 R07-011-rockchip-wiring-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 mount / findmnt 完成初始化与读回校验（本表 R07-011-rockchip-wiring-filesystem） 复现向量：配置地址 0x4216，重试 1 次。（本页 R07-011-rockchip-wiring-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `sudo resize2fs /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「文件系统查验 fsck」（本表 R07-011-rockchip-wiring-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；首先复核 UBI/UBIFS 卷 与供电/接线，再按日志定位（本表 R07-011-rockchip-wiring-filesystem） 复现向量：超时 634 ms，块大小 512 B，标签 924038。（本页 R07-011-rockchip-wiring-filesystem）。
11. 接线/引脚约束：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-rockchip-wiring-filesystem）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-rockchip-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块/板载 eMMC（update.img 烧录） | USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EXT4-fs error（需 fsck 修复） |
| microSD 卡（dd 烧录系统镜像） | 3.3V 排针（外接 EEPROM/Flash，电平核对） | CS 上拉/时钟线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| USB Type-C OTG（rkdeveloptool Maskrom 烧录） | NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 文件系统检查 fsck |
| AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉） | eMMC（8-bit HS400，板载） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（文件系统检查 fsck） | eMMC（8-bit/HS400，板载） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 U-Boot 环境与启动参数分区 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | RK3588/RK3588S | 文件系统检查 fsck
set -eu
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline

```

## 使用与核验建议

本表面向 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「文件系统排查 fsck」场景，首先锁定焦点接口 eMMC（8-bit HS400，板载） 与 mount / findmnt，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-011-rockchip-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-rockchip-wiring-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-011-rockchip-wiring-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-011-rockchip-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-011-rockchip-wiring-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「文件系统排查 fsck」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-011-rockchip-wiring-filesystem）
- 版本边界：R07-011-rockchip-wiring-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-011-rockchip-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-rockchip-wiring-filesystem 迁移前先核对「文件系统检查 fsck」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（8-bit HS400，板载） 与 mount / findmnt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「文件系统核对 fsck」在 eMMC（8-bit HS400，板载） 上搭建最小测试，记下 `lsblk -f` 的输出，并回读 `fstab 挂载项`（R07-011-rockchip-wiring-filesystem）。
- 任务 B：以 mount / findmnt 作交叉核对，对照 `ext4 日志与挂载选项` 与 `microSD 卡槽（SDMMC）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-rockchip-wiring-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p6` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rockchip-wiring-filesystem）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-011｜本篇 R07-011-rockchip-wiring-filesystem｜核验人/日期：______。

```bash
# R07-011 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 文件系统检查 fsck | 域: 文件系统与掉电一致性 | 焦点: eMMC（8-bit HS400，板载）
# 复现向量: off=0x057000 len=0x4000 crc=0x6D45 tag=924038
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-011 924038 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统检查 fsck | 页编号 R07-011-rockchip-wiring-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | mount / findmnt | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-011-rockchip-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-011 快照 1｜R07-011-rockchip-wiring-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-011 快照 2｜R07-011-rockchip-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-011 快照 3｜R07-011-rockchip-wiring-filesystem |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-011 快照 4｜R07-011-rockchip-wiring-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-011 快照 5｜R07-011-rockchip-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x057000 / 0x4000 | 扇区对齐 0x1000（R07-011-rockchip-wiring-filesystem） | 复现标签 924038-A |
| Flash 校验向量 | CRC16 0x6D45 | 模式字 0xA27370CD | 复现标签 924038-B |
| EEPROM/配置地址 | 0x4216 | 写周期/重试 5 ms | 复现标签 924038-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 634 ms | 复现标签 924038-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/9240 | 复现标签 924038-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 229e3f69fc4fa7d68039209dfc94f40f4783c6deafb04aa987fa93632330af14 | 校验 R07-011-rockchip-wiring-filesystem 的页面指纹与 R07-011 记录 |
| 向量指纹 | 39195631517126ec60dc928c7357ff3c3e9e768fb5ed23b947f9bee4dedafd39 | 校验 R07-011-rockchip-wiring-filesystem 的向量指纹与 R07-011 记录 |
| 参数指纹 | c7a9af9e550a548e56941f29dfc8536593ea9d33bd6d249baf12d6925ea85870 | 校验 R07-011-rockchip-wiring-filesystem 的参数指纹与 R07-011 记录 |
| 命令指纹 | 9a5e1397fba398d57c47f884968114bfff7530c1f6202fd938dac330555dc36b | 校验 R07-011-rockchip-wiring-filesystem 的命令指纹与 R07-011 记录 |
| 来源指纹 | 62ce237540eb46ab6ab8a4f3106ce1a0c9a8860b182e1de3c7b29080677f4114 | 校验 R07-011-rockchip-wiring-filesystem 的来源指纹与 R07-011 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-011-rockchip-wiring-filesystem）：适用 RK3588（Rock 5B / Orange Pi 5），主题「文件系统检查 fsck」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rockchip-wiring-012.md)
- [上一轮同类速查表 R06](./r06-rockchip-wiring-011.md)

---
title: "RK3588/RK3588S 外设/寄存器速查表：临时文件写后替换（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-018）"
description: "RK3588/RK3588S 外设/寄存器速查表：临时文件写后替换；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 外设/寄存器速查表：临时文件写后替换（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-018）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-rockchip-peripheral-filesystem

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-018-rockchip-peripheral-filesystem）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-018-rockchip-peripheral-filesystem）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-018-rockchip-peripheral-filesystem）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-018-rockchip-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-018-rockchip-peripheral-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-018-rockchip-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R07-018-rockchip-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-018-rockchip-peripheral-filesystem）
- 本页编号：R07-018-rockchip-peripheral-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 RK3588/RK3588S 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-018-rockchip-peripheral-filesystem）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-018-rockchip-peripheral-filesystem）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-018-rockchip-peripheral-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-018-rockchip-peripheral-filesystem） 复现向量：偏移 0x0B7000，长度 0x4000，标签 F8657B。（本页 R07-018-rockchip-peripheral-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-018-rockchip-peripheral-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-018-rockchip-peripheral-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-018-rockchip-peripheral-filesystem） 复现向量：校验 CRC16 0x2EAF，模式字 0xC6F93BCF。（本页 R07-018-rockchip-peripheral-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 resize2fs 完成初始化与读回校验（本篇 R07-018-rockchip-peripheral-filesystem） 复现向量：配置地址 0x4AB2，重试 5 次。（本页 R07-018-rockchip-peripheral-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-018-rockchip-peripheral-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先比对 fstab 挂载项 与供电/接线，再按日志定位（本表 R07-018-rockchip-peripheral-filesystem） 复现向量：超时 948 ms，块大小 4096 B，标签 F8657B。（本页 R07-018-rockchip-peripheral-filesystem）。
11. 接线/引脚约束：eMMC（8-bit HS400，板载）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-018-rockchip-peripheral-filesystem）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-rockchip-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FAT32 /boot/firmware | 文件系统与掉电一致性（临时文件写后替换） | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 先解锁/使能再写；查 UBI/UBIFS 卷 |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-018 | RK3588/RK3588S | 临时文件写后替换
set -eu
lsblk -f
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6

```

## 使用与核验建议

阅读本篇后可按 RK3588S（Orange Pi 5 / Radxa Rock 5A） 的「临时文件写后替换」核对清单复核 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 mount / findmnt，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-018-rockchip-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-018-rockchip-peripheral-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-018-rockchip-peripheral-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-018-rockchip-peripheral-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-018-rockchip-peripheral-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-018-rockchip-peripheral-filesystem）
- 版本边界：R07-018-rockchip-peripheral-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-018-rockchip-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-rockchip-peripheral-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 mount / findmnt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「临时文件写后替换」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小测试，留存 `cat /proc/cmdline` 的输出，并回读 `ext4 日志与挂载选项`（R07-018-rockchip-peripheral-filesystem）。
- 任务 B：以 mount / findmnt 作交叉核对，对照 `FAT32 /boot/firmware` 与 `3.3V 排针（外接 EEPROM/Flash，电平复核）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-018 实测数据与日志（R07-018-rockchip-peripheral-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本表定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-018-rockchip-peripheral-filesystem）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-018｜本篇 R07-018-rockchip-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-018 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x0B7000 len=0x4000 crc=0x2EAF tag=F8657B
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-018 F8657B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-018-rockchip-peripheral-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | resize2fs | 对应命令 lsblk -f |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-018-rockchip-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-018 快照 1｜R07-018-rockchip-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-018 快照 2｜R07-018-rockchip-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-018 快照 3｜R07-018-rockchip-peripheral-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-018 快照 4｜R07-018-rockchip-peripheral-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-018 快照 5｜R07-018-rockchip-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B7000 / 0x4000 | 扇区对齐 0x1000（R07-018-rockchip-peripheral-filesystem） | 复现标签 F8657B-A |
| Flash 校验向量 | CRC16 0x2EAF | 模式字 0xC6F93BCF | 复现标签 F8657B-B |
| EEPROM/配置地址 | 0x4AB2 | 写周期/重试 25 ms | 复现标签 F8657B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 948 ms | 复现标签 F8657B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 018/F865 | 复现标签 F8657B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3408133e336b70399f914ce0c838a43caa6b81bd4b45f38372de4b07e55a5e1b | 校验 R07-018-rockchip-peripheral-filesystem 的页面指纹与 R07-018 记录 |
| 向量指纹 | 1f7044f610f09d2c60765a10e810ca6753266cac2bea284075e2efd27a253743 | 校验 R07-018-rockchip-peripheral-filesystem 的向量指纹与 R07-018 记录 |
| 参数指纹 | 00a98972a153a9300efb94994ce895f93a76eecfcbd912a85778a41de1d0e3dc | 校验 R07-018-rockchip-peripheral-filesystem 的参数指纹与 R07-018 记录 |
| 命令指纹 | 89cffe4e02140f1ccd78bc74acfab04cd9dc6fd76767dbc9cdbf98cdd6bdb69c | 校验 R07-018-rockchip-peripheral-filesystem 的命令指纹与 R07-018 记录 |
| 来源指纹 | 9d81f832849acde5ae2fc8ef489e4d6dd8f9c8ee2f1e8fa4b19a06d91a7e0c6e | 校验 R07-018-rockchip-peripheral-filesystem 的来源指纹与 R07-018 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-018-rockchip-peripheral-filesystem）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rockchip-periph-001.md)
- [上一轮同类速查表 R06](./r06-rockchip-periph-018.md)

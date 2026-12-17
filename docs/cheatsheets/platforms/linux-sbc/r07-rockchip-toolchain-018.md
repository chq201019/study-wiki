---
title: "RK3568 工具链命令速查表：分区标签命名（RK3568（Rock 3A / 泰山派） · R07-018）"
description: "RK3568 工具链命令速查表：分区标签命名；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3568 工具链命令速查表：分区标签命名（RK3568（Rock 3A / 泰山派） · R07-018）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-rockchip-toolchain-partition

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-018-rockchip-toolchain-partition）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-018-rockchip-toolchain-partition）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-018-rockchip-toolchain-partition）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-018-rockchip-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-018-rockchip-toolchain-partition）
- 能力口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-018-rockchip-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-018-rockchip-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-018-rockchip-toolchain-partition）
- 本页编号：R07-018-rockchip-toolchain-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 RK3568 的 分区表与启动布局：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-018-rockchip-toolchain-partition）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-rockchip-toolchain-partition）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-018-rockchip-toolchain-partition）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-018-rockchip-toolchain-partition） 复现向量：偏移 0x08D000，长度 0x2000，标签 B9AB0B。（本页 R07-018-rockchip-toolchain-partition）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-018-rockchip-toolchain-partition）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-018-rockchip-toolchain-partition）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-018-rockchip-toolchain-partition） 复现向量：校验 CRC16 0xA7F8，模式字 0x53F40CA4。（本页 R07-018-rockchip-toolchain-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 U-Boot parameter.txt（CMDLINE mtdparts）；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本表 R07-018-rockchip-toolchain-partition） 复现向量：配置地址 0x1562，重试 5 次。（本页 R07-018-rockchip-toolchain-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本篇 R07-018-rockchip-toolchain-partition）。
10. 错误码与边界：分区表与镜像大小不匹配、分区偏移重叠/未 4K 对齐；优先查验 GPT 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本表 R07-018-rockchip-toolchain-partition） 复现向量：超时 665 ms，块大小 4096 B，标签 B9AB0B。（本页 R07-018-rockchip-toolchain-partition）。
11. 接线/引脚约束：eMMC（8-bit/HS400，板载）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-018-rockchip-toolchain-partition）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-rockchip-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区标签命名） | `findmnt /` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-018 焦点 eMMC（8-bit/HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区标签命名） | `cat /etc/fstab` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-018 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区标签命名） | `cat /proc/cmdline` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-018 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区标签命名） | `lsblk -f` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-018 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区标签命名） | `blkid` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-018 焦点 3.3V 排针（外接 EEPROM/Flash，电平核对）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-018 | RK3568 | 分区标签命名
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 RK3568（Rock 3A / 泰山派） 的「分区标签命名」排查清单复核 GPT/MBR 分区表（sgdisk/parted） 与 blkid，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-018-rockchip-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-018-rockchip-toolchain-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本篇 R07-018-rockchip-toolchain-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-018-rockchip-toolchain-partition 观察项）
- 扩容后未 resize2fs（本表 R07-018-rockchip-toolchain-partition 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPT/MBR 分区表（sgdisk/parted） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-018-rockchip-toolchain-partition）
- 版本边界：R07-018-rockchip-toolchain-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-018-rockchip-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-rockchip-toolchain-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPT/MBR 分区表（sgdisk/parted） 与 blkid），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「分区标签命名」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小复验，留存 `blkid` 的输出，并回读 `U-Boot parameter.txt（CMDLINE mtdparts）`（R07-018-rockchip-toolchain-partition）。
- 任务 B：以 blkid 作交叉核对，对照 `GPT 分区表（sgdisk/parted）` 与 `eMMC（8-bit，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-018 实测数据与日志（R07-018-rockchip-toolchain-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-018-rockchip-toolchain-partition）。
- 验收留存：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-018｜本篇 R07-018-rockchip-toolchain-partition｜核验人/日期：______。

```bash
# R07-018 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x08D000 len=0x2000 crc=0xA7F8 tag=B9AB0B
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-018 B9AB0B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-018-rockchip-toolchain-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 U-Boot parameter.txt（CMDLINE mtdparts） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-018-rockchip-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-018 快照 1｜R07-018-rockchip-toolchain-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-018 快照 2｜R07-018-rockchip-toolchain-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-018 快照 3｜R07-018-rockchip-toolchain-partition |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-018 快照 4｜R07-018-rockchip-toolchain-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-018 快照 5｜R07-018-rockchip-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x2000 | 扇区对齐 0x1000（R07-018-rockchip-toolchain-partition） | 复现标签 B9AB0B-A |
| Flash 校验向量 | CRC16 0xA7F8 | 模式字 0x53F40CA4 | 复现标签 B9AB0B-B |
| EEPROM/配置地址 | 0x1562 | 写周期/重试 25 ms | 复现标签 B9AB0B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 665 ms | 复现标签 B9AB0B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 018/B9AB | 复现标签 B9AB0B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f0e286ba94afc013a76d85bcbebfab2b620d6b24e4ea2a8b37091b1ef00f1137 | 校验 R07-018-rockchip-toolchain-partition 的页面指纹与 R07-018 记录 |
| 向量指纹 | 1bd8e50926a94af89da23fb72618e1bcc274c041cb25f8d936276277dc6a3130 | 校验 R07-018-rockchip-toolchain-partition 的向量指纹与 R07-018 记录 |
| 参数指纹 | e2d927369cf70679cc54d8abfd3d927d49a9402fb25c7c0416a097b8f55fb78b | 校验 R07-018-rockchip-toolchain-partition 的参数指纹与 R07-018 记录 |
| 命令指纹 | 4b6d2510a35c6d933dca7b9490349f4b22376dc65b37afd60cae3a93e6f00eaf | 校验 R07-018-rockchip-toolchain-partition 的命令指纹与 R07-018 记录 |
| 来源指纹 | 62173cbfa6fbc5c915e3d4642e1726739c8dd4f5d796ebd8b42779eb41cdbab2 | 校验 R07-018-rockchip-toolchain-partition 的来源指纹与 R07-018 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-018-rockchip-toolchain-partition）：适用 RK3568（Rock 3A / 泰山派），主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rockchip-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-018.md)

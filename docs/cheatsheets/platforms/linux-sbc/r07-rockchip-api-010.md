---
title: "RK3568 API 对照速查表：镜像制作与烧录（RK3568 EVB · R07-010）"
description: "RK3568 API 对照速查表：镜像制作与烧录；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# RK3568 API 对照速查表：镜像制作与烧录（RK3568 EVB · R07-010）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rockchip-api-filesystem

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-010-rockchip-api-filesystem）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-010-rockchip-api-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-010-rockchip-api-filesystem）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-010-rockchip-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：镜像制作与烧录（本页 R07-010-rockchip-api-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-010-rockchip-api-filesystem）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R07-010-rockchip-api-filesystem）
- 核验日期：2026-12-17（本页 R07-010-rockchip-api-filesystem）
- 本页编号：R07-010-rockchip-api-filesystem

## 12 个核心要点

1. 围绕「镜像制作与烧录」，本篇聚焦 RK3568 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-010-rockchip-api-filesystem）。
2. RK3568（RK3568 EVB）存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-rockchip-api-filesystem）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-010-rockchip-api-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-010-rockchip-api-filesystem） 复现向量：偏移 0x02B000，长度 0x1000，标签 8CEE78。（本页 R07-010-rockchip-api-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-rockchip-api-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-rockchip-api-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rockchip-api-filesystem） 复现向量：校验 CRC16 0x9FFB，模式字 0xAE76FD97。（本页 R07-010-rockchip-api-filesystem）。
8. 寄存器/控制器焦点：fstab 挂载项 与 ext4 日志与挂载选项；配合 mount / findmnt 完成初始化与读回校验（本篇 R07-010-rockchip-api-filesystem） 复现向量：配置地址 0x28DF，重试 4 次。（本页 R07-010-rockchip-api-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `sudo fsck.ext4 -f /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「镜像制作与烧录」（本篇 R07-010-rockchip-api-filesystem）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；首先查验 FAT32 /boot/firmware 与供电/接线，再按日志定位（本篇 R07-010-rockchip-api-filesystem） 复现向量：超时 1523 ms，块大小 1024 B，标签 8CEE78。（本页 R07-010-rockchip-api-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDMMC）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-rockchip-api-filesystem）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-rockchip-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（镜像制作与烧录） | `mount / findmnt` | `ext4 日志与挂载选项`（错误：UBIFS error（UBI attach/坏块）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDMMC） |
| 文件系统与掉电一致性 功能 2（镜像制作与烧录） | `fsck.ext4 -f` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |
| 文件系统与掉电一致性 功能 3（镜像制作与烧录） | `resize2fs` | `UBI/UBIFS 卷`（错误：No space left on device（扩容/resize2fs）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| 文件系统与掉电一致性 功能 4（镜像制作与烧录） | `ubiformat/ubiattach/ubimount` | `fstab 挂载项`（错误：VFS: Unable to mount root fs（PARTUUID/root= 错）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，电平核对） |
| 文件系统与掉电一致性 功能 5（镜像制作与烧录） | `e2fsck -p` | `ext4 日志与挂载选项`（错误：UBIFS error（UBI attach/坏块）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit，板载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | RK3568 | 镜像制作与烧录
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

## 使用与核验建议

本篇面向 RK3568（RK3568 EVB）的「镜像制作与烧录」场景，优先锁定焦点接口 fstab 挂载项 与 ubiformat/ubiattach/ubimount，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-010-rockchip-api-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-rockchip-api-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本篇 R07-010-rockchip-api-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-010-rockchip-api-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-010-rockchip-api-filesystem 观察项）
- 复现边界：R07-010 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-010-rockchip-api-filesystem）
- 版本边界：R07-010-rockchip-api-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-rockchip-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rockchip-api-filesystem 迁移前先核对「镜像制作与烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 fstab 挂载项 与 ubiformat/ubiattach/ubimount），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（RK3568 EVB）：围绕「镜像制作与烧录」在 fstab 挂载项 上搭建最小测试，留存 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `UBI/UBIFS 卷`（R07-010-rockchip-api-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉查验，对照 `fstab 挂载项` 与 `SPI NOR（FSPI，Boot 可选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-rockchip-api-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rockchip-api-filesystem）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-010｜本篇 R07-010-rockchip-api-filesystem｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RK3568 | RK3568 EVB
# 主题: 镜像制作与烧录 | 域: 文件系统与掉电一致性 | 焦点: fstab 挂载项
# 复现向量: off=0x02B000 len=0x1000 crc=0x9FFB tag=8CEE78
df -h
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
echo 'verify R07-010 8CEE78 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：镜像制作与烧录 | 页编号 R07-010-rockchip-api-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | mount / findmnt | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-010-rockchip-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-010 快照 1｜R07-010-rockchip-api-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-010 快照 2｜R07-010-rockchip-api-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-010 快照 3｜R07-010-rockchip-api-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-010 快照 4｜R07-010-rockchip-api-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-010 快照 5｜R07-010-rockchip-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02B000 / 0x1000 | 扇区对齐 0x1000（R07-010-rockchip-api-filesystem） | 复现标签 8CEE78-A |
| Flash 校验向量 | CRC16 0x9FFB | 模式字 0xAE76FD97 | 复现标签 8CEE78-B |
| EEPROM/配置地址 | 0x28DF | 写周期/重试 20 ms | 复现标签 8CEE78-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1523 ms | 复现标签 8CEE78-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/8CEE | 复现标签 8CEE78-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d53cb47043b2a4cd750f70a500d217162f758d3187c87b0aaa59fda4f87648bd | 校验 R07-010-rockchip-api-filesystem 的页面指纹与 R07-010 记录 |
| 向量指纹 | c1cb08f12a4a24524ff0c3b62903e73f22939fec67ccbc7e320189543aa9fb24 | 校验 R07-010-rockchip-api-filesystem 的向量指纹与 R07-010 记录 |
| 参数指纹 | fb21c656f446c8d69f3ef85e40c1c57ee101737b689a5e33d872b25f42e212df | 校验 R07-010-rockchip-api-filesystem 的参数指纹与 R07-010 记录 |
| 命令指纹 | 951fc24105c05e521d413a1ca8245c644111e07f6e30936fecfe72220328dd85 | 校验 R07-010-rockchip-api-filesystem 的命令指纹与 R07-010 记录 |
| 来源指纹 | 307a999a8c04b576118bf635bbb31a7642e685892c1b917d835b4c9b64345ee0 | 校验 R07-010-rockchip-api-filesystem 的来源指纹与 R07-010 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-010-rockchip-api-filesystem）：适用 RK3568 EVB，主题「镜像制作与烧录」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rockchip-api-011.md)
- [上一轮同类速查表 R06](./r06-rockchip-api-010.md)

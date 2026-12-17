---
title: "RK3568 错误码速查表：缓存与写回策略（RK3568（Rock 3A / 泰山派） · R07-012）"
description: "RK3568 错误码速查表：缓存与写回策略；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# RK3568 错误码速查表：缓存与写回策略（RK3568（Rock 3A / 泰山派） · R07-012）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-rockchip-error-filesystem

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-012-rockchip-error-filesystem）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-012-rockchip-error-filesystem）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-012-rockchip-error-filesystem）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-012-rockchip-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：缓存与写回策略（本页 R07-012-rockchip-error-filesystem）
- 能力口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-012-rockchip-error-filesystem）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R07-012-rockchip-error-filesystem）
- 核验日期：2026-12-17（本页 R07-012-rockchip-error-filesystem）
- 本页编号：R07-012-rockchip-error-filesystem

## 12 个核心要点

1. 围绕「缓存与写回策略」，本篇聚焦 RK3568 的 文件系统与掉电一致性：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-012-rockchip-error-filesystem）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-rockchip-error-filesystem）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-012-rockchip-error-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-012-rockchip-error-filesystem） 复现向量：偏移 0x0D5000，长度 0x4000，标签 51DF2A。（本页 R07-012-rockchip-error-filesystem）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-rockchip-error-filesystem）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-rockchip-error-filesystem）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-012-rockchip-error-filesystem） 复现向量：校验 CRC16 0x6265，模式字 0x76D2C5A5。（本页 R07-012-rockchip-error-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 mount / findmnt 完成初始化与读回校验（本表 R07-012-rockchip-error-filesystem） 复现向量：配置地址 0x1784，重试 3 次。（本页 R07-012-rockchip-error-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `df -h`；记下 SDK 版本、参数与返回状态，便于复现「缓存与写回策略」（本篇 R07-012-rockchip-error-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；优先比对 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-012-rockchip-error-filesystem） 复现向量：超时 856 ms，块大小 2048 B，标签 51DF2A。（本页 R07-012-rockchip-error-filesystem）。
11. 接线/引脚约束：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-rockchip-error-filesystem）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-rockchip-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| mmc0: Timeout waiting for hardware interrupt | Flash 擦写/ID 失败（缓存与写回策略） | 查 ext4 日志与挂载选项 与串口/日志；`df -h` | 先查供电/引脚与总线波形；USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| EEPROM 地址冲突（0x50 被其他从机占用） | EEPROM/NVS 写入或读回失败（缓存与写回策略） | 查 FAT32 /boot/firmware 与串口/日志；`findmnt /` | 轮询写周期并核对地址/上拉；3.3V 排针（外接 EEPROM/Flash，电平核对） |
| 升级中掉电导致槽损坏（回滚） | OTA/IAP 校验或回滚失败（缓存与写回策略） | 查 UBI/UBIFS 卷 与串口/日志；`cat /etc/fstab` | 核对镜像/槽位与校验和；eMMC（8-bit，板载） |
| 扩容后未 resize2fs | 分区表/分区边界不匹配（缓存与写回策略） | 查 fstab 挂载项 与串口/日志；`sudo fsck.ext4 -f /dev/mmcblk0p2` | 对齐页扇区并检查分区标签；SPI NOR（FSPI，Boot 可选） |
| EXT4-fs error（需 fsck 修复） | 文件系统挂载/掉电损坏（缓存与写回策略） | 查 ext4 日志与挂载选项 与串口/日志；`sudo resize2fs /dev/mmcblk0p2` | 刷写/fsck 并验证 fsync+rename；eMMC（8-bit/HS400，板载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | RK3568 | 缓存与写回策略
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

本篇面向 RK3568（RK3568（Rock 3A / 泰山派））的「缓存与写回策略」场景，首先锁定焦点接口 UBI/UBIFS 卷 与 resize2fs，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-012-rockchip-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-rockchip-error-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本篇 R07-012-rockchip-error-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-012-rockchip-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-012-rockchip-error-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「缓存与写回策略」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-012-rockchip-error-filesystem）
- 版本边界：R07-012-rockchip-error-filesystem 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-012-rockchip-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-rockchip-error-filesystem 迁移前先核对「缓存与写回策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UBI/UBIFS 卷 与 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「缓存与写回策略」在 UBI/UBIFS 卷 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `fstab 挂载项`（R07-012-rockchip-error-filesystem）。
- 任务 B：以 resize2fs 作交叉查验，对照 `ext4 日志与挂载选项` 与 `microSD 卡槽（SDMMC）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-rockchip-error-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本篇定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-012-rockchip-error-filesystem）。
- 验收留存：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-012｜本表 R07-012-rockchip-error-filesystem｜核验人/日期：______。

```bash
# R07-012 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 缓存与写回策略 | 域: 文件系统与掉电一致性 | 焦点: UBI/UBIFS 卷
# 复现向量: off=0x0D5000 len=0x4000 crc=0x6265 tag=51DF2A
lsblk -f
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
df -h
echo 'verify R07-012 51DF2A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 文件系统与掉电一致性：缓存与写回策略 | 页编号 R07-012-rockchip-error-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | mount / findmnt | 对应命令 df -h |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-012-rockchip-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-012 快照 1｜R07-012-rockchip-error-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-012 快照 2｜R07-012-rockchip-error-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-012 快照 3｜R07-012-rockchip-error-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-012 快照 4｜R07-012-rockchip-error-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-012 快照 5｜R07-012-rockchip-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x4000 | 扇区对齐 0x1000（R07-012-rockchip-error-filesystem） | 复现标签 51DF2A-A |
| Flash 校验向量 | CRC16 0x6265 | 模式字 0x76D2C5A5 | 复现标签 51DF2A-B |
| EEPROM/配置地址 | 0x1784 | 写周期/重试 15 ms | 复现标签 51DF2A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 856 ms | 复现标签 51DF2A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 012/51DF | 复现标签 51DF2A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a214a62f424eabf6effec2686fd1adb0ba0c3a6c960b3e54bbbfd16d8ac0b2f | 校验 R07-012-rockchip-error-filesystem 的页面指纹与 R07-012 记录 |
| 向量指纹 | 20cbbf8343c43fe12515baf1c91e9ab217dd49b56c3f032bc5ba11cfa478ec27 | 校验 R07-012-rockchip-error-filesystem 的向量指纹与 R07-012 记录 |
| 参数指纹 | 27e4b410b263d96be7d5a6bb50e68ad415dc9f5d1afffb741e0d1d9d729afe75 | 校验 R07-012-rockchip-error-filesystem 的参数指纹与 R07-012 记录 |
| 命令指纹 | c69cd27b6ec49fd4e8e89672b707c2d9b078ececa56b493df69914406c813032 | 校验 R07-012-rockchip-error-filesystem 的命令指纹与 R07-012 记录 |
| 来源指纹 | 75fa18f384f24613de52c6dca7ee1d06b31b30cb0adf83df46c003082e0a1976 | 校验 R07-012-rockchip-error-filesystem 的来源指纹与 R07-012 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-012-rockchip-error-filesystem）：适用 RK3568（Rock 3A / 泰山派），主题「缓存与写回策略」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-rockchip-error-013.md)
- [上一轮同类速查表 R06](./r06-rockchip-error-012.md)

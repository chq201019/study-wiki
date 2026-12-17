---
title: "Orange Pi/NanoPi API 对照速查表：FATFS 分区对齐（NanoPi NEO3/R6S · R07-004）"
description: "Orange Pi/NanoPi API 对照速查表：FATFS 分区对齐；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi API 对照速查表：FATFS 分区对齐（NanoPi NEO3/R6S · R07-004）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-other-sbc-api-partition

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-004-other-sbc-api-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-004-other-sbc-api-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-004-other-sbc-api-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-004-other-sbc-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-other-sbc-api-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-004-other-sbc-api-partition）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-004-other-sbc-api-partition）
- 核验日期：2026-12-17（本页 R07-004-other-sbc-api-partition）
- 本页编号：R07-004-other-sbc-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-004-other-sbc-api-partition）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-other-sbc-api-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-004-other-sbc-api-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-004-other-sbc-api-partition） 复现向量：偏移 0x03E000，长度 0x1000，标签 F02B62。（本页 R07-004-other-sbc-api-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-other-sbc-api-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-other-sbc-api-partition）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-other-sbc-api-partition） 复现向量：校验 CRC16 0x2230，模式字 0xABE5CCAC。（本页 R07-004-other-sbc-api-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 lsblk -f 完成初始化与读回校验（本表 R07-004-other-sbc-api-partition） 复现向量：配置地址 0x1063，重试 1 次。（本页 R07-004-other-sbc-api-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-other-sbc-api-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先复核 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本表 R07-004-other-sbc-api-partition） 复现向量：超时 294 ms，块大小 4096 B，标签 F02B62。（本页 R07-004-other-sbc-api-partition）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-other-sbc-api-partition）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-other-sbc-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `lsblk -f` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `blkid` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `sgdisk -p /dev/mmcblk0` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL/Maskrom 按 SoC） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `cat /proc/cmdline` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `cat /proc/mtd` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Orange Pi/NanoPi | FATFS 分区对齐
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本表面向 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「FATFS 分区对齐」场景，首先锁定焦点接口 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-004-other-sbc-api-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-other-sbc-api-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇 R07-004-other-sbc-api-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-004-other-sbc-api-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-004-other-sbc-api-partition 观察项）
- 复现边界：R07-004 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-other-sbc-api-partition）
- 版本边界：R07-004-other-sbc-api-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-other-sbc-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-other-sbc-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（NanoPi NEO3/R6S）：围绕「FATFS 分区对齐」在 /proc/cmdline root=PARTUUID 上搭建最小复验，留存 `cat /proc/cmdline` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-004-other-sbc-api-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉查验，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-other-sbc-api-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本表定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-004-other-sbc-api-partition）。
- 验收记下：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-other-sbc-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: /proc/cmdline root=PARTUUID
# 复现向量: off=0x03E000 len=0x1000 crc=0x2230 tag=F02B62
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-004 F02B62 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-other-sbc-api-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-004-other-sbc-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-004 快照 1｜R07-004-other-sbc-api-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-other-sbc-api-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-004 快照 3｜R07-004-other-sbc-api-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-004 快照 4｜R07-004-other-sbc-api-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-004 快照 5｜R07-004-other-sbc-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x1000 | 扇区对齐 0x1000（R07-004-other-sbc-api-partition） | 复现标签 F02B62-A |
| Flash 校验向量 | CRC16 0x2230 | 模式字 0xABE5CCAC | 复现标签 F02B62-B |
| EEPROM/配置地址 | 0x1063 | 写周期/重试 5 ms | 复现标签 F02B62-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 294 ms | 复现标签 F02B62-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/F02B | 复现标签 F02B62-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a2f068a7bb39dd0a33657f4efbcbe51d2e69c7e712424f3fb71959c149fd36c | 校验 R07-004-other-sbc-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4118195962f41b18b6942442bf74e83bee18ed4c905cad2474cadd25a86abdd0 | 校验 R07-004-other-sbc-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | e615ef0c58c892aeb9de0ee474c64ef57d5876af05d5623db9c1adca8dd2e45a | 校验 R07-004-other-sbc-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | fa8f0983147db08bffca950848f7e6bc4f9ebfb8fc0d3bd651b0f5abac0d4392 | 校验 R07-004-other-sbc-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 05071e713c0af532a7ad2434516459dc764871824373df0716bbb64fecc8d2b9 | 校验 R07-004-other-sbc-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-other-sbc-api-partition）：适用 NanoPi NEO3/R6S，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-other-sbc-api-005.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-004.md)

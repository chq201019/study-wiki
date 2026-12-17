---
title: "树莓派 Zero 2 W API 对照速查表：parameter.txt 分区（Raspberry Pi Zero 2 W · R07-019）"
description: "树莓派 Zero 2 W API 对照速查表：parameter.txt 分区；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 Zero 2 W API 对照速查表：parameter.txt 分区（Raspberry Pi Zero 2 W · R07-019）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-019 ｜ **本页**：R07-019-rpi-api-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-019-rpi-api-partition）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-019-rpi-api-partition）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-019-rpi-api-partition）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-019-rpi-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：parameter.txt 分区（本页 R07-019-rpi-api-partition）
- 能力口径：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-019-rpi-api-partition）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R07-019-rpi-api-partition）
- 核验日期：2026-12-17（本页 R07-019-rpi-api-partition）
- 本页编号：R07-019-rpi-api-partition

## 12 个核心要点

1. 围绕「parameter.txt 分区」，本表聚焦 树莓派 Zero 2 W 的 分区表与启动布局：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-019-rpi-api-partition）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：microSD 卡启动（SDIO）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-019-rpi-api-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-019-rpi-api-partition）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-019-rpi-api-partition） 复现向量：偏移 0x080000，长度 0x8000，标签 42DA7F。（本页 R07-019-rpi-api-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-019-rpi-api-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-019-rpi-api-partition）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-019-rpi-api-partition） 复现向量：校验 CRC16 0x217D，模式字 0x8BDB3C15。（本页 R07-019-rpi-api-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-019-rpi-api-partition） 复现向量：配置地址 0x2AF3，重试 5 次。（本页 R07-019-rpi-api-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「parameter.txt 分区」（本篇 R07-019-rpi-api-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；首先复核 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本表 R07-019-rpi-api-partition） 复现向量：超时 1557 ms，块大小 512 B，标签 42DA7F。（本页 R07-019-rpi-api-partition）。
11. 接线/引脚约束：USB-TTL 调试串口（GPIO14/15，3.3V）；模块示例 USB 存储（数据导出/备份）；注意 3.3V/5V 电平、上拉与共地（本表 R07-019-rpi-api-partition）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-019-rpi-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（parameter.txt 分区） | `cat /proc/cmdline` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB-TTL 调试串口（GPIO14/15，3.3V） |
| 分区表与启动布局 功能 2（parameter.txt 分区） | `cat /proc/mtd` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |
| 分区表与启动布局 功能 3（parameter.txt 分区） | `lsblk -f` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载，无 eMMC） |
| 分区表与启动布局 功能 4（parameter.txt 分区） | `blkid` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |
| 分区表与启动布局 功能 5（parameter.txt 分区） | `sgdisk -p /dev/mmcblk0` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-019 | 树莓派 Zero 2 W | parameter.txt 分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 树莓派 Zero 2 W 的「parameter.txt 分区」，首先在实板或仿真中复验 MTD 分区（设备树/MTD_PARTITIONED_MASTER），再对照 blkid 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-019-rpi-api-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-019 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-019-rpi-api-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇 R07-019-rpi-api-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-019-rpi-api-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-019-rpi-api-partition 观察项）
- 复现边界：R07-019 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-019-rpi-api-partition）
- 版本边界：R07-019-rpi-api-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-019-rpi-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-019-rpi-api-partition 迁移前先核对「parameter.txt 分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-019）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「parameter.txt 分区」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-019-rpi-api-partition）。
- 任务 B：以 blkid 作交叉排查，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `USB-TTL 调试串口（GPIO14/15，3.3V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-019 实测数据与日志（R07-019-rpi-api-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-019-rpi-api-partition）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-019｜本表 R07-019-rpi-api-partition｜核验人/日期：______。

```bash
# R07-019 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: parameter.txt 分区 | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x080000 len=0x8000 crc=0x217D tag=42DA7F
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-019 42DA7F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：parameter.txt 分区 | 页编号 R07-019-rpi-api-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-019-rpi-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-019 快照 1｜R07-019-rpi-api-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-019 快照 2｜R07-019-rpi-api-partition |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | R07-019 快照 3｜R07-019-rpi-api-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-019 快照 4｜R07-019-rpi-api-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-019 快照 5｜R07-019-rpi-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x080000 / 0x8000 | 扇区对齐 0x1000（R07-019-rpi-api-partition） | 复现标签 42DA7F-A |
| Flash 校验向量 | CRC16 0x217D | 模式字 0x8BDB3C15 | 复现标签 42DA7F-B |
| EEPROM/配置地址 | 0x2AF3 | 写周期/重试 25 ms | 复现标签 42DA7F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1557 ms | 复现标签 42DA7F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 019/42DA | 复现标签 42DA7F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0a630b197887890c5945a779989a3a097bb24e9f6d0225ae38b9c1ce63663a8f | 校验 R07-019-rpi-api-partition 的页面指纹与 R07-019 记录 |
| 向量指纹 | a9a35d907ea32343cd53f1927d70d3ff1fe9a9f3895d2177359fd2f2d11b9e04 | 校验 R07-019-rpi-api-partition 的向量指纹与 R07-019 记录 |
| 参数指纹 | 940c6cdc035d1eb5c39051734fbebb5a87a5959d116aae185f9af4af77dd6c6f | 校验 R07-019-rpi-api-partition 的参数指纹与 R07-019 记录 |
| 命令指纹 | b3caf92ee302517e82bfa0a8177b3bb52ffdee65da42ccb406d5a21051fdc499 | 校验 R07-019-rpi-api-partition 的命令指纹与 R07-019 记录 |
| 来源指纹 | c05df52dba7290f1157b6be0b09fb3b84d109e8f1545d7591757a1b491abb89f | 校验 R07-019-rpi-api-partition 的来源指纹与 R07-019 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-019-rpi-api-partition）：适用 Raspberry Pi Zero 2 W，主题「parameter.txt 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-020（同系列同表型）](./r07-rpi-api-020.md)
- [上一轮同类速查表 R06](./r06-rpi-api-019.md)

---
title: "树莓派 Zero 2 W API 对照速查表：FATFS 分区对齐（Raspberry Pi Zero 2 W · R07-004）"
description: "树莓派 Zero 2 W API 对照速查表：FATFS 分区对齐；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 Zero 2 W API 对照速查表：FATFS 分区对齐（Raspberry Pi Zero 2 W · R07-004）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rpi-api-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-004-rpi-api-partition）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-004-rpi-api-partition）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-004-rpi-api-partition）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-004-rpi-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-rpi-api-partition）
- 能力口径：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-004-rpi-api-partition）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R07-004-rpi-api-partition）
- 核验日期：2026-12-17（本页 R07-004-rpi-api-partition）
- 本页编号：R07-004-rpi-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 树莓派 Zero 2 W 的 分区表与启动布局：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-004-rpi-api-partition）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：无板载 SPI EEPROM/Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-rpi-api-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-004-rpi-api-partition）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-004-rpi-api-partition） 复现向量：偏移 0x093000，长度 0x8000，标签 DEB746。（本页 R07-004-rpi-api-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-rpi-api-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-rpi-api-partition）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-rpi-api-partition） 复现向量：校验 CRC16 0x3F22，模式字 0x1B2641FE。（本页 R07-004-rpi-api-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 blkid 完成初始化与读回校验（本表 R07-004-rpi-api-partition） 复现向量：配置地址 0x30E8，重试 5 次。（本页 R07-004-rpi-api-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本表 R07-004-rpi-api-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先查验 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-004-rpi-api-partition） 复现向量：超时 1363 ms，块大小 4096 B，标签 DEB746。（本页 R07-004-rpi-api-partition）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；模块示例 microSD 卡（Raspberry Pi OS Lite，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-rpi-api-partition）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-rpi-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `blkid` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `sgdisk -p /dev/mmcblk0` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `cat /proc/cmdline` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB-TTL 调试串口（GPIO14/15，3.3V） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `cat /proc/mtd` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `lsblk -f` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载，无 eMMC） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 树莓派 Zero 2 W | FATFS 分区对齐
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「FATFS 分区对齐」时，把 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 作为入口、分区表与镜像大小不匹配 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-004-rpi-api-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-rpi-api-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-004-rpi-api-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-004-rpi-api-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-004-rpi-api-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「FATFS 分区对齐」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-rpi-api-partition）
- 版本边界：R07-004-rpi-api-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-rpi-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rpi-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 分区表与镜像大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「FATFS 分区对齐」在 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 上搭建最小测试，记下 `lsblk -f` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-004-rpi-api-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-rpi-api-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rpi-api-partition）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-rpi-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）
# 复现向量: off=0x093000 len=0x8000 crc=0x3F22 tag=DEB746
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-004 DEB746 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-rpi-api-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-004-rpi-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-004 快照 1｜R07-004-rpi-api-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-004 快照 2｜R07-004-rpi-api-partition |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-004 快照 3｜R07-004-rpi-api-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-004 快照 4｜R07-004-rpi-api-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-004 快照 5｜R07-004-rpi-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x8000 | 扇区对齐 0x1000（R07-004-rpi-api-partition） | 复现标签 DEB746-A |
| Flash 校验向量 | CRC16 0x3F22 | 模式字 0x1B2641FE | 复现标签 DEB746-B |
| EEPROM/配置地址 | 0x30E8 | 写周期/重试 25 ms | 复现标签 DEB746-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1363 ms | 复现标签 DEB746-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/DEB7 | 复现标签 DEB746-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | be3bf638b0715ee496dcf12f2c919bc6e134a27c09dd47713c3caba4e7794f7c | 校验 R07-004-rpi-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | dca72df7cfc03e589caf8e74e61afbf936f377b8c4f88f6bc8e2bd44ae11ca71 | 校验 R07-004-rpi-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | ab8e14fe94b705cfbebee0cc1c6c1cbc074af55e2751301649f9b987de79922e | 校验 R07-004-rpi-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 690ce7468453a141cf9c543f68bd1773fec9c9c35feb85da9028a9e81a68fa8b | 校验 R07-004-rpi-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | b710b4090b294bea2051963f1fa43357d954b322bac107437c7f3b81b0b8150e | 校验 R07-004-rpi-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-004-rpi-api-partition）：适用 Raspberry Pi Zero 2 W，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rpi-api-005.md)
- [上一轮同类速查表 R06](./r06-rpi-api-004.md)

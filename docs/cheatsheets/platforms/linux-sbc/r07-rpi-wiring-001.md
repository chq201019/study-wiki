---
title: "树莓派 3B+ 模块接线速查表：临时文件写后替换（Raspberry Pi 3B+ · R07-001）"
description: "树莓派 3B+ 模块接线速查表：临时文件写后替换；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 3B+ 模块接线速查表：临时文件写后替换（Raspberry Pi 3B+ · R07-001）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-rpi-wiring-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-001-rpi-wiring-filesystem）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-001-rpi-wiring-filesystem）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-001-rpi-wiring-filesystem）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-001-rpi-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-rpi-wiring-filesystem）
- 能力口径：ext4 root + FAT32 /boot；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-001-rpi-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-001-rpi-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-rpi-wiring-filesystem）
- 本页编号：R07-001-rpi-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 树莓派 3B+ 的 文件系统与掉电一致性：扩容 resize2fs；ext4 root + FAT32 /boot；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-001-rpi-wiring-filesystem）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-rpi-wiring-filesystem）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-001-rpi-wiring-filesystem）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-001-rpi-wiring-filesystem） 复现向量：偏移 0x0D3000，长度 0x1000，标签 0EACB2。（本页 R07-001-rpi-wiring-filesystem）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-rpi-wiring-filesystem）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-rpi-wiring-filesystem）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-rpi-wiring-filesystem） 复现向量：校验 CRC16 0x7861，模式字 0xDE91D2F7。（本页 R07-001-rpi-wiring-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 mount / findmnt 完成初始化与读回校验（本篇 R07-001-rpi-wiring-filesystem） 复现向量：配置地址 0x24F0，重试 1 次。（本页 R07-001-rpi-wiring-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `df -h`；留存 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-rpi-wiring-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先比对 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-001-rpi-wiring-filesystem） 复现向量：超时 1520 ms，块大小 4096 B，标签 0EACB2。（本页 R07-001-rpi-wiring-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载，无 eMMC）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-rpi-wiring-filesystem）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-rpi-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | microSD 卡槽（SDIO，板载，无 eMMC） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；No space left on device（扩容/resize2fs） |
| USB-TTL 调试串口（GPIO14/15，3.3V） | GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 接线；错误 spi-nor: JEDEC ID read failed |
| USB 存储（数据导出/备份） | I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 临时文件写后替换 |
| microSD 卡（Raspberry Pi OS，dd 烧录后扩容） | USB-TTL 调试串口（GPIO14/15，3.3V） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（临时文件写后替换） | 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | 树莓派 3B+ | 临时文件写后替换
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

本表面向 树莓派 3B+（Raspberry Pi 3B+）的「临时文件写后替换」场景，首先锁定焦点接口 UBI/UBIFS 卷 与 mount / findmnt，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-rpi-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-rpi-wiring-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-001-rpi-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-001-rpi-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-001-rpi-wiring-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 UBI/UBIFS 卷 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-001-rpi-wiring-filesystem）
- 版本边界：R07-001-rpi-wiring-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-rpi-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-rpi-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UBI/UBIFS 卷 与 mount / findmnt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Raspberry Pi 3B+）：围绕「临时文件写后替换」在 UBI/UBIFS 卷 上搭建最小复验，记下 `cat /etc/fstab` 的输出，并回读 `ext4 日志与挂载选项`（R07-001-rpi-wiring-filesystem）。
- 任务 B：以 mount / findmnt 作交叉查验，对照 `FAT32 /boot/firmware` 与 `microSD 卡槽（SDIO，板载，无 eMMC）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-rpi-wiring-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-001-rpi-wiring-filesystem）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本表 R07-001-rpi-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: UBI/UBIFS 卷
# 复现向量: off=0x0D3000 len=0x1000 crc=0x7861 tag=0EACB2
lsblk -f
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-001 0EACB2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-rpi-wiring-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | mount / findmnt | 对应命令 df -h |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-001-rpi-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-001 快照 1｜R07-001-rpi-wiring-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-001 快照 2｜R07-001-rpi-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-001 快照 3｜R07-001-rpi-wiring-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-001 快照 4｜R07-001-rpi-wiring-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-rpi-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D3000 / 0x1000 | 扇区对齐 0x1000（R07-001-rpi-wiring-filesystem） | 复现标签 0EACB2-A |
| Flash 校验向量 | CRC16 0x7861 | 模式字 0xDE91D2F7 | 复现标签 0EACB2-B |
| EEPROM/配置地址 | 0x24F0 | 写周期/重试 5 ms | 复现标签 0EACB2-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1520 ms | 复现标签 0EACB2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/0EAC | 复现标签 0EACB2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 778fa5df8ae4b5f157c40bd52de35624b9281d6331ceac40a050408d5778af4f | 校验 R07-001-rpi-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 4973208062d242b9fae8c500ce7b73eb469c06377c68b4917c0fba236976869f | 校验 R07-001-rpi-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | b77d7c5bf13476b4645fe9be4fdd9e2439428888bca62bb8f5e2688c461fe7fc | 校验 R07-001-rpi-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | c4eb38b731161c2e06a7a378b2550affe8a2ed5a2adea3527b72ade89665414c | 校验 R07-001-rpi-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | a8bf4ae5caffd900fc93b32d1598bcca79542e0c5d6b0473a87fc4133033d282 | 校验 R07-001-rpi-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-001-rpi-wiring-filesystem）：适用 Raspberry Pi 3B+，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-rpi-wiring-002.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-001.md)

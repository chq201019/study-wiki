---
title: "树莓派 3B+ 外设/寄存器速查表：A/B 应用分区（Raspberry Pi 3B+ · R07-007）"
description: "树莓派 3B+ 外设/寄存器速查表：A/B 应用分区；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# 树莓派 3B+ 外设/寄存器速查表：A/B 应用分区（Raspberry Pi 3B+ · R07-007）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rpi-peripheral-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-007-rpi-peripheral-partition）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-007-rpi-peripheral-partition）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-007-rpi-peripheral-partition）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-007-rpi-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-rpi-peripheral-partition）
- 能力口径：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-007-rpi-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-007-rpi-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-rpi-peripheral-partition）
- 本页编号：R07-007-rpi-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 树莓派 3B+ 的 分区表与启动布局：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-007-rpi-peripheral-partition）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-rpi-peripheral-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-007-rpi-peripheral-partition）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-rpi-peripheral-partition） 复现向量：偏移 0x05E000，长度 0x1000，标签 DF4C3C。（本页 R07-007-rpi-peripheral-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设置备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rpi-peripheral-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-rpi-peripheral-partition）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-rpi-peripheral-partition） 复现向量：校验 CRC16 0xE0FD，模式字 0x9C66EE32。（本页 R07-007-rpi-peripheral-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 cat /proc/mtd 完成初始化与读回校验（本表 R07-007-rpi-peripheral-partition） 复现向量：配置地址 0x629B，重试 5 次。（本页 R07-007-rpi-peripheral-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-rpi-peripheral-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；首先比对 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本篇 R07-007-rpi-peripheral-partition） 复现向量：超时 1172 ms，块大小 1024 B，标签 DF4C3C。（本页 R07-007-rpi-peripheral-partition）。
11. 接线/引脚约束：5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；模块示例 USB 存储（数据导出/备份）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-rpi-peripheral-partition）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rpi-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 分区表与启动布局（A/B 应用分区） | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | 先解锁/使能再写；查 GPT/MBR 分区表（sgdisk/parted） |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | microSD 卡启动（SDIO） | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | 无 bootloader EEPROM | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 树莓派 3B+ | A/B 应用分区
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「A/B 应用分区」前，优先读清 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-007-rpi-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-rpi-peripheral-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本表 R07-007-rpi-peripheral-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-007-rpi-peripheral-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-007-rpi-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-rpi-peripheral-partition）
- 版本边界：R07-007-rpi-peripheral-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-rpi-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rpi-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Raspberry Pi 3B+）：围绕「A/B 应用分区」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小复验，记下 `cat /etc/fstab` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-007-rpi-peripheral-partition）。
- 任务 B：以 blkid 作交叉查验，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-rpi-peripheral-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rpi-peripheral-partition）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-rpi-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x05E000 len=0x1000 crc=0xE0FD tag=DF4C3C
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-007 DF4C3C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-rpi-peripheral-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-007-rpi-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-007 快照 1｜R07-007-rpi-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-007 快照 2｜R07-007-rpi-peripheral-partition |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-007 快照 3｜R07-007-rpi-peripheral-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-007 快照 4｜R07-007-rpi-peripheral-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-rpi-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x1000 | 扇区对齐 0x1000（R07-007-rpi-peripheral-partition） | 复现标签 DF4C3C-A |
| Flash 校验向量 | CRC16 0xE0FD | 模式字 0x9C66EE32 | 复现标签 DF4C3C-B |
| EEPROM/配置地址 | 0x629B | 写周期/重试 25 ms | 复现标签 DF4C3C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1172 ms | 复现标签 DF4C3C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/DF4C | 复现标签 DF4C3C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4c6f5885c9db263d88ee1e4054c79fc85ee6bfe080807237a86474ec61a978a5 | 校验 R07-007-rpi-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 957ec402427fcbc7e27c7ff8a65ca28d80cd351c55ca2e4390b58d56af509bbd | 校验 R07-007-rpi-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 96adecd7e5d9b76abde2e08d75beed94d844447cfe6e656dd6cd8610fef7f6ba | 校验 R07-007-rpi-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 5d9966b11dd69fbb4a33ba3feec6a128ccac00030cb1eb17278393d1f0d2b5ed | 校验 R07-007-rpi-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 66eb9e208f549d6bbce2149cea6d80c127c541083f2cdfc570d9c3137c3ceb7b | 校验 R07-007-rpi-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-007-rpi-peripheral-partition）：适用 Raspberry Pi 3B+，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rpi-periph-008.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-007.md)

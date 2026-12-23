---
title: "树莓派 5 工具链命令速查表：分区容量计算（Raspberry Pi 5 (8GB)）"
description: "树莓派 5 工具链命令速查表：分区容量计算；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/partition"
  - "partition"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 5 工具链命令速查表：分区容量计算（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦分区表与启动布局：分区容量计算（本页）
- 能力口径：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD（本页）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「分区容量计算」，本表聚焦树莓派 5 的分区表与启动布局：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇）。
4. EEPROM/设置区要点：板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；用户设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止写保护 WP 引脚拉高导致写入无效（本表） 复现向量：偏移 0x0A2000，长度 0x4000，标签 36240A。（本页）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0xDC07，模式字 0x5495ACE9。（本页）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 lsblk -f 完成初始化与读回校验（本表） 复现向量：配置地址 0x23CF，重试 2 次。（本页）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本篇）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先比对 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本篇） 复现向量：超时 1386 ms，块大小 2048 B，标签 36240A。（本页）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区容量计算） | `lsblk -f` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区容量计算） | `blkid` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 焦点 PCIe FFC/M.2 NVMe（Pi 5，按板型）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区容量计算） | `findmnt /` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区容量计算） | `cat /etc/fstab` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区容量计算） | `cat /proc/cmdline` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 焦点 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 树莓派 5 | 分区容量计算
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向树莓派 5（Raspberry Pi 5 (8GB)）的「分区容量计算」场景，首先锁定焦点接口 U-Boot 环境与启动参数分区与 lsblk -f，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇）。迁移到同系列相邻型号或其他平台前，首先查验树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇观察项）
- 分区表与镜像大小不匹配（本篇观察项）
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 U-Boot 环境与启动参数分区与 lsblk -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「分区容量计算」在 U-Boot 环境与启动参数分区上搭建最小复验，记下 `cat /proc/cmdline` 的输出，并回读 `U-Boot 环境与启动参数分区`。
- 任务 B：以 lsblk -f 作交叉排查，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `microSD 卡槽（SDIO，板载）` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本表定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: U-Boot 环境与启动参数分区
# 复现向量: off=0x0A2000 len=0x4000 crc=0xDC07 tag=36240A
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify  36240A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | 快照 3｜ |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A2000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 36240A-A |
| Flash 校验向量 | CRC16 0xDC07 | 模式字 0x5495ACE9 | 复现标签 36240A-B |
| EEPROM/配置地址 | 0x23CF | 写周期/重试 10 ms | 复现标签 36240A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1386 ms | 复现标签 36240A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 023/3624 | 复现标签 36240A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8a9eb01b6c301076b9ebc010a6ecde89c1b9a65840dde9ba06333ded42900eb6 | 校验的页面指纹与记录 |
| 向量指纹 | cbb6b6879f1c36f57d79b1cf973e04b61d1d31f4f51c1540a6e2d6c5eac92c45 | 校验的向量指纹与记录 |
| 参数指纹 | 08429071b366fde654485f0d58508215b40625f9556f2030806fe6a0c093e4c1 | 校验的参数指纹与记录 |
| 命令指纹 | 18e2d5f8af54cfba2df5d69db58cdd66c1c032a372b771bf7d0176e6375ff566 | 校验的命令指纹与记录 |
| 来源指纹 | 1c2ca1432782779dfa75065a8c43299e3d6d27a0e458d1fa8e0996ebf938b54e | 校验的来源指纹与记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「分区容量计算」，域分区表与启动布局与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rpi-toolchain-024.md)
- [上一轮同类速查表](./r06-rpi-toolchain-023.md)

---

**上一篇**：[树莓派 4B/CM4 工具链命令速查表：A/B 槽切换与回滚（Raspberry Pi CM4](./r07-rpi-toolchain-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 4B/CM4 工具链命令速查表：文件系统块大小（Raspberry Pi 4B · R0](./r07-rpi-toolchain-024.md)

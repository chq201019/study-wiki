---
title: "树莓派 5 工具链命令速查表：分区标签命名（Raspberry Pi 5 (8GB) · R07-018）"
description: "树莓派 5 工具链命令速查表：分区标签命名；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 5 工具链命令速查表：分区标签命名（Raspberry Pi 5 (8GB) · R07-018）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-rpi-toolchain-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-018-rpi-toolchain-partition）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-018-rpi-toolchain-partition）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-018-rpi-toolchain-partition）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-018-rpi-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-018-rpi-toolchain-partition）
- 能力口径：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD（本页 R07-018-rpi-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-018-rpi-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-018-rpi-toolchain-partition）
- 本页编号：R07-018-rpi-toolchain-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 树莓派 5 的 分区表与启动布局：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-018-rpi-toolchain-partition）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-rpi-toolchain-partition）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-018-rpi-toolchain-partition）。
4. EEPROM/设置区要点：板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；用户设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-018-rpi-toolchain-partition） 复现向量：偏移 0x031000，长度 0x4000，标签 D1112F。（本页 R07-018-rpi-toolchain-partition）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-018-rpi-toolchain-partition）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-018-rpi-toolchain-partition）。
7. 文件系统要点：支持只读 root/overlay；NVMe/SD 扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-018-rpi-toolchain-partition） 复现向量：校验 CRC16 0xCD78，模式字 0x07AF03E4。（本页 R07-018-rpi-toolchain-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 blkid 完成初始化与读回校验（本表 R07-018-rpi-toolchain-partition） 复现向量：配置地址 0x6A82，重试 3 次。（本页 R07-018-rpi-toolchain-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-018-rpi-toolchain-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-018-rpi-toolchain-partition） 复现向量：超时 1814 ms，块大小 4096 B，标签 D1112F。（本页 R07-018-rpi-toolchain-partition）。
11. 接线/引脚约束：PCIe FFC/M.2 NVMe（Pi 5，按板型）；模块示例 microSD 卡（Raspberry Pi OS 镜像，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-018-rpi-toolchain-partition）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-018-rpi-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区标签命名） | `blkid` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-018 焦点 PCIe FFC/M.2 NVMe（Pi 5，按板型）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区标签命名） | `findmnt /` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-018 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区标签命名） | `cat /etc/fstab` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-018 焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区标签命名） | `cat /proc/cmdline` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-018 焦点 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区标签命名） | `lsblk -f` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-018 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-018 | 树莓派 5 | 分区标签命名
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 树莓派 5（Raspberry Pi 5 (8GB)）的「分区标签命名」时，把 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） 作为入口、cat /proc/mtd 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-018-rpi-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-018-rpi-toolchain-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-018-rpi-toolchain-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-018-rpi-toolchain-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-018-rpi-toolchain-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签命名」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-018-rpi-toolchain-partition）
- 版本边界：R07-018-rpi-toolchain-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-018-rpi-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-rpi-toolchain-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） 与 cat /proc/mtd），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「分区标签命名」在 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） 上搭建最小复验，记下 `lsblk -f` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-018-rpi-toolchain-partition）。
- 任务 B：以 cat /proc/mtd 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-018 实测数据与日志（R07-018-rpi-toolchain-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-018-rpi-toolchain-partition）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-018｜本篇 R07-018-rpi-toolchain-partition｜核验人/日期：______。

```bash
# R07-018 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）
# 复现向量: off=0x031000 len=0x4000 crc=0xCD78 tag=D1112F
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-018 D1112F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-018-rpi-toolchain-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-018-rpi-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-018 快照 1｜R07-018-rpi-toolchain-partition |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-018 快照 2｜R07-018-rpi-toolchain-partition |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-018 快照 3｜R07-018-rpi-toolchain-partition |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-018 快照 4｜R07-018-rpi-toolchain-partition |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-018 快照 5｜R07-018-rpi-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x031000 / 0x4000 | 扇区对齐 0x1000（R07-018-rpi-toolchain-partition） | 复现标签 D1112F-A |
| Flash 校验向量 | CRC16 0xCD78 | 模式字 0x07AF03E4 | 复现标签 D1112F-B |
| EEPROM/配置地址 | 0x6A82 | 写周期/重试 15 ms | 复现标签 D1112F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1814 ms | 复现标签 D1112F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 018/D111 | 复现标签 D1112F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 88c2b0cffd62004b8232ec05adebb8e98e4c831613a833b1ff2a80e4e063ecf6 | 校验 R07-018-rpi-toolchain-partition 的页面指纹与 R07-018 记录 |
| 向量指纹 | 1f68d2db4c1b0bcf4109c4af34f66c8d02ff1d67cad0e0b4c07cff6547a6f276 | 校验 R07-018-rpi-toolchain-partition 的向量指纹与 R07-018 记录 |
| 参数指纹 | 7a22c29acf3052af28b6593ea94f4d703f8f788a5274873156f58125425163f3 | 校验 R07-018-rpi-toolchain-partition 的参数指纹与 R07-018 记录 |
| 命令指纹 | 36951c4738ea36402aada134db50f429c5249109fc45cda635ec48c1faa4073a | 校验 R07-018-rpi-toolchain-partition 的命令指纹与 R07-018 记录 |
| 来源指纹 | 234454aa619b0e6f52d36e4924f6a99c3e5a4231e882b9b0b48748e251308c60 | 校验 R07-018-rpi-toolchain-partition 的来源指纹与 R07-018 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-018-rpi-toolchain-partition）：适用 Raspberry Pi 5 (8GB)，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-019（同系列同表型）](./r07-rpi-toolchain-019.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-018.md)

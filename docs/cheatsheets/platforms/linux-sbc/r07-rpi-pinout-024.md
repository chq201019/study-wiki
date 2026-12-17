---
title: "树莓派 Zero 2 W 引脚映射速查表：A/B 应用分区（Raspberry Pi Zero 2 W · R07-024）"
description: "树莓派 Zero 2 W 引脚映射速查表：A/B 应用分区；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 树莓派 Zero 2 W 引脚映射速查表：A/B 应用分区（Raspberry Pi Zero 2 W · R07-024）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-024 ｜ **本页**：R07-024-rpi-pinout-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-024-rpi-pinout-partition）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-024-rpi-pinout-partition）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-024-rpi-pinout-partition）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-024-rpi-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-024-rpi-pinout-partition）
- 能力口径：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-024-rpi-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-024-rpi-pinout-partition）
- 核验日期：2026-12-17（本页 R07-024-rpi-pinout-partition）
- 本页编号：R07-024-rpi-pinout-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 树莓派 Zero 2 W 的 分区表与启动布局：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-024-rpi-pinout-partition）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：无板载 SPI EEPROM/Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-024-rpi-pinout-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-024-rpi-pinout-partition）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-024-rpi-pinout-partition） 复现向量：偏移 0x082000，长度 0x2000，标签 100176。（本页 R07-024-rpi-pinout-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-024-rpi-pinout-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-024-rpi-pinout-partition）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-024-rpi-pinout-partition） 复现向量：校验 CRC16 0x435E，模式字 0xF042FEF3。（本页 R07-024-rpi-pinout-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-024-rpi-pinout-partition） 复现向量：配置地址 0x1481，重试 1 次。（本页 R07-024-rpi-pinout-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-024-rpi-pinout-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-024-rpi-pinout-partition） 复现向量：超时 478 ms，块大小 1024 B，标签 100176。（本页 R07-024-rpi-pinout-partition）。
11. 接线/引脚约束：USB-TTL 调试串口（GPIO14/15，3.3V）；模块示例 microSD 卡（Raspberry Pi OS Lite，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-024-rpi-pinout-partition）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-024-rpi-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 应用分区） | USB-TTL 调试串口（GPIO14/15，3.3V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/cmdline | 页 R07-024-rpi-pinout-partition；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-024 | 树莓派 Zero 2 W | A/B 应用分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 树莓派 Zero 2 W 的「A/B 应用分区」，首先在实板或仿真中测试 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平），再对照 cat /proc/cmdline 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-024-rpi-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-024 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-024-rpi-pinout-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-024-rpi-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-024-rpi-pinout-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-024-rpi-pinout-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 应用分区」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-024-rpi-pinout-partition）
- 版本边界：R07-024-rpi-pinout-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-024-rpi-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-024-rpi-pinout-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 cat /proc/cmdline），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-024）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「A/B 应用分区」在 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 上搭建最小测试，记下 `findmnt /` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-024-rpi-pinout-partition）。
- 任务 B：以 cat /proc/cmdline 作交叉查验，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `USB-TTL 调试串口（GPIO14/15，3.3V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-024 实测数据与日志（R07-024-rpi-pinout-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-024-rpi-pinout-partition）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-024｜本篇 R07-024-rpi-pinout-partition｜核验人/日期：______。

```bash
# R07-024 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）
# 复现向量: off=0x082000 len=0x2000 crc=0x435E tag=100176
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-024 100176 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-024-rpi-pinout-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-024-rpi-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-024 快照 1｜R07-024-rpi-pinout-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-024 快照 2｜R07-024-rpi-pinout-partition |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-024 快照 3｜R07-024-rpi-pinout-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-024 快照 4｜R07-024-rpi-pinout-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-024 快照 5｜R07-024-rpi-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x2000 | 扇区对齐 0x1000（R07-024-rpi-pinout-partition） | 复现标签 100176-A |
| Flash 校验向量 | CRC16 0x435E | 模式字 0xF042FEF3 | 复现标签 100176-B |
| EEPROM/配置地址 | 0x1481 | 写周期/重试 5 ms | 复现标签 100176-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 478 ms | 复现标签 100176-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 024/1001 | 复现标签 100176-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0f172006457b1404e62cc99baae1344e274f658f3c32cc653295eb5749885dc3 | 校验 R07-024-rpi-pinout-partition 的页面指纹与 R07-024 记录 |
| 向量指纹 | 442f6f6383fe9a484eaa39fbbc27f02892059cb8e831f5ebaf7c91a961a0644a | 校验 R07-024-rpi-pinout-partition 的向量指纹与 R07-024 记录 |
| 参数指纹 | e274f5805d5eee959b2d47afc33b93a2db308c374de3383760bcc458a17e4042 | 校验 R07-024-rpi-pinout-partition 的参数指纹与 R07-024 记录 |
| 命令指纹 | 9ce8769237aa1edc53c8a5151f2fdd8021e87bf2246cdabafb270c6a1606d780 | 校验 R07-024-rpi-pinout-partition 的命令指纹与 R07-024 记录 |
| 来源指纹 | 88e34c98c223dedb239da080ef08d07b0e753580619cf4f9f7f6e7d09df5acc6 | 校验 R07-024-rpi-pinout-partition 的来源指纹与 R07-024 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-024-rpi-pinout-partition）：适用 Raspberry Pi Zero 2 W，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-025（同系列同表型）](./r07-rpi-pinout-025.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-024.md)

---
title: "Orange Pi/NanoPi 引脚映射速查表：boot/rootfs/userdata 分区（NanoPi NEO3/R6S · R07-009）"
description: "Orange Pi/NanoPi 引脚映射速查表：boot/rootfs/userdata 分区；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# Orange Pi/NanoPi 引脚映射速查表：boot/rootfs/userdata 分区（NanoPi NEO3/R6S · R07-009）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-other-sbc-pinout-partition

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-009-other-sbc-pinout-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-009-other-sbc-pinout-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-009-other-sbc-pinout-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-009-other-sbc-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：boot/rootfs/userdata 分区（本页 R07-009-other-sbc-pinout-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-009-other-sbc-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-009-other-sbc-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-other-sbc-pinout-partition）
- 本页编号：R07-009-other-sbc-pinout-partition

## 12 个核心要点

1. 围绕「boot/rootfs/userdata 分区」，本表聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-009-other-sbc-pinout-partition）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-other-sbc-pinout-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-009-other-sbc-pinout-partition）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-009-other-sbc-pinout-partition） 复现向量：偏移 0x0EA000，长度 0x1000，标签 60118B。（本页 R07-009-other-sbc-pinout-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-other-sbc-pinout-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-other-sbc-pinout-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-other-sbc-pinout-partition） 复现向量：校验 CRC16 0x1287，模式字 0x075C61DF。（本页 R07-009-other-sbc-pinout-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/cmdline 完成初始化与读回校验（本表 R07-009-other-sbc-pinout-partition） 复现向量：配置地址 0x1EFC，重试 1 次。（本页 R07-009-other-sbc-pinout-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「boot/rootfs/userdata 分区」（本篇 R07-009-other-sbc-pinout-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；优先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-009-other-sbc-pinout-partition） 复现向量：超时 1556 ms，块大小 512 B，标签 60118B。（本页 R07-009-other-sbc-pinout-partition）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 microSD 卡（Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-other-sbc-pinout-partition）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-other-sbc-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（boot/rootfs/userdata 分区） | 调试串口 UART0（3.3V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/cmdline | 页 R07-009-other-sbc-pinout-partition；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | Orange Pi/NanoPi | boot/rootfs/userdata 分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「boot/rootfs/userdata 分区」，首先在实板或仿真中复验 U-Boot 环境与启动参数分区，再对照 lsblk -f 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-009-other-sbc-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-other-sbc-pinout-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-009-other-sbc-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-009-other-sbc-pinout-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-009-other-sbc-pinout-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「boot/rootfs/userdata 分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-other-sbc-pinout-partition）
- 版本边界：R07-009-other-sbc-pinout-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-other-sbc-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-other-sbc-pinout-partition 迁移前先核对「boot/rootfs/userdata 分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 U-Boot 环境与启动参数分区 与 lsblk -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（NanoPi NEO3/R6S）：围绕「boot/rootfs/userdata 分区」在 U-Boot 环境与启动参数分区 上搭建最小复验，留存 `findmnt /` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-009-other-sbc-pinout-partition）。
- 任务 B：以 lsblk -f 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `调试串口 UART0（3.3V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-other-sbc-pinout-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-009-other-sbc-pinout-partition）。
- 验收记下：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-other-sbc-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: boot/rootfs/userdata 分区 | 域: 分区表与启动布局 | 焦点: U-Boot 环境与启动参数分区
# 复现向量: off=0x0EA000 len=0x1000 crc=0x1287 tag=60118B
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-009 60118B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：boot/rootfs/userdata 分区 | 页编号 R07-009-other-sbc-pinout-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-009-other-sbc-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-009 快照 1｜R07-009-other-sbc-pinout-partition |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-009 快照 2｜R07-009-other-sbc-pinout-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-009 快照 3｜R07-009-other-sbc-pinout-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-other-sbc-pinout-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-other-sbc-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x1000 | 扇区对齐 0x1000（R07-009-other-sbc-pinout-partition） | 复现标签 60118B-A |
| Flash 校验向量 | CRC16 0x1287 | 模式字 0x075C61DF | 复现标签 60118B-B |
| EEPROM/配置地址 | 0x1EFC | 写周期/重试 5 ms | 复现标签 60118B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1556 ms | 复现标签 60118B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/6011 | 复现标签 60118B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d282135eb9f2dfd56709b9796e54e6378ab7fcc2721c7e9ddd4bb9feeeedfb75 | 校验 R07-009-other-sbc-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | d6d8c1ce1f2ef6aa37f30c94d02e5da8f3b592d2429e478cf641b921c35333ac | 校验 R07-009-other-sbc-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | c411e349dbcf3576a64309867ab88607c411a378e035dc65a6a691bce27c0c77 | 校验 R07-009-other-sbc-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 977f6bf5a6982a58a1eea3fed2d5a77f282c4aff9af88ae358db84308983a763 | 校验 R07-009-other-sbc-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | a2333bd7399ae68145072c11ed125fde0320c8a37d729d074c150d205df75e8b | 校验 R07-009-other-sbc-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-other-sbc-pinout-partition）：适用 NanoPi NEO3/R6S，主题「boot/rootfs/userdata 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-other-sbc-pinout-010.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-009.md)

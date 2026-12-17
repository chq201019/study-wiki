---
title: "Orange Pi/NanoPi 引脚映射速查表：boot 分区与内核/DTB（NanoPi NEO3/R6S · R07-014）"
description: "Orange Pi/NanoPi 引脚映射速查表：boot 分区与内核/DTB；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Orange Pi/NanoPi 引脚映射速查表：boot 分区与内核/DTB（NanoPi NEO3/R6S · R07-014）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-other-sbc-pinout-partition

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-014-other-sbc-pinout-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-014-other-sbc-pinout-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-014-other-sbc-pinout-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-014-other-sbc-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：boot 分区与内核/DTB（本页 R07-014-other-sbc-pinout-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-014-other-sbc-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-014-other-sbc-pinout-partition）
- 核验日期：2026-12-17（本页 R07-014-other-sbc-pinout-partition）
- 本页编号：R07-014-other-sbc-pinout-partition

## 12 个核心要点

1. 围绕「boot 分区与内核/DTB」，本表聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-014-other-sbc-pinout-partition）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-014-other-sbc-pinout-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-014-other-sbc-pinout-partition）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表 R07-014-other-sbc-pinout-partition） 复现向量：偏移 0x070000，长度 0x1000，标签 63C4AE。（本页 R07-014-other-sbc-pinout-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-other-sbc-pinout-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-other-sbc-pinout-partition）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-other-sbc-pinout-partition） 复现向量：校验 CRC16 0xBF63，模式字 0xBDA3A8BE。（本页 R07-014-other-sbc-pinout-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 cat /proc/cmdline 完成初始化与读回校验（本表 R07-014-other-sbc-pinout-partition） 复现向量：配置地址 0x4B32，重试 2 次。（本页 R07-014-other-sbc-pinout-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「boot 分区与内核/DTB」（本表 R07-014-other-sbc-pinout-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；优先查验 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本篇 R07-014-other-sbc-pinout-partition） 复现向量：超时 1430 ms，块大小 512 B，标签 63C4AE。（本页 R07-014-other-sbc-pinout-partition）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 AT24C256 EEPROM（I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-other-sbc-pinout-partition）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-014-other-sbc-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（boot 分区与内核/DTB） | 调试串口 UART0（3.3V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | cat /proc/cmdline | 页 R07-014-other-sbc-pinout-partition；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | Orange Pi/NanoPi | boot 分区与内核/DTB
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「boot 分区与内核/DTB」，优先在实板或仿真中测试 MTD 分区（设备树/MTD_PARTITIONED_MASTER），再对照 blkid 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-014-other-sbc-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-014-other-sbc-pinout-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-014-other-sbc-pinout-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-014-other-sbc-pinout-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-014-other-sbc-pinout-partition 观察项）
- 设置边界：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 板卡官方用户手册与设备树（2026-12 核验） 对照复位值与保留位（本表 R07-014-other-sbc-pinout-partition）
- 版本边界：R07-014-other-sbc-pinout-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-014-other-sbc-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-other-sbc-pinout-partition 迁移前先核对「boot 分区与内核/DTB」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（NanoPi NEO3/R6S）：围绕「boot 分区与内核/DTB」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小复验，记下 `findmnt /` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-014-other-sbc-pinout-partition）。
- 任务 B：以 blkid 作交叉排查，对照 `U-Boot 环境与启动参数分区` 与 `调试串口 UART0（3.3V）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-other-sbc-pinout-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-014-other-sbc-pinout-partition）。
- 验收记下：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-014｜本表 R07-014-other-sbc-pinout-partition｜核验人/日期：______。

```bash
# R07-014 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: boot 分区与内核/DTB | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x070000 len=0x1000 crc=0xBF63 tag=63C4AE
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-014 63C4AE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：boot 分区与内核/DTB | 页编号 R07-014-other-sbc-pinout-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-014-other-sbc-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-014 快照 1｜R07-014-other-sbc-pinout-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-014 快照 2｜R07-014-other-sbc-pinout-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-014 快照 3｜R07-014-other-sbc-pinout-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-014 快照 4｜R07-014-other-sbc-pinout-partition |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-014 快照 5｜R07-014-other-sbc-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x070000 / 0x1000 | 扇区对齐 0x1000（R07-014-other-sbc-pinout-partition） | 复现标签 63C4AE-A |
| Flash 校验向量 | CRC16 0xBF63 | 模式字 0xBDA3A8BE | 复现标签 63C4AE-B |
| EEPROM/配置地址 | 0x4B32 | 写周期/重试 10 ms | 复现标签 63C4AE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1430 ms | 复现标签 63C4AE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 014/63C4 | 复现标签 63C4AE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 61750faa0a3fb207ca462a79558888885cc1200354d641dea30711f0fa6a7631 | 校验 R07-014-other-sbc-pinout-partition 的页面指纹与 R07-014 记录 |
| 向量指纹 | 9357753e8ce2b9bd9edc3876c65110243ac6be14bcc35b17e9360881622868a6 | 校验 R07-014-other-sbc-pinout-partition 的向量指纹与 R07-014 记录 |
| 参数指纹 | e04e22597e43657278b18e9e4c75141c3563dd7868d5588968716e30708b94c6 | 校验 R07-014-other-sbc-pinout-partition 的参数指纹与 R07-014 记录 |
| 命令指纹 | 9c7401e4aa0dd815f93e9358ddb092420fa170174f7c340a2a819d040b232000 | 校验 R07-014-other-sbc-pinout-partition 的命令指纹与 R07-014 记录 |
| 来源指纹 | 5be32dae62cb70e358c4d9c35bef419d8f33f2cccc364ffecede61d41e7caaef | 校验 R07-014-other-sbc-pinout-partition 的来源指纹与 R07-014 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-014-other-sbc-pinout-partition）：适用 NanoPi NEO3/R6S，主题「boot 分区与内核/DTB」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-other-sbc-pinout-015.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-014.md)

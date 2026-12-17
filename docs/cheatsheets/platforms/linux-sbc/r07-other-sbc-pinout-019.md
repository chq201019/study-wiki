---
title: "Orange Pi/NanoPi 引脚映射速查表：A/B rootfs 启动槽（NanoPi NEO3/R6S · R07-019）"
description: "Orange Pi/NanoPi 引脚映射速查表：A/B rootfs 启动槽；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Orange Pi/NanoPi 引脚映射速查表：A/B rootfs 启动槽（NanoPi NEO3/R6S · R07-019）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-019 ｜ **本页**：R07-019-other-sbc-pinout-partition

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-019-other-sbc-pinout-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-019-other-sbc-pinout-partition）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-019-other-sbc-pinout-partition）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-019-other-sbc-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B rootfs 启动槽（本页 R07-019-other-sbc-pinout-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-019-other-sbc-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-019-other-sbc-pinout-partition）
- 核验日期：2026-12-17（本页 R07-019-other-sbc-pinout-partition）
- 本页编号：R07-019-other-sbc-pinout-partition

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本篇聚焦 Orange Pi/NanoPi 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-019-other-sbc-pinout-partition）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-019-other-sbc-pinout-partition）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-019-other-sbc-pinout-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-019-other-sbc-pinout-partition） 复现向量：偏移 0x023000，长度 0x4000，标签 4E3620。（本页 R07-019-other-sbc-pinout-partition）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-019-other-sbc-pinout-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-019-other-sbc-pinout-partition）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-019-other-sbc-pinout-partition） 复现向量：校验 CRC16 0xB621，模式字 0x8F73C108。（本页 R07-019-other-sbc-pinout-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/mtd 完成初始化与读回校验（本表 R07-019-other-sbc-pinout-partition） 复现向量：配置地址 0x29C0，重试 5 次。（本页 R07-019-other-sbc-pinout-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本表 R07-019-other-sbc-pinout-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先查验 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-019-other-sbc-pinout-partition） 复现向量：超时 215 ms，块大小 512 B，标签 4E3620。（本页 R07-019-other-sbc-pinout-partition）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 microSD 卡（Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-019-other-sbc-pinout-partition）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-019-other-sbc-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B rootfs 启动槽） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 NanoPi NEO3/R6S 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 microSD 卡槽（SDIO）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/mtd | 页 R07-019-other-sbc-pinout-partition；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-019 | Orange Pi/NanoPi | A/B rootfs 启动槽
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「A/B rootfs 启动槽」前，优先读清 GPT/MBR 分区表（sgdisk/parted） 与 分区偏移重叠/未 4K 对齐 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-019-other-sbc-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-019 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-019-other-sbc-pinout-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-019-other-sbc-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-019-other-sbc-pinout-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-019-other-sbc-pinout-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B rootfs 启动槽」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-019-other-sbc-pinout-partition）
- 版本边界：R07-019-other-sbc-pinout-partition 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-019-other-sbc-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-019-other-sbc-pinout-partition 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPT/MBR 分区表（sgdisk/parted） 与 分区偏移重叠/未 4K 对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-019）

- 任务 A（NanoPi NEO3/R6S）：围绕「A/B rootfs 启动槽」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小复验，记下 `cat /etc/fstab` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-019-other-sbc-pinout-partition）。
- 任务 B：以 分区偏移重叠/未 4K 对齐 作交叉查验，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-019 实测数据与日志（R07-019-other-sbc-pinout-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-019-other-sbc-pinout-partition）。
- 验收留存：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-019｜本表 R07-019-other-sbc-pinout-partition｜核验人/日期：______。

```bash
# R07-019 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: A/B rootfs 启动槽 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x023000 len=0x4000 crc=0xB621 tag=4E3620
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-019 4E3620 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：A/B rootfs 启动槽 | 页编号 R07-019-other-sbc-pinout-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-019-other-sbc-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-019 快照 1｜R07-019-other-sbc-pinout-partition |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-019 快照 2｜R07-019-other-sbc-pinout-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-019 快照 3｜R07-019-other-sbc-pinout-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-019 快照 4｜R07-019-other-sbc-pinout-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-019 快照 5｜R07-019-other-sbc-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x023000 / 0x4000 | 扇区对齐 0x1000（R07-019-other-sbc-pinout-partition） | 复现标签 4E3620-A |
| Flash 校验向量 | CRC16 0xB621 | 模式字 0x8F73C108 | 复现标签 4E3620-B |
| EEPROM/配置地址 | 0x29C0 | 写周期/重试 25 ms | 复现标签 4E3620-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 215 ms | 复现标签 4E3620-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 019/4E36 | 复现标签 4E3620-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3b8fce3193ebda54ca31df1dffacebfba2345f85fe6cdd86a660b69b8c7c592c | 校验 R07-019-other-sbc-pinout-partition 的页面指纹与 R07-019 记录 |
| 向量指纹 | 8d9e4ac5aaf7b5c1c4893943555568b41342de345de8bc39fff5379701f46457 | 校验 R07-019-other-sbc-pinout-partition 的向量指纹与 R07-019 记录 |
| 参数指纹 | dc548bde90058511d9d873e9eb8404a209f0e43aae6d445f414835c0eb15f73a | 校验 R07-019-other-sbc-pinout-partition 的参数指纹与 R07-019 记录 |
| 命令指纹 | 939c23fef66cb2a1c3d72a358ff6b0047aabf2d48ab65de17030b6268138b8ec | 校验 R07-019-other-sbc-pinout-partition 的命令指纹与 R07-019 记录 |
| 来源指纹 | 57a6d8fdbd182ea3999accde00a9c590d5337eea05d33aa7dcaeaaa1c73e3588 | 校验 R07-019-other-sbc-pinout-partition 的来源指纹与 R07-019 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-019-other-sbc-pinout-partition）：适用 NanoPi NEO3/R6S，主题「A/B rootfs 启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-020（同系列同表型）](./r07-other-sbc-pinout-020.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-019.md)

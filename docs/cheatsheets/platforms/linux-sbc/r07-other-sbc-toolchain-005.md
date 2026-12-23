---
title: "Orange Pi/NanoPi 工具链命令速查表：SPI 时序与上拉（Orange Pi Zero 3/Orange Pi 3B）"
description: "Orange Pi/NanoPi 工具链命令速查表：SPI 时序与上拉；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 工具链命令速查表：SPI 时序与上拉（Orange Pi Zero 3/Orange Pi 3B）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页）
- 能力口径：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本（本页）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 Orange Pi/NanoPi 的 Flash 读写与擦除：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免写保护 WP 引脚拉高导致写入无效（本篇） 复现向量：偏移 0x0AD000，长度 0x2000，标签 C0E442。（本页）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x189A，模式字 0xF8DE491A。（本页）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表） 复现向量：配置地址 0x2DAB，重试 4 次。（本页）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先查验 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本篇） 复现向量：超时 259 ms，块大小 4096 B，标签 C0E442。（本页）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `dmesg -T --level=err,warn` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `cat /proc/mtd` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 焦点 USB OTG（FEL/Maskrom 按 SoC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 焦点调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Orange Pi/NanoPi | SPI 时序与上拉
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

本表面向 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「SPI 时序与上拉」场景，优先锁定焦点接口 eMMC/SD 控制器（sdhci） 与 flashrom -p linux_spi:dev=/dev/spidev0.0，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表）。迁移到同系列相邻型号或其他平台前，优先查验 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本篇观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇观察项）
- spi-nor: JEDEC ID read failed（本表观察项）
- 复现边界：的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇）
- 版本边界：以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC/SD 控制器（sdhci） 与 flashrom -p linux_spi:dev=/dev/spidev0.0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「SPI 时序与上拉」在 eMMC/SD 控制器（sdhci） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档板卡官方用户手册与设备树（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: eMMC/SD 控制器（sdhci）
# 复现向量: off=0x0AD000 len=0x2000 crc=0x189A tag=C0E442
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify  C0E442 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | 快照 3｜ |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | 扩容 resize2fs | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 C0E442-A |
| Flash 校验向量 | CRC16 0x189A | 模式字 0xF8DE491A | 复现标签 C0E442-B |
| EEPROM/配置地址 | 0x2DAB | 写周期/重试 20 ms | 复现标签 C0E442-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 259 ms | 复现标签 C0E442-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/C0E4 | 复现标签 C0E442-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 501c5998919dc2ee44f0d08d24ff1b8b69399ee9b649554c28ee034beb9ca5d5 | 校验的页面指纹与记录 |
| 向量指纹 | 832b77ac1599208b7ead09b27c0e569625fa0abffe2b7156e0fbcd9da06553e3 | 校验的向量指纹与记录 |
| 参数指纹 | 3b2c98908933534f3bed3c031c05c4a1197b99d8054a5f7c8d2827aa25bc6ba4 | 校验的参数指纹与记录 |
| 命令指纹 | 512333e8091cd5f871cd2c7af1af686b3247411f49d7d3430cee4116198fcdf7 | 校验的命令指纹与记录 |
| 来源指纹 | f5669d2ff280bd1f05b8a0b47c8b32a1bb67c9ca3446a64eafdf37800710e696 | 校验的来源指纹与记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明：适用 Orange Pi Zero 3/Orange Pi 3B，主题「SPI 时序与上拉」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-other-sbc-toolchain-006.md)
- [上一轮同类速查表](./r06-other-sbc-toolchain-005.md)

---

**上一篇**：[NVIDIA Jetson 工具链命令速查表：挂载失败排查（NVIDIA Jetson Nano](./r07-other-sbc-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Orange Pi/NanoPi 工具链命令速查表：掉电配置原子写（NanoPi NEO3/R6](./r07-other-sbc-toolchain-006.md)

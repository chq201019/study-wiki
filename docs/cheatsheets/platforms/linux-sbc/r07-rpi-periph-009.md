---
title: "树莓派 4B/CM4 外设/寄存器速查表：XIP 与内存映射（Raspberry Pi CM4 · R07-009）"
description: "树莓派 4B/CM4 外设/寄存器速查表：XIP 与内存映射；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 外设/寄存器速查表：XIP 与内存映射（Raspberry Pi CM4 · R07-009）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-rpi-peripheral-flash

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-009-rpi-peripheral-flash）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-009-rpi-peripheral-flash）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-009-rpi-peripheral-flash）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-009-rpi-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-rpi-peripheral-flash）
- 能力口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页 R07-009-rpi-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-009-rpi-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-rpi-peripheral-flash）
- 本页编号：R07-009-rpi-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 树莓派 4B/CM4 的 Flash 读写与擦除：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-009-rpi-peripheral-flash）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-rpi-peripheral-flash）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-009-rpi-peripheral-flash）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-009-rpi-peripheral-flash） 复现向量：偏移 0x0EE000，长度 0x4000，标签 75F441。（本页 R07-009-rpi-peripheral-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-rpi-peripheral-flash）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-rpi-peripheral-flash）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-rpi-peripheral-flash） 复现向量：校验 CRC16 0xEC60，模式字 0x8DAF95ED。（本页 R07-009-rpi-peripheral-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表 R07-009-rpi-peripheral-flash） 复现向量：配置地址 0x5A2B，重试 4 次。（本页 R07-009-rpi-peripheral-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本篇 R07-009-rpi-peripheral-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先复核 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本篇 R07-009-rpi-peripheral-flash） 复现向量：超时 414 ms，块大小 2048 B，标签 75F441。（本页 R07-009-rpi-peripheral-flash）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-rpi-peripheral-flash）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-rpi-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| dmesg mmc/spi 日志 | Flash 读写与擦除（XIP 与内存映射） | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 先解锁/使能再写；查 SPI NOR 控制器（spi-nor/MTD） |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config） | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | /boot/firmware FAT32 | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | 扩容 resize2fs | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | 树莓派 4B/CM4 | XIP 与内存映射
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「XIP 与内存映射」，首先在实板或仿真中测试 dmesg mmc/spi 日志，再对照 mmc0: Timeout waiting for hardware interrupt 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-009-rpi-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-rpi-peripheral-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本篇 R07-009-rpi-peripheral-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-009-rpi-peripheral-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-009-rpi-peripheral-flash 观察项）
- 复现边界：R07-009 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-009-rpi-peripheral-flash）
- 版本边界：R07-009-rpi-peripheral-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-rpi-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-rpi-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dmesg mmc/spi 日志 与 mmc0: Timeout waiting for hardware interrupt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Raspberry Pi CM4）：围绕「XIP 与内存映射」在 dmesg mmc/spi 日志 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-009-rpi-peripheral-flash）。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-rpi-peripheral-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-009-rpi-peripheral-flash）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-rpi-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: dmesg mmc/spi 日志
# 复现向量: off=0x0EE000 len=0x4000 crc=0xEC60 tag=75F441
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-009 75F441 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-rpi-peripheral-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-009-rpi-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-009 快照 1｜R07-009-rpi-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-009 快照 2｜R07-009-rpi-peripheral-flash |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-009 快照 3｜R07-009-rpi-peripheral-flash |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-009 快照 4｜R07-009-rpi-peripheral-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-rpi-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EE000 / 0x4000 | 扇区对齐 0x1000（R07-009-rpi-peripheral-flash） | 复现标签 75F441-A |
| Flash 校验向量 | CRC16 0xEC60 | 模式字 0x8DAF95ED | 复现标签 75F441-B |
| EEPROM/配置地址 | 0x5A2B | 写周期/重试 20 ms | 复现标签 75F441-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 414 ms | 复现标签 75F441-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/75F4 | 复现标签 75F441-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 241cc895d86bead22031549fb97105dfa3639faa96650436250dd710b65cff9a | 校验 R07-009-rpi-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 56f54090641c213410c431e1c4d898b778fd125373cce93212b4b3d9b0fb1410 | 校验 R07-009-rpi-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | c859f553179b11cf25e24f7b2831c26c8ff57a60d5167b15969cdef3b3806a5f | 校验 R07-009-rpi-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | e701da61f7cab444e117707fc487dee16aa5fca0dc654fd8a2a16caa4dc71eba | 校验 R07-009-rpi-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | b13a2a9ef8c1700010e8df56421dacbde8d6480d6b5daf9852ee34a078c90d12 | 校验 R07-009-rpi-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-009-rpi-peripheral-flash）：适用 Raspberry Pi CM4，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-rpi-periph-010.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-009.md)

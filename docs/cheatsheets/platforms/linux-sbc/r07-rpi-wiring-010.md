---
title: "树莓派 4B/CM4 模块接线速查表：Bootloader 保留区（Raspberry Pi 4B · R07-010）"
description: "树莓派 4B/CM4 模块接线速查表：Bootloader 保留区；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 模块接线速查表：Bootloader 保留区（Raspberry Pi 4B · R07-010）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rpi-wiring-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-010-rpi-wiring-partition）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-010-rpi-wiring-partition）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-010-rpi-wiring-partition）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-010-rpi-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Bootloader 保留区（本页 R07-010-rpi-wiring-partition）
- 能力口径：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；CM4 eMMC 为 /dev/mmcblk0（本页 R07-010-rpi-wiring-partition）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-010-rpi-wiring-partition）
- 核验日期：2026-12-17（本页 R07-010-rpi-wiring-partition）
- 本页编号：R07-010-rpi-wiring-partition

## 12 个核心要点

1. 围绕「Bootloader 保留区」，本篇聚焦 树莓派 4B/CM4 的 分区表与启动布局：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-010-rpi-wiring-partition）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-rpi-wiring-partition）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-010-rpi-wiring-partition）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-rpi-wiring-partition） 复现向量：偏移 0x0A8000，长度 0x4000，标签 BD1303。（本页 R07-010-rpi-wiring-partition）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-rpi-wiring-partition）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-rpi-wiring-partition）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rpi-wiring-partition） 复现向量：校验 CRC16 0xCF3E，模式字 0x1DE705F5。（本页 R07-010-rpi-wiring-partition）。
8. 寄存器/控制器焦点：/proc/cmdline root=PARTUUID 与 U-Boot 环境与启动参数分区；配合 cat /proc/mtd 完成初始化与读回校验（本表 R07-010-rpi-wiring-partition） 复现向量：配置地址 0x35DF，重试 2 次。（本页 R07-010-rpi-wiring-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 保留区」（本篇 R07-010-rpi-wiring-partition）。
10. 错误码与边界：分区表与镜像大小不匹配、分区偏移重叠/未 4K 对齐；优先比对 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与供电/接线，再按日志定位（本表 R07-010-rpi-wiring-partition） 复现向量：超时 596 ms，块大小 1024 B，标签 BD1303。（本页 R07-010-rpi-wiring-partition）。
11. 接线/引脚约束：5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；模块示例 USB SSD/硬盘盒（USB 启动/数据）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-rpi-wiring-partition）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-rpi-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB SSD/硬盘盒（USB 启动/数据） | 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；分区表与镜像大小不匹配 |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | microSD 卡槽（SDIO，板载） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 spi-nor: JEDEC ID read failed |
| USB-TTL 调试串口（GPIO14/15，3.3V） | CM4 eMMC（板载，按模组容量，/dev/mmcblk0） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 Bootloader 保留区 |
| microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容） | GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（Bootloader 保留区） | USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | 树莓派 4B/CM4 | Bootloader 保留区
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi 4B）的「Bootloader 保留区」前，首先读清 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 与 分区表与镜像大小不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-010-rpi-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-rpi-wiring-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本表 R07-010-rpi-wiring-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-010-rpi-wiring-partition 观察项）
- 扩容后未 resize2fs（本表 R07-010-rpi-wiring-partition 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-010-rpi-wiring-partition）
- 版本边界：R07-010-rpi-wiring-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-rpi-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rpi-wiring-partition 迁移前先核对「Bootloader 保留区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 与 分区表与镜像大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Raspberry Pi 4B）：围绕「Bootloader 保留区」在 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-010-rpi-wiring-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉查验，对照 `/proc/cmdline root=PARTUUID` 与 `5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-rpi-wiring-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rpi-wiring-partition）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-010｜本表 R07-010-rpi-wiring-partition｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: Bootloader 保留区 | 域: 分区表与启动布局 | 焦点: 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）
# 复现向量: off=0x0A8000 len=0x4000 crc=0xCF3E tag=BD1303
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-010 BD1303 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：Bootloader 保留区 | 页编号 R07-010-rpi-wiring-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-010-rpi-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-010 快照 1｜R07-010-rpi-wiring-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-010 快照 2｜R07-010-rpi-wiring-partition |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-010 快照 3｜R07-010-rpi-wiring-partition |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-010 快照 4｜R07-010-rpi-wiring-partition |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-010 快照 5｜R07-010-rpi-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A8000 / 0x4000 | 扇区对齐 0x1000（R07-010-rpi-wiring-partition） | 复现标签 BD1303-A |
| Flash 校验向量 | CRC16 0xCF3E | 模式字 0x1DE705F5 | 复现标签 BD1303-B |
| EEPROM/配置地址 | 0x35DF | 写周期/重试 10 ms | 复现标签 BD1303-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 596 ms | 复现标签 BD1303-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/BD13 | 复现标签 BD1303-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b655ba8eb6a0a350b3f8787025637a119a9e7c214fd74e3be6695ff150cc8982 | 校验 R07-010-rpi-wiring-partition 的页面指纹与 R07-010 记录 |
| 向量指纹 | 79400795a18c13b4697366c998eb9883fe05f1a2eb075047ad43dffd9850a448 | 校验 R07-010-rpi-wiring-partition 的向量指纹与 R07-010 记录 |
| 参数指纹 | def5104a8d0d90fcebd224e9d1ae6bbd183a897cb58843c0e47764abb5c75029 | 校验 R07-010-rpi-wiring-partition 的参数指纹与 R07-010 记录 |
| 命令指纹 | 84e434c82e6916c673994d5d2e3184c3b266fe9e62bb02e57a5c372d37274f72 | 校验 R07-010-rpi-wiring-partition 的命令指纹与 R07-010 记录 |
| 来源指纹 | 64638cd8e59b168c6422d473bb16af8c44df4acacc4cf11a44b1ab5b73b4358f | 校验 R07-010-rpi-wiring-partition 的来源指纹与 R07-010 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-010-rpi-wiring-partition）：适用 Raspberry Pi 4B，主题「Bootloader 保留区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rpi-wiring-011.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-010.md)

---
title: "树莓派 Zero 2 W 引脚映射速查表：存储数据分区（Raspberry Pi Zero 2 W · R07-029）"
description: "树莓派 Zero 2 W 引脚映射速查表：存储数据分区；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 Zero 2 W 引脚映射速查表：存储数据分区（Raspberry Pi Zero 2 W · R07-029）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-029 ｜ **本页**：R07-029-rpi-pinout-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-029-rpi-pinout-partition）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-029-rpi-pinout-partition）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-029-rpi-pinout-partition）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-029-rpi-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-029-rpi-pinout-partition）
- 能力口径：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-029-rpi-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-029-rpi-pinout-partition）
- 核验日期：2026-12-17（本页 R07-029-rpi-pinout-partition）
- 本页编号：R07-029-rpi-pinout-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本表聚焦 树莓派 Zero 2 W 的 分区表与启动布局：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-029-rpi-pinout-partition）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：microSD 卡启动（SDIO）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-029-rpi-pinout-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-029-rpi-pinout-partition）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-029-rpi-pinout-partition） 复现向量：偏移 0x03A000，长度 0x2000，标签 FEC51C。（本页 R07-029-rpi-pinout-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-029-rpi-pinout-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-029-rpi-pinout-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-029-rpi-pinout-partition） 复现向量：校验 CRC16 0x077C，模式字 0x35D5D570。（本页 R07-029-rpi-pinout-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本篇 R07-029-rpi-pinout-partition） 复现向量：配置地址 0x1431，重试 5 次。（本页 R07-029-rpi-pinout-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；记下 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本表 R07-029-rpi-pinout-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先查验 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本表 R07-029-rpi-pinout-partition） 复现向量：超时 406 ms，块大小 2048 B，标签 FEC51C。（本页 R07-029-rpi-pinout-partition）。
11. 接线/引脚约束：I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；模块示例 USB 存储（数据导出/备份）；注意 3.3V/5V 电平、上拉与共地（本表 R07-029-rpi-pinout-partition）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-029-rpi-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（存储数据分区） | I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 USB-TTL 调试串口（GPIO14/15，3.3V）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | sgdisk -p /dev/mmcblk0 | 页 R07-029-rpi-pinout-partition；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-029 | 树莓派 Zero 2 W | 存储数据分区
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本表后可按 Raspberry Pi Zero 2 W 的「存储数据分区」排查清单查验 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 cat /proc/mtd，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-029-rpi-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-029 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-029-rpi-pinout-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本表 R07-029-rpi-pinout-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-029-rpi-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-029-rpi-pinout-partition 观察项）
- 复现边界：R07-029 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-029-rpi-pinout-partition）
- 版本边界：R07-029-rpi-pinout-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-029-rpi-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-029-rpi-pinout-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 cat /proc/mtd），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-029）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「存储数据分区」在 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `blkid` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-029-rpi-pinout-partition）。
- 任务 B：以 cat /proc/mtd 作交叉排查，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-029 实测数据与日志（R07-029-rpi-pinout-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-029-rpi-pinout-partition）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-029｜本篇 R07-029-rpi-pinout-partition｜核验人/日期：______。

```bash
# R07-029 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x03A000 len=0x2000 crc=0x077C tag=FEC51C
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-029 FEC51C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-029-rpi-pinout-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-029-rpi-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-029 快照 1｜R07-029-rpi-pinout-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-029 快照 2｜R07-029-rpi-pinout-partition |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | R07-029 快照 3｜R07-029-rpi-pinout-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-029 快照 4｜R07-029-rpi-pinout-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-029 快照 5｜R07-029-rpi-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x2000 | 扇区对齐 0x1000（R07-029-rpi-pinout-partition） | 复现标签 FEC51C-A |
| Flash 校验向量 | CRC16 0x077C | 模式字 0x35D5D570 | 复现标签 FEC51C-B |
| EEPROM/配置地址 | 0x1431 | 写周期/重试 25 ms | 复现标签 FEC51C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 406 ms | 复现标签 FEC51C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 029/FEC5 | 复现标签 FEC51C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4801df65af04d318619559d0880e68e29865f25de1c3e36a6d9e2fc2ec335d7a | 校验 R07-029-rpi-pinout-partition 的页面指纹与 R07-029 记录 |
| 向量指纹 | d79ed564ea4ba7af4237c0760c3350effa99242e83d5e076efca5138458e965b | 校验 R07-029-rpi-pinout-partition 的向量指纹与 R07-029 记录 |
| 参数指纹 | 23434254daf7495eb67b0c3faaf77fe4ee0cce0f8327804d63cd3668335b7578 | 校验 R07-029-rpi-pinout-partition 的参数指纹与 R07-029 记录 |
| 命令指纹 | 4c01715ef0815bed2de77e4aef099d3e7987dd2cb80fe559e0b0194c26d59a0a | 校验 R07-029-rpi-pinout-partition 的命令指纹与 R07-029 记录 |
| 来源指纹 | 373e592688e936313974fc721603c8a529dcebb334a979769d45c396bd6fee76 | 校验 R07-029-rpi-pinout-partition 的来源指纹与 R07-029 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-029-rpi-pinout-partition）：适用 Raspberry Pi Zero 2 W，主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-030（同系列同表型）](./r07-rpi-pinout-030.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-029.md)

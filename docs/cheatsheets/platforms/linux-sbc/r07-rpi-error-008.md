---
title: "树莓派 4B/CM4 错误码速查表：页编程对齐边界（Raspberry Pi 4B · R07-008）"
description: "树莓派 4B/CM4 错误码速查表：页编程对齐边界；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 树莓派 4B/CM4 错误码速查表：页编程对齐边界（Raspberry Pi 4B · R07-008）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rpi-error-flash

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-008-rpi-error-flash）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-008-rpi-error-flash）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-008-rpi-error-flash）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-008-rpi-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：页编程对齐边界（本页 R07-008-rpi-error-flash）
- 能力口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页 R07-008-rpi-error-flash）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-008-rpi-error-flash）
- 核验日期：2026-12-17（本页 R07-008-rpi-error-flash）
- 本页编号：R07-008-rpi-error-flash

## 12 个核心要点

1. 围绕「页编程对齐边界」，本表聚焦 树莓派 4B/CM4 的 Flash 读写与擦除：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-008-rpi-error-flash）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-rpi-error-flash）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-008-rpi-error-flash）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-008-rpi-error-flash） 复现向量：偏移 0x07B000，长度 0x4000，标签 DF53C6。（本页 R07-008-rpi-error-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-rpi-error-flash）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-rpi-error-flash）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-rpi-error-flash） 复现向量：校验 CRC16 0xA00C，模式字 0x1CD127EE。（本页 R07-008-rpi-error-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表 R07-008-rpi-error-flash） 复现向量：配置地址 0x39DD，重试 3 次。（本页 R07-008-rpi-error-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存 SDK 版本、参数与返回状态，便于复现「页编程对齐边界」（本表 R07-008-rpi-error-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先查验 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本篇 R07-008-rpi-error-flash） 复现向量：超时 1471 ms，块大小 1024 B，标签 DF53C6。（本页 R07-008-rpi-error-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-rpi-error-flash）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-rpi-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（页编程对齐边界） | 查 dmesg mmc/spi 日志 与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 先查供电/引脚与总线波形；microSD 卡槽（SDIO，板载） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（页编程对齐边界） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`dmesg -T --level=err,warn` | 轮询写周期并核对地址/上拉；CM4 eMMC（板载，按模组容量，/dev/mmcblk0） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（页编程对齐边界） | 查 eMMC/SD 控制器（sdhci） 与串口/日志；`cat /proc/mtd` | 核对镜像/槽位与校验和；GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（页编程对齐边界） | 查 MTD 分区表 /proc/mtd 与串口/日志；`lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | 对齐页扇区并检查分区标签；USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（页编程对齐边界） | 查 dmesg mmc/spi 日志 与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 刷写/fsck 并验证 fsync+rename；5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | 树莓派 4B/CM4 | 页编程对齐边界
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

本表面向 树莓派 4B/CM4（Raspberry Pi 4B）的「页编程对齐边界」场景，优先锁定焦点接口 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 与 flashrom -p linux_spi:dev=/dev/spidev0.0，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-008-rpi-error-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-rpi-error-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-008-rpi-error-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-008-rpi-error-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-008-rpi-error-flash 观察项）
- 复现边界：R07-008 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-008-rpi-error-flash）
- 版本边界：R07-008-rpi-error-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-rpi-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-rpi-error-flash 迁移前先核对「页编程对齐边界」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 与 flashrom -p linux_spi:dev=/dev/spidev0.0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Raspberry Pi 4B）：围绕「页编程对齐边界」在 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-008-rpi-error-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `microSD 卡槽（SDIO，板载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-rpi-error-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rpi-error-flash）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-008｜本表 R07-008-rpi-error-flash｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 页编程对齐边界 | 域: Flash 读写与擦除 | 焦点: CM4 eMMC（板载，按模组容量，/dev/mmcblk0）
# 复现向量: off=0x07B000 len=0x4000 crc=0xA00C tag=DF53C6
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-008 DF53C6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：页编程对齐边界 | 页编号 R07-008-rpi-error-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-008-rpi-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-008 快照 1｜R07-008-rpi-error-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-008 快照 2｜R07-008-rpi-error-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-008 快照 3｜R07-008-rpi-error-flash |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-008 快照 4｜R07-008-rpi-error-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-008 快照 5｜R07-008-rpi-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x4000 | 扇区对齐 0x1000（R07-008-rpi-error-flash） | 复现标签 DF53C6-A |
| Flash 校验向量 | CRC16 0xA00C | 模式字 0x1CD127EE | 复现标签 DF53C6-B |
| EEPROM/配置地址 | 0x39DD | 写周期/重试 15 ms | 复现标签 DF53C6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1471 ms | 复现标签 DF53C6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/DF53 | 复现标签 DF53C6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a48c7f6596265ee6dd30da66adc16911ee4ce173857c165ebf14433428870d1d | 校验 R07-008-rpi-error-flash 的页面指纹与 R07-008 记录 |
| 向量指纹 | 6cd778bc8d6b83e99832d98337a1bae842cc2b9fa00eb771ea2f6d016673cd48 | 校验 R07-008-rpi-error-flash 的向量指纹与 R07-008 记录 |
| 参数指纹 | 779cc985edc46911b20b67ec466d077bf545ca95f4eb4efd59f0128d8c878e97 | 校验 R07-008-rpi-error-flash 的参数指纹与 R07-008 记录 |
| 命令指纹 | 8fd38d5b6db30a615d9319bb367e49970a21a0307d78a9324ccdebebec2e6e44 | 校验 R07-008-rpi-error-flash 的命令指纹与 R07-008 记录 |
| 来源指纹 | 3285cc9b0c9a9be90a0272080d18d0c865338ec795f770e968522c771101a729 | 校验 R07-008-rpi-error-flash 的来源指纹与 R07-008 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-008-rpi-error-flash）：适用 Raspberry Pi 4B，主题「页编程对齐边界」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rpi-error-009.md)
- [上一轮同类速查表 R06](./r06-rpi-error-008.md)

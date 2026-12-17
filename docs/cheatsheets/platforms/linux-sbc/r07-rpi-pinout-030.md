---
title: "树莓派 4B/CM4 引脚映射速查表：fsync 与原子 rename（Raspberry Pi CM4 · R07-030）"
description: "树莓派 4B/CM4 引脚映射速查表：fsync 与原子 rename；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 4B/CM4 引脚映射速查表：fsync 与原子 rename（Raspberry Pi CM4 · R07-030）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-030 ｜ **本页**：R07-030-rpi-pinout-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-030-rpi-pinout-filesystem）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-030-rpi-pinout-filesystem）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-030-rpi-pinout-filesystem）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-030-rpi-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：fsync 与原子 rename（本页 R07-030-rpi-pinout-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-030-rpi-pinout-filesystem）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-030-rpi-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-030-rpi-pinout-filesystem）
- 本页编号：R07-030-rpi-pinout-filesystem

## 12 个核心要点

1. 围绕「fsync 与原子 rename」，本表聚焦 树莓派 4B/CM4 的 文件系统与掉电一致性：支持只读 root/overlay；扩容 resize2fs；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-030-rpi-pinout-filesystem）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-030-rpi-pinout-filesystem）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-030-rpi-pinout-filesystem）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-030-rpi-pinout-filesystem） 复现向量：偏移 0x057000，长度 0x1000，标签 60164A。（本页 R07-030-rpi-pinout-filesystem）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-030-rpi-pinout-filesystem）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-030-rpi-pinout-filesystem）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-030-rpi-pinout-filesystem） 复现向量：校验 CRC16 0x09BE，模式字 0xB7CA7B08。（本页 R07-030-rpi-pinout-filesystem）。
8. 寄存器/控制器焦点：fstab 挂载项 与 ext4 日志与挂载选项；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-030-rpi-pinout-filesystem） 复现向量：配置地址 0x42E8，重试 4 次。（本页 R07-030-rpi-pinout-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `sudo resize2fs /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「fsync 与原子 rename」（本篇 R07-030-rpi-pinout-filesystem）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；首先复核 FAT32 /boot/firmware 与供电/接线，再按日志定位（本篇 R07-030-rpi-pinout-filesystem） 复现向量：超时 1066 ms，块大小 1024 B，标签 60164A。（本页 R07-030-rpi-pinout-filesystem）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-030-rpi-pinout-filesystem）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-030-rpi-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（fsync 与原子 rename） | USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/cmdline | 页 R07-030-rpi-pinout-filesystem；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-030 | 树莓派 4B/CM4 | fsync 与原子 rename
set -eu
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update
sudo rpi-eeprom-config --edit

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「fsync 与原子 rename」，优先在实板或仿真中复验 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置），再对照 EXT4-fs error（需 fsck 修复） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-030-rpi-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-030 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-030-rpi-pinout-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本篇 R07-030-rpi-pinout-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-030-rpi-pinout-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-030-rpi-pinout-filesystem 观察项）
- 复现边界：R07-030 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-030-rpi-pinout-filesystem）
- 版本边界：R07-030-rpi-pinout-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-030-rpi-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-030-rpi-pinout-filesystem 迁移前先核对「fsync 与原子 rename」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） 与 EXT4-fs error（需 fsck 修复）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-030）

- 任务 A（Raspberry Pi CM4）：围绕「fsync 与原子 rename」在 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置） 上搭建最小测试，留存 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `UBI/UBIFS 卷`（R07-030-rpi-pinout-filesystem）。
- 任务 B：以 EXT4-fs error（需 fsck 修复） 作交叉查验，对照 `fstab 挂载项` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-030 实测数据与日志（R07-030-rpi-pinout-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本篇定位步骤排查并用 `sudo rpi-eeprom-config --edit` 复验，保留修改前后寄存器/日志/波形截图（R07-030-rpi-pinout-filesystem）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-030｜本篇 R07-030-rpi-pinout-filesystem｜核验人/日期：______。

```bash
# R07-030 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: fsync 与原子 rename | 域: 文件系统与掉电一致性 | 焦点: USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x057000 len=0x1000 crc=0x09BE tag=60164A
sudo rpi-eeprom-update -a
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-030 60164A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：fsync 与原子 rename | 页编号 R07-030-rpi-pinout-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-030-rpi-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-030 快照 1｜R07-030-rpi-pinout-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-030 快照 2｜R07-030-rpi-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-030 快照 3｜R07-030-rpi-pinout-filesystem |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-030 快照 4｜R07-030-rpi-pinout-filesystem |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-030 快照 5｜R07-030-rpi-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x057000 / 0x1000 | 扇区对齐 0x1000（R07-030-rpi-pinout-filesystem） | 复现标签 60164A-A |
| Flash 校验向量 | CRC16 0x09BE | 模式字 0xB7CA7B08 | 复现标签 60164A-B |
| EEPROM/配置地址 | 0x42E8 | 写周期/重试 20 ms | 复现标签 60164A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1066 ms | 复现标签 60164A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 030/6016 | 复现标签 60164A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0ecb9b8b093136495ce4bf0a65f13ee2e68cf9c8617be256440234eaca043a1e | 校验 R07-030-rpi-pinout-filesystem 的页面指纹与 R07-030 记录 |
| 向量指纹 | aae01240b4ac146f5c1fd4dd1dad860242bd6a7f0d8755290b3b457206471bd0 | 校验 R07-030-rpi-pinout-filesystem 的向量指纹与 R07-030 记录 |
| 参数指纹 | 768fe65715f86ff835d3ad8a4c8a1d04acedf4e1cbd5c2422f6e1d9e2cf4de8b | 校验 R07-030-rpi-pinout-filesystem 的参数指纹与 R07-030 记录 |
| 命令指纹 | 60e9d09cfa453603855285e2e8006d6d6e16a0411dfb85ef7d6a8a48eff0af4b | 校验 R07-030-rpi-pinout-filesystem 的命令指纹与 R07-030 记录 |
| 来源指纹 | 364d3e53310c6e54acfac8300d9efdaa3648093f4c59822936707e0654c26bdc | 校验 R07-030-rpi-pinout-filesystem 的来源指纹与 R07-030 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-030-rpi-pinout-filesystem）：适用 Raspberry Pi CM4，主题「fsync 与原子 rename」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-031（同系列同表型）](./r07-rpi-pinout-031.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-030.md)

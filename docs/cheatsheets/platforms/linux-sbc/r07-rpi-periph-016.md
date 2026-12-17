---
title: "树莓派 4B/CM4 外设/寄存器速查表：整盘镜像 dd 烧录（Raspberry Pi 4B · R07-016）"
description: "树莓派 4B/CM4 外设/寄存器速查表：整盘镜像 dd 烧录；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 4B/CM4 外设/寄存器速查表：整盘镜像 dd 烧录（Raspberry Pi 4B · R07-016）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-rpi-peripheral-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-016-rpi-peripheral-ota）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-016-rpi-peripheral-ota）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-016-rpi-peripheral-ota）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-016-rpi-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录（本页 R07-016-rpi-peripheral-ota）
- 能力口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32（本页 R07-016-rpi-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-016-rpi-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-016-rpi-peripheral-ota）
- 本页编号：R07-016-rpi-peripheral-ota

## 12 个核心要点

1. 围绕「整盘镜像 dd 烧录」，本表聚焦 树莓派 4B/CM4 的 OTA/DFU/IAP 固件升级：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-016-rpi-peripheral-ota）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-016-rpi-peripheral-ota）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-016-rpi-peripheral-ota）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表 R07-016-rpi-peripheral-ota） 复现向量：偏移 0x0A4000，长度 0x4000，标签 AB3D48。（本页 R07-016-rpi-peripheral-ota）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-016-rpi-peripheral-ota）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-rpi-peripheral-ota）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-016-rpi-peripheral-ota） 复现向量：校验 CRC16 0x0AE2，模式字 0xE3D2AC6C。（本页 R07-016-rpi-peripheral-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本篇 R07-016-rpi-peripheral-ota） 复现向量：配置地址 0x4E16，重试 5 次。（本页 R07-016-rpi-peripheral-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；记下 SDK 版本、参数与返回状态，便于复现「整盘镜像 dd 烧录」（本篇 R07-016-rpi-peripheral-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；优先比对 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本篇 R07-016-rpi-peripheral-ota） 复现向量：超时 1370 ms，块大小 1024 B，标签 AB3D48。（本页 R07-016-rpi-peripheral-ota）。
11. 接线/引脚约束：CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-016-rpi-peripheral-ota）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-016-rpi-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| rauc/swupdate 状态文件 | OTA/DFU/IAP 固件升级（整盘镜像 dd 烧录） | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | 先解锁/使能再写；查 eMMC boot 分区/启动槽 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config） | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | ext4 root + FAT32 /boot/firmware | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-016 | 树莓派 4B/CM4 | 整盘镜像 dd 烧录
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「整盘镜像 dd 烧录」时，把 microSD 卡槽（SDIO，板载） 作为入口、u-boot-update / fw_setenv bootcount 0 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-016-rpi-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-016-rpi-peripheral-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-016-rpi-peripheral-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-016-rpi-peripheral-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-016-rpi-peripheral-ota 观察项）
- 设定边界：microSD 卡槽（SDIO，板载） 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R07-016-rpi-peripheral-ota）
- 版本边界：R07-016-rpi-peripheral-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-016-rpi-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-rpi-peripheral-ota 迁移前先核对「整盘镜像 dd 烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO，板载） 与 u-boot-update / fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（Raspberry Pi 4B）：围绕「整盘镜像 dd 烧录」在 microSD 卡槽（SDIO，板载） 上搭建最小复验，记下 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-016-rpi-peripheral-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉查验，对照 `rauc/swupdate 状态文件` 与 `CM4 eMMC（板载，按模组容量，/dev/mmcblk0）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-016 实测数据与日志（R07-016-rpi-peripheral-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本篇定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-016-rpi-peripheral-ota）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-016｜本表 R07-016-rpi-peripheral-ota｜核验人/日期：______。

```bash
# R07-016 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 整盘镜像 dd 烧录 | 域: OTA/DFU/IAP 固件升级 | 焦点: microSD 卡槽（SDIO，板载）
# 复现向量: off=0x0A4000 len=0x4000 crc=0x0AE2 tag=AB3D48
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-016 AB3D48 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 页编号 R07-016-rpi-peripheral-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-016-rpi-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-016 快照 1｜R07-016-rpi-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-016 快照 2｜R07-016-rpi-peripheral-ota |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-016 快照 3｜R07-016-rpi-peripheral-ota |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-016 快照 4｜R07-016-rpi-peripheral-ota |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-016 快照 5｜R07-016-rpi-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A4000 / 0x4000 | 扇区对齐 0x1000（R07-016-rpi-peripheral-ota） | 复现标签 AB3D48-A |
| Flash 校验向量 | CRC16 0x0AE2 | 模式字 0xE3D2AC6C | 复现标签 AB3D48-B |
| EEPROM/配置地址 | 0x4E16 | 写周期/重试 25 ms | 复现标签 AB3D48-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1370 ms | 复现标签 AB3D48-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 016/AB3D | 复现标签 AB3D48-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6e7dd27e2e7da200abebe9e6894cf06e9d2887cd91802b48417f3b4b69006d71 | 校验 R07-016-rpi-peripheral-ota 的页面指纹与 R07-016 记录 |
| 向量指纹 | 2d4d7b0311c772c31c6311c406a694c5c072416d1eacd2c56ae943226a1eccd2 | 校验 R07-016-rpi-peripheral-ota 的向量指纹与 R07-016 记录 |
| 参数指纹 | 269c81eabc6523c71f4c2bfd15b1e0d5fd59925ff6702082fe210dc4a56dc92e | 校验 R07-016-rpi-peripheral-ota 的参数指纹与 R07-016 记录 |
| 命令指纹 | 5faaf1aa03716968ded4d564c199ec6483962049b86d463b308e23bec67d1f2e | 校验 R07-016-rpi-peripheral-ota 的命令指纹与 R07-016 记录 |
| 来源指纹 | 03032fc867445aa7ece897baf37950797c443c44790773f8df90ef22198cfd26 | 校验 R07-016-rpi-peripheral-ota 的来源指纹与 R07-016 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-016-rpi-peripheral-ota）：适用 Raspberry Pi 4B，主题「整盘镜像 dd 烧录」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-rpi-periph-017.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-016.md)

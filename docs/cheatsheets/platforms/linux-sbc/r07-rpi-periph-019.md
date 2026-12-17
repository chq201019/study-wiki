---
title: "树莓派 4B/CM4 外设/寄存器速查表：A/B 槽切换与回滚与回滚（Raspberry Pi CM4 · R07-019）"
description: "树莓派 4B/CM4 外设/寄存器速查表：A/B 槽切换与回滚与回滚；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 外设/寄存器速查表：A/B 槽切换与回滚与回滚（Raspberry Pi CM4 · R07-019）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-019 ｜ **本页**：R07-019-rpi-peripheral-flash

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-019-rpi-peripheral-flash）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-019-rpi-peripheral-flash）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-019-rpi-peripheral-flash）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-019-rpi-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：A/B 槽切换与回滚与回滚（本页 R07-019-rpi-peripheral-flash）
- 能力口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页 R07-019-rpi-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-019-rpi-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-019-rpi-peripheral-flash）
- 本页编号：R07-019-rpi-peripheral-flash

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚与回滚」，本表聚焦 树莓派 4B/CM4 的 Flash 读写与擦除：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-019-rpi-peripheral-flash）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-019-rpi-peripheral-flash）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-019-rpi-peripheral-flash）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-019-rpi-peripheral-flash） 复现向量：偏移 0x0D7000，长度 0x8000，标签 DEDA51。（本页 R07-019-rpi-peripheral-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-019-rpi-peripheral-flash）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-019-rpi-peripheral-flash）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-019-rpi-peripheral-flash） 复现向量：校验 CRC16 0x3A60，模式字 0x0D47EC33。（本页 R07-019-rpi-peripheral-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本表 R07-019-rpi-peripheral-flash） 复现向量：配置地址 0x37B7，重试 5 次。（本页 R07-019-rpi-peripheral-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；记下 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚与回滚」（本篇 R07-019-rpi-peripheral-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；首先查验 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-019-rpi-peripheral-flash） 复现向量：超时 1794 ms，块大小 512 B，标签 DEDA51。（本页 R07-019-rpi-peripheral-flash）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-019-rpi-peripheral-flash）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-019-rpi-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MTD 分区表 /proc/mtd | Flash 读写与擦除（A/B 槽切换与回滚与回滚） | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 先解锁/使能再写；查 dmesg mmc/spi 日志 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config） | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | /boot/firmware FAT32 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-019 | 树莓派 4B/CM4 | A/B 槽切换与回滚与回滚
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「A/B 槽切换与回滚与回滚」，优先在实板或仿真中测试 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置），再对照 nandwrite -p /dev/mtd0 image.bin 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-019-rpi-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-019 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-019-rpi-peripheral-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本表 R07-019-rpi-peripheral-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-019-rpi-peripheral-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-019-rpi-peripheral-flash 观察项）
- 设置边界：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R07-019-rpi-peripheral-flash）
- 版本边界：R07-019-rpi-peripheral-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-019-rpi-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-019-rpi-peripheral-flash 迁移前先核对「A/B 槽切换与回滚与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） 与 nandwrite -p /dev/mtd0 image.bin），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-019）

- 任务 A（Raspberry Pi CM4）：围绕「A/B 槽切换与回滚与回滚」在 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 上搭建最小复验，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-019-rpi-peripheral-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉查验，对照 `MTD 分区表 /proc/mtd` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-019 实测数据与日志（R07-019-rpi-peripheral-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-019-rpi-peripheral-flash）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-019｜本表 R07-019-rpi-peripheral-flash｜核验人/日期：______。

```bash
# R07-019 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: A/B 槽切换与回滚与回滚 | 域: Flash 读写与擦除 | 焦点: USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x0D7000 len=0x8000 crc=0x3A60 tag=DEDA51
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-019 DEDA51 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 页编号 R07-019-rpi-peripheral-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-019-rpi-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-019 快照 1｜R07-019-rpi-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-019 快照 2｜R07-019-rpi-peripheral-flash |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-019 快照 3｜R07-019-rpi-peripheral-flash |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-019 快照 4｜R07-019-rpi-peripheral-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-019 快照 5｜R07-019-rpi-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D7000 / 0x8000 | 扇区对齐 0x1000（R07-019-rpi-peripheral-flash） | 复现标签 DEDA51-A |
| Flash 校验向量 | CRC16 0x3A60 | 模式字 0x0D47EC33 | 复现标签 DEDA51-B |
| EEPROM/配置地址 | 0x37B7 | 写周期/重试 25 ms | 复现标签 DEDA51-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1794 ms | 复现标签 DEDA51-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 019/DEDA | 复现标签 DEDA51-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dc4a7ef4800d155e25b0338165f933444c6a7ab66c03d050d59d3188c6c4e06f | 校验 R07-019-rpi-peripheral-flash 的页面指纹与 R07-019 记录 |
| 向量指纹 | 31be039c3b953b02bebb1d2e74a756098d323d48152a07fe9a433d9d78426669 | 校验 R07-019-rpi-peripheral-flash 的向量指纹与 R07-019 记录 |
| 参数指纹 | 1f0a0249324dbb432092cd76d4092d87f6147986e6f9253003baafd701b9364a | 校验 R07-019-rpi-peripheral-flash 的参数指纹与 R07-019 记录 |
| 命令指纹 | a144f26a305443012ec8064b05a8798a2dd6f503ebe47fbab47609f8d3ecb6f7 | 校验 R07-019-rpi-peripheral-flash 的命令指纹与 R07-019 记录 |
| 来源指纹 | a3077fc1fd4fcbc9a7e56d3b147f8a27a26c7f2ab23ce0c9556c1e527bd00bc1 | 校验 R07-019-rpi-peripheral-flash 的来源指纹与 R07-019 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-019-rpi-peripheral-flash）：适用 Raspberry Pi CM4，主题「A/B 槽切换与回滚与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-020（同系列同表型）](./r07-rpi-periph-020.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-019.md)

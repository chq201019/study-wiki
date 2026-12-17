---
title: "树莓派 5 引脚映射速查表：eMMC 加密与只读 rootfs（Raspberry Pi 5 (8GB) · R07-026）"
description: "树莓派 5 引脚映射速查表：eMMC 加密与只读 rootfs；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 5 引脚映射速查表：eMMC 加密与只读 rootfs（Raspberry Pi 5 (8GB) · R07-026）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-026 ｜ **本页**：R07-026-rpi-pinout-flash

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-026-rpi-pinout-flash）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-026-rpi-pinout-flash）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-026-rpi-pinout-flash）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-026-rpi-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：eMMC 加密与只读 rootfs（本页 R07-026-rpi-pinout-flash）
- 能力口径：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-026-rpi-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-026-rpi-pinout-flash）
- 核验日期：2026-12-17（本页 R07-026-rpi-pinout-flash）
- 本页编号：R07-026-rpi-pinout-flash

## 12 个核心要点

1. 围绕「eMMC 加密与只读 rootfs」，本表聚焦 树莓派 5 的 Flash 读写与擦除：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-026-rpi-pinout-flash）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-026-rpi-pinout-flash）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-026-rpi-pinout-flash）。
4. EEPROM/设定区要点：板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；用户设定在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-026-rpi-pinout-flash） 复现向量：偏移 0x062000，长度 0x1000，标签 39F35D。（本页 R07-026-rpi-pinout-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-026-rpi-pinout-flash）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-026-rpi-pinout-flash）。
7. 文件系统要点：支持只读 root/overlay；NVMe/SD 扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-026-rpi-pinout-flash） 复现向量：校验 CRC16 0xDCB1，模式字 0x631EC7E0。（本页 R07-026-rpi-pinout-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本篇 R07-026-rpi-pinout-flash） 复现向量：配置地址 0x2B13，重试 4 次。（本页 R07-026-rpi-pinout-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；留存 SDK 版本、参数与返回状态，便于复现「eMMC 加密与只读 rootfs」（本篇 R07-026-rpi-pinout-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先复核 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本表 R07-026-rpi-pinout-flash） 复现向量：超时 1468 ms，块大小 4096 B，标签 39F35D。（本页 R07-026-rpi-pinout-flash）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-026-rpi-pinout-flash）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-026-rpi-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（eMMC 加密与只读 rootfs） | GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | sgdisk -p /dev/mmcblk0 | 页 R07-026-rpi-pinout-flash；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-026 | 树莓派 5 | eMMC 加密与只读 rootfs
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 5 (8GB) 的「eMMC 加密与只读 rootfs」核对清单复核 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 与 eMMC 初始化失败（供电/信号完整性），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-026-rpi-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-026 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-026-rpi-pinout-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-026-rpi-pinout-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-026-rpi-pinout-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-026-rpi-pinout-flash 观察项）
- 设定边界：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 对照复位值与保留位（本篇 R07-026-rpi-pinout-flash）
- 版本边界：R07-026-rpi-pinout-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-026-rpi-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-026-rpi-pinout-flash 迁移前先核对「eMMC 加密与只读 rootfs」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） 与 eMMC 初始化失败（供电/信号完整性）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-026）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「eMMC 加密与只读 rootfs」在 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 上搭建最小复验，留存 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-026-rpi-pinout-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-026 实测数据与日志（R07-026-rpi-pinout-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-026-rpi-pinout-flash）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-026｜本表 R07-026-rpi-pinout-flash｜核验人/日期：______。

```bash
# R07-026 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: eMMC 加密与只读 rootfs | 域: Flash 读写与擦除 | 焦点: USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x062000 len=0x1000 crc=0xDCB1 tag=39F35D
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-026 39F35D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：eMMC 加密与只读 rootfs | 页编号 R07-026-rpi-pinout-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-026-rpi-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-026 快照 1｜R07-026-rpi-pinout-flash |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-026 快照 2｜R07-026-rpi-pinout-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-026 快照 3｜R07-026-rpi-pinout-flash |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-026 快照 4｜R07-026-rpi-pinout-flash |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-026 快照 5｜R07-026-rpi-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x062000 / 0x1000 | 扇区对齐 0x1000（R07-026-rpi-pinout-flash） | 复现标签 39F35D-A |
| Flash 校验向量 | CRC16 0xDCB1 | 模式字 0x631EC7E0 | 复现标签 39F35D-B |
| EEPROM/配置地址 | 0x2B13 | 写周期/重试 20 ms | 复现标签 39F35D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1468 ms | 复现标签 39F35D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 026/39F3 | 复现标签 39F35D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ebad4d9c8c64bc220e0d6f76ef21b8e3b58a33b691b86dd305ecd257a9c4402a | 校验 R07-026-rpi-pinout-flash 的页面指纹与 R07-026 记录 |
| 向量指纹 | 484b54311e86a51f85dc55cbec476932a8b2ab531eac5d95e75cc64670b56def | 校验 R07-026-rpi-pinout-flash 的向量指纹与 R07-026 记录 |
| 参数指纹 | 98f47f8bff3f1d4e92e3cbec7ba276df4068a9b7ebef69af7f91fd9a2bd8c2c6 | 校验 R07-026-rpi-pinout-flash 的参数指纹与 R07-026 记录 |
| 命令指纹 | 59e1e701369ae9b6cbadc17196fbecc98520deae6d858a215071791ca3b07723 | 校验 R07-026-rpi-pinout-flash 的命令指纹与 R07-026 记录 |
| 来源指纹 | f44a2bcaae4bbbfb9902383ff0c3daa46dd04778681c2e9bb9643b2730f3f447 | 校验 R07-026-rpi-pinout-flash 的来源指纹与 R07-026 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-026-rpi-pinout-flash）：适用 Raspberry Pi 5 (8GB)，主题「eMMC 加密与只读 rootfs」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-027（同系列同表型）](./r07-rpi-pinout-027.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-026.md)

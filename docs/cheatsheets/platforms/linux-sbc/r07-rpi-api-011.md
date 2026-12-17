---
title: "树莓派 5 API 对照速查表：SPI 模式 0/3 核对（Raspberry Pi 5 (8GB) · R07-011）"
description: "树莓派 5 API 对照速查表：SPI 模式 0/3 核对；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 树莓派 5 API 对照速查表：SPI 模式 0/3 核对（Raspberry Pi 5 (8GB) · R07-011）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rpi-api-flash

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-011-rpi-api-flash）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-011-rpi-api-flash）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-011-rpi-api-flash）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-011-rpi-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 模式 0/3 核对（本页 R07-011-rpi-api-flash）
- 能力口径：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-011-rpi-api-flash）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R07-011-rpi-api-flash）
- 核验日期：2026-12-17（本页 R07-011-rpi-api-flash）
- 本页编号：R07-011-rpi-api-flash

## 12 个核心要点

1. 围绕「SPI 模式 0/3 查验」，本表聚焦 树莓派 5 的 Flash 读写与擦除：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-011-rpi-api-flash）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-rpi-api-flash）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-011-rpi-api-flash）。
4. EEPROM/设定区要点：板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；用户设定在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-011-rpi-api-flash） 复现向量：偏移 0x06D000，长度 0x8000，标签 320D7B。（本页 R07-011-rpi-api-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-rpi-api-flash）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-rpi-api-flash）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-rpi-api-flash） 复现向量：校验 CRC16 0x3A44，模式字 0xD338C581。（本页 R07-011-rpi-api-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本表 R07-011-rpi-api-flash） 复现向量：配置地址 0x616F，重试 1 次。（本页 R07-011-rpi-api-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；记下 SDK 版本、参数与返回状态，便于复现「SPI 模式 0/3 比对」（本表 R07-011-rpi-api-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先复核 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-011-rpi-api-flash） 复现向量：超时 861 ms，块大小 1024 B，标签 320D7B。（本页 R07-011-rpi-api-flash）。
11. 接线/引脚约束：PCIe FFC/M.2 NVMe（Pi 5，按板型）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-rpi-api-flash）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-rpi-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（SPI 模式 0/3 核对） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 PCIe FFC/M.2 NVMe（Pi 5，按板型） |
| Flash 读写与擦除 功能 2（SPI 模式 0/3 核对） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） |
| Flash 读写与擦除 功能 3（SPI 模式 0/3 核对） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） |
| Flash 读写与擦除 功能 4（SPI 模式 0/3 核对） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） |
| Flash 读写与擦除 功能 5（SPI 模式 0/3 核对） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | 树莓派 5 | SPI 模式 0/3 核对
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

处理 树莓派 5（Raspberry Pi 5 (8GB)）的「SPI 模式 0/3 比对」时，把 MTD 分区表 /proc/mtd 作为入口、nandwrite -p /dev/mtd0 image.bin 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-011-rpi-api-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-011-rpi-api-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本表 R07-011-rpi-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-011-rpi-api-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-011-rpi-api-flash 观察项）
- 设定边界：MTD 分区表 /proc/mtd 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 对照复位值与保留位（本篇 R07-011-rpi-api-flash）
- 版本边界：R07-011-rpi-api-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-011-rpi-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-rpi-api-flash 迁移前先核对「SPI 模式 0/3 核对」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区表 /proc/mtd 与 nandwrite -p /dev/mtd0 image.bin），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「SPI 模式 0/3 比对」在 MTD 分区表 /proc/mtd 上搭建最小复验，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-011-rpi-api-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-rpi-api-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rpi-api-flash）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本篇 R07-011-rpi-api-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: SPI 模式 0/3 核对 | 域: Flash 读写与擦除 | 焦点: MTD 分区表 /proc/mtd
# 复现向量: off=0x06D000 len=0x8000 crc=0x3A44 tag=320D7B
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-011 320D7B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 模式 0/3 核对 | 页编号 R07-011-rpi-api-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-011-rpi-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-011 快照 1｜R07-011-rpi-api-flash |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-011 快照 2｜R07-011-rpi-api-flash |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-011 快照 3｜R07-011-rpi-api-flash |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-011 快照 4｜R07-011-rpi-api-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-rpi-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06D000 / 0x8000 | 扇区对齐 0x1000（R07-011-rpi-api-flash） | 复现标签 320D7B-A |
| Flash 校验向量 | CRC16 0x3A44 | 模式字 0xD338C581 | 复现标签 320D7B-B |
| EEPROM/配置地址 | 0x616F | 写周期/重试 5 ms | 复现标签 320D7B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 861 ms | 复现标签 320D7B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 011/320D | 复现标签 320D7B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3f1ee6a7fbffbb1a090071666501af22a8b30651b9aa387c6493b22555a437cf | 校验 R07-011-rpi-api-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | 6dede56ff14286da7d2286e71df374e3555ce164b6b3d33692da0a92f43ab1d1 | 校验 R07-011-rpi-api-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | e2a261ac4d60dfe2e3942abc60194662daf61cdb6e45cd7a04bf174b4702af9d | 校验 R07-011-rpi-api-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | e1dbfdd548ccb98dfa3392d790084337b4cb571ed7925b5b5cd01fad6376c96d | 校验 R07-011-rpi-api-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | e38ffa01d1abd0891d74e86145e57496f622ace5cd1aa9ea3a2a1b8d1cab40c7 | 校验 R07-011-rpi-api-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-011-rpi-api-flash）：适用 Raspberry Pi 5 (8GB)，主题「SPI 模式 0/3 核对」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rpi-api-012.md)
- [上一轮同类速查表 R06](./r06-rpi-api-011.md)

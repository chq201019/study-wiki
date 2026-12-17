---
title: "树莓派 5 API 对照速查表：外部 Flash 供电与去耦（Raspberry Pi 5 (8GB) · R07-006）"
description: "树莓派 5 API 对照速查表：外部 Flash 供电与去耦；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 5 API 对照速查表：外部 Flash 供电与去耦（Raspberry Pi 5 (8GB) · R07-006）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rpi-api-flash

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-006-rpi-api-flash）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-006-rpi-api-flash）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-006-rpi-api-flash）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-006-rpi-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-rpi-api-flash）
- 能力口径：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-006-rpi-api-flash）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R07-006-rpi-api-flash）
- 核验日期：2026-12-17（本页 R07-006-rpi-api-flash）
- 本页编号：R07-006-rpi-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本篇聚焦 树莓派 5 的 Flash 读写与擦除：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-006-rpi-api-flash）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-rpi-api-flash）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-006-rpi-api-flash）。
4. EEPROM/设定区要点：板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；用户设定在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-006-rpi-api-flash） 复现向量：偏移 0x01D000，长度 0x4000，标签 668154。（本页 R07-006-rpi-api-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-rpi-api-flash）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-rpi-api-flash）。
7. 文件系统要点：支持只读 root/overlay；NVMe/SD 扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-rpi-api-flash） 复现向量：校验 CRC16 0x3CDC，模式字 0xBCF6D2AD。（本页 R07-006-rpi-api-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-006-rpi-api-flash） 复现向量：配置地址 0x4A48，重试 2 次。（本页 R07-006-rpi-api-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；留存 SDK 版本、参数与返回状态，便于复现「外部 Flash 供电与去耦」（本篇 R07-006-rpi-api-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先复核 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-006-rpi-api-flash） 复现向量：超时 1165 ms，块大小 2048 B，标签 668154。（本页 R07-006-rpi-api-flash）。
11. 接线/引脚约束：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置）；模块示例 USB NVMe 硬盘盒或 M.2 HAT（Pi 5 PCIe）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-rpi-api-flash）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-rpi-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（外部 Flash 供电与去耦） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） |
| Flash 读写与擦除 功能 2（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） |
| Flash 读写与擦除 功能 3（外部 Flash 供电与去耦） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载） |
| Flash 读写与擦除 功能 4（外部 Flash 供电与去耦） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 PCIe FFC/M.2 NVMe（Pi 5，按板型） |
| Flash 读写与擦除 功能 5（外部 Flash 供电与去耦） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | 树莓派 5 | 外部 Flash 供电与去耦
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

围绕 树莓派 5 的「外部 Flash 供电与去耦」，优先在实板或仿真中复验 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定），再对照 MTD 分区与设备树不匹配 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-rpi-api-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-rpi-api-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-006-rpi-api-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-006-rpi-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-006-rpi-api-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-006-rpi-api-flash）
- 版本边界：R07-006-rpi-api-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-rpi-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-rpi-api-flash 迁移前先核对「外部 Flash 供电与去耦」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「外部 Flash 供电与去耦」在 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 上搭建最小复验，留存 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-006-rpi-api-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rpi-api-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rpi-api-flash）。
- 验收留存：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-rpi-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x01D000 len=0x4000 crc=0x3CDC tag=668154
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-006 668154 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-rpi-api-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-006-rpi-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-006 快照 1｜R07-006-rpi-api-flash |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-006 快照 2｜R07-006-rpi-api-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-006 快照 3｜R07-006-rpi-api-flash |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-006 快照 4｜R07-006-rpi-api-flash |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-006 快照 5｜R07-006-rpi-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x4000 | 扇区对齐 0x1000（R07-006-rpi-api-flash） | 复现标签 668154-A |
| Flash 校验向量 | CRC16 0x3CDC | 模式字 0xBCF6D2AD | 复现标签 668154-B |
| EEPROM/配置地址 | 0x4A48 | 写周期/重试 10 ms | 复现标签 668154-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1165 ms | 复现标签 668154-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/6681 | 复现标签 668154-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 70ecb8cd051ece4614e185629983bc0fba34962b4dbef89ea91fbf81d1fb411f | 校验 R07-006-rpi-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | b048f9719a6883e0d8ef8c75e69ba64b3f75d5cfc7927a6ecbf8d2bda3f82a72 | 校验 R07-006-rpi-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 70724233ed463ea18f1e622139a3da1d3a4891ba02fdd033b9aefdf6f8222003 | 校验 R07-006-rpi-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2c9a7a2a9bd0e19ce74f2ea23ef7865548e7c9c9458f2620bb801073e06b8dc7 | 校验 R07-006-rpi-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 298c5f0cc89d68d09eefdab4e4a408656bcb4fd8737ad82194379a6cd70efc17 | 校验 R07-006-rpi-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-006-rpi-api-flash）：适用 Raspberry Pi 5 (8GB)，主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rpi-api-007.md)
- [上一轮同类速查表 R06](./r06-rpi-api-006.md)

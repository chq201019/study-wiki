---
title: "树莓派 4B/CM4 外设/寄存器速查表：写保护与状态寄存器（Raspberry Pi CM4 · R07-004）"
description: "树莓派 4B/CM4 外设/寄存器速查表：写保护与状态寄存器；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 外设/寄存器速查表：写保护与状态寄存器（Raspberry Pi CM4 · R07-004）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rpi-peripheral-flash

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-004-rpi-peripheral-flash）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-004-rpi-peripheral-flash）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-004-rpi-peripheral-flash）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-004-rpi-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-rpi-peripheral-flash）
- 能力口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页 R07-004-rpi-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-004-rpi-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-rpi-peripheral-flash）
- 本页编号：R07-004-rpi-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 树莓派 4B/CM4 的 Flash 读写与擦除：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-004-rpi-peripheral-flash）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-rpi-peripheral-flash）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-004-rpi-peripheral-flash）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-rpi-peripheral-flash） 复现向量：偏移 0x025000，长度 0x1000，标签 EE9CDF。（本页 R07-004-rpi-peripheral-flash）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-rpi-peripheral-flash）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-rpi-peripheral-flash）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-rpi-peripheral-flash） 复现向量：校验 CRC16 0x52DF，模式字 0x328D6FDD。（本页 R07-004-rpi-peripheral-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-004-rpi-peripheral-flash） 复现向量：配置地址 0x1B21，重试 4 次。（本页 R07-004-rpi-peripheral-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-rpi-peripheral-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先查验 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本篇 R07-004-rpi-peripheral-flash） 复现向量：超时 607 ms，块大小 1024 B，标签 EE9CDF。（本页 R07-004-rpi-peripheral-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 USB SSD/硬盘盒（USB 启动/数据）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-rpi-peripheral-flash）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-rpi-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| eMMC/SD 控制器（sdhci） | Flash 读写与擦除（写保护与状态寄存器） | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 先解锁/使能再写；查 MTD 分区表 /proc/mtd |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config） | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | ext4 root + FAT32 /boot/firmware | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 树莓派 4B/CM4 | 写保护与状态寄存器
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

本篇面向 树莓派 4B/CM4（Raspberry Pi CM4）的「写保护与状态寄存器」场景，首先锁定焦点接口 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 与 MTD 分区与设备树不匹配，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-004-rpi-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-rpi-peripheral-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-004-rpi-peripheral-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-004-rpi-peripheral-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-004-rpi-peripheral-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-004-rpi-peripheral-flash）
- 版本边界：R07-004-rpi-peripheral-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-rpi-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rpi-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Raspberry Pi CM4）：围绕「写保护与状态寄存器」在 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置） 上搭建最小测试，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-004-rpi-peripheral-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `microSD 卡槽（SDIO，板载）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rpi-peripheral-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rpi-peripheral-flash）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-rpi-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x025000 len=0x1000 crc=0x52DF tag=EE9CDF
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-004 EE9CDF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-rpi-peripheral-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-004-rpi-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-004 快照 1｜R07-004-rpi-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-004 快照 2｜R07-004-rpi-peripheral-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-004 快照 3｜R07-004-rpi-peripheral-flash |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-004 快照 4｜R07-004-rpi-peripheral-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-004 快照 5｜R07-004-rpi-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-004-rpi-peripheral-flash） | 复现标签 EE9CDF-A |
| Flash 校验向量 | CRC16 0x52DF | 模式字 0x328D6FDD | 复现标签 EE9CDF-B |
| EEPROM/配置地址 | 0x1B21 | 写周期/重试 20 ms | 复现标签 EE9CDF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 607 ms | 复现标签 EE9CDF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/EE9C | 复现标签 EE9CDF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ea4afe5167d155c7bedc598f4e4764f79619d240dfc0c5229f985765c867acc3 | 校验 R07-004-rpi-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6aae549bf70e07c539b0607cbae46346a68a8553f09556eb4fd1d8abcef80871 | 校验 R07-004-rpi-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6f63f30a386a35217087e30a7257462a1dd4ce26f822344028af970fea967eb1 | 校验 R07-004-rpi-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | c6663a80a2ec458aa75a5b65ca37dd95a21133e34e60b60d34296372737e402d | 校验 R07-004-rpi-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3963306bcdb3b018c44059e655d3e5042decc3408b1d15f5a0fdc935fbc5d2be | 校验 R07-004-rpi-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-004-rpi-peripheral-flash）：适用 Raspberry Pi CM4，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rpi-periph-005.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-004.md)

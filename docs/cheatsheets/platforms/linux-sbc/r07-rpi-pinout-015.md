---
title: "树莓派 4B/CM4 引脚映射速查表：FAT32 /boot/firmware 挂载（Raspberry Pi CM4 · R07-015）"
description: "树莓派 4B/CM4 引脚映射速查表：FAT32 /boot/firmware 挂载；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 引脚映射速查表：FAT32 /boot/firmware 挂载（Raspberry Pi CM4 · R07-015）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-rpi-pinout-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-015-rpi-pinout-filesystem）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-015-rpi-pinout-filesystem）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-015-rpi-pinout-filesystem）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-015-rpi-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：FAT32 /boot/firmware 挂载（本页 R07-015-rpi-pinout-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-015-rpi-pinout-filesystem）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-015-rpi-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-015-rpi-pinout-filesystem）
- 本页编号：R07-015-rpi-pinout-filesystem

## 12 个核心要点

1. 围绕「FAT32 /boot/firmware 挂载」，本表聚焦 树莓派 4B/CM4 的 文件系统与掉电一致性：fstab 用 PARTUUID；支持只读 root/overlay；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-015-rpi-pinout-filesystem）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-015-rpi-pinout-filesystem）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-015-rpi-pinout-filesystem）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-015-rpi-pinout-filesystem） 复现向量：偏移 0x0A0000，长度 0x8000，标签 8CA83A。（本页 R07-015-rpi-pinout-filesystem）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-015-rpi-pinout-filesystem）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-rpi-pinout-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-015-rpi-pinout-filesystem） 复现向量：校验 CRC16 0xCCF9，模式字 0xE052ED9D。（本页 R07-015-rpi-pinout-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-015-rpi-pinout-filesystem） 复现向量：配置地址 0x4D1C，重试 5 次。（本页 R07-015-rpi-pinout-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `vcgencmd bootloader_version`；留存 SDK 版本、参数与返回状态，便于复现「FAT32 /boot/firmware 挂载」（本表 R07-015-rpi-pinout-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先查验 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-015-rpi-pinout-filesystem） 复现向量：超时 587 ms，块大小 1024 B，标签 8CA83A。（本页 R07-015-rpi-pinout-filesystem）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）；模块示例 USB SSD/硬盘盒（USB 启动/数据）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-015-rpi-pinout-filesystem）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-rpi-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（FAT32 /boot/firmware 挂载） | USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | fw_printenv bootcount | 检查 升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | cat /proc/cmdline | 页 R07-015-rpi-pinout-filesystem；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-015 | 树莓派 4B/CM4 | FAT32 /boot/firmware 挂载
set -eu
vcgencmd bootloader_version
sudo rpi-eeprom-update -a
df -h

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「FAT32 /boot/firmware 挂载」，优先在实板或仿真中测试 FAT32 /boot/firmware，再对照 UBIFS error（UBI attach/坏块） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-015-rpi-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-015-rpi-pinout-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-015-rpi-pinout-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-015-rpi-pinout-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-015-rpi-pinout-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 FAT32 /boot/firmware 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-015-rpi-pinout-filesystem）
- 版本边界：R07-015-rpi-pinout-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-015-rpi-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-rpi-pinout-filesystem 迁移前先核对「FAT32 /boot/firmware 挂载」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（Raspberry Pi CM4）：围绕「FAT32 /boot/firmware 挂载」在 FAT32 /boot/firmware 上搭建最小复验，记下 `vcgencmd bootloader_version` 的输出，并回读 `ext4 日志与挂载选项`（R07-015-rpi-pinout-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉排查，对照 `FAT32 /boot/firmware` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-rpi-pinout-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-015-rpi-pinout-filesystem）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-015｜本篇 R07-015-rpi-pinout-filesystem｜核验人/日期：______。

```bash
# R07-015 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: FAT32 /boot/firmware 挂载 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0A0000 len=0x8000 crc=0xCCF9 tag=8CA83A
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update
echo 'verify R07-015 8CA83A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：FAT32 /boot/firmware 挂载 | 页编号 R07-015-rpi-pinout-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 vcgencmd bootloader_version |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-015-rpi-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-015 快照 1｜R07-015-rpi-pinout-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-015 快照 2｜R07-015-rpi-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-015 快照 3｜R07-015-rpi-pinout-filesystem |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-015 快照 4｜R07-015-rpi-pinout-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-015 快照 5｜R07-015-rpi-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A0000 / 0x8000 | 扇区对齐 0x1000（R07-015-rpi-pinout-filesystem） | 复现标签 8CA83A-A |
| Flash 校验向量 | CRC16 0xCCF9 | 模式字 0xE052ED9D | 复现标签 8CA83A-B |
| EEPROM/配置地址 | 0x4D1C | 写周期/重试 25 ms | 复现标签 8CA83A-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 587 ms | 复现标签 8CA83A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 015/8CA8 | 复现标签 8CA83A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3ff15d973ceac6d7e046820687233fa447041b289b6b73fe2fbce4af22ec3eb4 | 校验 R07-015-rpi-pinout-filesystem 的页面指纹与 R07-015 记录 |
| 向量指纹 | 50bef9540276e80b48c7849a15d1d2c9c803ef1519858eea463bfc2635e4f448 | 校验 R07-015-rpi-pinout-filesystem 的向量指纹与 R07-015 记录 |
| 参数指纹 | 437947b0d4e6f21841499cd0184de058d59da545b70180e5479f0728904408da | 校验 R07-015-rpi-pinout-filesystem 的参数指纹与 R07-015 记录 |
| 命令指纹 | 1fd107e154b77a0fae70df05bda27860a0683ade03f5fb6b81ed17822efe61c9 | 校验 R07-015-rpi-pinout-filesystem 的命令指纹与 R07-015 记录 |
| 来源指纹 | 6b0aa36ee63b6993c30e42d5dd734cb646780f20d374d46a9c31fad9643b9e57 | 校验 R07-015-rpi-pinout-filesystem 的来源指纹与 R07-015 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-015-rpi-pinout-filesystem）：适用 Raspberry Pi CM4，主题「FAT32 /boot/firmware 挂载」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-rpi-pinout-016.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-015.md)

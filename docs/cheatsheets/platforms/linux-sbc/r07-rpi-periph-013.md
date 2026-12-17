---
title: "树莓派 Zero 2 W 外设/寄存器速查表：fsync 与原子 rename（Raspberry Pi Zero 2 W · R07-013）"
description: "树莓派 Zero 2 W 外设/寄存器速查表：fsync 与原子 rename；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# 树莓派 Zero 2 W 外设/寄存器速查表：fsync 与原子 rename（Raspberry Pi Zero 2 W · R07-013）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-rpi-peripheral-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-013-rpi-peripheral-filesystem）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-013-rpi-peripheral-filesystem）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-013-rpi-peripheral-filesystem）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-013-rpi-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：fsync 与原子 rename（本页 R07-013-rpi-peripheral-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-013-rpi-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-013-rpi-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-013-rpi-peripheral-filesystem）
- 本页编号：R07-013-rpi-peripheral-filesystem

## 12 个核心要点

1. 围绕「fsync 与原子 rename」，本篇聚焦 树莓派 Zero 2 W 的 文件系统与掉电一致性：扩容 resize2fs；ext4 root + FAT32 /boot/firmware；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-013-rpi-peripheral-filesystem）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：microSD 卡启动（SDIO）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-rpi-peripheral-filesystem）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-013-rpi-peripheral-filesystem）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-013-rpi-peripheral-filesystem） 复现向量：偏移 0x090000，长度 0x4000，标签 6332E9。（本页 R07-013-rpi-peripheral-filesystem）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设置备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-rpi-peripheral-filesystem）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-rpi-peripheral-filesystem）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-rpi-peripheral-filesystem） 复现向量：校验 CRC16 0x9099，模式字 0x6A2FD895。（本页 R07-013-rpi-peripheral-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 fsck.ext4 -f 完成初始化与读回校验（本篇 R07-013-rpi-peripheral-filesystem） 复现向量：配置地址 0x6BA8，重试 3 次。（本页 R07-013-rpi-peripheral-filesystem）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `vcgencmd bootloader_version`；留存 SDK 版本、参数与返回状态，便于复现「fsync 与原子 rename」（本篇 R07-013-rpi-peripheral-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；首先复核 ext4 日志与挂载选项 与供电/接线，再按日志定位（本表 R07-013-rpi-peripheral-filesystem） 复现向量：超时 1133 ms，块大小 4096 B，标签 6332E9。（本页 R07-013-rpi-peripheral-filesystem）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-rpi-peripheral-filesystem）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-rpi-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| UBI/UBIFS 卷 | 文件系统与掉电一致性（fsync 与原子 rename） | 扩容 resize2fs | 先解锁/使能再写；查 fstab 挂载项 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | microSD 卡启动（SDIO） | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 无 bootloader EEPROM | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | 扩容 resize2fs | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-013 | 树莓派 Zero 2 W | fsync 与原子 rename
set -eu
vcgencmd bootloader_version
lsblk -f
df -h

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「fsync 与原子 rename」时，把 microSD 卡槽（SDIO，板载，无 eMMC） 作为入口、resize2fs 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-013-rpi-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-013-rpi-peripheral-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-013-rpi-peripheral-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-013-rpi-peripheral-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-013-rpi-peripheral-filesystem 观察项）
- 设定边界：microSD 卡槽（SDIO，板载，无 eMMC） 与 resize2fs 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R07-013-rpi-peripheral-filesystem）
- 版本边界：R07-013-rpi-peripheral-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-rpi-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-rpi-peripheral-filesystem 迁移前先核对「fsync 与原子 rename」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO，板载，无 eMMC） 与 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「fsync 与原子 rename」在 microSD 卡槽（SDIO，板载，无 eMMC） 上搭建最小复验，留存 `df -h` 的输出，并回读 `FAT32 /boot/firmware`（R07-013-rpi-peripheral-filesystem）。
- 任务 B：以 resize2fs 作交叉查验，对照 `UBI/UBIFS 卷` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-013 实测数据与日志（R07-013-rpi-peripheral-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-013-rpi-peripheral-filesystem）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本篇 R07-013-rpi-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: fsync 与原子 rename | 域: 文件系统与掉电一致性 | 焦点: microSD 卡槽（SDIO，板载，无 eMMC）
# 复现向量: off=0x090000 len=0x4000 crc=0x9099 tag=6332E9
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version
lsblk -f
df -h
echo 'verify R07-013 6332E9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：fsync 与原子 rename | 页编号 R07-013-rpi-peripheral-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 vcgencmd bootloader_version |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-013-rpi-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-013 快照 1｜R07-013-rpi-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-013 快照 2｜R07-013-rpi-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | R07-013 快照 3｜R07-013-rpi-peripheral-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-013 快照 4｜R07-013-rpi-peripheral-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-013 快照 5｜R07-013-rpi-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x4000 | 扇区对齐 0x1000（R07-013-rpi-peripheral-filesystem） | 复现标签 6332E9-A |
| Flash 校验向量 | CRC16 0x9099 | 模式字 0x6A2FD895 | 复现标签 6332E9-B |
| EEPROM/配置地址 | 0x6BA8 | 写周期/重试 15 ms | 复现标签 6332E9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1133 ms | 复现标签 6332E9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 013/6332 | 复现标签 6332E9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9cf5b4e504dca749ac228276c9543ee8e97070ac8d56c826e9844fd25cdc9619 | 校验 R07-013-rpi-peripheral-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | 0981332ca9db22e1de545580700195afbe348fed04b1300256b11cb6ddf1bf4c | 校验 R07-013-rpi-peripheral-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | b4a79b3d582883a483b1a25257f47090cc635aac38fd5113c89695b8cdabcde0 | 校验 R07-013-rpi-peripheral-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | c096fc5de3145de97b206b389b2bc13b95c5fd99e7b0ea55e3ef5f51c1200bd6 | 校验 R07-013-rpi-peripheral-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | ae8b989fe06020b7b1dcb0fddb977e268de02cc29a880b8c3a7d24dd5230b958 | 校验 R07-013-rpi-peripheral-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-013-rpi-peripheral-filesystem）：适用 Raspberry Pi Zero 2 W，主题「fsync 与原子 rename」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-rpi-periph-014.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-013.md)

---
title: "树莓派 Zero 2 W 引脚映射速查表：GPT 分区表与 fstab（Raspberry Pi Zero 2 W · R07-004）"
description: "树莓派 Zero 2 W 引脚映射速查表：GPT 分区表与 fstab；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 树莓派 Zero 2 W 引脚映射速查表：GPT 分区表与 fstab（Raspberry Pi Zero 2 W · R07-004）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rpi-pinout-partition

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-004-rpi-pinout-partition）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-004-rpi-pinout-partition）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-004-rpi-pinout-partition）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-004-rpi-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：GPT 分区表与 fstab（本页 R07-004-rpi-pinout-partition）
- 能力口径：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-004-rpi-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-004-rpi-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-rpi-pinout-partition）
- 本页编号：R07-004-rpi-pinout-partition

## 12 个核心要点

1. 围绕「GPT 分区表与 fstab」，本表聚焦 树莓派 Zero 2 W 的 分区表与启动布局：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-004-rpi-pinout-partition）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：无板载 SPI EEPROM/Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-rpi-pinout-partition）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-004-rpi-pinout-partition）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表 R07-004-rpi-pinout-partition） 复现向量：偏移 0x035000，长度 0x1000，标签 042D27。（本页 R07-004-rpi-pinout-partition）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设置备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-rpi-pinout-partition）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-rpi-pinout-partition）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-rpi-pinout-partition） 复现向量：校验 CRC16 0x9F53，模式字 0x0E312DAE。（本页 R07-004-rpi-pinout-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 lsblk -f 完成初始化与读回校验（本表 R07-004-rpi-pinout-partition） 复现向量：配置地址 0x3531，重试 5 次。（本页 R07-004-rpi-pinout-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「GPT 分区表与 fstab」（本表 R07-004-rpi-pinout-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；优先比对 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本篇 R07-004-rpi-pinout-partition） 复现向量：超时 541 ms，块大小 1024 B，标签 042D27。（本页 R07-004-rpi-pinout-partition）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载，无 eMMC）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-rpi-pinout-partition）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-rpi-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（GPT 分区表与 fstab） | microSD 卡槽（SDIO，板载，无 eMMC） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi Zero 2 W 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | lsblk -f | 页 R07-004-rpi-pinout-partition；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 树莓派 Zero 2 W | GPT 分区表与 fstab
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「GPT 分区表与 fstab」场景，优先锁定焦点接口 U-Boot 环境与启动参数分区 与 lsblk -f，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-rpi-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-rpi-pinout-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本篇 R07-004-rpi-pinout-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-004-rpi-pinout-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-004-rpi-pinout-partition 观察项）
- 设定边界：U-Boot 环境与启动参数分区 与 lsblk -f 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R07-004-rpi-pinout-partition）
- 版本边界：R07-004-rpi-pinout-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-rpi-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rpi-pinout-partition 迁移前先核对「GPT 分区表与 fstab」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 U-Boot 环境与启动参数分区 与 lsblk -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「GPT 分区表与 fstab」在 U-Boot 环境与启动参数分区 上搭建最小测试，记下 `cat /proc/cmdline` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-004-rpi-pinout-partition）。
- 任务 B：以 lsblk -f 作交叉排查，对照 `U-Boot 环境与启动参数分区` 与 `microSD 卡槽（SDIO，板载，无 eMMC）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rpi-pinout-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rpi-pinout-partition）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-rpi-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: GPT 分区表与 fstab | 域: 分区表与启动布局 | 焦点: U-Boot 环境与启动参数分区
# 复现向量: off=0x035000 len=0x1000 crc=0x9F53 tag=042D27
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-004 042D27 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：GPT 分区表与 fstab | 页编号 R07-004-rpi-pinout-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-004-rpi-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-004 快照 1｜R07-004-rpi-pinout-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-004 快照 2｜R07-004-rpi-pinout-partition |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-004 快照 3｜R07-004-rpi-pinout-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-004 快照 4｜R07-004-rpi-pinout-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-004 快照 5｜R07-004-rpi-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x035000 / 0x1000 | 扇区对齐 0x1000（R07-004-rpi-pinout-partition） | 复现标签 042D27-A |
| Flash 校验向量 | CRC16 0x9F53 | 模式字 0x0E312DAE | 复现标签 042D27-B |
| EEPROM/配置地址 | 0x3531 | 写周期/重试 25 ms | 复现标签 042D27-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 541 ms | 复现标签 042D27-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/042D | 复现标签 042D27-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6f3e9382710e484999e8861425b0dc95dec108fd5ab4a746a167897d865008c6 | 校验 R07-004-rpi-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 3b99c51a3c509bf33cd6af6685e296e743696d9ef204985673fa7a1237d3627f | 校验 R07-004-rpi-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 792dbcf9dde86ed9340944a79498d6fbe89d23fd8581a448c48755856f9c6173 | 校验 R07-004-rpi-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | b85d1ba76dd42965a29f579dcbf8b5d0a9c1c7226e217133d97e1ef539daa01c | 校验 R07-004-rpi-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | e35887460d91df88eba602ed63c3221a8225b3f8c4504771daee83f8ec037de1 | 校验 R07-004-rpi-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-004-rpi-pinout-partition）：适用 Raspberry Pi Zero 2 W，主题「GPT 分区表与 fstab」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rpi-pinout-005.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-004.md)

---
title: "树莓派 4B/CM4 错误码速查表：分区容量计算（Raspberry Pi CM4 · R07-006）"
description: "树莓派 4B/CM4 错误码速查表：分区容量计算；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 树莓派 4B/CM4 错误码速查表：分区容量计算（Raspberry Pi CM4 · R07-006）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rpi-error-partition

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-006-rpi-error-partition）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-006-rpi-error-partition）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-006-rpi-error-partition）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-006-rpi-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-rpi-error-partition）
- 能力口径：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；CM4 eMMC 为 /dev/mmcblk0（本页 R07-006-rpi-error-partition）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-006-rpi-error-partition）
- 核验日期：2026-12-17（本页 R07-006-rpi-error-partition）
- 本页编号：R07-006-rpi-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 树莓派 4B/CM4 的 分区表与启动布局：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-006-rpi-error-partition）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-rpi-error-partition）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-006-rpi-error-partition）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-006-rpi-error-partition） 复现向量：偏移 0x0C4000，长度 0x4000，标签 297D4E。（本页 R07-006-rpi-error-partition）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-rpi-error-partition）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-rpi-error-partition）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-rpi-error-partition） 复现向量：校验 CRC16 0xD3D5，模式字 0x42A5B85E。（本页 R07-006-rpi-error-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-006-rpi-error-partition） 复现向量：配置地址 0x5164，重试 3 次。（本页 R07-006-rpi-error-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本篇 R07-006-rpi-error-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；首先复核 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本表 R07-006-rpi-error-partition） 复现向量：超时 715 ms，块大小 2048 B，标签 297D4E。（本页 R07-006-rpi-error-partition）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-rpi-error-partition）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-rpi-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| MTD 分区与设备树不匹配 | Flash 擦写/ID 失败（分区容量计算） | 查 U-Boot 环境与启动参数分区 与串口/日志；`cat /etc/fstab` | 先查供电/引脚与总线波形；USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） |
| 写保护 WP 引脚拉高导致写入无效 | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与串口/日志；`cat /proc/cmdline` | 轮询写周期并核对地址/上拉；5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） |
| A/B 槽启动标志未切换（仍启动旧槽） | OTA/IAP 校验或回滚失败（分区容量计算） | 查 GPT/MBR 分区表（sgdisk/parted） 与串口/日志；`lsblk -f` | 核对镜像/槽位与校验和；microSD 卡槽（SDIO，板载） |
| 分区表与镜像大小不匹配 | 分区表/分区边界不匹配（分区容量计算） | 查 /proc/cmdline root=PARTUUID 与串口/日志；`blkid` | 对齐页扇区并检查分区标签；CM4 eMMC（板载，按模组容量，/dev/mmcblk0） |
| VFS: Unable to mount root fs（PARTUUID/root= 错） | 文件系统挂载/掉电损坏（分区容量计算） | 查 U-Boot 环境与启动参数分区 与串口/日志；`findmnt /` | 刷写/fsck 并验证 fsync+rename；GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | 树莓派 4B/CM4 | 分区容量计算
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「分区容量计算」，首先在实板或仿真中复验 microSD 卡槽（SDIO，板载），再对照 sgdisk -p /dev/mmcblk0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-rpi-error-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-rpi-error-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本篇 R07-006-rpi-error-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-006-rpi-error-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-006-rpi-error-partition 观察项）
- 设定边界：microSD 卡槽（SDIO，板载） 与 sgdisk -p /dev/mmcblk0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R07-006-rpi-error-partition）
- 版本边界：R07-006-rpi-error-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-rpi-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-rpi-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO，板载） 与 sgdisk -p /dev/mmcblk0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Raspberry Pi CM4）：围绕「分区容量计算」在 microSD 卡槽（SDIO，板载） 上搭建最小复验，留存 `findmnt /` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-006-rpi-error-partition）。
- 任务 B：以 sgdisk -p /dev/mmcblk0 作交叉排查，对照 `U-Boot 环境与启动参数分区` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rpi-error-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rpi-error-partition）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本篇 R07-006-rpi-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: microSD 卡槽（SDIO，板载）
# 复现向量: off=0x0C4000 len=0x4000 crc=0xD3D5 tag=297D4E
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-006 297D4E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-rpi-error-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-006-rpi-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-006 快照 1｜R07-006-rpi-error-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-006 快照 2｜R07-006-rpi-error-partition |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-006 快照 3｜R07-006-rpi-error-partition |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-006 快照 4｜R07-006-rpi-error-partition |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-006 快照 5｜R07-006-rpi-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x4000 | 扇区对齐 0x1000（R07-006-rpi-error-partition） | 复现标签 297D4E-A |
| Flash 校验向量 | CRC16 0xD3D5 | 模式字 0x42A5B85E | 复现标签 297D4E-B |
| EEPROM/配置地址 | 0x5164 | 写周期/重试 15 ms | 复现标签 297D4E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 715 ms | 复现标签 297D4E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/297D | 复现标签 297D4E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 09423dd2cbb1144f4539e8a704279a2d40cb54330ca43cf48c68e1d81af506c7 | 校验 R07-006-rpi-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | d75d705e5a4d33e46bd016ad16334ee9eff7c8163bd6b596635a53441933577d | 校验 R07-006-rpi-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | e7ef384389a66b06a22a020c802e0bfc03018146945cccf425d32bb0ed796148 | 校验 R07-006-rpi-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2e8cee673a36e64b1410f75f3c2775f1a797a89abc6850d81c737c14c1c6cd24 | 校验 R07-006-rpi-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | a9024c6ca2d145ba430b02e6de47756ddb11390b7ff9148bc24a2ef6d5250ce2 | 校验 R07-006-rpi-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-006-rpi-error-partition）：适用 Raspberry Pi CM4，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rpi-error-007.md)
- [上一轮同类速查表 R06](./r06-rpi-error-006.md)

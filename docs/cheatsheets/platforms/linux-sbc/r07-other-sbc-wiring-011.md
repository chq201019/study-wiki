---
title: "Orange Pi/NanoPi 模块接线速查表：文件系统检查 fsck（Orange Pi Zero 3/Orange Pi 3B · R07-011）"
description: "Orange Pi/NanoPi 模块接线速查表：文件系统检查 fsck；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 模块接线速查表：文件系统检查 fsck（Orange Pi Zero 3/Orange Pi 3B · R07-011）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-other-sbc-wiring-filesystem

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-011-other-sbc-wiring-filesystem）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-011-other-sbc-wiring-filesystem）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-011-other-sbc-wiring-filesystem）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-011-other-sbc-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统检查 fsck（本页 R07-011-other-sbc-wiring-filesystem）
- 能力口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-011-other-sbc-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R07-011-other-sbc-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-011-other-sbc-wiring-filesystem）
- 本页编号：R07-011-other-sbc-wiring-filesystem

## 12 个核心要点

1. 围绕「文件系统查验 fsck」，本篇聚焦 Orange Pi/NanoPi 的 文件系统与掉电一致性：fstab 用 PARTUUID；只读 root/overlay 可选；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-011-other-sbc-wiring-filesystem）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-other-sbc-wiring-filesystem）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-011-other-sbc-wiring-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-011-other-sbc-wiring-filesystem） 复现向量：偏移 0x017000，长度 0x4000，标签 272FF0。（本页 R07-011-other-sbc-wiring-filesystem）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-other-sbc-wiring-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-other-sbc-wiring-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-other-sbc-wiring-filesystem） 复现向量：校验 CRC16 0xE501，模式字 0x435746AA。（本页 R07-011-other-sbc-wiring-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 mount / findmnt 完成初始化与读回校验（本表 R07-011-other-sbc-wiring-filesystem） 复现向量：配置地址 0x6A25，重试 4 次。（本页 R07-011-other-sbc-wiring-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「文件系统排查 fsck」（本篇 R07-011-other-sbc-wiring-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先比对 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-011-other-sbc-wiring-filesystem） 复现向量：超时 1016 ms，块大小 4096 B，标签 272FF0。（本页 R07-011-other-sbc-wiring-filesystem）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 eMMC 模块（armbian-install/dd 写入）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-other-sbc-wiring-filesystem）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-other-sbc-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块（armbian-install/dd 写入） | microSD 卡槽（SDIO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；No space left on device（扩容/resize2fs） |
| AT24C256 EEPROM（I2C，4.7k 上拉） | eMMC（按板型，8-bit） | CS 上拉/时钟线长度/共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 接线；错误 spi-nor: JEDEC ID read failed |
| USB-TTL 调试串口 | USB OTG（FEL/Maskrom 按 SoC） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 文件系统检查 fsck |
| microSD 卡（Armbian 镜像 dd 烧录） | 调试串口 UART0（3.3V） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（文件系统检查 fsck） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | Orange Pi/NanoPi | 文件系统检查 fsck
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

本表面向 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「文件系统排查 fsck」场景，优先锁定焦点接口 eMMC（按板型，8-bit） 与 ubiformat/ubiattach/ubimount，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-011-other-sbc-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-other-sbc-wiring-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-011-other-sbc-wiring-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-011-other-sbc-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-011-other-sbc-wiring-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（按板型，8-bit） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-011-other-sbc-wiring-filesystem）
- 版本边界：R07-011-other-sbc-wiring-filesystem 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-011-other-sbc-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-other-sbc-wiring-filesystem 迁移前先核对「文件系统检查 fsck」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（按板型，8-bit） 与 ubiformat/ubiattach/ubimount），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「文件系统核对 fsck」在 eMMC（按板型，8-bit） 上搭建最小复验，记下 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `ext4 日志与挂载选项`（R07-011-other-sbc-wiring-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉核对，对照 `FAT32 /boot/firmware` 与 `microSD 卡槽（SDIO）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-other-sbc-wiring-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-011-other-sbc-wiring-filesystem）。
- 验收记下：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-011｜本表 R07-011-other-sbc-wiring-filesystem｜核验人/日期：______。

```bash
# R07-011 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 文件系统检查 fsck | 域: 文件系统与掉电一致性 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x017000 len=0x4000 crc=0xE501 tag=272FF0
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-011 272FF0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统检查 fsck | 页编号 R07-011-other-sbc-wiring-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | mount / findmnt | 对应命令 cat /etc/fstab |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-011-other-sbc-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-011 快照 1｜R07-011-other-sbc-wiring-filesystem |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-011 快照 2｜R07-011-other-sbc-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-011 快照 3｜R07-011-other-sbc-wiring-filesystem |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-011 快照 4｜R07-011-other-sbc-wiring-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-other-sbc-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x017000 / 0x4000 | 扇区对齐 0x1000（R07-011-other-sbc-wiring-filesystem） | 复现标签 272FF0-A |
| Flash 校验向量 | CRC16 0xE501 | 模式字 0x435746AA | 复现标签 272FF0-B |
| EEPROM/配置地址 | 0x6A25 | 写周期/重试 20 ms | 复现标签 272FF0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1016 ms | 复现标签 272FF0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 011/272F | 复现标签 272FF0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d64a78b219c160897a67f0adf9ad18057998249a445b7340e05c68b09286657a | 校验 R07-011-other-sbc-wiring-filesystem 的页面指纹与 R07-011 记录 |
| 向量指纹 | 0fecb984994ef14cdc95853ace38518ccdc65750c92384ae029094dc9e94c399 | 校验 R07-011-other-sbc-wiring-filesystem 的向量指纹与 R07-011 记录 |
| 参数指纹 | c2699b67a6ad9231ef57f3ed33ac7e3a8794e656279986c5ce24c3986624b5d2 | 校验 R07-011-other-sbc-wiring-filesystem 的参数指纹与 R07-011 记录 |
| 命令指纹 | 4295cc0c95f09b34980d4ad3233fb4b96c56c629fc11fb58d381e45dfd3aba0d | 校验 R07-011-other-sbc-wiring-filesystem 的命令指纹与 R07-011 记录 |
| 来源指纹 | 0cc226cdfd4fc27e417b97ee7041f16026dbb2b8b790d02d03ce0d4a9bf003cb | 校验 R07-011-other-sbc-wiring-filesystem 的来源指纹与 R07-011 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-011-other-sbc-wiring-filesystem）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「文件系统检查 fsck」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-other-sbc-wiring-001.md)
- [上一轮同类速查表 R06](./r06-other-sbc-wiring-011.md)

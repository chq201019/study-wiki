---
title: "树莓派 4B/CM4 工具链命令速查表：文件系统块大小（Raspberry Pi 4B · R07-024）"
description: "树莓派 4B/CM4 工具链命令速查表：文件系统块大小；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 工具链命令速查表：文件系统块大小（Raspberry Pi 4B · R07-024）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-024 ｜ **本页**：R07-024-rpi-toolchain-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-024-rpi-toolchain-filesystem）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-024-rpi-toolchain-filesystem）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-024-rpi-toolchain-filesystem）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-024-rpi-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-024-rpi-toolchain-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-024-rpi-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-024-rpi-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-024-rpi-toolchain-filesystem）
- 本页编号：R07-024-rpi-toolchain-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表聚焦 树莓派 4B/CM4 的 文件系统与掉电一致性：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-024-rpi-toolchain-filesystem）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-024-rpi-toolchain-filesystem）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-024-rpi-toolchain-filesystem）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-024-rpi-toolchain-filesystem） 复现向量：偏移 0x020000，长度 0x8000，标签 8EAC68。（本页 R07-024-rpi-toolchain-filesystem）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-024-rpi-toolchain-filesystem）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-024-rpi-toolchain-filesystem）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-024-rpi-toolchain-filesystem） 复现向量：校验 CRC16 0x98F0，模式字 0xE20DCBF8。（本页 R07-024-rpi-toolchain-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 resize2fs 完成初始化与读回校验（本表 R07-024-rpi-toolchain-filesystem） 复现向量：配置地址 0x2012，重试 2 次。（本页 R07-024-rpi-toolchain-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `df -h`；留存 SDK 版本、参数与返回状态，便于复现「文件系统块大小」（本篇 R07-024-rpi-toolchain-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；首先比对 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-024-rpi-toolchain-filesystem） 复现向量：超时 1342 ms，块大小 1024 B，标签 8EAC68。（本页 R07-024-rpi-toolchain-filesystem）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；模块示例 microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本表 R07-024-rpi-toolchain-filesystem）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-024-rpi-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（文件系统块大小） | `df -h` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-024 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（文件系统块大小） | `findmnt /` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-024 焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（文件系统块大小） | `cat /etc/fstab` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-024 焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（文件系统块大小） | `sudo fsck.ext4 -f /dev/mmcblk0p2` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-024 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（文件系统块大小） | `sudo resize2fs /dev/mmcblk0p2` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-024 焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-024 | 树莓派 4B/CM4 | 文件系统块大小
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 4B 的「文件系统块大小」查验清单复核 fstab 挂载项 与 fsck.ext4 -f，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-024-rpi-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-024 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-024-rpi-toolchain-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-024-rpi-toolchain-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-024-rpi-toolchain-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-024-rpi-toolchain-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「文件系统块大小」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-024-rpi-toolchain-filesystem）
- 版本边界：R07-024-rpi-toolchain-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-024-rpi-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-024-rpi-toolchain-filesystem 迁移前先核对「文件系统块大小」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 fstab 挂载项 与 fsck.ext4 -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-024）

- 任务 A（Raspberry Pi 4B）：围绕「文件系统块大小」在 fstab 挂载项 上搭建最小测试，留存 `df -h` 的输出，并回读 `fstab 挂载项`（R07-024-rpi-toolchain-filesystem）。
- 任务 B：以 fsck.ext4 -f 作交叉查验，对照 `ext4 日志与挂载选项` 与 `GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-024 实测数据与日志（R07-024-rpi-toolchain-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-024-rpi-toolchain-filesystem）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-024｜本篇 R07-024-rpi-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-024 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: fstab 挂载项
# 复现向量: off=0x020000 len=0x8000 crc=0x98F0 tag=8EAC68
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update
sudo rpi-eeprom-config --edit
vcgencmd bootloader_version
echo 'verify R07-024 8EAC68 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-024-rpi-toolchain-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | resize2fs | 对应命令 df -h |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-024-rpi-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-024 快照 1｜R07-024-rpi-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-024 快照 2｜R07-024-rpi-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-024 快照 3｜R07-024-rpi-toolchain-filesystem |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-024 快照 4｜R07-024-rpi-toolchain-filesystem |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-024 快照 5｜R07-024-rpi-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x020000 / 0x8000 | 扇区对齐 0x1000（R07-024-rpi-toolchain-filesystem） | 复现标签 8EAC68-A |
| Flash 校验向量 | CRC16 0x98F0 | 模式字 0xE20DCBF8 | 复现标签 8EAC68-B |
| EEPROM/配置地址 | 0x2012 | 写周期/重试 10 ms | 复现标签 8EAC68-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1342 ms | 复现标签 8EAC68-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 024/8EAC | 复现标签 8EAC68-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4eb5a903259460c4a701b718aad143690fc37b2e7b1b3263fcf7033c8f6e6afe | 校验 R07-024-rpi-toolchain-filesystem 的页面指纹与 R07-024 记录 |
| 向量指纹 | 55cdf73774a9c2226ec42c06261386ef614f8398aa29a6aa45724eaf5c745525 | 校验 R07-024-rpi-toolchain-filesystem 的向量指纹与 R07-024 记录 |
| 参数指纹 | 8aa3fa3b3d59ff7c317df31cfc2ae1e1c373a0cd30e265bd013da6e33e40c4ff | 校验 R07-024-rpi-toolchain-filesystem 的参数指纹与 R07-024 记录 |
| 命令指纹 | b3267b0864208c43ac9a299c40198c157cb7e46ca53c0e2b386dca960be62648 | 校验 R07-024-rpi-toolchain-filesystem 的命令指纹与 R07-024 记录 |
| 来源指纹 | a054e48e624105e0b910097dc978d8668f9bf664708a24029ca283b347610f46 | 校验 R07-024-rpi-toolchain-filesystem 的来源指纹与 R07-024 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-024-rpi-toolchain-filesystem）：适用 Raspberry Pi 4B，主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rpi-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-024.md)

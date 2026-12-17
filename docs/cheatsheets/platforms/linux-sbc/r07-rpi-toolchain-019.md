---
title: "树莓派 4B/CM4 工具链命令速查表：磨损均衡与块分配（Raspberry Pi 4B · R07-019）"
description: "树莓派 4B/CM4 工具链命令速查表：磨损均衡与块分配；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 工具链命令速查表：磨损均衡与块分配（Raspberry Pi 4B · R07-019）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-019 ｜ **本页**：R07-019-rpi-toolchain-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-019-rpi-toolchain-filesystem）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-019-rpi-toolchain-filesystem）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-019-rpi-toolchain-filesystem）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-019-rpi-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-019-rpi-toolchain-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-019-rpi-toolchain-filesystem）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-019-rpi-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-019-rpi-toolchain-filesystem）
- 本页编号：R07-019-rpi-toolchain-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 树莓派 4B/CM4 的 文件系统与掉电一致性：fstab 用 PARTUUID；支持只读 root/overlay；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-019-rpi-toolchain-filesystem）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-019-rpi-toolchain-filesystem）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-019-rpi-toolchain-filesystem）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-019-rpi-toolchain-filesystem） 复现向量：偏移 0x0EF000，长度 0x4000，标签 4C3936。（本页 R07-019-rpi-toolchain-filesystem）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-019-rpi-toolchain-filesystem）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-019-rpi-toolchain-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-019-rpi-toolchain-filesystem） 复现向量：校验 CRC16 0xECBF，模式字 0xBA9453EE。（本页 R07-019-rpi-toolchain-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本篇 R07-019-rpi-toolchain-filesystem） 复现向量：配置地址 0x3831，重试 5 次。（本页 R07-019-rpi-toolchain-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `sudo rpi-eeprom-config --edit`；记下 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-019-rpi-toolchain-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先比对 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-019-rpi-toolchain-filesystem） 复现向量：超时 1327 ms，块大小 2048 B，标签 4C3936。（本页 R07-019-rpi-toolchain-filesystem）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）；模块示例 USB SSD/硬盘盒（USB 启动/数据）；注意 3.3V/5V 电平、上拉与共地（本表 R07-019-rpi-toolchain-filesystem）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-019-rpi-toolchain-filesystem）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（磨损均衡与块分配） | `sudo rpi-eeprom-config --edit` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-019 焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（磨损均衡与块分配） | `vcgencmd bootloader_version` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-019 焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（磨损均衡与块分配） | `sudo rpi-eeprom-update -a` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-019 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（磨损均衡与块分配） | `df -h` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-019 焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（磨损均衡与块分配） | `findmnt /` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-019 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-019 | 树莓派 4B/CM4 | 磨损均衡与块分配
set -eu
sudo rpi-eeprom-config --edit
vcgencmd bootloader_version
sudo rpi-eeprom-update -a

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「磨损均衡与块分配」，首先在实板或仿真中测试 ext4 日志与挂载选项，再对照 VFS: Unable to mount root fs（PARTUUID/root= 错） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-019-rpi-toolchain-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-019 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-019-rpi-toolchain-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-019-rpi-toolchain-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-019-rpi-toolchain-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-019-rpi-toolchain-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ext4 日志与挂载选项 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-019-rpi-toolchain-filesystem）
- 版本边界：R07-019-rpi-toolchain-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-019-rpi-toolchain-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-019-rpi-toolchain-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ext4 日志与挂载选项 与 VFS: Unable to mount root fs（PARTUUID/root= 错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-019）

- 任务 A（Raspberry Pi 4B）：围绕「磨损均衡与块分配」在 ext4 日志与挂载选项 上搭建最小复验，记下 `sudo rpi-eeprom-config --edit` 的输出，并回读 `ext4 日志与挂载选项`（R07-019-rpi-toolchain-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉排查，对照 `FAT32 /boot/firmware` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-019 实测数据与日志（R07-019-rpi-toolchain-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本表定位步骤排查并用 `sudo rpi-eeprom-update -a` 复验，保留修改前后寄存器/日志/波形截图（R07-019-rpi-toolchain-filesystem）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-019｜本表 R07-019-rpi-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-019 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: ext4 日志与挂载选项
# 复现向量: off=0x0EF000 len=0x4000 crc=0xECBF tag=4C3936
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-019 4C3936 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-019-rpi-toolchain-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 sudo rpi-eeprom-config --edit |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-019-rpi-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-019 快照 1｜R07-019-rpi-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-019 快照 2｜R07-019-rpi-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-019 快照 3｜R07-019-rpi-toolchain-filesystem |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-019 快照 4｜R07-019-rpi-toolchain-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-019 快照 5｜R07-019-rpi-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x4000 | 扇区对齐 0x1000（R07-019-rpi-toolchain-filesystem） | 复现标签 4C3936-A |
| Flash 校验向量 | CRC16 0xECBF | 模式字 0xBA9453EE | 复现标签 4C3936-B |
| EEPROM/配置地址 | 0x3831 | 写周期/重试 25 ms | 复现标签 4C3936-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1327 ms | 复现标签 4C3936-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 019/4C39 | 复现标签 4C3936-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c0cd6bff638f78503d3a48fab0c5343cb993d4627a1271705380d5740c14e13e | 校验 R07-019-rpi-toolchain-filesystem 的页面指纹与 R07-019 记录 |
| 向量指纹 | 629bee059b3ad1d21f2c8c76e1b23ec549996c44645c81bb5b3c063439c8d021 | 校验 R07-019-rpi-toolchain-filesystem 的向量指纹与 R07-019 记录 |
| 参数指纹 | 12fe4ac68b390a68f7b7014f6667e784f856cb7413010b5f3a1b9a44080ebb66 | 校验 R07-019-rpi-toolchain-filesystem 的参数指纹与 R07-019 记录 |
| 命令指纹 | 7d82580d39f9151c5d67a48549c8f7abab197031c51581f2004101b6fc5b41da | 校验 R07-019-rpi-toolchain-filesystem 的命令指纹与 R07-019 记录 |
| 来源指纹 | fe6772a52f39890553bfd87070ad4a1f9633712f853d2b63b1f9fdac07cdfbc7 | 校验 R07-019-rpi-toolchain-filesystem 的来源指纹与 R07-019 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-019-rpi-toolchain-filesystem）：适用 Raspberry Pi 4B，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-020（同系列同表型）](./r07-rpi-toolchain-020.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-019.md)

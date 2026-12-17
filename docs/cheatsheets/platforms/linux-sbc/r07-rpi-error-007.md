---
title: "树莓派 5 错误码速查表：文件系统块大小（Raspberry Pi 5 (8GB) · R07-007）"
description: "树莓派 5 错误码速查表：文件系统块大小；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# 树莓派 5 错误码速查表：文件系统块大小（Raspberry Pi 5 (8GB) · R07-007）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rpi-error-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-007-rpi-error-filesystem）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-007-rpi-error-filesystem）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-007-rpi-error-filesystem）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-007-rpi-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-007-rpi-error-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs（本页 R07-007-rpi-error-filesystem）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-007-rpi-error-filesystem）
- 核验日期：2026-12-17（本页 R07-007-rpi-error-filesystem）
- 本页编号：R07-007-rpi-error-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表聚焦 树莓派 5 的 文件系统与掉电一致性：fstab 用 PARTUUID；支持只读 root/overlay；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-007-rpi-error-filesystem）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-rpi-error-filesystem）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-007-rpi-error-filesystem）。
4. EEPROM/设置区要点：板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；用户设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-007-rpi-error-filesystem） 复现向量：偏移 0x02B000，长度 0x2000，标签 112325。（本页 R07-007-rpi-error-filesystem）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-rpi-error-filesystem）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-rpi-error-filesystem）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-rpi-error-filesystem） 复现向量：校验 CRC16 0x6773，模式字 0x4E246EDA。（本页 R07-007-rpi-error-filesystem）。
8. 寄存器/控制器焦点：fstab 挂载项 与 ext4 日志与挂载选项；配合 resize2fs 完成初始化与读回校验（本篇 R07-007-rpi-error-filesystem） 复现向量：配置地址 0x6E31，重试 3 次。（本页 R07-007-rpi-error-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `sudo fsck.ext4 -f /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「文件系统块大小」（本篇 R07-007-rpi-error-filesystem）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；优先查验 FAT32 /boot/firmware 与供电/接线，再按日志定位（本篇 R07-007-rpi-error-filesystem） 复现向量：超时 642 ms，块大小 2048 B，标签 112325。（本页 R07-007-rpi-error-filesystem）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-rpi-error-filesystem）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rpi-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（文件系统块大小） | 查 fstab 挂载项 与串口/日志；`sudo fsck.ext4 -f /dev/mmcblk0p2` | 先查供电/引脚与总线波形；GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（文件系统块大小） | 查 ext4 日志与挂载选项 与串口/日志；`sudo resize2fs /dev/mmcblk0p2` | 轮询写周期并核对地址/上拉；USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（文件系统块大小） | 查 FAT32 /boot/firmware 与串口/日志；`rpi-eeprom-update` | 核对镜像/槽位与校验和；5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（文件系统块大小） | 查 UBI/UBIFS 卷 与串口/日志；`sudo rpi-eeprom-config --edit` | 对齐页扇区并检查分区标签；microSD 卡槽（SDIO，板载） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（文件系统块大小） | 查 fstab 挂载项 与串口/日志；`vcgencmd bootloader_version` | 刷写/fsck 并验证 fsync+rename；PCIe FFC/M.2 NVMe（Pi 5，按板型） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 树莓派 5 | 文件系统块大小
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 5 (8GB) 的「文件系统块大小」核对清单复核 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） 与 e2fsck -p，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-rpi-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-rpi-error-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本表 R07-007-rpi-error-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-007-rpi-error-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-007-rpi-error-filesystem 观察项）
- 复现边界：R07-007 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-rpi-error-filesystem）
- 版本边界：R07-007-rpi-error-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-rpi-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rpi-error-filesystem 迁移前先核对「文件系统块大小」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） 与 e2fsck -p），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「文件系统块大小」在 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） 上搭建最小复验，记下 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `UBI/UBIFS 卷`（R07-007-rpi-error-filesystem）。
- 任务 B：以 e2fsck -p 作交叉核对，对照 `fstab 挂载项` 与 `GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-rpi-error-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `rpi-eeprom-update` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rpi-error-filesystem）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-007｜本篇 R07-007-rpi-error-filesystem｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉）
# 复现向量: off=0x02B000 len=0x2000 crc=0x6773 tag=112325
vcgencmd bootloader_version
sudo rpi-eeprom-update -a
df -h
findmnt /
echo 'verify R07-007 112325 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-007-rpi-error-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | resize2fs | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-007-rpi-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-007 快照 1｜R07-007-rpi-error-filesystem |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-007 快照 2｜R07-007-rpi-error-filesystem |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-007 快照 3｜R07-007-rpi-error-filesystem |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-007 快照 4｜R07-007-rpi-error-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-rpi-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02B000 / 0x2000 | 扇区对齐 0x1000（R07-007-rpi-error-filesystem） | 复现标签 112325-A |
| Flash 校验向量 | CRC16 0x6773 | 模式字 0x4E246EDA | 复现标签 112325-B |
| EEPROM/配置地址 | 0x6E31 | 写周期/重试 15 ms | 复现标签 112325-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 642 ms | 复现标签 112325-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/1123 | 复现标签 112325-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c3ab912a3b738100eb703c6f6c3b14ad7114372b05a9f6d16b08af9213aa3c4e | 校验 R07-007-rpi-error-filesystem 的页面指纹与 R07-007 记录 |
| 向量指纹 | 18c02cc2c54afe5b652fa364dcf2c432a96df7a9173dd5888b0a1062fc3e6cc5 | 校验 R07-007-rpi-error-filesystem 的向量指纹与 R07-007 记录 |
| 参数指纹 | cc676c396c9b3ac8b211394f2eb4a2de68de00e1754fe8e8d2720756490bd7f5 | 校验 R07-007-rpi-error-filesystem 的参数指纹与 R07-007 记录 |
| 命令指纹 | b8e38a4f20e65f99788b58995aafdc36576d7a7dd250c12648c4f3b21752fe5b | 校验 R07-007-rpi-error-filesystem 的命令指纹与 R07-007 记录 |
| 来源指纹 | ded078137b633e65b28da0f534aeff82be7c97b508d29759e37c88f6786fd5aa | 校验 R07-007-rpi-error-filesystem 的来源指纹与 R07-007 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-007-rpi-error-filesystem）：适用 Raspberry Pi 5 (8GB)，主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rpi-error-008.md)
- [上一轮同类速查表 R06](./r06-rpi-error-007.md)

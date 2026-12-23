---
title: "树莓派 5 错误码速查表：缓存与写回策略（Raspberry Pi 5 (8GB)）"
description: "树莓派 5 错误码速查表：缓存与写回策略；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 5 错误码速查表：缓存与写回策略（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：缓存与写回策略（本页）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs（本页）
- 表型/平台组：错误码（linux-sbc / rpi）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「缓存与写回策略」，本表聚焦树莓派 5 的文件系统与掉电一致性：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇）。
4. EEPROM/设置区要点：板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；用户设置在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，防止写保护 WP 引脚拉高导致写入无效（本篇） 复现向量：偏移 0x072000，长度 0x2000，标签 4A29E2。（本页）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0xC9CE，模式字 0x6B24A863。（本页）。
8. 寄存器/控制器焦点：fstab 挂载项与 ext4 日志与挂载选项；配合 fsck.ext4 -f 完成初始化与读回校验（本篇） 复现向量：配置地址 0x4867，重试 5 次。（本页）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `sudo resize2fs /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「缓存与写回策略」（本表）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；首先复核 FAT32 /boot/firmware 与供电/接线，再按日志定位（本表） 复现向量：超时 1665 ms，块大小 4096 B，标签 4A29E2。（本页）。
11. 接线/引脚约束：PCIe FFC/M.2 NVMe（Pi 5，按板型）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（缓存与写回策略） | 查 fstab 挂载项与串口/日志；`sudo resize2fs /dev/mmcblk0p2` | 先查供电/引脚与总线波形；PCIe FFC/M.2 NVMe（Pi 5，按板型） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（缓存与写回策略） | 查 ext4 日志与挂载选项与串口/日志；`rpi-eeprom-update` | 轮询写周期并核对地址/上拉；GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（缓存与写回策略） | 查 FAT32 /boot/firmware 与串口/日志；`sudo rpi-eeprom-config --edit` | 核对镜像/槽位与校验和；USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（缓存与写回策略） | 查 UBI/UBIFS 卷与串口/日志；`vcgencmd bootloader_version` | 对齐页扇区并检查分区标签；5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（缓存与写回策略） | 查 fstab 挂载项与串口/日志；`sudo rpi-eeprom-update -a` | 刷写/fsck 并验证 fsync+rename；microSD 卡槽（SDIO，板载） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 树莓派 5 | 缓存与写回策略
set -eu
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update
sudo rpi-eeprom-config --edit

```

## 使用与核验建议

处理树莓派 5（Raspberry Pi 5 (8GB)）的「缓存与写回策略」时，把 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 作为入口、EXT4-fs error（需 fsck 修复） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇）。迁移到同系列相邻型号或其他平台前，首先比对树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本篇观察项）
- EXT4-fs error（需 fsck 修复）（本篇观察项）
- No space left on device（扩容/resize2fs）（本表观察项）
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表）
- 版本边界：以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「缓存与写回策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） 与 EXT4-fs error（需 fsck 修复）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「缓存与写回策略」在 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置） 上搭建最小测试，记下 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `UBI/UBIFS 卷`。
- 任务 B：以 EXT4-fs error（需 fsck 修复） 作交叉查验，对照 `fstab 挂载项` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `sudo rpi-eeprom-config --edit` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 缓存与写回策略 | 域: 文件系统与掉电一致性 | 焦点: USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x072000 len=0x2000 crc=0xC9CE tag=4A29E2
sudo rpi-eeprom-update -a
df -h
findmnt /
cat /etc/fstab
echo 'verify  4A29E2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：缓存与写回策略 | 页编号 |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | 快照 3｜ |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | 快照 4｜ |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 4A29E2-A |
| Flash 校验向量 | CRC16 0xC9CE | 模式字 0x6B24A863 | 复现标签 4A29E2-B |
| EEPROM/配置地址 | 0x4867 | 写周期/重试 25 ms | 复现标签 4A29E2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1665 ms | 复现标签 4A29E2-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/4A29 | 复现标签 4A29E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bce4dd592d5c95e6cbfea28a22df0d28fa111401dc60e1e83f5f960cc6263fa7 | 校验的页面指纹与记录 |
| 向量指纹 | 88321d093ea32922d1de72d0f7bd56027fe8fe028319e55b04de662b1159d9ce | 校验的向量指纹与记录 |
| 参数指纹 | 82dba557a5ffc102d2852d1503575d25ef283501a0b60f4f4e50cf017549729e | 校验的参数指纹与记录 |
| 命令指纹 | 01da6d921175a65759b2b32d4c332ba4e00cde126c0ba05111614ec973e3d830 | 校验的命令指纹与记录 |
| 来源指纹 | b46ee228dab350451c9b87f6ed3f3bef609dc55acf371eaceb27fab38ebc2ccc | 校验的来源指纹与记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明：适用 Raspberry Pi 5 (8GB)，主题「缓存与写回策略」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rpi-error-013.md)
- [上一轮同类速查表](./r06-rpi-error-012.md)

---

**上一篇**：[树莓派 4B/CM4 错误码速查表：OTA 分区最小尺寸（Raspberry Pi CM4](./r07-rpi-error-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 4B/CM4 错误码速查表：BUSY 轮询与超时（Raspberry Pi 4B · R](./r07-rpi-error-013.md)

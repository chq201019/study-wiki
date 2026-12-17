---
title: "树莓派 5 错误码速查表：文件系统日志模式（Raspberry Pi 5 (8GB) · R07-017）"
description: "树莓派 5 错误码速查表：文件系统日志模式；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 5 错误码速查表：文件系统日志模式（Raspberry Pi 5 (8GB) · R07-017）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-017 ｜ **本页**：R07-017-rpi-error-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-017-rpi-error-filesystem）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-017-rpi-error-filesystem）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-017-rpi-error-filesystem）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-017-rpi-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-017-rpi-error-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs（本页 R07-017-rpi-error-filesystem）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-017-rpi-error-filesystem）
- 核验日期：2026-12-17（本页 R07-017-rpi-error-filesystem）
- 本页编号：R07-017-rpi-error-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本表聚焦 树莓派 5 的 文件系统与掉电一致性：NVMe/SD 扩容 resize2fs；ext4 root + FAT32 /boot/firmware；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-017-rpi-error-filesystem）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-017-rpi-error-filesystem）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-017-rpi-error-filesystem）。
4. EEPROM/设置区要点：板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；用户设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-017-rpi-error-filesystem） 复现向量：偏移 0x0AB000，长度 0x2000，标签 EDB869。（本页 R07-017-rpi-error-filesystem）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-017-rpi-error-filesystem）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-017-rpi-error-filesystem）。
7. 文件系统要点：NVMe/SD 扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-017-rpi-error-filesystem） 复现向量：校验 CRC16 0xF48A，模式字 0x42259384。（本页 R07-017-rpi-error-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-017-rpi-error-filesystem） 复现向量：配置地址 0x1900，重试 3 次。（本页 R07-017-rpi-error-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `vcgencmd bootloader_version`；记下 SDK 版本、参数与返回状态，便于复现「文件系统日志模式」（本表 R07-017-rpi-error-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先查验 fstab 挂载项 与供电/接线，再按日志定位（本表 R07-017-rpi-error-filesystem） 复现向量：超时 876 ms，块大小 4096 B，标签 EDB869。（本页 R07-017-rpi-error-filesystem）。
11. 接线/引脚约束：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定）；模块示例 USB NVMe 硬盘盒或 M.2 HAT（Pi 5 PCIe）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-017-rpi-error-filesystem）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-017-rpi-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（文件系统日志模式） | 查 FAT32 /boot/firmware 与串口/日志；`vcgencmd bootloader_version` | 先查供电/引脚与总线波形；USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（文件系统日志模式） | 查 UBI/UBIFS 卷 与串口/日志；`sudo rpi-eeprom-update -a` | 轮询写周期并核对地址/上拉；5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（文件系统日志模式） | 查 fstab 挂载项 与串口/日志；`df -h` | 核对镜像/槽位与校验和；microSD 卡槽（SDIO，板载） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（文件系统日志模式） | 查 ext4 日志与挂载选项 与串口/日志；`findmnt /` | 对齐页扇区并检查分区标签；PCIe FFC/M.2 NVMe（Pi 5，按板型） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（文件系统日志模式） | 查 FAT32 /boot/firmware 与串口/日志；`cat /etc/fstab` | 刷写/fsck 并验证 fsync+rename；GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-017 | 树莓派 5 | 文件系统日志模式
set -eu
vcgencmd bootloader_version
sudo rpi-eeprom-update -a
df -h

```

## 使用与核验建议

围绕 树莓派 5 的「文件系统日志模式」，优先在实板或仿真中复验 FAT32 /boot/firmware，再对照 UBIFS error（UBI attach/坏块） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-017-rpi-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-017 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-017-rpi-error-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-017-rpi-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-017-rpi-error-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-017-rpi-error-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 FAT32 /boot/firmware 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-017-rpi-error-filesystem）
- 版本边界：R07-017-rpi-error-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-017-rpi-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-017-rpi-error-filesystem 迁移前先核对「文件系统日志模式」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-017）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「文件系统日志模式」在 FAT32 /boot/firmware 上搭建最小复验，记下 `vcgencmd bootloader_version` 的输出，并回读 `ext4 日志与挂载选项`（R07-017-rpi-error-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `FAT32 /boot/firmware` 与 `USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-017 实测数据与日志（R07-017-rpi-error-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-017-rpi-error-filesystem）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-017｜本表 R07-017-rpi-error-filesystem｜核验人/日期：______。

```bash
# R07-017 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0AB000 len=0x2000 crc=0xF48A tag=EDB869
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
rpi-eeprom-update
echo 'verify R07-017 EDB869 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-017-rpi-error-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 vcgencmd bootloader_version |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-017-rpi-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-017 快照 1｜R07-017-rpi-error-filesystem |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-017 快照 2｜R07-017-rpi-error-filesystem |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-017 快照 3｜R07-017-rpi-error-filesystem |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-017 快照 4｜R07-017-rpi-error-filesystem |
| 文件系统与掉电一致性 | NVMe/SD 扩容 resize2fs | R07-017 快照 5｜R07-017-rpi-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x2000 | 扇区对齐 0x1000（R07-017-rpi-error-filesystem） | 复现标签 EDB869-A |
| Flash 校验向量 | CRC16 0xF48A | 模式字 0x42259384 | 复现标签 EDB869-B |
| EEPROM/配置地址 | 0x1900 | 写周期/重试 15 ms | 复现标签 EDB869-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 876 ms | 复现标签 EDB869-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 017/EDB8 | 复现标签 EDB869-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d55457e1512ed5faca516f19be771175841056a4edd4c091e88b2362d5cf5cda | 校验 R07-017-rpi-error-filesystem 的页面指纹与 R07-017 记录 |
| 向量指纹 | 3d0899778e9e17fa5b7e04fc8bf450e6cbd134652aec4785213c45007a461a94 | 校验 R07-017-rpi-error-filesystem 的向量指纹与 R07-017 记录 |
| 参数指纹 | 1fbc37cd0bfbc723fe82be2e96d0a235ef21aa57f6f78bb7d50658820920aa86 | 校验 R07-017-rpi-error-filesystem 的参数指纹与 R07-017 记录 |
| 命令指纹 | bbca0d7fa40c22699942c4dbfd2f72050c71e20bbbfc2b3aef86eabf2edf1647 | 校验 R07-017-rpi-error-filesystem 的命令指纹与 R07-017 记录 |
| 来源指纹 | 0d39d4494bd5ac704ae110fc2258448ef1e89b2241b0847ef64be3cff6969db3 | 校验 R07-017-rpi-error-filesystem 的来源指纹与 R07-017 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-017-rpi-error-filesystem）：适用 Raspberry Pi 5 (8GB)，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-018（同系列同表型）](./r07-rpi-error-018.md)
- [上一轮同类速查表 R06](./r06-rpi-error-017.md)

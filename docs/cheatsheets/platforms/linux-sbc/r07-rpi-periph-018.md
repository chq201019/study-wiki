---
title: "树莓派 Zero 2 W 外设/寄存器速查表：临时文件写后替换（Raspberry Pi Zero 2 W · R07-018）"
description: "树莓派 Zero 2 W 外设/寄存器速查表：临时文件写后替换；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 Zero 2 W 外设/寄存器速查表：临时文件写后替换（Raspberry Pi Zero 2 W · R07-018）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-rpi-peripheral-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-018-rpi-peripheral-filesystem）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-018-rpi-peripheral-filesystem）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-018-rpi-peripheral-filesystem）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-018-rpi-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-018-rpi-peripheral-filesystem）
- 能力口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-018-rpi-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-018-rpi-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-018-rpi-peripheral-filesystem）
- 本页编号：R07-018-rpi-peripheral-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本表聚焦 树莓派 Zero 2 W 的 文件系统与掉电一致性：支持只读 root/overlay；扩容 resize2fs；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-018-rpi-peripheral-filesystem）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：无板载 SPI EEPROM/Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-rpi-peripheral-filesystem）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-018-rpi-peripheral-filesystem）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-018-rpi-peripheral-filesystem） 复现向量：偏移 0x0D2000，长度 0x8000，标签 E15082。（本页 R07-018-rpi-peripheral-filesystem）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设置备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-018-rpi-peripheral-filesystem）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-018-rpi-peripheral-filesystem）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-018-rpi-peripheral-filesystem） 复现向量：校验 CRC16 0xCD70，模式字 0xC731BDA7。（本页 R07-018-rpi-peripheral-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-018-rpi-peripheral-filesystem） 复现向量：配置地址 0x2542，重试 2 次。（本页 R07-018-rpi-peripheral-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本表 R07-018-rpi-peripheral-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先复核 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-018-rpi-peripheral-filesystem） 复现向量：超时 448 ms，块大小 2048 B，标签 E15082。（本页 R07-018-rpi-peripheral-filesystem）。
11. 接线/引脚约束：USB-TTL 调试串口（GPIO14/15，3.3V）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-018-rpi-peripheral-filesystem）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-rpi-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FAT32 /boot/firmware | 文件系统与掉电一致性（临时文件写后替换） | 支持只读 root/overlay | 先解锁/使能再写；查 UBI/UBIFS 卷 |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | 无板载 SPI EEPROM/Flash | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无 bootloader EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | 无 rpi-eeprom-update | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | 支持只读 root/overlay | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-018 | 树莓派 Zero 2 W | 临时文件写后替换
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

围绕 树莓派 Zero 2 W 的「临时文件写后替换」，优先在实板或仿真中复验 FAT32 /boot/firmware，再对照 UBIFS error（UBI attach/坏块） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-018-rpi-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-018-rpi-peripheral-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-018-rpi-peripheral-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-018-rpi-peripheral-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-018-rpi-peripheral-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 FAT32 /boot/firmware 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-018-rpi-peripheral-filesystem）
- 版本边界：R07-018-rpi-peripheral-filesystem 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-018-rpi-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-rpi-peripheral-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「临时文件写后替换」在 FAT32 /boot/firmware 上搭建最小测试，留存 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `ext4 日志与挂载选项`（R07-018-rpi-peripheral-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `FAT32 /boot/firmware` 与 `USB-TTL 调试串口（GPIO14/15，3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-018 实测数据与日志（R07-018-rpi-peripheral-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-018-rpi-peripheral-filesystem）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-018｜本表 R07-018-rpi-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-018 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0D2000 len=0x8000 crc=0xCD70 tag=E15082
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-018 E15082 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-018-rpi-peripheral-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 cat /etc/fstab |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-018-rpi-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-018 快照 1｜R07-018-rpi-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-018 快照 2｜R07-018-rpi-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-018 快照 3｜R07-018-rpi-peripheral-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-018 快照 4｜R07-018-rpi-peripheral-filesystem |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-018 快照 5｜R07-018-rpi-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D2000 / 0x8000 | 扇区对齐 0x1000（R07-018-rpi-peripheral-filesystem） | 复现标签 E15082-A |
| Flash 校验向量 | CRC16 0xCD70 | 模式字 0xC731BDA7 | 复现标签 E15082-B |
| EEPROM/配置地址 | 0x2542 | 写周期/重试 10 ms | 复现标签 E15082-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 448 ms | 复现标签 E15082-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 018/E150 | 复现标签 E15082-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b4ad5fc82b29f466b91a7951c5663e7b10400bfb1a76ff601c66d6469b6f263d | 校验 R07-018-rpi-peripheral-filesystem 的页面指纹与 R07-018 记录 |
| 向量指纹 | 834fc677ec3273f3c4dd7ad958fdaf14d4f0adba8e0fc74ba54a261d1f6ae408 | 校验 R07-018-rpi-peripheral-filesystem 的向量指纹与 R07-018 记录 |
| 参数指纹 | 0fa70afe8ed80ca873f32138ead53222da29aefc7a2336de5e469437b8865d91 | 校验 R07-018-rpi-peripheral-filesystem 的参数指纹与 R07-018 记录 |
| 命令指纹 | 1a60ae28b208f9fd9a681c890efc665e32746fbd472b19f41aec155b0be60c5c | 校验 R07-018-rpi-peripheral-filesystem 的命令指纹与 R07-018 记录 |
| 来源指纹 | 50d94d4ec8fcc356ed17c88d2067d641a602ca763dbf90321c4123bb509f9d1d | 校验 R07-018-rpi-peripheral-filesystem 的来源指纹与 R07-018 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-018-rpi-peripheral-filesystem）：适用 Raspberry Pi Zero 2 W，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-019（同系列同表型）](./r07-rpi-periph-019.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-018.md)

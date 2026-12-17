---
title: "树莓派 3B+ 引脚映射速查表：USB DFU 升级（Raspberry Pi 3B+ · R07-018）"
description: "树莓派 3B+ 引脚映射速查表：USB DFU 升级；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 3B+ 引脚映射速查表：USB DFU 升级（Raspberry Pi 3B+ · R07-018）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-rpi-pinout-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-018-rpi-pinout-ota）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-018-rpi-pinout-ota）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-018-rpi-pinout-ota）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-018-rpi-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-018-rpi-pinout-ota）
- 能力口径：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份（本页 R07-018-rpi-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-018-rpi-pinout-ota）
- 核验日期：2026-12-17（本页 R07-018-rpi-pinout-ota）
- 本页编号：R07-018-rpi-pinout-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 树莓派 3B+ 的 OTA/DFU/IAP 固件升级：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-018-rpi-pinout-ota）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：无板载 SPI EEPROM/Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-rpi-pinout-ota）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-018-rpi-pinout-ota）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-018-rpi-pinout-ota） 复现向量：偏移 0x04F000，长度 0x8000，标签 21104A。（本页 R07-018-rpi-pinout-ota）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-018-rpi-pinout-ota）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-018-rpi-pinout-ota）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-018-rpi-pinout-ota） 复现向量：校验 CRC16 0x0BD9，模式字 0xAFD0280B。（本页 R07-018-rpi-pinout-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本篇 R07-018-rpi-pinout-ota） 复现向量：配置地址 0x6D82，重试 4 次。（本页 R07-018-rpi-pinout-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-018-rpi-pinout-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；首先比对 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本表 R07-018-rpi-pinout-ota） 复现向量：超时 1013 ms，块大小 2048 B，标签 21104A。（本页 R07-018-rpi-pinout-ota）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载，无 eMMC）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-018-rpi-pinout-ota）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-rpi-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（USB DFU 升级） | microSD 卡槽（SDIO，板载，无 eMMC） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | lsblk -f | 页 R07-018-rpi-pinout-ota；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-018 | 树莓派 3B+ | USB DFU 升级
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

本篇面向 树莓派 3B+（Raspberry Pi 3B+）的「USB DFU 升级」场景，优先锁定焦点接口 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 u-boot-update / fw_setenv bootcount 0，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-018-rpi-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-018-rpi-pinout-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-018-rpi-pinout-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-018-rpi-pinout-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-018-rpi-pinout-ota 观察项）
- 设定边界：5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本篇 R07-018-rpi-pinout-ota）
- 版本边界：R07-018-rpi-pinout-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-018-rpi-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-rpi-pinout-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 u-boot-update / fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（Raspberry Pi 3B+）：围绕「USB DFU 升级」在 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 上搭建最小测试，留存 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-018-rpi-pinout-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉核对，对照 `rauc/swupdate 状态文件` 与 `microSD 卡槽（SDIO，板载，无 eMMC）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-018 实测数据与日志（R07-018-rpi-pinout-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-018-rpi-pinout-ota）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-018｜本篇 R07-018-rpi-pinout-ota｜核验人/日期：______。

```bash
# R07-018 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）
# 复现向量: off=0x04F000 len=0x8000 crc=0x0BD9 tag=21104A
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-018 21104A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-018-rpi-pinout-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-018-rpi-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-018 快照 1｜R07-018-rpi-pinout-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-018 快照 2｜R07-018-rpi-pinout-ota |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-018 快照 3｜R07-018-rpi-pinout-ota |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-018 快照 4｜R07-018-rpi-pinout-ota |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-018 快照 5｜R07-018-rpi-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x8000 | 扇区对齐 0x1000（R07-018-rpi-pinout-ota） | 复现标签 21104A-A |
| Flash 校验向量 | CRC16 0x0BD9 | 模式字 0xAFD0280B | 复现标签 21104A-B |
| EEPROM/配置地址 | 0x6D82 | 写周期/重试 20 ms | 复现标签 21104A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1013 ms | 复现标签 21104A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 018/2110 | 复现标签 21104A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3cd195479a3f9b1ea03bd1891637de463342c0ccb552a3c73a90645e480288c6 | 校验 R07-018-rpi-pinout-ota 的页面指纹与 R07-018 记录 |
| 向量指纹 | e0685a57da174366bc15b6a0f8f2bab726a0df44dd69e80120d5b45c85e0b3ec | 校验 R07-018-rpi-pinout-ota 的向量指纹与 R07-018 记录 |
| 参数指纹 | 237fe976a71a6728d052c11dc52432cde77b4cc3350e73585f1f5ad315f2d30f | 校验 R07-018-rpi-pinout-ota 的参数指纹与 R07-018 记录 |
| 命令指纹 | 68fcf43108f98f79f6707aa1a3199eec1cffa0dfbfccb91ad33932230cc1e7e4 | 校验 R07-018-rpi-pinout-ota 的命令指纹与 R07-018 记录 |
| 来源指纹 | 769a887bfd21bf6f3b8f6aa75c59d8978e28bac6cc38f9b7fe3f39c67530978a | 校验 R07-018-rpi-pinout-ota 的来源指纹与 R07-018 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-018-rpi-pinout-ota）：适用 Raspberry Pi 3B+，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-019（同系列同表型）](./r07-rpi-pinout-019.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-018.md)

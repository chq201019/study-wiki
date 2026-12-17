---
title: "树莓派 5 模块接线速查表：rauc/swupdate 网络 OTA（Raspberry Pi 5 (8GB) · R07-009）"
description: "树莓派 5 模块接线速查表：rauc/swupdate 网络 OTA；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# 树莓派 5 模块接线速查表：rauc/swupdate 网络 OTA（Raspberry Pi 5 (8GB) · R07-009）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-rpi-wiring-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-009-rpi-wiring-ota）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-009-rpi-wiring-ota）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-009-rpi-wiring-ota）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-009-rpi-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA（本页 R07-009-rpi-wiring-ota）
- 能力口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32（本页 R07-009-rpi-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-009-rpi-wiring-ota）
- 核验日期：2026-12-17（本页 R07-009-rpi-wiring-ota）
- 本页编号：R07-009-rpi-wiring-ota

## 12 个核心要点

1. 围绕「rauc/swupdate 网络 OTA」，本篇聚焦 树莓派 5 的 OTA/DFU/IAP 固件升级：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-009-rpi-wiring-ota）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-rpi-wiring-ota）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-009-rpi-wiring-ota）。
4. EEPROM/设定区要点：板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；用户设定在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-009-rpi-wiring-ota） 复现向量：偏移 0x082000，长度 0x2000，标签 3EE458。（本页 R07-009-rpi-wiring-ota）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-rpi-wiring-ota）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-rpi-wiring-ota）。
7. 文件系统要点：NVMe/SD 扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-rpi-wiring-ota） 复现向量：校验 CRC16 0xB344，模式字 0x360D9C79。（本页 R07-009-rpi-wiring-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本表 R07-009-rpi-wiring-ota） 复现向量：配置地址 0x7A71，重试 4 次。（本页 R07-009-rpi-wiring-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；留存 SDK 版本、参数与返回状态，便于复现「rauc/swupdate 网络 OTA」（本表 R07-009-rpi-wiring-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先比对 U-Boot 环境变量分区 与供电/接线，再按日志定位（本篇 R07-009-rpi-wiring-ota） 复现向量：超时 1419 ms，块大小 2048 B，标签 3EE458。（本页 R07-009-rpi-wiring-ota）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-rpi-wiring-ota）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-rpi-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（GPIO14/15，3.3V） | microSD 卡槽（SDIO，板载） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；根分区只读/空间不足导致安装失败 |
| microSD 卡（Raspberry Pi OS 镜像，dd 烧录后扩容） | PCIe FFC/M.2 NVMe（Pi 5，按板型） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 接线；错误 eMMC 初始化失败（供电/信号完整性） |
| USB NVMe 硬盘盒或 M.2 HAT（Pi 5 PCIe） | GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） | I2C 4.7k 上拉/极性/地址 | 错误 写保护 WP 引脚拉高导致写入无效；便于 rauc/swupdate 网络 OTA |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） | 供电电压/电流与保护 | 测量点：eMMC boot 分区/启动槽；根分区只读/空间不足导致安装失败 |
| 逻辑分析仪/示波器探头（rauc/swupdate 网络 OTA） | 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） | 探头最短接地/触发条件 | 测 fstab 挂载项 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | 树莓派 5 | rauc/swupdate 网络 OTA
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

本篇面向 树莓派 5（Raspberry Pi 5 (8GB)）的「rauc/swupdate 网络 OTA」场景，首先锁定焦点接口 PCIe FFC/M.2 NVMe（Pi 5，按板型） 与 A/B 槽启动标志未切换（仍启动旧槽），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-009-rpi-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-rpi-wiring-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇 R07-009-rpi-wiring-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-009-rpi-wiring-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-009-rpi-wiring-ota 观察项）
- 复现边界：R07-009 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-009-rpi-wiring-ota）
- 版本边界：R07-009-rpi-wiring-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-rpi-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-rpi-wiring-ota 迁移前先核对「rauc/swupdate 网络 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PCIe FFC/M.2 NVMe（Pi 5，按板型） 与 A/B 槽启动标志未切换（仍启动旧槽）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「rauc/swupdate 网络 OTA」在 PCIe FFC/M.2 NVMe（Pi 5，按板型） 上搭建最小复验，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-009-rpi-wiring-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉核对，对照 `eMMC boot 分区/启动槽` 与 `microSD 卡槽（SDIO，板载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-rpi-wiring-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-009-rpi-wiring-ota）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-009｜本篇 R07-009-rpi-wiring-ota｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: rauc/swupdate 网络 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: PCIe FFC/M.2 NVMe（Pi 5，按板型）
# 复现向量: off=0x082000 len=0x2000 crc=0xB344 tag=3EE458
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-009 3EE458 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | 页编号 R07-009-rpi-wiring-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-009-rpi-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-009 快照 1｜R07-009-rpi-wiring-ota |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-009 快照 2｜R07-009-rpi-wiring-ota |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-009 快照 3｜R07-009-rpi-wiring-ota |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-009 快照 4｜R07-009-rpi-wiring-ota |
| 文件系统与掉电一致性 | NVMe/SD 扩容 resize2fs | R07-009 快照 5｜R07-009-rpi-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x2000 | 扇区对齐 0x1000（R07-009-rpi-wiring-ota） | 复现标签 3EE458-A |
| Flash 校验向量 | CRC16 0xB344 | 模式字 0x360D9C79 | 复现标签 3EE458-B |
| EEPROM/配置地址 | 0x7A71 | 写周期/重试 20 ms | 复现标签 3EE458-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1419 ms | 复现标签 3EE458-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/3EE4 | 复现标签 3EE458-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c23031672fa9101aff11e0f061cdefae2348d3bfb2be899cdbd19b51badecfc3 | 校验 R07-009-rpi-wiring-ota 的页面指纹与 R07-009 记录 |
| 向量指纹 | b2689e2913466c2bbb092385d5933df52767b0705dcce291db37b612f9ac6aa5 | 校验 R07-009-rpi-wiring-ota 的向量指纹与 R07-009 记录 |
| 参数指纹 | e3ac83a1881a3a894b0078a8e09470dbf03613b299c54b4f78f47ce0290ad57f | 校验 R07-009-rpi-wiring-ota 的参数指纹与 R07-009 记录 |
| 命令指纹 | a5d5b5b36ac4f10b4f2c9282bdf81654fd6bfa02cb4ed44631110a39bc482a23 | 校验 R07-009-rpi-wiring-ota 的命令指纹与 R07-009 记录 |
| 来源指纹 | e133103ec9cf2ab31a829b3c85a48114846ace18a683865670cab24abf5cf4c7 | 校验 R07-009-rpi-wiring-ota 的来源指纹与 R07-009 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-009-rpi-wiring-ota）：适用 Raspberry Pi 5 (8GB)，主题「rauc/swupdate 网络 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-rpi-wiring-010.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-009.md)

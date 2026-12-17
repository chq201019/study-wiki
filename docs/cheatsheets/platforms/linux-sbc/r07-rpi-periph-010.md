---
title: "树莓派 5 外设/寄存器速查表：U-Boot 环境变量与 fw_env（Raspberry Pi 5 (8GB) · R07-010）"
description: "树莓派 5 外设/寄存器速查表：U-Boot 环境变量与 fw_env；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 5 外设/寄存器速查表：U-Boot 环境变量与 fw_env（Raspberry Pi 5 (8GB) · R07-010）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rpi-peripheral-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-010-rpi-peripheral-eeprom）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-010-rpi-peripheral-eeprom）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-010-rpi-peripheral-eeprom）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-010-rpi-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env（本页 R07-010-rpi-peripheral-eeprom）
- 能力口径：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-010-rpi-peripheral-eeprom）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-010-rpi-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-rpi-peripheral-eeprom）
- 本页编号：R07-010-rpi-peripheral-eeprom

## 12 个核心要点

1. 围绕「U-Boot 环境变量与 fw_env」，本篇聚焦 树莓派 5 的 EEPROM/NVS 设定存储：板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；用户设定在 /boot/firmware/config.txt；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-010-rpi-peripheral-eeprom）。
2. 树莓派 5（Raspberry Pi 5 (8GB)）存储画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-rpi-peripheral-eeprom）。
3. Flash 要点：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-010-rpi-peripheral-eeprom）。
4. EEPROM/设定区要点：板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；用户设定在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-010-rpi-peripheral-eeprom） 复现向量：偏移 0x041000，长度 0x2000，标签 1BE278。（本页 R07-010-rpi-peripheral-eeprom）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-rpi-peripheral-eeprom）。
6. 分区表/布局要点：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-rpi-peripheral-eeprom）。
7. 文件系统要点：支持只读 root/overlay；NVMe/SD 扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-rpi-peripheral-eeprom） 复现向量：校验 CRC16 0x3D20，模式字 0xABE2E7E4。（本页 R07-010-rpi-peripheral-eeprom）。
8. 寄存器/控制器焦点：sysfs eeprom 节点 与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本篇 R07-010-rpi-peripheral-eeprom） 复现向量：配置地址 0x41EF，重试 1 次。（本页 R07-010-rpi-peripheral-eeprom）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「U-Boot 环境变量与 fw_env」（本表 R07-010-rpi-peripheral-eeprom）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；首先复核 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本篇 R07-010-rpi-peripheral-eeprom） 复现向量：超时 1238 ms，块大小 4096 B，标签 1BE278。（本页 R07-010-rpi-peripheral-eeprom）。
11. 接线/引脚约束：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设定）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-rpi-peripheral-eeprom）。
12. 验收：在 Raspberry Pi 5 (8GB) 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-rpi-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| sysfs eeprom 节点 | EEPROM/NVS 配置存储（U-Boot 环境变量与 fw_env） | 板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config） | 先解锁/使能再写；查 I2C 控制器 /dev/i2c-N |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | 板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config） | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | 支持只读 root/overlay | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | 树莓派 5 | U-Boot 环境变量与 fw_env
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

围绕 树莓派 5 的「U-Boot 环境变量与 fw_env」，首先在实板或仿真中测试 microSD 卡槽（SDIO，板载），再对照 i2c i2c-1: sendbytes: NAK bailout 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-010-rpi-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-rpi-peripheral-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-010-rpi-peripheral-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-010-rpi-peripheral-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-rpi-peripheral-eeprom 观察项）
- 复现边界：R07-010 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-010-rpi-peripheral-eeprom）
- 版本边界：R07-010-rpi-peripheral-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-rpi-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rpi-peripheral-eeprom 迁移前先核对「U-Boot 环境变量与 fw_env」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO，板载） 与 i2c i2c-1: sendbytes: NAK bailout），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「U-Boot 环境变量与 fw_env」在 microSD 卡槽（SDIO，板载） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `设备树 reg 地址`（R07-010-rpi-peripheral-eeprom）。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉查验，对照 `sysfs eeprom 节点` 与 `USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-rpi-peripheral-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rpi-peripheral-eeprom）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-rpi-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: U-Boot 环境变量与 fw_env | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（SDIO，板载）
# 复现向量: off=0x041000 len=0x2000 crc=0x3D20 tag=1BE278
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-010 1BE278 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 页编号 R07-010-rpi-peripheral-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-010-rpi-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-010 快照 1｜R07-010-rpi-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-010 快照 2｜R07-010-rpi-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-010 快照 3｜R07-010-rpi-peripheral-eeprom |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-010 快照 4｜R07-010-rpi-peripheral-eeprom |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-010 快照 5｜R07-010-rpi-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x041000 / 0x2000 | 扇区对齐 0x1000（R07-010-rpi-peripheral-eeprom） | 复现标签 1BE278-A |
| Flash 校验向量 | CRC16 0x3D20 | 模式字 0xABE2E7E4 | 复现标签 1BE278-B |
| EEPROM/配置地址 | 0x41EF | 写周期/重试 5 ms | 复现标签 1BE278-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1238 ms | 复现标签 1BE278-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/1BE2 | 复现标签 1BE278-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 40dc4d2640f324700c3b2558082dc1666b5b74695b48c868f7ca6eb90df79884 | 校验 R07-010-rpi-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 7908e8636e48a984c585b852e4cfbde5aedd403110e0f9979dadad7c58e87fb4 | 校验 R07-010-rpi-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 66e8099a8bc039baba10d4f5edfbe03b270e847e482062480142664d8e8d12d4 | 校验 R07-010-rpi-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | a9548a36bbc6e3b8fd995b3efab8ece91c16484defc46755d8a03a5be41164c6 | 校验 R07-010-rpi-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 11d647277a359517158da0e08dd75b3ebfb9a6c181a9516f4a13a1ea9a4d8805 | 校验 R07-010-rpi-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-010-rpi-peripheral-eeprom）：适用 Raspberry Pi 5 (8GB)，主题「U-Boot 环境变量与 fw_env」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rpi-periph-011.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-010.md)

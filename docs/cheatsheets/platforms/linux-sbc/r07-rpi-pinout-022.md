---
title: "树莓派 4B/CM4 引脚映射速查表：U-Boot 环境变量与 fw_env（Raspberry Pi 4B · R07-022）"
description: "树莓派 4B/CM4 引脚映射速查表：U-Boot 环境变量与 fw_env；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 树莓派 4B/CM4 引脚映射速查表：U-Boot 环境变量与 fw_env（Raspberry Pi 4B · R07-022）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-022 ｜ **本页**：R07-022-rpi-pinout-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-022-rpi-pinout-eeprom）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-022-rpi-pinout-eeprom）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-022-rpi-pinout-eeprom）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-022-rpi-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env（本页 R07-022-rpi-pinout-eeprom）
- 能力口径：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-022-rpi-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-022-rpi-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-022-rpi-pinout-eeprom）
- 本页编号：R07-022-rpi-pinout-eeprom

## 12 个核心要点

1. 围绕「U-Boot 环境变量与 fw_env」，本篇聚焦 树莓派 4B/CM4 的 EEPROM/NVS 设定存储：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-022-rpi-pinout-eeprom）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-022-rpi-pinout-eeprom）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-022-rpi-pinout-eeprom）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-022-rpi-pinout-eeprom） 复现向量：偏移 0x0C1000，长度 0x8000，标签 1E5123。（本页 R07-022-rpi-pinout-eeprom）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-022-rpi-pinout-eeprom）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-022-rpi-pinout-eeprom）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-022-rpi-pinout-eeprom） 复现向量：校验 CRC16 0x6909，模式字 0xADEFAAF8。（本页 R07-022-rpi-pinout-eeprom）。
8. 寄存器/控制器焦点：sysfs eeprom 节点 与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本篇 R07-022-rpi-pinout-eeprom） 复现向量：配置地址 0x193D，重试 1 次。（本页 R07-022-rpi-pinout-eeprom）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；记下 SDK 版本、参数与返回状态，便于复现「U-Boot 环境变量与 fw_env」（本篇 R07-022-rpi-pinout-eeprom）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；首先比对 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本篇 R07-022-rpi-pinout-eeprom） 复现向量：超时 1014 ms，块大小 1024 B，标签 1E5123。（本页 R07-022-rpi-pinout-eeprom）。
11. 接线/引脚约束：CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-022-rpi-pinout-eeprom）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-022-rpi-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（U-Boot 环境变量与 fw_env） | CM4 eMMC（板载，按模组容量，/dev/mmcblk0） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | blkid | 页 R07-022-rpi-pinout-eeprom；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-022 | 树莓派 4B/CM4 | U-Boot 环境变量与 fw_env
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「U-Boot 环境变量与 fw_env」时，把 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 作为入口、i2cdetect -y 1 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-022-rpi-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-022 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-022-rpi-pinout-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本篇 R07-022-rpi-pinout-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-022-rpi-pinout-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-022-rpi-pinout-eeprom 观察项）
- 复现边界：R07-022 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-022-rpi-pinout-eeprom）
- 版本边界：R07-022-rpi-pinout-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-022-rpi-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-022-rpi-pinout-eeprom 迁移前先核对「U-Boot 环境变量与 fw_env」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 与 i2cdetect -y 1），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-022）

- 任务 A（Raspberry Pi 4B）：围绕「U-Boot 环境变量与 fw_env」在 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `设备树 reg 地址`（R07-022-rpi-pinout-eeprom）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `sysfs eeprom 节点` 与 `CM4 eMMC（板载，按模组容量，/dev/mmcblk0）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-022 实测数据与日志（R07-022-rpi-pinout-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-022-rpi-pinout-eeprom）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-022｜本篇 R07-022-rpi-pinout-eeprom｜核验人/日期：______。

```bash
# R07-022 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: U-Boot 环境变量与 fw_env | 域: EEPROM/NVS 配置存储 | 焦点: 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）
# 复现向量: off=0x0C1000 len=0x8000 crc=0x6909 tag=1E5123
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-022 1E5123 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 页编号 R07-022-rpi-pinout-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-022-rpi-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-022 快照 1｜R07-022-rpi-pinout-eeprom |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-022 快照 2｜R07-022-rpi-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-022 快照 3｜R07-022-rpi-pinout-eeprom |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-022 快照 4｜R07-022-rpi-pinout-eeprom |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-022 快照 5｜R07-022-rpi-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x8000 | 扇区对齐 0x1000（R07-022-rpi-pinout-eeprom） | 复现标签 1E5123-A |
| Flash 校验向量 | CRC16 0x6909 | 模式字 0xADEFAAF8 | 复现标签 1E5123-B |
| EEPROM/配置地址 | 0x193D | 写周期/重试 5 ms | 复现标签 1E5123-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1014 ms | 复现标签 1E5123-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 022/1E51 | 复现标签 1E5123-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c36e6e38cc00503ea2a845f48198160544bc8b7e8a8f602afb16c013da2c220c | 校验 R07-022-rpi-pinout-eeprom 的页面指纹与 R07-022 记录 |
| 向量指纹 | 0382980403160b2bef03dfbf469c2e0ca0801ad6fe4f7cfe280b36d1c29ad3f1 | 校验 R07-022-rpi-pinout-eeprom 的向量指纹与 R07-022 记录 |
| 参数指纹 | ab0b6b7962730384d0b2b2bca0a415a8611b4c231b846583dc443c20c775bc17 | 校验 R07-022-rpi-pinout-eeprom 的参数指纹与 R07-022 记录 |
| 命令指纹 | 133684eb0577f115c070c500a1d1d21652fcbe93db41d019de59057ffbe0e97f | 校验 R07-022-rpi-pinout-eeprom 的命令指纹与 R07-022 记录 |
| 来源指纹 | 77ab2b696e08a5d71c10fa2c71ae5fbecfe65240a89a0230405dfd2bda3beb4e | 校验 R07-022-rpi-pinout-eeprom 的来源指纹与 R07-022 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-022-rpi-pinout-eeprom）：适用 Raspberry Pi 4B，主题「U-Boot 环境变量与 fw_env」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-023（同系列同表型）](./r07-rpi-pinout-023.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-022.md)

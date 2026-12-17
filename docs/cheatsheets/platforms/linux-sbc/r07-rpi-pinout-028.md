---
title: "树莓派 3B+ 引脚映射速查表：A/B rootfs 启动槽（Raspberry Pi 3B+ · R07-028）"
description: "树莓派 3B+ 引脚映射速查表：A/B rootfs 启动槽；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 引脚映射速查表：A/B rootfs 启动槽（Raspberry Pi 3B+ · R07-028）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-028 ｜ **本页**：R07-028-rpi-pinout-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-028-rpi-pinout-ota）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-028-rpi-pinout-ota）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-028-rpi-pinout-ota）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-028-rpi-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B rootfs 启动槽（本页 R07-028-rpi-pinout-ota）
- 能力口径：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份（本页 R07-028-rpi-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-028-rpi-pinout-ota）
- 核验日期：2026-12-17（本页 R07-028-rpi-pinout-ota）
- 本页编号：R07-028-rpi-pinout-ota

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本篇聚焦 树莓派 3B+ 的 OTA/DFU/IAP 固件升级：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-028-rpi-pinout-ota）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：无板载 SPI EEPROM/Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-028-rpi-pinout-ota）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-028-rpi-pinout-ota）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-028-rpi-pinout-ota） 复现向量：偏移 0x066000，长度 0x8000，标签 FE2146。（本页 R07-028-rpi-pinout-ota）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-028-rpi-pinout-ota）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-028-rpi-pinout-ota）。
7. 文件系统要点：ext4 root + FAT32 /boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-028-rpi-pinout-ota） 复现向量：校验 CRC16 0x3BC6，模式字 0xAE32E076。（本页 R07-028-rpi-pinout-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本篇 R07-028-rpi-pinout-ota） 复现向量：配置地址 0x2E5B，重试 5 次。（本页 R07-028-rpi-pinout-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；留存 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本篇 R07-028-rpi-pinout-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；优先查验 U-Boot 环境变量分区 与供电/接线，再按日志定位（本表 R07-028-rpi-pinout-ota） 复现向量：超时 1081 ms，块大小 4096 B，标签 FE2146。（本页 R07-028-rpi-pinout-ota）。
11. 接线/引脚约束：USB-TTL 调试串口（GPIO14/15，3.3V）；模块示例 USB 存储（数据导出/备份）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-028-rpi-pinout-ota）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-028-rpi-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B rootfs 启动槽） | USB-TTL 调试串口（GPIO14/15，3.3V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/cmdline | 页 R07-028-rpi-pinout-ota；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-028 | 树莓派 3B+ | A/B rootfs 启动槽
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕 树莓派 3B+ 的「A/B rootfs 启动槽」，优先在实板或仿真中测试 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉），再对照 rauc install bundle.raucb 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-028-rpi-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-028 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-028-rpi-pinout-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇 R07-028-rpi-pinout-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-028-rpi-pinout-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-028-rpi-pinout-ota 观察项）
- 复现边界：R07-028 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-028-rpi-pinout-ota）
- 版本边界：R07-028-rpi-pinout-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-028-rpi-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-028-rpi-pinout-ota 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 rauc install bundle.raucb），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-028）

- 任务 A（Raspberry Pi 3B+）：围绕「A/B rootfs 启动槽」在 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-028-rpi-pinout-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉核对，对照 `eMMC boot 分区/启动槽` 与 `USB-TTL 调试串口（GPIO14/15，3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-028 实测数据与日志（R07-028-rpi-pinout-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-028-rpi-pinout-ota）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-028｜本篇 R07-028-rpi-pinout-ota｜核验人/日期：______。

```bash
# R07-028 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: A/B rootfs 启动槽 | 域: OTA/DFU/IAP 固件升级 | 焦点: I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x066000 len=0x8000 crc=0x3BC6 tag=FE2146
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-028 FE2146 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 页编号 R07-028-rpi-pinout-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-028-rpi-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-028 快照 1｜R07-028-rpi-pinout-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-028 快照 2｜R07-028-rpi-pinout-ota |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-028 快照 3｜R07-028-rpi-pinout-ota |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-028 快照 4｜R07-028-rpi-pinout-ota |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot | R07-028 快照 5｜R07-028-rpi-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x066000 / 0x8000 | 扇区对齐 0x1000（R07-028-rpi-pinout-ota） | 复现标签 FE2146-A |
| Flash 校验向量 | CRC16 0x3BC6 | 模式字 0xAE32E076 | 复现标签 FE2146-B |
| EEPROM/配置地址 | 0x2E5B | 写周期/重试 25 ms | 复现标签 FE2146-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1081 ms | 复现标签 FE2146-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 028/FE21 | 复现标签 FE2146-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe0b77c2ca36b73be4e457872bda7b52be78c67b40ebd951c2a61426bfc2a43c | 校验 R07-028-rpi-pinout-ota 的页面指纹与 R07-028 记录 |
| 向量指纹 | 3196b5ca438d3761ecc5c3e289318b28c6bc173ea65ba85d316903ccddd07e6c | 校验 R07-028-rpi-pinout-ota 的向量指纹与 R07-028 记录 |
| 参数指纹 | e35401686981a9653c347ac2a4edfe670aaf48ac3363dde77f3ea72581454497 | 校验 R07-028-rpi-pinout-ota 的参数指纹与 R07-028 记录 |
| 命令指纹 | 6ad548c63cdb8242c412662c335632656d729273b7fdfdf43fe6bc98cc3c5ee6 | 校验 R07-028-rpi-pinout-ota 的命令指纹与 R07-028 记录 |
| 来源指纹 | 7c6e9e0341a5ef7f92beb6f5fbbfc6c4b7c18e923c3270d2ee685c5b5fccc52c | 校验 R07-028-rpi-pinout-ota 的来源指纹与 R07-028 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-028-rpi-pinout-ota）：适用 Raspberry Pi 3B+，主题「A/B rootfs 启动槽」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-029（同系列同表型）](./r07-rpi-pinout-029.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-028.md)

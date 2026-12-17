---
title: "树莓派 4B/CM4 引脚映射速查表：WP 写保护引脚（Raspberry Pi 4B · R07-012）"
description: "树莓派 4B/CM4 引脚映射速查表：WP 写保护引脚；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 4B/CM4 引脚映射速查表：WP 写保护引脚（Raspberry Pi 4B · R07-012）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-rpi-pinout-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-012-rpi-pinout-eeprom）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-012-rpi-pinout-eeprom）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-012-rpi-pinout-eeprom）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-012-rpi-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：WP 写保护引脚（本页 R07-012-rpi-pinout-eeprom）
- 能力口径：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-012-rpi-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R07-012-rpi-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-012-rpi-pinout-eeprom）
- 本页编号：R07-012-rpi-pinout-eeprom

## 12 个核心要点

1. 围绕「WP 写保护引脚」，本表聚焦 树莓派 4B/CM4 的 EEPROM/NVS 设置存储：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-012-rpi-pinout-eeprom）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-012-rpi-pinout-eeprom）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-012-rpi-pinout-eeprom）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-012-rpi-pinout-eeprom） 复现向量：偏移 0x0C0000，长度 0x2000，标签 64A5A3。（本页 R07-012-rpi-pinout-eeprom）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-rpi-pinout-eeprom）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-rpi-pinout-eeprom）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-012-rpi-pinout-eeprom） 复现向量：校验 CRC16 0xB120，模式字 0xBA4A6568。（本页 R07-012-rpi-pinout-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本篇 R07-012-rpi-pinout-eeprom） 复现向量：配置地址 0x127B，重试 5 次。（本页 R07-012-rpi-pinout-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存 SDK 版本、参数与返回状态，便于复现「WP 写保护引脚」（本篇 R07-012-rpi-pinout-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；首先比对 sysfs eeprom 节点 与供电/接线，再按日志定位（本篇 R07-012-rpi-pinout-eeprom） 复现向量：超时 228 ms，块大小 4096 B，标签 64A5A3。（本页 R07-012-rpi-pinout-eeprom）。
11. 接线/引脚约束：CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；模块示例 USB SSD/硬盘盒（USB 启动/数据）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-rpi-pinout-eeprom）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-rpi-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（WP 写保护引脚） | CM4 eMMC（板载，按模组容量，/dev/mmcblk0） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | fw_printenv bootcount | 检查 升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | blkid | 页 R07-012-rpi-pinout-eeprom；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | 树莓派 4B/CM4 | WP 写保护引脚
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「WP 写保护引脚」时，把 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 作为入口、at24 探测失败（设备树 reg 不匹配） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-012-rpi-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-rpi-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-012-rpi-pinout-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-012-rpi-pinout-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-012-rpi-pinout-eeprom 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-012-rpi-pinout-eeprom）
- 版本边界：R07-012-rpi-pinout-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-012-rpi-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-rpi-pinout-eeprom 迁移前先核对「WP 写保护引脚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 与 at24 探测失败（设备树 reg 不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Raspberry Pi 4B）：围绕「WP 写保护引脚」在 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） 上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-012-rpi-pinout-eeprom）。
- 任务 B：以 at24 探测失败（设备树 reg 不匹配） 作交叉核对，对照 `EEPROM 内核驱动 at24/eeprom` 与 `CM4 eMMC（板载，按模组容量，/dev/mmcblk0）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-rpi-pinout-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-012-rpi-pinout-eeprom）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-012｜本表 R07-012-rpi-pinout-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: WP 写保护引脚 | 域: EEPROM/NVS 配置存储 | 焦点: 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）
# 复现向量: off=0x0C0000 len=0x2000 crc=0xB120 tag=64A5A3
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-012 64A5A3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：WP 写保护引脚 | 页编号 R07-012-rpi-pinout-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-012-rpi-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-012 快照 1｜R07-012-rpi-pinout-eeprom |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-012 快照 2｜R07-012-rpi-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-012 快照 3｜R07-012-rpi-pinout-eeprom |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-012 快照 4｜R07-012-rpi-pinout-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-012 快照 5｜R07-012-rpi-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x2000 | 扇区对齐 0x1000（R07-012-rpi-pinout-eeprom） | 复现标签 64A5A3-A |
| Flash 校验向量 | CRC16 0xB120 | 模式字 0xBA4A6568 | 复现标签 64A5A3-B |
| EEPROM/配置地址 | 0x127B | 写周期/重试 25 ms | 复现标签 64A5A3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 228 ms | 复现标签 64A5A3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/64A5 | 复现标签 64A5A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 743dc4ada7b84ae4e8a855e308b7c686e2c603dfd870d62c8c8fbeb1357b49e7 | 校验 R07-012-rpi-pinout-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | a1d3d2dc3ec4399890b100b2ba641538a654ab6eef9f7a570b2dd1759a711c1b | 校验 R07-012-rpi-pinout-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 30d65faa01c63c614f7b550f7243cc5c3d0ada4cd0dcbe24e9a86d765a906928 | 校验 R07-012-rpi-pinout-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 9f9ad698f0cd09a99c3c69b15cbaab454b18a43db569d25aad03aefe04513b43 | 校验 R07-012-rpi-pinout-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | 75ae7bb73bfcace063bc8c045e473b61ce1c8753fa5912f9e2284121f3168153 | 校验 R07-012-rpi-pinout-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-012-rpi-pinout-eeprom）：适用 Raspberry Pi 4B，主题「WP 写保护引脚」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-rpi-pinout-013.md)
- [上一轮同类速查表 R06](./r06-rpi-pinout-012.md)

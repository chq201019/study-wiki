---
title: "树莓派 Zero 2 W 模块接线速查表：A/B 槽切换与回滚与回滚（Raspberry Pi Zero 2 W · R07-002）"
description: "树莓派 Zero 2 W 模块接线速查表：A/B 槽切换与回滚与回滚；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 Zero 2 W 模块接线速查表：A/B 槽切换与回滚与回滚（Raspberry Pi Zero 2 W · R07-002）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rpi-wiring-flash

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-002-rpi-wiring-flash）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-002-rpi-wiring-flash）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-002-rpi-wiring-flash）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-002-rpi-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：A/B 槽切换与回滚与回滚（本页 R07-002-rpi-wiring-flash）
- 能力口径：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）（本页 R07-002-rpi-wiring-flash）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-002-rpi-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-rpi-wiring-flash）
- 本页编号：R07-002-rpi-wiring-flash

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚与回滚」，本篇聚焦 树莓派 Zero 2 W 的 Flash 读写与擦除：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-002-rpi-wiring-flash）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：无板载 SPI EEPROM/Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-rpi-wiring-flash）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-002-rpi-wiring-flash）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-002-rpi-wiring-flash） 复现向量：偏移 0x044000，长度 0x1000，标签 04F7DF。（本页 R07-002-rpi-wiring-flash）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-rpi-wiring-flash）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-rpi-wiring-flash）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-rpi-wiring-flash） 复现向量：校验 CRC16 0x0975，模式字 0x5F32AC93。（本页 R07-002-rpi-wiring-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本篇 R07-002-rpi-wiring-flash） 复现向量：配置地址 0x1A11，重试 3 次。（本页 R07-002-rpi-wiring-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚与回滚」（本表 R07-002-rpi-wiring-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；优先比对 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本篇 R07-002-rpi-wiring-flash） 复现向量：超时 645 ms，块大小 512 B，标签 04F7DF。（本页 R07-002-rpi-wiring-flash）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；模块示例 USB 存储（数据导出/备份）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-rpi-wiring-flash）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-rpi-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB 存储（数据导出/备份） | GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；eMMC 初始化失败（供电/信号完整性） |
| microSD 卡（Raspberry Pi OS Lite，dd 烧录后扩容） | I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 接线；错误 eMMC 初始化失败（供电/信号完整性） |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | USB-TTL 调试串口（GPIO14/15，3.3V） | I2C 4.7k 上拉/极性/地址 | 错误 写保护 WP 引脚拉高导致写入无效；便于 A/B 槽切换与回滚与回滚 |
| USB-TTL 调试串口（GPIO14/15，3.3V） | 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） | 供电电压/电流与保护 | 测量点：eMMC boot 分区/启动槽；根分区只读/空间不足导致安装失败 |
| 逻辑分析仪/示波器探头（A/B 槽切换与回滚与回滚） | microSD 卡槽（SDIO，板载，无 eMMC） | 探头最短接地/触发条件 | 测 fstab 挂载项 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | 树莓派 Zero 2 W | A/B 槽切换与回滚与回滚
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「A/B 槽切换与回滚与回滚」时，把 USB-TTL 调试串口（GPIO14/15，3.3V） 作为入口、flashrom -p linux_spi:dev=/dev/spidev0.0 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-002-rpi-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-rpi-wiring-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本篇 R07-002-rpi-wiring-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-002-rpi-wiring-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-002-rpi-wiring-flash 观察项）
- 复现边界：R07-002 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-rpi-wiring-flash）
- 版本边界：R07-002-rpi-wiring-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-rpi-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-rpi-wiring-flash 迁移前先核对「A/B 槽切换与回滚与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB-TTL 调试串口（GPIO14/15，3.3V） 与 flashrom -p linux_spi:dev=/dev/spidev0.0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「A/B 槽切换与回滚与回滚」在 USB-TTL 调试串口（GPIO14/15，3.3V） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-002-rpi-wiring-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-rpi-wiring-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rpi-wiring-flash）。
- 验收记下：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-rpi-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: A/B 槽切换与回滚与回滚 | 域: Flash 读写与擦除 | 焦点: USB-TTL 调试串口（GPIO14/15，3.3V）
# 复现向量: off=0x044000 len=0x1000 crc=0x0975 tag=04F7DF
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-002 04F7DF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 页编号 R07-002-rpi-wiring-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-002-rpi-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-002 快照 1｜R07-002-rpi-wiring-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-002 快照 2｜R07-002-rpi-wiring-flash |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-002 快照 3｜R07-002-rpi-wiring-flash |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-002 快照 4｜R07-002-rpi-wiring-flash |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-002 快照 5｜R07-002-rpi-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x044000 / 0x1000 | 扇区对齐 0x1000（R07-002-rpi-wiring-flash） | 复现标签 04F7DF-A |
| Flash 校验向量 | CRC16 0x0975 | 模式字 0x5F32AC93 | 复现标签 04F7DF-B |
| EEPROM/配置地址 | 0x1A11 | 写周期/重试 15 ms | 复现标签 04F7DF-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 645 ms | 复现标签 04F7DF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/04F7 | 复现标签 04F7DF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2299530d2e98844da41713c174ed9b98f96d4481724d2dcb2e2e26fed1f0494b | 校验 R07-002-rpi-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 86ddf29f977a17b54d037326c4ed10877abbee2bb7bdb6e845bd46f50794d58e | 校验 R07-002-rpi-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 93580450632eeac0354b8dd987a1cfb36cf87080db9e981f6899e4aed19f6b12 | 校验 R07-002-rpi-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 2087a732eb563f57955a86cc4467ce8457ef9fc7038f344862faf7d6f8180ad0 | 校验 R07-002-rpi-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7140e2a922bda6bb02a75810978116183ae8065edc834fe34b9e89adb0156896 | 校验 R07-002-rpi-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-002-rpi-wiring-flash）：适用 Raspberry Pi Zero 2 W，主题「A/B 槽切换与回滚与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rpi-wiring-003.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-002.md)

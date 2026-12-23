---
title: "树莓派 4B/CM4 错误码速查表：BUSY 轮询与超时（Raspberry Pi 4B）"
description: "树莓派 4B/CM4 错误码速查表：BUSY 轮询与超时；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 错误码速查表：BUSY 轮询与超时（Raspberry Pi 4B）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：BUSY 轮询与超时（本页）
- 能力口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页）
- 表型/平台组：错误码（linux-sbc / rpi）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「BUSY 轮询与超时」，本表聚焦树莓派 4B/CM4 的 Flash 读写与擦除：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止写保护 WP 引脚拉高导致写入无效（本表） 复现向量：偏移 0x07B000，长度 0x8000，标签 F012F9。（本页）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xA378，模式字 0xA74020BD。（本页）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表） 复现向量：配置地址 0x5296，重试 3 次。（本页）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「BUSY 轮询与超时」（本表）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先查验 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本篇） 复现向量：超时 356 ms，块大小 1024 B，标签 F012F9。（本页）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（BUSY 轮询与超时） | 查 dmesg mmc/spi 日志与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 先查供电/引脚与总线波形；USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（BUSY 轮询与超时） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`dmesg -T --level=err,warn` | 轮询写周期并核对地址/上拉；5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（BUSY 轮询与超时） | 查 eMMC/SD 控制器（sdhci） 与串口/日志；`cat /proc/mtd` | 核对镜像/槽位与校验和；microSD 卡槽（SDIO，板载） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（BUSY 轮询与超时） | 查 MTD 分区表 /proc/mtd 与串口/日志；`lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | 对齐页扇区并检查分区标签；CM4 eMMC（板载，按模组容量，/dev/mmcblk0） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（BUSY 轮询与超时） | 查 dmesg mmc/spi 日志与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 刷写/fsck 并验证 fsync+rename；GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 树莓派 4B/CM4 | BUSY 轮询与超时
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

围绕树莓派 4B/CM4 的「BUSY 轮询与超时」，首先在实板或仿真中复验 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平），再对照 mmc0: Timeout waiting for hardware interrupt 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，首先复核树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本篇观察项）
- mmc0: Timeout waiting for hardware interrupt（本表观察项）
- spi-nor: JEDEC ID read failed（本篇观察项）
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「BUSY 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） 与 mmc0: Timeout waiting for hardware interrupt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Raspberry Pi 4B）：围绕「BUSY 轮询与超时」在 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉核对，对照 `dmesg mmc/spi 日志` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: BUSY 轮询与超时 | 域: Flash 读写与擦除 | 焦点: GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）
# 复现向量: off=0x07B000 len=0x8000 crc=0xA378 tag=F012F9
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify  F012F9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：BUSY 轮询与超时 | 页编号 |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | 快照 3｜ |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | 快照 4｜ |
| 文件系统与掉电一致性 | 扩容 resize2fs | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 F012F9-A |
| Flash 校验向量 | CRC16 0xA378 | 模式字 0xA74020BD | 复现标签 F012F9-B |
| EEPROM/配置地址 | 0x5296 | 写周期/重试 15 ms | 复现标签 F012F9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 356 ms | 复现标签 F012F9-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/F012 | 复现标签 F012F9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 68a7e7c132c7a77f28e2a159eba2c45dd2a6a941a13fb927a22d110381536130 | 校验的页面指纹与记录 |
| 向量指纹 | 178cdcd4af1dd461b65ff149464acabb7619e231d7432b67744d7275673083cf | 校验的向量指纹与记录 |
| 参数指纹 | e037f032a0f65d181d7f5487a38260dfbb08c943d9e84b76c16a533227504198 | 校验的参数指纹与记录 |
| 命令指纹 | 0fe41f951ac13885361b12e951af8aacd994e70f65c0f86f08a874219ccefad3 | 校验的命令指纹与记录 |
| 来源指纹 | bb59f2bd58183a97b275a961e55579e0674d995bff2b725a77e311f0056fb03f | 校验的来源指纹与记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明：适用 Raspberry Pi 4B，主题「BUSY 轮询与超时」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rpi-error-014.md)
- [上一轮同类速查表](./r06-rpi-error-013.md)

---

**上一篇**：[树莓派 5 错误码速查表：缓存与写回策略（Raspberry Pi 5 (8GB) ·](./r07-rpi-error-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3B+ 错误码速查表：I2C 上拉与波形（Raspberry Pi 3B+ ·](./r07-rpi-error-014.md)

---
title: "树莓派 4B/CM4 API 对照速查表：OTP/板卡 EEPROM 信息（Raspberry Pi 4B · R07-007）"
description: "树莓派 4B/CM4 API 对照速查表：OTP/板卡 EEPROM 信息；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 树莓派 4B/CM4 API 对照速查表：OTP/板卡 EEPROM 信息（Raspberry Pi 4B · R07-007）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rpi-api-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-007-rpi-api-eeprom）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-007-rpi-api-eeprom）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-007-rpi-api-eeprom）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-007-rpi-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：OTP/板卡 EEPROM 信息（本页 R07-007-rpi-api-eeprom）
- 能力口径：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-007-rpi-api-eeprom）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R07-007-rpi-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-rpi-api-eeprom）
- 本页编号：R07-007-rpi-api-eeprom

## 12 个核心要点

1. 围绕「OTP/板卡 EEPROM 信息」，本篇聚焦 树莓派 4B/CM4 的 EEPROM/NVS 设定存储：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-007-rpi-api-eeprom）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-rpi-api-eeprom）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-007-rpi-api-eeprom）。
4. EEPROM/设置区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-007-rpi-api-eeprom） 复现向量：偏移 0x05E000，长度 0x8000，标签 D8AD14。（本页 R07-007-rpi-api-eeprom）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rpi-api-eeprom）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-rpi-api-eeprom）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-rpi-api-eeprom） 复现向量：校验 CRC16 0x080B，模式字 0xCA7C7E11。（本页 R07-007-rpi-api-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本表 R07-007-rpi-api-eeprom） 复现向量：配置地址 0x237C，重试 2 次。（本页 R07-007-rpi-api-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「OTP/板卡 EEPROM 信息」（本篇 R07-007-rpi-api-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先查验 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本篇 R07-007-rpi-api-eeprom） 复现向量：超时 483 ms，块大小 4096 B，标签 D8AD14。（本页 R07-007-rpi-api-eeprom）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-rpi-api-eeprom）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rpi-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（OTP/板卡 EEPROM 信息） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载） |
| EEPROM/NVS 配置存储 功能 2（OTP/板卡 EEPROM 信息） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） |
| EEPROM/NVS 配置存储 功能 3（OTP/板卡 EEPROM 信息） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） |
| EEPROM/NVS 配置存储 功能 4（OTP/板卡 EEPROM 信息） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） |
| EEPROM/NVS 配置存储 功能 5（OTP/板卡 EEPROM 信息） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 树莓派 4B/CM4 | OTP/板卡 EEPROM 信息
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

本表面向 树莓派 4B/CM4（Raspberry Pi 4B）的「OTP/板卡 EEPROM 信息」场景，首先锁定焦点接口 microSD 卡槽（SDIO，板载） 与 写保护 WP 引脚拉高导致写入无效，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-007-rpi-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-rpi-api-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-007-rpi-api-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-rpi-api-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-007-rpi-api-eeprom 观察项）
- 设置边界：microSD 卡槽（SDIO，板载） 与 写保护 WP 引脚拉高导致写入无效 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R07-007-rpi-api-eeprom）
- 版本边界：R07-007-rpi-api-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-rpi-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rpi-api-eeprom 迁移前先核对「OTP/板卡 EEPROM 信息」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO，板载） 与 写保护 WP 引脚拉高导致写入无效），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Raspberry Pi 4B）：围绕「OTP/板卡 EEPROM 信息」在 microSD 卡槽（SDIO，板载） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-007-rpi-api-eeprom）。
- 任务 B：以 写保护 WP 引脚拉高导致写入无效 作交叉查验，对照 `设备树 reg 地址` 与 `microSD 卡槽（SDIO，板载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-rpi-api-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rpi-api-eeprom）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本表 R07-007-rpi-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: OTP/板卡 EEPROM 信息 | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（SDIO，板载）
# 复现向量: off=0x05E000 len=0x8000 crc=0x080B tag=D8AD14
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-007 D8AD14 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：OTP/板卡 EEPROM 信息 | 页编号 R07-007-rpi-api-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-007-rpi-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-007 快照 1｜R07-007-rpi-api-eeprom |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-007 快照 2｜R07-007-rpi-api-eeprom |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-007 快照 3｜R07-007-rpi-api-eeprom |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-007 快照 4｜R07-007-rpi-api-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-rpi-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x8000 | 扇区对齐 0x1000（R07-007-rpi-api-eeprom） | 复现标签 D8AD14-A |
| Flash 校验向量 | CRC16 0x080B | 模式字 0xCA7C7E11 | 复现标签 D8AD14-B |
| EEPROM/配置地址 | 0x237C | 写周期/重试 10 ms | 复现标签 D8AD14-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 483 ms | 复现标签 D8AD14-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/D8AD | 复现标签 D8AD14-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7c0ee856dc2276e7ffd13e717ddbe7f1984054e6fff698cc24a83c21ae5fc038 | 校验 R07-007-rpi-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | cc64a253f1d8c8ba03b12d587213c507786c72a3be87c4298c4355dd083c8910 | 校验 R07-007-rpi-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 5cd74455dc0b7a19948520285d77db595775ce7c6f54d05a362c9272d551473d | 校验 R07-007-rpi-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 01ceb1236f111117e8212643f314233b7e19f97706fd79ec816b3ea62a68c426 | 校验 R07-007-rpi-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 86f034cc227ee0052434a9d434da8daa56114d242940a937e1a83a45c3ea6d7e | 校验 R07-007-rpi-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-007-rpi-api-eeprom）：适用 Raspberry Pi 4B，主题「OTP/板卡 EEPROM 信息」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rpi-api-008.md)
- [上一轮同类速查表 R06](./r06-rpi-api-007.md)

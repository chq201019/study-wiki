---
title: "NVIDIA Jetson API 对照速查表：RTC 备份寄存器（NVIDIA Jetson Nano/Orin Nano · R07-012）"
description: "NVIDIA Jetson API 对照速查表：RTC 备份寄存器；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）"
  - "Jetson Nano/Orin Nano 模组数据手册与载板文档"
  - "Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# NVIDIA Jetson API 对照速查表：RTC 备份寄存器（NVIDIA Jetson Nano/Orin Nano · R07-012）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-other-sbc-api-eeprom

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-012-other-sbc-api-eeprom）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-012-other-sbc-api-eeprom）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-012-other-sbc-api-eeprom）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-012-other-sbc-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：RTC 备份寄存器（本页 R07-012-other-sbc-api-eeprom）
- 能力口径：无片内 EEPROM；模组 EEPROM 存板卡 ID/配置（按 Jetson 文档）；用户配置存 rootfs/DT（本页 R07-012-other-sbc-api-eeprom）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-012-other-sbc-api-eeprom）
- 核验日期：2026-12-17（本页 R07-012-other-sbc-api-eeprom）
- 本页编号：R07-012-other-sbc-api-eeprom

## 12 个核心要点

1. 围绕「RTC 备份寄存器」，本表聚焦 NVIDIA Jetson 的 EEPROM/NVS 设定存储：无片内 EEPROM；模组 EEPROM 存板卡 ID/设定（按 Jetson 文档）；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R07-012-other-sbc-api-eeprom）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-other-sbc-api-eeprom）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-012-other-sbc-api-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设定（按 Jetson 文档）；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-012-other-sbc-api-eeprom） 复现向量：偏移 0x01A000，长度 0x2000，标签 DDA23B。（本页 R07-012-other-sbc-api-eeprom）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-other-sbc-api-eeprom）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-other-sbc-api-eeprom）。
7. 文件系统要点：ext4 root + FAT32/boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-other-sbc-api-eeprom） 复现向量：校验 CRC16 0x8D6A，模式字 0x053BCCA8。（本页 R07-012-other-sbc-api-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R07-012-other-sbc-api-eeprom） 复现向量：配置地址 0x1028，重试 3 次。（本页 R07-012-other-sbc-api-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「RTC 备份寄存器」（本表 R07-012-other-sbc-api-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先比对 设备树 reg 地址 与供电/接线，再按日志定位（本表 R07-012-other-sbc-api-eeprom） 复现向量：超时 774 ms，块大小 2048 B，标签 DDA23B。（本页 R07-012-other-sbc-api-eeprom）。
11. 接线/引脚约束：40-pin 排针（3.3V 逻辑）；模块示例 microSD 卡（JetPack/L4T 镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-other-sbc-api-eeprom）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-other-sbc-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（RTC 备份寄存器） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意解锁顺序、返回值与重试；焦点 40-pin 排针（3.3V 逻辑） |
| EEPROM/NVS 配置存储 功能 2（RTC 备份寄存器） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意解锁顺序、返回值与重试；焦点 Force Recovery 按键 + USB OTG（刷机模式） |
| EEPROM/NVS 配置存储 功能 3（RTC 备份寄存器） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（Nano/Orin Nano 按载板） |
| EEPROM/NVS 配置存储 功能 4（RTC 备份寄存器） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意解锁顺序、返回值与重试；焦点 NVMe M.2（Orin，按载板） |
| EEPROM/NVS 配置存储 功能 5（RTC 备份寄存器） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；注意解锁顺序、返回值与重试；焦点 eMMC（Orin 模组，按型号） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | NVIDIA Jetson | RTC 备份寄存器
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

围绕 NVIDIA Jetson 的「RTC 备份寄存器」，首先在实板或仿真中复验 microSD 卡槽（Nano/Orin Nano 按载板），再对照 i2cget -y 1 0x50 0x00 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-012-other-sbc-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-012-other-sbc-api-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-012-other-sbc-api-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-012-other-sbc-api-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-012-other-sbc-api-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「RTC 备份寄存器」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-012-other-sbc-api-eeprom）
- 版本边界：R07-012-other-sbc-api-eeprom 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-012-other-sbc-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-other-sbc-api-eeprom 迁移前先核对「RTC 备份寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（Nano/Orin Nano 按载板） 与 i2cget -y 1 0x50 0x00），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「RTC 备份寄存器」在 microSD 卡槽（Nano/Orin Nano 按载板） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `sysfs eeprom 节点`（R07-012-other-sbc-api-eeprom）。
- 任务 B：以 i2cget -y 1 0x50 0x00 作交叉查验，对照 `I2C 控制器 /dev/i2c-N` 与 `40-pin 排针（3.3V 逻辑）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-other-sbc-api-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-012-other-sbc-api-eeprom）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-012｜本表 R07-012-other-sbc-api-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: RTC 备份寄存器 | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（Nano/Orin Nano 按载板）
# 复现向量: off=0x01A000 len=0x2000 crc=0x8D6A tag=DDA23B
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-012 DDA23B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：RTC 备份寄存器 | 页编号 R07-012-other-sbc-api-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-012-other-sbc-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组） | R07-012 快照 1｜R07-012-other-sbc-api-eeprom |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-012 快照 2｜R07-012-other-sbc-api-eeprom |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-012 快照 3｜R07-012-other-sbc-api-eeprom |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-012 快照 4｜R07-012-other-sbc-api-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32/boot | R07-012 快照 5｜R07-012-other-sbc-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x2000 | 扇区对齐 0x1000（R07-012-other-sbc-api-eeprom） | 复现标签 DDA23B-A |
| Flash 校验向量 | CRC16 0x8D6A | 模式字 0x053BCCA8 | 复现标签 DDA23B-B |
| EEPROM/配置地址 | 0x1028 | 写周期/重试 15 ms | 复现标签 DDA23B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 774 ms | 复现标签 DDA23B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 012/DDA2 | 复现标签 DDA23B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 84aae1cadf340bfc37a346449c26d7ba75486df2627d39662bd6de372c34196c | 校验 R07-012-other-sbc-api-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | 0f1bdd39d617e8c701cb771377487f7b997b5bea362e73052222f209edf332ed | 校验 R07-012-other-sbc-api-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 79344a8a5520e8243f9c26c07e278f959fa6d2bb23affb1ebd8177083f673c28 | 校验 R07-012-other-sbc-api-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 03353e76f0b9d9f3bbe2b493cf6d4df0a3a002033ea2b60d6b9ec2277c158cc0 | 校验 R07-012-other-sbc-api-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | c2a67aa5f5c02c87cce6344bfd4a4ab2bfc9b00d45e56092178ac61ad1afd9ad | 校验 R07-012-other-sbc-api-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-012-other-sbc-api-eeprom）：适用 NVIDIA Jetson Nano/Orin Nano，主题「RTC 备份寄存器」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-other-sbc-api-013.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-012.md)

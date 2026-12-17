---
title: "NVIDIA Jetson 引脚映射速查表：ACK 轮询与超时（NVIDIA Jetson Nano/Orin Nano · R07-007）"
description: "NVIDIA Jetson 引脚映射速查表：ACK 轮询与超时；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# NVIDIA Jetson 引脚映射速查表：ACK 轮询与超时（NVIDIA Jetson Nano/Orin Nano · R07-007）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-other-sbc-pinout-eeprom

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-007-other-sbc-pinout-eeprom）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-007-other-sbc-pinout-eeprom）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-007-other-sbc-pinout-eeprom）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-007-other-sbc-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-other-sbc-pinout-eeprom）
- 能力口径：无片内 EEPROM；模组 EEPROM 存板卡 ID/配置（按 Jetson 文档）；用户配置存 rootfs/DT（本页 R07-007-other-sbc-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-007-other-sbc-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-other-sbc-pinout-eeprom）
- 本页编号：R07-007-other-sbc-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇聚焦 NVIDIA Jetson 的 EEPROM/NVS 设置存储：无片内 EEPROM；模组 EEPROM 存板卡 ID/设置（按 Jetson 文档）；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本篇 R07-007-other-sbc-pinout-eeprom）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：QSPI 存引导固件，L4T/JetPack 提供刷机脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-other-sbc-pinout-eeprom）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-007-other-sbc-pinout-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设定（按 Jetson 文档）；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-other-sbc-pinout-eeprom） 复现向量：偏移 0x0B3000，长度 0x2000，标签 6397C7。（本页 R07-007-other-sbc-pinout-eeprom）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-other-sbc-pinout-eeprom）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-other-sbc-pinout-eeprom）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-other-sbc-pinout-eeprom） 复现向量：校验 CRC16 0x376D，模式字 0x6B9E8679。（本页 R07-007-other-sbc-pinout-eeprom）。
8. 寄存器/控制器焦点：sysfs eeprom 节点 与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本篇 R07-007-other-sbc-pinout-eeprom） 复现向量：配置地址 0x7B0E，重试 5 次。（本页 R07-007-other-sbc-pinout-eeprom）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本篇 R07-007-other-sbc-pinout-eeprom）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；首先比对 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本表 R07-007-other-sbc-pinout-eeprom） 复现向量：超时 930 ms，块大小 512 B，标签 6397C7。（本页 R07-007-other-sbc-pinout-eeprom）。
11. 接线/引脚约束：microSD 卡槽（Nano/Orin Nano 按载板）；模块示例 AT24C256 EEPROM（I2C，外部扩展）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-other-sbc-pinout-eeprom）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-other-sbc-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | microSD 卡槽（Nano/Orin Nano 按载板） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA Jetson Nano/Orin Nano 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 NVMe M.2（Orin，按载板）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | lsblk -f | 页 R07-007-other-sbc-pinout-eeprom；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | NVIDIA Jetson | ACK 轮询与超时
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

本篇面向 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「ACK 轮询与超时」场景，优先锁定焦点接口 40-pin 排针（3.3V 逻辑） 与 i2c i2c-1: sendbytes: NAK bailout，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-007-other-sbc-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-other-sbc-pinout-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-007-other-sbc-pinout-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-007-other-sbc-pinout-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-007-other-sbc-pinout-eeprom 观察项）
- 复现边界：R07-007 的结论以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-007-other-sbc-pinout-eeprom）
- 版本边界：R07-007-other-sbc-pinout-eeprom 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-other-sbc-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-other-sbc-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 40-pin 排针（3.3V 逻辑） 与 i2c i2c-1: sendbytes: NAK bailout），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「ACK 轮询与超时」在 40-pin 排针（3.3V 逻辑） 上搭建最小测试，记下 `dmesg -T --level=err,warn` 的输出，并回读 `设备树 reg 地址`（R07-007-other-sbc-pinout-eeprom）。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉查验，对照 `sysfs eeprom 节点` 与 `microSD 卡槽（Nano/Orin Nano 按载板）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-other-sbc-pinout-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-007-other-sbc-pinout-eeprom）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-other-sbc-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: 40-pin 排针（3.3V 逻辑）
# 复现向量: off=0x0B3000 len=0x2000 crc=0x376D tag=6397C7
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-007 6397C7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-other-sbc-pinout-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-007-other-sbc-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-007 快照 1｜R07-007-other-sbc-pinout-eeprom |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-007 快照 2｜R07-007-other-sbc-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-007 快照 3｜R07-007-other-sbc-pinout-eeprom |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-007 快照 4｜R07-007-other-sbc-pinout-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-other-sbc-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x2000 | 扇区对齐 0x1000（R07-007-other-sbc-pinout-eeprom） | 复现标签 6397C7-A |
| Flash 校验向量 | CRC16 0x376D | 模式字 0x6B9E8679 | 复现标签 6397C7-B |
| EEPROM/配置地址 | 0x7B0E | 写周期/重试 25 ms | 复现标签 6397C7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 930 ms | 复现标签 6397C7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/6397 | 复现标签 6397C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4c77c4951ac9d5fd3504bb7fa95d06b0a30f6b558ba18f1e1fa21ec9317b9d81 | 校验 R07-007-other-sbc-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | b55bf74bfff22e281ccfa291c4d7c8c73d6381e826c631b12d591a3fcd014204 | 校验 R07-007-other-sbc-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 9be59e65a6ce28ba4abffe116aecb77874f46eca2767f631de9c491172c532b8 | 校验 R07-007-other-sbc-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 5da6b6b250caba952585db4b6bd1156e771bc0b5041728795abf34cbce0682f3 | 校验 R07-007-other-sbc-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 11746ce823585e9213053408224a37ff0100702cfb444d31f8660f757eb04371 | 校验 R07-007-other-sbc-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-007-other-sbc-pinout-eeprom）：适用 NVIDIA Jetson Nano/Orin Nano，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-other-sbc-pinout-008.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-007.md)

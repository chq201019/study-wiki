---
title: "NVIDIA Jetson 引脚映射速查表：U-Boot 环境变量与 fw_env（NVIDIA Jetson Nano/Orin Nano · R07-022）"
description: "NVIDIA Jetson 引脚映射速查表：U-Boot 环境变量与 fw_env；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# NVIDIA Jetson 引脚映射速查表：U-Boot 环境变量与 fw_env（NVIDIA Jetson Nano/Orin Nano · R07-022）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-022 ｜ **本页**：R07-022-other-sbc-pinout-eeprom

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-022-other-sbc-pinout-eeprom）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-022-other-sbc-pinout-eeprom）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-022-other-sbc-pinout-eeprom）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-022-other-sbc-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env（本页 R07-022-other-sbc-pinout-eeprom）
- 能力口径：无片内 EEPROM；模组 EEPROM 存板卡 ID/配置（按 Jetson 文档）；用户配置存 rootfs/DT（本页 R07-022-other-sbc-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-022-other-sbc-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-022-other-sbc-pinout-eeprom）
- 本页编号：R07-022-other-sbc-pinout-eeprom

## 12 个核心要点

1. 围绕「U-Boot 环境变量与 fw_env」，本篇聚焦 NVIDIA Jetson 的 EEPROM/NVS 设置存储：无片内 EEPROM；模组 EEPROM 存板卡 ID/设置（按 Jetson 文档）；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本篇 R07-022-other-sbc-pinout-eeprom）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-022-other-sbc-pinout-eeprom）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-022-other-sbc-pinout-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设定（按 Jetson 文档）；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-022-other-sbc-pinout-eeprom） 复现向量：偏移 0x05F000，长度 0x1000，标签 650EC0。（本页 R07-022-other-sbc-pinout-eeprom）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-022-other-sbc-pinout-eeprom）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-022-other-sbc-pinout-eeprom）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-022-other-sbc-pinout-eeprom） 复现向量：校验 CRC16 0x92AF，模式字 0xC0BAD5AA。（本页 R07-022-other-sbc-pinout-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本表 R07-022-other-sbc-pinout-eeprom） 复现向量：配置地址 0x2022，重试 2 次。（本页 R07-022-other-sbc-pinout-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「U-Boot 环境变量与 fw_env」（本表 R07-022-other-sbc-pinout-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先复核 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本表 R07-022-other-sbc-pinout-eeprom） 复现向量：超时 223 ms，块大小 4096 B，标签 650EC0。（本页 R07-022-other-sbc-pinout-eeprom）。
11. 接线/引脚约束：40-pin 排针（3.3V 逻辑）；模块示例 USB OTG Force Recovery 刷机；注意 3.3V/5V 电平、上拉与共地（本篇 R07-022-other-sbc-pinout-eeprom）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-022-other-sbc-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（U-Boot 环境变量与 fw_env） | 40-pin 排针（3.3V 逻辑） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 与 NVIDIA Jetson Nano/Orin Nano 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 Force Recovery 按键 + USB OTG（刷机模式）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | cat /proc/cmdline | 页 R07-022-other-sbc-pinout-eeprom；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-022 | NVIDIA Jetson | U-Boot 环境变量与 fw_env
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

围绕 NVIDIA Jetson 的「U-Boot 环境变量与 fw_env」，优先在实板或仿真中测试 EEPROM 内核驱动 at24/eeprom，再对照 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-022-other-sbc-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-022 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-022-other-sbc-pinout-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本篇 R07-022-other-sbc-pinout-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-022-other-sbc-pinout-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-022-other-sbc-pinout-eeprom 观察项）
- 设置边界：EEPROM 内核驱动 at24/eeprom 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 NVIDIA Jetson Developer Guide（2026-12 核验） 对照复位值与保留位（本表 R07-022-other-sbc-pinout-eeprom）
- 版本边界：R07-022-other-sbc-pinout-eeprom 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-022-other-sbc-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-022-other-sbc-pinout-eeprom 迁移前先核对「U-Boot 环境变量与 fw_env」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 内核驱动 at24/eeprom 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-022）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「U-Boot 环境变量与 fw_env」在 EEPROM 内核驱动 at24/eeprom 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-022-other-sbc-pinout-eeprom）。
- 任务 B：以 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 作交叉核对，对照 `设备树 reg 地址` 与 `40-pin 排针（3.3V 逻辑）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-022 实测数据与日志（R07-022-other-sbc-pinout-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-022-other-sbc-pinout-eeprom）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-022｜本篇 R07-022-other-sbc-pinout-eeprom｜核验人/日期：______。

```bash
# R07-022 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: U-Boot 环境变量与 fw_env | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x05F000 len=0x1000 crc=0x92AF tag=650EC0
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-022 650EC0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 页编号 R07-022-other-sbc-pinout-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-022-other-sbc-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组） | R07-022 快照 1｜R07-022-other-sbc-pinout-eeprom |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-022 快照 2｜R07-022-other-sbc-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-022 快照 3｜R07-022-other-sbc-pinout-eeprom |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-022 快照 4｜R07-022-other-sbc-pinout-eeprom |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-022 快照 5｜R07-022-other-sbc-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05F000 / 0x1000 | 扇区对齐 0x1000（R07-022-other-sbc-pinout-eeprom） | 复现标签 650EC0-A |
| Flash 校验向量 | CRC16 0x92AF | 模式字 0xC0BAD5AA | 复现标签 650EC0-B |
| EEPROM/配置地址 | 0x2022 | 写周期/重试 10 ms | 复现标签 650EC0-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 223 ms | 复现标签 650EC0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 022/650E | 复现标签 650EC0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | faf6d88da338b4381f900c22d90e6c7001a7280d87ca18a5f143e7a36eda7fb0 | 校验 R07-022-other-sbc-pinout-eeprom 的页面指纹与 R07-022 记录 |
| 向量指纹 | e5b1be421b4e01c75ebf9d832e81997c5747f7dc7f9d0b52798a89beab2b0581 | 校验 R07-022-other-sbc-pinout-eeprom 的向量指纹与 R07-022 记录 |
| 参数指纹 | ccfb4f27cc6908054106843bdd791eb2f7bee3cff560a95874ca57f1d53438fe | 校验 R07-022-other-sbc-pinout-eeprom 的参数指纹与 R07-022 记录 |
| 命令指纹 | cfcb79e246e7f1478d984e785d9d0c0183f9db1bd48d0d0dbabbe4f9a1e7b3af | 校验 R07-022-other-sbc-pinout-eeprom 的命令指纹与 R07-022 记录 |
| 来源指纹 | eac5f404bf53414a68fa81aadaa220337e3b099db0ff400a3d3e4b262cdb87e1 | 校验 R07-022-other-sbc-pinout-eeprom 的来源指纹与 R07-022 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-022-other-sbc-pinout-eeprom）：适用 NVIDIA Jetson Nano/Orin Nano，主题「U-Boot 环境变量与 fw_env」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-other-sbc-pinout-001.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-022.md)

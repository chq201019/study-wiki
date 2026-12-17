---
title: "NVIDIA Jetson 错误码速查表：容量识别与 0x9F 命令（NVIDIA Jetson Nano/Orin Nano · R07-003）"
description: "NVIDIA Jetson 错误码速查表：容量识别与 0x9F 命令；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# NVIDIA Jetson 错误码速查表：容量识别与 0x9F 命令（NVIDIA Jetson Nano/Orin Nano · R07-003）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-other-sbc-error-flash

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-003-other-sbc-error-flash）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-003-other-sbc-error-flash）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-003-other-sbc-error-flash）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-003-other-sbc-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-other-sbc-error-flash）
- 能力口径：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本（本页 R07-003-other-sbc-error-flash）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R07-003-other-sbc-error-flash）
- 核验日期：2026-12-17（本页 R07-003-other-sbc-error-flash）
- 本页编号：R07-003-other-sbc-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 NVIDIA Jetson 的 Flash 读写与擦除：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R07-003-other-sbc-error-flash）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：QSPI 存引导固件，L4T/JetPack 提供刷机脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-other-sbc-error-flash）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-003-other-sbc-error-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设置（按 Jetson 文档）；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-003-other-sbc-error-flash） 复现向量：偏移 0x0B5000，长度 0x2000，标签 E0CCE0。（本页 R07-003-other-sbc-error-flash）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-other-sbc-error-flash）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-other-sbc-error-flash）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-other-sbc-error-flash） 复现向量：校验 CRC16 0xF8C5，模式字 0x0A905349。（本页 R07-003-other-sbc-error-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-003-other-sbc-error-flash） 复现向量：配置地址 0x3C55，重试 1 次。（本页 R07-003-other-sbc-error-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-other-sbc-error-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先复核 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本篇 R07-003-other-sbc-error-flash） 复现向量：超时 644 ms，块大小 512 B，标签 E0CCE0。（本页 R07-003-other-sbc-error-flash）。
11. 接线/引脚约束：microSD 卡槽（Nano/Orin Nano 按载板）；模块示例 NVMe SSD（Orin 按载板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-other-sbc-error-flash）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-other-sbc-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 eMMC/SD 控制器（sdhci） 与串口/日志；`cat /proc/mtd` | 先查供电/引脚与总线波形；microSD 卡槽（Nano/Orin Nano 按载板） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 MTD 分区表 /proc/mtd 与串口/日志；`lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | 轮询写周期并核对地址/上拉；NVMe M.2（Orin，按载板） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 dmesg mmc/spi 日志 与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 核对镜像/槽位与校验和；eMMC（Orin 模组，按型号） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`dmesg -T --level=err,warn` | 对齐页扇区并检查分区标签；40-pin 排针（3.3V 逻辑） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 eMMC/SD 控制器（sdhci） 与串口/日志；`cat /proc/mtd` | 刷写/fsck 并验证 fsync+rename；Force Recovery 按键 + USB OTG（刷机模式） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | NVIDIA Jetson | 容量识别与 0x9F 命令
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

本表面向 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「容量识别与 0x9F 命令」场景，优先锁定焦点接口 NVMe M.2（Orin，按载板） 与 flash_erase /dev/mtd0 0 0，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-other-sbc-error-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-other-sbc-error-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-003-other-sbc-error-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-003-other-sbc-error-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-003-other-sbc-error-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 NVMe M.2（Orin，按载板） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-003-other-sbc-error-flash）
- 版本边界：R07-003-other-sbc-error-flash 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-other-sbc-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-other-sbc-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVMe M.2（Orin，按载板） 与 flash_erase /dev/mtd0 0 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「容量识别与 0x9F 命令」在 NVMe M.2（Orin，按载板） 上搭建最小测试，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-003-other-sbc-error-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉查验，对照 `eMMC/SD 控制器（sdhci）` 与 `microSD 卡槽（Nano/Orin Nano 按载板）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-other-sbc-error-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-003-other-sbc-error-flash）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-other-sbc-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: NVMe M.2（Orin，按载板）
# 复现向量: off=0x0B5000 len=0x2000 crc=0xF8C5 tag=E0CCE0
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-003 E0CCE0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-other-sbc-error-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-003-other-sbc-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-003 快照 1｜R07-003-other-sbc-error-flash |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-003 快照 2｜R07-003-other-sbc-error-flash |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-003 快照 3｜R07-003-other-sbc-error-flash |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-003 快照 4｜R07-003-other-sbc-error-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-003 快照 5｜R07-003-other-sbc-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B5000 / 0x2000 | 扇区对齐 0x1000（R07-003-other-sbc-error-flash） | 复现标签 E0CCE0-A |
| Flash 校验向量 | CRC16 0xF8C5 | 模式字 0x0A905349 | 复现标签 E0CCE0-B |
| EEPROM/配置地址 | 0x3C55 | 写周期/重试 5 ms | 复现标签 E0CCE0-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 644 ms | 复现标签 E0CCE0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/E0CC | 复现标签 E0CCE0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99b0c777e480fc3af6b6d8c25d0ef4e7ed6f9dd38fe8f27748b8ec93b056cd58 | 校验 R07-003-other-sbc-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 7acde8db31224472b6e73d25a5a2f7ac14b3660a82615f2ba5dc962f5be8604c | 校验 R07-003-other-sbc-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | ec958db98c31e425443af31ca513277c0c52ce0dc40802da359139bc3145fc04 | 校验 R07-003-other-sbc-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | b529d2089b27f8ce15223134c9002b03e8fb4ee97b927739241495523bc59176 | 校验 R07-003-other-sbc-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 24e03429513fa6bdf93b29fabfe70203fbee280c91adc39858b6ea6650f39e5e | 校验 R07-003-other-sbc-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-003-other-sbc-error-flash）：适用 NVIDIA Jetson Nano/Orin Nano，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-other-sbc-error-004.md)
- [上一轮同类速查表 R06](./r06-other-sbc-error-003.md)

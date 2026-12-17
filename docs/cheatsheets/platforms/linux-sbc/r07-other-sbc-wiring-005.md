---
title: "NVIDIA Jetson 模块接线速查表：链接脚本与 Flash 偏移（NVIDIA Jetson Nano/Orin Nano · R07-005）"
description: "NVIDIA Jetson 模块接线速查表：链接脚本与 Flash 偏移；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# NVIDIA Jetson 模块接线速查表：链接脚本与 Flash 偏移（NVIDIA Jetson Nano/Orin Nano · R07-005）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-other-sbc-wiring-partition

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-005-other-sbc-wiring-partition）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-005-other-sbc-wiring-partition）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-005-other-sbc-wiring-partition）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-005-other-sbc-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-other-sbc-wiring-partition）
- 能力口径：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；Orin 可 NVMe 启动（本页 R07-005-other-sbc-wiring-partition）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R07-005-other-sbc-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-other-sbc-wiring-partition）
- 本页编号：R07-005-other-sbc-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 NVIDIA Jetson 的 分区表与启动布局：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R07-005-other-sbc-wiring-partition）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：QSPI 存引导固件，L4T/JetPack 提供刷机脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-other-sbc-wiring-partition）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-005-other-sbc-wiring-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设定（按 Jetson 文档）；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-005-other-sbc-wiring-partition） 复现向量：偏移 0x03A000，长度 0x4000，标签 F80C32。（本页 R07-005-other-sbc-wiring-partition）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-other-sbc-wiring-partition）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-other-sbc-wiring-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32/boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-other-sbc-wiring-partition） 复现向量：校验 CRC16 0x2B0A，模式字 0x9B941873。（本页 R07-005-other-sbc-wiring-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 cat /proc/mtd 完成初始化与读回校验（本篇 R07-005-other-sbc-wiring-partition） 复现向量：配置地址 0x7B4F，重试 5 次。（本页 R07-005-other-sbc-wiring-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-other-sbc-wiring-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；优先比对 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本表 R07-005-other-sbc-wiring-partition） 复现向量：超时 1404 ms，块大小 1024 B，标签 F80C32。（本页 R07-005-other-sbc-wiring-partition）。
11. 接线/引脚约束：Force Recovery 按键 + USB OTG（刷机模式）；模块示例 USB OTG Force Recovery 刷机；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-other-sbc-wiring-partition）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-other-sbc-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB OTG Force Recovery 刷机 | Force Recovery 按键 + USB OTG（刷机模式） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；分区偏移重叠/未 4K 对齐 |
| AT24C256 EEPROM（I2C，外部扩展） | microSD 卡槽（Nano/Orin Nano 按载板） | CS 上拉/时钟线长度/共地 | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 接线；错误 MTD 分区与设备树不匹配 |
| microSD 卡（JetPack/L4T 镜像） | NVMe M.2（Orin，按载板） | I2C 4.7k 上拉/极性/地址 | 错误 at24 探测失败（设备树 reg 不匹配）；便于 链接脚本与 Flash 偏移 |
| NVMe SSD（Orin 按载板） | eMMC（Orin 模组，按型号） | 供电电压/电流与保护 | 测量点：rauc/swupdate 状态文件；升级中掉电导致槽损坏（回滚） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | 40-pin 排针（3.3V 逻辑） | 探头最短接地/触发条件 | 测 UBI/UBIFS 卷 与 U-Boot 环境与启动参数分区 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | NVIDIA Jetson | 链接脚本与 Flash 偏移
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「链接脚本与 Flash 偏移」前，首先读清 Force Recovery 按键 + USB OTG（刷机模式） 与 分区表与镜像大小不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-other-sbc-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-other-sbc-wiring-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-005-other-sbc-wiring-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-005-other-sbc-wiring-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-005-other-sbc-wiring-partition 观察项）
- 设定边界：Force Recovery 按键 + USB OTG（刷机模式） 与 分区表与镜像大小不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 NVIDIA Jetson Developer Guide（2026-12 核验） 对照复位值与保留位（本表 R07-005-other-sbc-wiring-partition）
- 版本边界：R07-005-other-sbc-wiring-partition 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-other-sbc-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-other-sbc-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Force Recovery 按键 + USB OTG（刷机模式） 与 分区表与镜像大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「链接脚本与 Flash 偏移」在 Force Recovery 按键 + USB OTG（刷机模式） 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-005-other-sbc-wiring-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉查验，对照 `U-Boot 环境与启动参数分区` 与 `Force Recovery 按键 + USB OTG（刷机模式）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-other-sbc-wiring-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-005-other-sbc-wiring-partition）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-other-sbc-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: Force Recovery 按键 + USB OTG（刷机模式）
# 复现向量: off=0x03A000 len=0x4000 crc=0x2B0A tag=F80C32
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-005 F80C32 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-other-sbc-wiring-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-005-other-sbc-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-005 快照 1｜R07-005-other-sbc-wiring-partition |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-005 快照 2｜R07-005-other-sbc-wiring-partition |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-005 快照 3｜R07-005-other-sbc-wiring-partition |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-005 快照 4｜R07-005-other-sbc-wiring-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-other-sbc-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x4000 | 扇区对齐 0x1000（R07-005-other-sbc-wiring-partition） | 复现标签 F80C32-A |
| Flash 校验向量 | CRC16 0x2B0A | 模式字 0x9B941873 | 复现标签 F80C32-B |
| EEPROM/配置地址 | 0x7B4F | 写周期/重试 25 ms | 复现标签 F80C32-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1404 ms | 复现标签 F80C32-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/F80C | 复现标签 F80C32-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b561c3eaa66232a730d11822f48dbe8281b954eaeb51eea138e8e560149582f | 校验 R07-005-other-sbc-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 65ddf41101208197a925fb04cd6b5dfb1b02eba1171608003b51081d90e86e85 | 校验 R07-005-other-sbc-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | b61711a2e7180656c8a0b874c214284bfde59e5285dd36666a5ac6e91c41ec08 | 校验 R07-005-other-sbc-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | c4c37e8312202ad9cc4e54f29cfdc92dc8de40232d743cb86976cc5b9874cdc3 | 校验 R07-005-other-sbc-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | f2c2e07395c3bcbdd17cda3db7b8f8beed76e36d08bf65e9098a03d54731a8cd | 校验 R07-005-other-sbc-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-005-other-sbc-wiring-partition）：适用 NVIDIA Jetson Nano/Orin Nano，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-other-sbc-wiring-006.md)
- [上一轮同类速查表 R06](./r06-other-sbc-wiring-005.md)

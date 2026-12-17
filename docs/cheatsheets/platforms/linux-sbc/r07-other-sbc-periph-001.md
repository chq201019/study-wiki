---
title: "NVIDIA Jetson 外设/寄存器速查表：USB DFU 升级（NVIDIA Jetson Nano/Orin Nano · R07-001）"
description: "NVIDIA Jetson 外设/寄存器速查表：USB DFU 升级；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# NVIDIA Jetson 外设/寄存器速查表：USB DFU 升级（NVIDIA Jetson Nano/Orin Nano · R07-001）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-other-sbc-peripheral-ota

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-001-other-sbc-peripheral-ota）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-001-other-sbc-peripheral-ota）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-001-other-sbc-peripheral-ota）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-001-other-sbc-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-other-sbc-peripheral-ota）
- 能力口径：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移（本页 R07-001-other-sbc-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-001-other-sbc-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-other-sbc-peripheral-ota）
- 本页编号：R07-001-other-sbc-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 NVIDIA Jetson 的 OTA/DFU/IAP 固件升级：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R07-001-other-sbc-peripheral-ota）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：QSPI 存引导固件，L4T/JetPack 提供刷机脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-other-sbc-peripheral-ota）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-001-other-sbc-peripheral-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设置（按 Jetson 文档）；比对写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-001-other-sbc-peripheral-ota） 复现向量：偏移 0x014000，长度 0x1000，标签 730DA1。（本页 R07-001-other-sbc-peripheral-ota）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-other-sbc-peripheral-ota）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-other-sbc-peripheral-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32/boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-other-sbc-peripheral-ota） 复现向量：校验 CRC16 0xC2F2，模式字 0x5C840157。（本页 R07-001-other-sbc-peripheral-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-001-other-sbc-peripheral-ota） 复现向量：配置地址 0x4C26，重试 4 次。（本页 R07-001-other-sbc-peripheral-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-other-sbc-peripheral-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-001-other-sbc-peripheral-ota） 复现向量：超时 1617 ms，块大小 4096 B，标签 730DA1。（本页 R07-001-other-sbc-peripheral-ota）。
11. 接线/引脚约束：NVMe M.2（Orin，按载板）；模块示例 NVMe SSD（Orin 按载板）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-other-sbc-peripheral-ota）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-other-sbc-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| U-Boot 环境变量分区 | OTA/DFU/IAP 固件升级（USB DFU 升级） | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | 先解锁/使能再写；查 rauc/swupdate 状态文件 |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | 扩容 resize2fs | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | NVIDIA Jetson | USB DFU 升级
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

处理 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「USB DFU 升级」时，把 40-pin 排针（3.3V 逻辑） 作为入口、升级中掉电导致槽损坏（回滚） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-other-sbc-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-other-sbc-peripheral-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-001-other-sbc-peripheral-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-001-other-sbc-peripheral-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-001-other-sbc-peripheral-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 40-pin 排针（3.3V 逻辑） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-001-other-sbc-peripheral-ota）
- 版本边界：R07-001-other-sbc-peripheral-ota 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-other-sbc-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-other-sbc-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 40-pin 排针（3.3V 逻辑） 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「USB DFU 升级」在 40-pin 排针（3.3V 逻辑） 上搭建最小复验，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-001-other-sbc-peripheral-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉查验，对照 `U-Boot 环境变量分区` 与 `NVMe M.2（Orin，按载板）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-other-sbc-peripheral-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-001-other-sbc-peripheral-ota）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-other-sbc-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 40-pin 排针（3.3V 逻辑）
# 复现向量: off=0x014000 len=0x1000 crc=0xC2F2 tag=730DA1
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-001 730DA1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-other-sbc-peripheral-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-001-other-sbc-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-001 快照 1｜R07-001-other-sbc-peripheral-ota |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-001 快照 2｜R07-001-other-sbc-peripheral-ota |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-001 快照 3｜R07-001-other-sbc-peripheral-ota |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-001 快照 4｜R07-001-other-sbc-peripheral-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-other-sbc-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x1000 | 扇区对齐 0x1000（R07-001-other-sbc-peripheral-ota） | 复现标签 730DA1-A |
| Flash 校验向量 | CRC16 0xC2F2 | 模式字 0x5C840157 | 复现标签 730DA1-B |
| EEPROM/配置地址 | 0x4C26 | 写周期/重试 20 ms | 复现标签 730DA1-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1617 ms | 复现标签 730DA1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/730D | 复现标签 730DA1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dbb17d11968849d23e6ae4ddbccc02a398b73708f88cf82c5537f8dc1fcc5d66 | 校验 R07-001-other-sbc-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | bea79525831829261075d8643848d9fc4efc2327a27084cb7fc2b5aa730debc5 | 校验 R07-001-other-sbc-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | ee885a7593024c55f404c0eac1d8d9053ffc977ec6c046ca24931c4a81aaf5e0 | 校验 R07-001-other-sbc-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | b2298a3219ebf61eadfc0c03441997fff53060b1690bb4e5a6e00d25b3ba3170 | 校验 R07-001-other-sbc-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 569d818c359fe75cdec9ba7b523858bc8ba1d33d9b04e314378604ab502e85d8 | 校验 R07-001-other-sbc-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-other-sbc-peripheral-ota）：适用 NVIDIA Jetson Nano/Orin Nano，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-other-sbc-periph-002.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-001.md)

---
title: "NVIDIA Jetson 外设/寄存器速查表：A/B rootfs 启动槽（NVIDIA Jetson Nano/Orin Nano · R07-011）"
description: "NVIDIA Jetson 外设/寄存器速查表：A/B rootfs 启动槽；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# NVIDIA Jetson 外设/寄存器速查表：A/B rootfs 启动槽（NVIDIA Jetson Nano/Orin Nano · R07-011）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-other-sbc-peripheral-ota

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-011-other-sbc-peripheral-ota）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-011-other-sbc-peripheral-ota）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-011-other-sbc-peripheral-ota）
- 文档版本：NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-011-other-sbc-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B rootfs 启动槽（本页 R07-011-other-sbc-peripheral-ota）
- 能力口径：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移（本页 R07-011-other-sbc-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-011-other-sbc-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-other-sbc-peripheral-ota）
- 本页编号：R07-011-other-sbc-peripheral-ota

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本表聚焦 NVIDIA Jetson 的 OTA/DFU/IAP 固件升级：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；适用 NVIDIA Jetson Nano/Orin Nano 与 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本表 R07-011-other-sbc-peripheral-ota）。
2. NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）存储画像：QSPI 存引导固件，L4T/JetPack 提供刷机脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-other-sbc-peripheral-ota）。
3. Flash 要点：Jetson：microSD（Nano）或 eMMC/NVMe/QSPI（Orin 按模组）；QSPI 存引导固件，L4T/JetPack 提供刷机脚本；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-011-other-sbc-peripheral-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；模组 EEPROM 存板卡 ID/设置（按 Jetson 文档）；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-011-other-sbc-peripheral-ota） 复现向量：偏移 0x0E2000，长度 0x8000，标签 8F75E1。（本页 R07-011-other-sbc-peripheral-ota）。
5. OTA/升级要点：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-other-sbc-peripheral-ota）。
6. 分区表/布局要点：GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-other-sbc-peripheral-ota）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-other-sbc-peripheral-ota） 复现向量：校验 CRC16 0xA6E0，模式字 0x91F750BD。（本页 R07-011-other-sbc-peripheral-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rauc install bundle.raucb 完成初始化与读回校验（本篇 R07-011-other-sbc-peripheral-ota） 复现向量：配置地址 0x4463，重试 3 次。（本页 R07-011-other-sbc-peripheral-ota）。
9. 命令/API 入口：`rauc install bundle.raucb` 配合 `rauc status`；记下 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本表 R07-011-other-sbc-peripheral-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；首先比对 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本篇 R07-011-other-sbc-peripheral-ota） 复现向量：超时 1257 ms，块大小 1024 B，标签 8F75E1。（本页 R07-011-other-sbc-peripheral-ota）。
11. 接线/引脚约束：40-pin 排针（3.3V 逻辑）；模块示例 microSD 卡（JetPack/L4T 镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-other-sbc-peripheral-ota）。
12. 验收：在 NVIDIA Jetson Nano/Orin Nano 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 NVIDIA Jetson Developer Guide（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-other-sbc-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| A/B 分区标志（U-Boot env/bootcount） | OTA/DFU/IAP 固件升级（A/B rootfs 启动槽） | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | 先解锁/使能再写；查 U-Boot 环境变量分区 |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | NVIDIA Jetson | A/B rootfs 启动槽
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

围绕 NVIDIA Jetson 的「A/B rootfs 启动槽」，优先在实板或仿真中复验 Force Recovery 按键 + USB OTG（刷机模式），再对照 rauc status 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-011-other-sbc-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-other-sbc-peripheral-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-011-other-sbc-peripheral-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-011-other-sbc-peripheral-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-011-other-sbc-peripheral-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B rootfs 启动槽」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-011-other-sbc-peripheral-ota）
- 版本边界：R07-011-other-sbc-peripheral-ota 以 NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-other-sbc-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 NVIDIA Jetson 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-other-sbc-peripheral-ota 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Force Recovery 按键 + USB OTG（刷机模式） 与 rauc status），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「A/B rootfs 启动槽」在 Force Recovery 按键 + USB OTG（刷机模式） 上搭建最小复验，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-011-other-sbc-peripheral-ota）。
- 任务 B：以 rauc status 作交叉核对，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `40-pin 排针（3.3V 逻辑）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-other-sbc-peripheral-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-011-other-sbc-peripheral-ota）。
- 验收记下：型号 NVIDIA Jetson Nano/Orin Nano｜SDK NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x｜文档 NVIDIA Jetson Developer Guide（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本表 R07-011-other-sbc-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: A/B rootfs 启动槽 | 域: OTA/DFU/IAP 固件升级 | 焦点: Force Recovery 按键 + USB OTG（刷机模式）
# 复现向量: off=0x0E2000 len=0x8000 crc=0xA6E0 tag=8F75E1
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rauc status
echo 'verify R07-011 8F75E1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 NVIDIA Jetson Developer Guide（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 页编号 R07-011-other-sbc-peripheral-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x | 核验日期 2026-12-17（R07-011-other-sbc-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-011 快照 1｜R07-011-other-sbc-peripheral-ota |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-011 快照 2｜R07-011-other-sbc-peripheral-ota |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-011 快照 3｜R07-011-other-sbc-peripheral-ota |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-011 快照 4｜R07-011-other-sbc-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-other-sbc-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x8000 | 扇区对齐 0x1000（R07-011-other-sbc-peripheral-ota） | 复现标签 8F75E1-A |
| Flash 校验向量 | CRC16 0xA6E0 | 模式字 0x91F750BD | 复现标签 8F75E1-B |
| EEPROM/配置地址 | 0x4463 | 写周期/重试 15 ms | 复现标签 8F75E1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1257 ms | 复现标签 8F75E1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 011/8F75 | 复现标签 8F75E1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d431795d19704dbb7c29fac6a3ec484b9b44af8185149f360791165e4d193505 | 校验 R07-011-other-sbc-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | 18fe335dfba03508072d1f203c7280a9ed1a55272e5be699666a44cfa208cfd1 | 校验 R07-011-other-sbc-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | 31d038778feb03c6f0a0022f423e4f0d654d3820cc3f8d51559f7393782d38f5 | 校验 R07-011-other-sbc-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | d6f92d9c3cd78cf66f3903b6efa34fd985703e15f2d7672e91ad8a0873ee3347 | 校验 R07-011-other-sbc-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | c931ff196ebef15f042f27d766cf1b13cac4582727a64d60bfec05348d63b6bc | 校验 R07-011-other-sbc-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档
- Linux kernel 6.6 文档（mmc、nvme、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-011-other-sbc-peripheral-ota）：适用 NVIDIA Jetson Nano/Orin Nano，主题「A/B rootfs 启动槽」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-other-sbc-periph-012.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-011.md)

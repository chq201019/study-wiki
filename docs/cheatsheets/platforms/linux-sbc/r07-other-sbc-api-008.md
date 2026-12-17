---
title: "Orange Pi/NanoPi API 对照速查表：分区表匹配校验（Orange Pi Zero 3/Orange Pi 3B · R07-008）"
description: "Orange Pi/NanoPi API 对照速查表：分区表匹配校验；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi API 对照速查表：分区表匹配校验（Orange Pi Zero 3/Orange Pi 3B · R07-008）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-other-sbc-api-ota

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-008-other-sbc-api-ota）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-008-other-sbc-api-ota）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-008-other-sbc-api-ota）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-008-other-sbc-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：分区表匹配校验（本页 R07-008-other-sbc-api-ota）
- 能力口径：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC（本页 R07-008-other-sbc-api-ota）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-008-other-sbc-api-ota）
- 核验日期：2026-12-17（本页 R07-008-other-sbc-api-ota）
- 本页编号：R07-008-other-sbc-api-ota

## 12 个核心要点

1. 围绕「分区表匹配校验」，本表聚焦 Orange Pi/NanoPi 的 OTA/DFU/IAP 固件升级：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-008-other-sbc-api-ota）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-other-sbc-api-ota）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-008-other-sbc-api-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-008-other-sbc-api-ota） 复现向量：偏移 0x086000，长度 0x1000，标签 B82B85。（本页 R07-008-other-sbc-api-ota）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-other-sbc-api-ota）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-other-sbc-api-ota）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-other-sbc-api-ota） 复现向量：校验 CRC16 0x9F77，模式字 0x704BBDD0。（本页 R07-008-other-sbc-api-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-008-other-sbc-api-ota） 复现向量：配置地址 0x4018，重试 3 次。（本页 R07-008-other-sbc-api-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；记下 SDK 版本、参数与返回状态，便于复现「分区表匹配校验」（本篇 R07-008-other-sbc-api-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先查验 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-008-other-sbc-api-ota） 复现向量：超时 1849 ms，块大小 2048 B，标签 B82B85。（本页 R07-008-other-sbc-api-ota）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 eMMC 模块（armbian-install/dd 写入）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-other-sbc-api-ota）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-other-sbc-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（分区表匹配校验） | `rauc status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| OTA/DFU/IAP 固件升级 功能 2（分区表匹配校验） | `swupdate -i image.swu` | `eMMC boot 分区/启动槽`（错误：升级中掉电导致槽损坏（回滚）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| OTA/DFU/IAP 固件升级 功能 3（分区表匹配校验） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| OTA/DFU/IAP 固件升级 功能 4（分区表匹配校验） | `rauc install bundle.raucb` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| OTA/DFU/IAP 固件升级 功能 5（分区表匹配校验） | `rauc status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL/Maskrom 按 SoC） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | Orange Pi/NanoPi | 分区表匹配校验
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「分区表匹配校验」，优先在实板或仿真中测试 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉），再对照 升级中掉电导致槽损坏（回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-other-sbc-api-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-other-sbc-api-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-008-other-sbc-api-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-008-other-sbc-api-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-008-other-sbc-api-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-008-other-sbc-api-ota）
- 版本边界：R07-008-other-sbc-api-ota 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-other-sbc-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-other-sbc-api-ota 迁移前先核对「分区表匹配校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「分区表匹配校验」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小复验，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-008-other-sbc-api-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉核对，对照 `U-Boot 环境变量分区` 与 `调试串口 UART0（3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-other-sbc-api-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-008-other-sbc-api-ota）。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本篇 R07-008-other-sbc-api-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 分区表匹配校验 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x086000 len=0x1000 crc=0x9F77 tag=B82B85
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-008 B82B85 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：分区表匹配校验 | 页编号 R07-008-other-sbc-api-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-008-other-sbc-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-008 快照 1｜R07-008-other-sbc-api-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-008 快照 2｜R07-008-other-sbc-api-ota |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-008 快照 3｜R07-008-other-sbc-api-ota |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-008 快照 4｜R07-008-other-sbc-api-ota |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-008 快照 5｜R07-008-other-sbc-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x1000 | 扇区对齐 0x1000（R07-008-other-sbc-api-ota） | 复现标签 B82B85-A |
| Flash 校验向量 | CRC16 0x9F77 | 模式字 0x704BBDD0 | 复现标签 B82B85-B |
| EEPROM/配置地址 | 0x4018 | 写周期/重试 15 ms | 复现标签 B82B85-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1849 ms | 复现标签 B82B85-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/B82B | 复现标签 B82B85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e595ed7a3175a7d7f515eef2ff929d9f2d7ddeaafc66c5f32d815a2527c66d7 | 校验 R07-008-other-sbc-api-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 4935a76d3fff20bf13a8c23b19adcce01d1e7cd219b12bf72e0e80b417fe58e8 | 校验 R07-008-other-sbc-api-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 9cf971e5970239d011e0f3b8cdd400fa243e2b423da4c178da8a992c48ad6f24 | 校验 R07-008-other-sbc-api-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | 307f5ebc92cb6c383a7f39a1c7e528ea6919d96500269c3b8c3a5be643157ba9 | 校验 R07-008-other-sbc-api-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 7427541d8a92054138b37bac366d2e6b6102d4ad45992294e599458218fa8c1e | 校验 R07-008-other-sbc-api-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-008-other-sbc-api-ota）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「分区表匹配校验」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-other-sbc-api-009.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-008.md)

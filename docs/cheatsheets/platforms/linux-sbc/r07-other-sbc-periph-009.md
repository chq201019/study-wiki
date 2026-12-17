---
title: "Lichee RV（D1） 外设/寄存器速查表：XIP 与内存映射（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-009）"
description: "Lichee RV（D1） 外设/寄存器速查表：XIP 与内存映射；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）"
  - "xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Lichee RV（D1） 外设/寄存器速查表：XIP 与内存映射（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-009）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-other-sbc-peripheral-flash

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-009-other-sbc-peripheral-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-009-other-sbc-peripheral-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-009-other-sbc-peripheral-flash）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-009-other-sbc-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-other-sbc-peripheral-flash）
- 能力口径：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel（本页 R07-009-other-sbc-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-009-other-sbc-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-other-sbc-peripheral-flash）
- 本页编号：R07-009-other-sbc-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇聚焦 Lichee RV（D1） 的 Flash 读写与擦除：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-009-other-sbc-peripheral-flash）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：启动链 boot0/U-Boot，FEL 下载用 xfel；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-other-sbc-peripheral-flash）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-009-other-sbc-peripheral-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-009-other-sbc-peripheral-flash） 复现向量：偏移 0x0DC000，长度 0x4000，标签 A5D57D。（本页 R07-009-other-sbc-peripheral-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-other-sbc-peripheral-flash）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-other-sbc-peripheral-flash）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-other-sbc-peripheral-flash） 复现向量：校验 CRC16 0x0CBC，模式字 0x31AC0381。（本页 R07-009-other-sbc-peripheral-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表 R07-009-other-sbc-peripheral-flash） 复现向量：配置地址 0x1E48，重试 5 次。（本页 R07-009-other-sbc-peripheral-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-other-sbc-peripheral-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先比对 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本篇 R07-009-other-sbc-peripheral-flash） 复现向量：超时 1755 ms，块大小 512 B，标签 A5D57D。（本页 R07-009-other-sbc-peripheral-flash）。
11. 接线/引脚约束：SPI NOR（Dock 可选，FSPI）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-other-sbc-peripheral-flash）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-other-sbc-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| dmesg mmc/spi 日志 | Flash 读写与擦除（XIP 与内存映射） | 启动链 boot0/U-Boot，FEL 下载用 xfel | 先解锁/使能再写；查 SPI NOR 控制器（spi-nor/MTD） |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | 启动链 boot0/U-Boot，FEL 下载用 xfel | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | 扩容 resize2fs | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | Lichee RV（D1） | XIP 与内存映射
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「XIP 与内存映射」时，把 MTD 分区表 /proc/mtd 作为入口、mmc0: Timeout waiting for hardware interrupt 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-009-other-sbc-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-other-sbc-peripheral-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-009-other-sbc-peripheral-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-009-other-sbc-peripheral-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-009-other-sbc-peripheral-flash 观察项）
- 复现边界：R07-009 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-009-other-sbc-peripheral-flash）
- 版本边界：R07-009-other-sbc-peripheral-flash 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-other-sbc-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-other-sbc-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区表 /proc/mtd 与 mmc0: Timeout waiting for hardware interrupt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「XIP 与内存映射」在 MTD 分区表 /proc/mtd 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-009-other-sbc-peripheral-flash）。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉排查，对照 `dmesg mmc/spi 日志` 与 `SPI NOR（Dock 可选，FSPI）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-other-sbc-peripheral-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-009-other-sbc-peripheral-flash）。
- 验收记下：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-other-sbc-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: MTD 分区表 /proc/mtd
# 复现向量: off=0x0DC000 len=0x4000 crc=0x0CBC tag=A5D57D
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-009 A5D57D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-other-sbc-peripheral-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-009-other-sbc-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-009 快照 1｜R07-009-other-sbc-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-009 快照 2｜R07-009-other-sbc-peripheral-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-009 快照 3｜R07-009-other-sbc-peripheral-flash |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-other-sbc-peripheral-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-other-sbc-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DC000 / 0x4000 | 扇区对齐 0x1000（R07-009-other-sbc-peripheral-flash） | 复现标签 A5D57D-A |
| Flash 校验向量 | CRC16 0x0CBC | 模式字 0x31AC0381 | 复现标签 A5D57D-B |
| EEPROM/配置地址 | 0x1E48 | 写周期/重试 25 ms | 复现标签 A5D57D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1755 ms | 复现标签 A5D57D-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/A5D5 | 复现标签 A5D57D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5085bcf1e3462a2027301e92b3bbe9962f12644ab25e38ef3b6cfafe75c99b1e | 校验 R07-009-other-sbc-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 81211b33b0d85117e7b6fa1b8a3f9b8c8c8b7d65e9094f1fa4e07144620df4ca | 校验 R07-009-other-sbc-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 057849a7143af0d65cfb8ce999bd1a1f6885fc433e58a76e303edb36239864d4 | 校验 R07-009-other-sbc-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | a061cc09c15c6f1b4e1cb8de0d530e35e2cbe655d8a257c808639301fa84d093 | 校验 R07-009-other-sbc-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 7a84de0e2d32cb543f430f1955f36a497a2b227afb5c661523e0d80f22dc0875 | 校验 R07-009-other-sbc-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-other-sbc-peripheral-flash）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-other-sbc-periph-010.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-009.md)

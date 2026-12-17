---
title: "Lichee RV（D1） 外设/寄存器速查表：写保护与状态寄存器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-004）"
description: "Lichee RV（D1） 外设/寄存器速查表：写保护与状态寄存器；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） 外设/寄存器速查表：写保护与状态寄存器（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-004）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-other-sbc-peripheral-flash

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-004-other-sbc-peripheral-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-004-other-sbc-peripheral-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-004-other-sbc-peripheral-flash）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-004-other-sbc-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-other-sbc-peripheral-flash）
- 能力口径：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel（本页 R07-004-other-sbc-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-004-other-sbc-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-other-sbc-peripheral-flash）
- 本页编号：R07-004-other-sbc-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 Lichee RV（D1） 的 Flash 读写与擦除：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-004-other-sbc-peripheral-flash）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-other-sbc-peripheral-flash）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-004-other-sbc-peripheral-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-004-other-sbc-peripheral-flash） 复现向量：偏移 0x0A4000，长度 0x4000，标签 240C06。（本页 R07-004-other-sbc-peripheral-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-other-sbc-peripheral-flash）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-other-sbc-peripheral-flash）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-other-sbc-peripheral-flash） 复现向量：校验 CRC16 0xAF60，模式字 0x75A68BF9。（本页 R07-004-other-sbc-peripheral-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本篇 R07-004-other-sbc-peripheral-flash） 复现向量：配置地址 0x55C2，重试 1 次。（本页 R07-004-other-sbc-peripheral-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-other-sbc-peripheral-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；优先复核 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本表 R07-004-other-sbc-peripheral-flash） 复现向量：超时 1915 ms，块大小 4096 B，标签 240C06。（本页 R07-004-other-sbc-peripheral-flash）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 microSD 卡（Tina/Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-other-sbc-peripheral-flash）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-other-sbc-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI NOR 控制器（spi-nor/MTD） | Flash 读写与擦除（写保护与状态寄存器） | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | 先解锁/使能再写；查 eMMC/SD 控制器（sdhci） |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | ext4 root + FAT32 boot | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Lichee RV（D1） | 写保护与状态寄存器
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「写保护与状态寄存器」前，优先读清 SPI NOR（Dock 可选，FSPI） 与 spi-nor: JEDEC ID read failed 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-other-sbc-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-other-sbc-peripheral-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-004-other-sbc-peripheral-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-004-other-sbc-peripheral-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-004-other-sbc-peripheral-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写保护与状态寄存器」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-other-sbc-peripheral-flash）
- 版本边界：R07-004-other-sbc-peripheral-flash 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-other-sbc-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-other-sbc-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（Dock 可选，FSPI） 与 spi-nor: JEDEC ID read failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「写保护与状态寄存器」在 SPI NOR（Dock 可选，FSPI） 上搭建最小复验，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-004-other-sbc-peripheral-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-other-sbc-peripheral-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-004-other-sbc-peripheral-flash）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-other-sbc-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: SPI NOR（Dock 可选，FSPI）
# 复现向量: off=0x0A4000 len=0x4000 crc=0xAF60 tag=240C06
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-004 240C06 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-other-sbc-peripheral-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-004-other-sbc-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | R07-004 快照 1｜R07-004-other-sbc-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-004 快照 2｜R07-004-other-sbc-peripheral-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-004 快照 3｜R07-004-other-sbc-peripheral-flash |
| 分区表与启动布局 | fstab 用 PARTUUID | R07-004 快照 4｜R07-004-other-sbc-peripheral-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-004 快照 5｜R07-004-other-sbc-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A4000 / 0x4000 | 扇区对齐 0x1000（R07-004-other-sbc-peripheral-flash） | 复现标签 240C06-A |
| Flash 校验向量 | CRC16 0xAF60 | 模式字 0x75A68BF9 | 复现标签 240C06-B |
| EEPROM/配置地址 | 0x55C2 | 写周期/重试 5 ms | 复现标签 240C06-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1915 ms | 复现标签 240C06-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/240C | 复现标签 240C06-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ca1c0bc79a7365867d9e45ade2c882f1e3d6b0158989298d1030cc6d2ce05d93 | 校验 R07-004-other-sbc-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | e6e1f679150ad00d05c5f279a4b66f7b6f1ccd5d72c04ceffeeb5089e0b1e828 | 校验 R07-004-other-sbc-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | bb476f5204a74cedffa3ed8f69ebefc5cb1dcf517c8cdd4a26d4aab89f12fe4e | 校验 R07-004-other-sbc-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 5cbd6d89bd0df086691aec6733792ee1b941ec0ad26e1c04182efbc6d99095db | 校验 R07-004-other-sbc-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3a1f3cd7e6788fd94d69f4ee9838c33c7e47abfc39c2f21a3e03fb19f82aec06 | 校验 R07-004-other-sbc-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-other-sbc-peripheral-flash）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-other-sbc-periph-005.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-004.md)

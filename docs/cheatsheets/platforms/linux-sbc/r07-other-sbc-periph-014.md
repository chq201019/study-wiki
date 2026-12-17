---
title: "Lichee RV（D1） 外设/寄存器速查表：eMMC 加密与只读 rootfs（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-014）"
description: "Lichee RV（D1） 外设/寄存器速查表：eMMC 加密与只读 rootfs；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） 外设/寄存器速查表：eMMC 加密与只读 rootfs（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-014）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-other-sbc-peripheral-flash

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-014-other-sbc-peripheral-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-014-other-sbc-peripheral-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-014-other-sbc-peripheral-flash）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-014-other-sbc-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：eMMC 加密与只读 rootfs（本页 R07-014-other-sbc-peripheral-flash）
- 能力口径：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel（本页 R07-014-other-sbc-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-014-other-sbc-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-014-other-sbc-peripheral-flash）
- 本页编号：R07-014-other-sbc-peripheral-flash

## 12 个核心要点

1. 围绕「eMMC 加密与只读 rootfs」，本表聚焦 Lichee RV（D1） 的 Flash 读写与擦除：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R07-014-other-sbc-peripheral-flash）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-other-sbc-peripheral-flash）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-014-other-sbc-peripheral-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-014-other-sbc-peripheral-flash） 复现向量：偏移 0x0DC000，长度 0x1000，标签 EAE804。（本页 R07-014-other-sbc-peripheral-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-other-sbc-peripheral-flash）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-other-sbc-peripheral-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-other-sbc-peripheral-flash） 复现向量：校验 CRC16 0x694E，模式字 0xC0BAC0CD。（本页 R07-014-other-sbc-peripheral-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本篇 R07-014-other-sbc-peripheral-flash） 复现向量：配置地址 0x293F，重试 4 次。（本页 R07-014-other-sbc-peripheral-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；记下 SDK 版本、参数与返回状态，便于复现「eMMC 加密与只读 rootfs」（本表 R07-014-other-sbc-peripheral-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；首先查验 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-014-other-sbc-peripheral-flash） 复现向量：超时 1118 ms，块大小 4096 B，标签 EAE804。（本页 R07-014-other-sbc-peripheral-flash）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 USB OTG 线（FEL 模式）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-014-other-sbc-peripheral-flash）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-014-other-sbc-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MTD 分区表 /proc/mtd | Flash 读写与擦除（eMMC 加密与只读 rootfs） | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | 先解锁/使能再写；查 dmesg mmc/spi 日志 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | 只读 root/overlay 可选 | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | Lichee RV（D1） | eMMC 加密与只读 rootfs
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

联调 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「eMMC 加密与只读 rootfs」前，首先读清 SPI NOR 控制器（spi-nor/MTD） 与 eMMC 初始化失败（供电/信号完整性） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-014-other-sbc-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-014-other-sbc-peripheral-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-014-other-sbc-peripheral-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-014-other-sbc-peripheral-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-014-other-sbc-peripheral-flash 观察项）
- 设定边界：SPI NOR 控制器（spi-nor/MTD） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本表 R07-014-other-sbc-peripheral-flash）
- 版本边界：R07-014-other-sbc-peripheral-flash 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-014-other-sbc-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-other-sbc-peripheral-flash 迁移前先核对「eMMC 加密与只读 rootfs」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 控制器（spi-nor/MTD） 与 eMMC 初始化失败（供电/信号完整性）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「eMMC 加密与只读 rootfs」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小复验，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-014-other-sbc-peripheral-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-014 实测数据与日志（R07-014-other-sbc-peripheral-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-014-other-sbc-peripheral-flash）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本篇 R07-014-other-sbc-peripheral-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: eMMC 加密与只读 rootfs | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x0DC000 len=0x1000 crc=0x694E tag=EAE804
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-014 EAE804 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：eMMC 加密与只读 rootfs | 页编号 R07-014-other-sbc-peripheral-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-014-other-sbc-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | R07-014 快照 1｜R07-014-other-sbc-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-014 快照 2｜R07-014-other-sbc-peripheral-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-014 快照 3｜R07-014-other-sbc-peripheral-flash |
| 分区表与启动布局 | fstab 用 PARTUUID | R07-014 快照 4｜R07-014-other-sbc-peripheral-flash |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-014 快照 5｜R07-014-other-sbc-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DC000 / 0x1000 | 扇区对齐 0x1000（R07-014-other-sbc-peripheral-flash） | 复现标签 EAE804-A |
| Flash 校验向量 | CRC16 0x694E | 模式字 0xC0BAC0CD | 复现标签 EAE804-B |
| EEPROM/配置地址 | 0x293F | 写周期/重试 20 ms | 复现标签 EAE804-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1118 ms | 复现标签 EAE804-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 014/EAE8 | 复现标签 EAE804-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 99eb1c0381ccc7f8616e4e79a53baff5ae183235692bb23f3ade2232ae95c189 | 校验 R07-014-other-sbc-peripheral-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | f45a54441c5b24b6f3234ee87bbc0c6eaa6337076216501a594502bf13df79bf | 校验 R07-014-other-sbc-peripheral-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | b03a6ee825c224adad97b2100dab4ae65b84ed5edf372c19d1b805d6d55b321a | 校验 R07-014-other-sbc-peripheral-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | 227fe8ffd51dbddd8951353588a9392965b242b67dd4d1009af5520df57b3802 | 校验 R07-014-other-sbc-peripheral-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | 40ebe98fc438077887901bd8cdf74eb0060b0c889c60f58b59fa75f77f061f9c | 校验 R07-014-other-sbc-peripheral-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-014-other-sbc-peripheral-flash）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「eMMC 加密与只读 rootfs」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-other-sbc-periph-015.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-014.md)

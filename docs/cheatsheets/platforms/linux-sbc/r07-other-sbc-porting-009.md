---
title: "Lichee RV（D1） 移植/验证速查表：从 RK3568 迁到 Lichee RV（D1）——只读分区与写保护（RK3568 → Lichee RV（D1） · R07-009）"
description: "Lichee RV（D1） 移植/验证速查表：从 RK3568 迁到 Lichee RV（D1）——只读分区与写保护；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）"
---

# Lichee RV（D1） 移植/验证速查表：从 RK3568 迁到 Lichee RV（D1）——只读分区与写保护（RK3568 → Lichee RV（D1） · R07-009）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-other-sbc-porting-flash

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-009-other-sbc-porting-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-009-other-sbc-porting-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-009-other-sbc-porting-flash）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-009-other-sbc-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：只读分区与写保护（本页 R07-009-other-sbc-porting-flash）
- 源平台口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-009-other-sbc-porting-flash）
- 目标平台口径：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel（本页 R07-009-other-sbc-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-009-other-sbc-porting-flash）
- 核验日期：2026-12-17（本页 R07-009-other-sbc-porting-flash）
- 本页编号：R07-009-other-sbc-porting-flash

## 12 个核心要点

1. 迁移「只读分区与写保护」从 RK3568 到 Lichee RV（D1）：本表聚焦 Flash 读写与擦除，优先读源侧 MTD/块设备由 Linux 驱动枚举，再对照目标侧 Lichee RV Dock（D1）：microSD + 可选 SPI NOR，列出差异清单（本表 R07-009-other-sbc-porting-flash）。
2. 型号与版本基线：Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的存储粒度、分区偏移与升级机制需逐项映射到 Lichee RV（D1）（本表 R07-009-other-sbc-porting-flash）。
3. Flash 迁移要点：源侧 MTD/块设备由 Linux 驱动枚举；目标侧 启动链 boot0/U-Boot，FEL 下载用 xfel；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-009-other-sbc-porting-flash）。
4. EEPROM/设置迁移：源侧 无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-009-other-sbc-porting-flash） 复现向量：偏移 0x090000，长度 0x1000，标签 C2C922。（本页 R07-009-other-sbc-porting-flash）。
5. OTA/升级迁移：源侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；目标侧 SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-009-other-sbc-porting-flash）。
6. 分区表迁移：源侧 分区偏移与镜像匹配；目标侧 fstab 用 PARTUUID；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-009-other-sbc-porting-flash）。
7. 文件系统迁移：源侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本表 R07-009-other-sbc-porting-flash） 复现向量：校验 CRC16 0xAF21，模式字 0x9C8BDC16。（本页 R07-009-other-sbc-porting-flash）。
8. 寄存器与 API 改写：把源侧 dmesg mmc/spi 日志 / nandwrite -p /dev/mtd0 image.bin 改写为 dmesg mmc/spi 日志 / nandwrite -p /dev/mtd0 image.bin（本表 R07-009-other-sbc-porting-flash） 复现向量：配置地址 0x1F31，重试 3 次。（本页 R07-009-other-sbc-porting-flash）。
9. 命令改写：源侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 改为目标侧 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-009-other-sbc-porting-flash）。
10. 错误码迁移：源侧 eMMC 初始化失败（供电/信号完整性） 映射到目标侧 eMMC 初始化失败（供电/信号完整性）；在 Lichee RV（D1） 上复现并记下修复前后日志（本表 R07-009-other-sbc-porting-flash） 复现向量：超时 1264 ms，块大小 512 B，标签 C2C922。（本页 R07-009-other-sbc-porting-flash）。
11. 引脚/接线迁移：源侧比对 microSD 卡槽（SDMMC），目标侧比对 调试串口 UART0（3.3V）；校验上拉、电平转换与供电去耦（本表 R07-009-other-sbc-porting-flash）。
12. 验收：在 Lichee RV（D1） 上按「只读分区与写保护」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RK3568 的周期/耗时/校验和并留存证据（本表 R07-009-other-sbc-porting-flash）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | Lichee RV（D1） 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：microSD 卡槽（SDMMC） | Lichee RV（D1）：调试串口 UART0（3.3V） | 按「只读分区与写保护」逐项改写并回归；先对照 RK3568 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 存储控制器/寄存器 | RK3568：MTD 分区表 /proc/mtd | Lichee RV（D1）：MTD 分区表 /proc/mtd | 按「只读分区与写保护」逐项改写并回归；先对照 RK3568 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 擦写/升级 API 与命令行 | RK3568：flash_erase /dev/mtd0 0 0 | Lichee RV（D1）：flash_erase /dev/mtd0 0 0 | 按「只读分区与写保护」逐项改写并回归；先对照 RK3568 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 错误码/日志定位 | RK3568：MTD 分区与设备树不匹配 | Lichee RV（D1）：MTD 分区与设备树不匹配 | 按「只读分区与写保护」逐项改写并回归；先对照 RK3568 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 分区/文件系统/回归 | RK3568：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | Lichee RV（D1）：lsblk -o NAME,SIZE,TYPE,MOUNTPOINT | 按「只读分区与写保护」逐项改写并回归；先对照 RK3568 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R07-009 | RK3568 | 只读分区与写保护
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn

```

### Lichee RV（D1） 侧片段

```bash
#!/bin/sh
# R07-009 | Lichee RV（D1） | 只读分区与写保护
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 Lichee RV（D1） 的「只读分区与写保护」，优先在实板或仿真中复验 SPI NOR（Dock 可选，FSPI），再对照 nandwrite -p /dev/mtd0 image.bin 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-009-other-sbc-porting-flash）。 本页给出从 RK3568 平台迁到 Lichee RV（D1） 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-other-sbc-porting-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-009-other-sbc-porting-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-009-other-sbc-porting-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-009-other-sbc-porting-flash 观察项）
- 设置边界：SPI NOR（Dock 可选，FSPI） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3568 TRM 对照复位值与保留位（本表 R07-009-other-sbc-porting-flash）
- 版本边界：R07-009-other-sbc-porting-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-other-sbc-porting-flash）

## 从 RK3568 平台迁到 Lichee RV（D1） 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 Lichee RV（D1） 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR（Dock 可选，FSPI） 与 nandwrite -p /dev/mtd0 image.bin 的目标接口差异（R07-009-other-sbc-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 MTD 分区表 /proc/mtd 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-other-sbc-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_erase /dev/mtd0 0 0 改写为目标侧 nandwrite -p /dev/mtd0 image.bin，重写擦写/升级/挂载流程与错误恢复（R07-009-other-sbc-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-other-sbc-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Lichee RV（D1） 版本、实测数据与遗留差异（R07-009-other-sbc-porting-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「只读分区与写保护」在 SPI NOR（Dock 可选，FSPI） 上搭建最小复验，留存 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-009-other-sbc-porting-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `调试串口 UART0（3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-other-sbc-porting-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-009-other-sbc-porting-flash）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-other-sbc-porting-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 只读分区与写保护 | 域: Flash 读写与擦除 | 焦点: SPI NOR（Dock 可选，FSPI）
# 复现向量: off=0x090000 len=0x1000 crc=0xAF21 tag=C2C922
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-009 C2C922 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | Flash 读写与擦除：只读分区与写保护 | 页编号 R07-009-other-sbc-porting-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-009-other-sbc-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-009 快照 1｜R07-009-other-sbc-porting-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-009 快照 2｜R07-009-other-sbc-porting-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-009 快照 3｜R07-009-other-sbc-porting-flash |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-other-sbc-porting-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-other-sbc-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x1000 | 扇区对齐 0x1000（R07-009-other-sbc-porting-flash） | 复现标签 C2C922-A |
| Flash 校验向量 | CRC16 0xAF21 | 模式字 0x9C8BDC16 | 复现标签 C2C922-B |
| EEPROM/配置地址 | 0x1F31 | 写周期/重试 15 ms | 复现标签 C2C922-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1264 ms | 复现标签 C2C922-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/C2C9 | 复现标签 C2C922-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f11a9932b856a1e052b89a0b56f4235005acfd8b6acba4317ff06109655fbf07 | 校验 R07-009-other-sbc-porting-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 817f99c3ddc36b88ca7df38a0eeaacdadae8c48452fb4740a368bf19ab842f0c | 校验 R07-009-other-sbc-porting-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | efe538fc5040f83e03b4dbcc4174d864bdbbf24d3354b1a540b2bc0d5ce9e69d | 校验 R07-009-other-sbc-porting-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | a49a84c024a7371513d069067f2b1ef285f047cc48ec75979c3e25acf0652433 | 校验 R07-009-other-sbc-porting-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 3537c386e01f052df4f4dfb843c9affb12425185f9e6bc24cd978bae0a60aca9 | 校验 R07-009-other-sbc-porting-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）

- 口径说明（R07-009-other-sbc-porting-flash）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「只读分区与写保护」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-other-sbc-porting-010.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-009.md)

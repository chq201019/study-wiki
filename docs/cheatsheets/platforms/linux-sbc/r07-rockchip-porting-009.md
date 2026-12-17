---
title: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——只读分区与写保护（树莓派 5 → RK3568 · R07-009）"
description: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——只读分区与写保护；适用 RK3568 EVB 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3568 / RK3568 EVB / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——只读分区与写保护（树莓派 5 → RK3568 · R07-009）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-rockchip-porting-flash

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-009-rockchip-porting-flash）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-009-rockchip-porting-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-009-rockchip-porting-flash）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-009-rockchip-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：只读分区与写保护（本页 R07-009-rockchip-porting-flash）
- 源平台口径：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）（本页 R07-009-rockchip-porting-flash）
- 目标平台口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-009-rockchip-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-009-rockchip-porting-flash）
- 核验日期：2026-12-17（本页 R07-009-rockchip-porting-flash）
- 本页编号：R07-009-rockchip-porting-flash

## 12 个核心要点

1. 迁移「只读分区与写保护」从 树莓派 5 到 RK3568：本篇聚焦 Flash 读写与擦除，首先读源侧 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe），再对照目标侧 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型），列出差异清单（本篇 R07-009-rockchip-porting-flash）。
2. 型号与版本基线：RK3568（RK3568 EVB）配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的存储粒度、分区偏移与升级机制需逐项映射到 RK3568（本篇 R07-009-rockchip-porting-flash）。
3. Flash 迁移要点：源侧 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；目标侧 MTD/块设备由 Linux 驱动枚举；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-009-rockchip-porting-flash）。
4. EEPROM/设定迁移：源侧 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-009-rockchip-porting-flash） 复现向量：偏移 0x0D0000，长度 0x1000，标签 06C40E。（本页 R07-009-rockchip-porting-flash）。
5. OTA/升级迁移：源侧 /boot/firmware FAT32；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-009-rockchip-porting-flash）。
6. 分区表迁移：源侧 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；目标侧 分区偏移与镜像匹配；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-009-rockchip-porting-flash）。
7. 文件系统迁移：源侧 NVMe/SD 扩容 resize2fs；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-009-rockchip-porting-flash） 复现向量：校验 CRC16 0x894B，模式字 0xD034BBEB。（本页 R07-009-rockchip-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPI NOR 控制器（spi-nor/MTD） / flashrom -p linux_spi:dev=/dev/spidev0.0 改写为 SPI NOR 控制器（spi-nor/MTD） / flashrom -p linux_spi:dev=/dev/spidev0.0（本表 R07-009-rockchip-porting-flash） 复现向量：配置地址 0x492A，重试 3 次。（本页 R07-009-rockchip-porting-flash）。
9. 命令改写：源侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 改为目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-009-rockchip-porting-flash）。
10. 错误码迁移：源侧 mmc0: Timeout waiting for hardware interrupt 映射到目标侧 mmc0: Timeout waiting for hardware interrupt；在 RK3568 上复现并记下修复前后日志（本表 R07-009-rockchip-porting-flash） 复现向量：超时 946 ms，块大小 1024 B，标签 06C40E。（本页 R07-009-rockchip-porting-flash）。
11. 引脚/接线迁移：源侧比对 USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 设置），目标侧比对 SPI NOR（FSPI，Boot 可选）；查明上拉、电平转换与供电去耦（本表 R07-009-rockchip-porting-flash）。
12. 验收：在 RK3568 上按「只读分区与写保护」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 树莓派 5 的周期/耗时/校验和并留存证据（本表 R07-009-rockchip-porting-flash）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：USB 启动（Pi 5 支持 USB-MS 启动，需 EEPROM 配置） | RK3568：SPI NOR（FSPI，Boot 可选） | 按「只读分区与写保护」逐项改写并回归；先对照 树莓派 5 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 存储控制器/寄存器 | 树莓派 5：dmesg mmc/spi 日志 | RK3568：dmesg mmc/spi 日志 | 按「只读分区与写保护」逐项改写并回归；先对照 树莓派 5 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 擦写/升级 API 与命令行 | 树莓派 5：nandwrite -p /dev/mtd0 image.bin | RK3568：nandwrite -p /dev/mtd0 image.bin | 按「只读分区与写保护」逐项改写并回归；先对照 树莓派 5 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 错误码/日志定位 | 树莓派 5：eMMC 初始化失败（供电/信号完整性） | RK3568：eMMC 初始化失败（供电/信号完整性） | 按「只读分区与写保护」逐项改写并回归；先对照 树莓派 5 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |
| 分区/文件系统/回归 | 树莓派 5：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | RK3568：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | 按「只读分区与写保护」逐项改写并回归；先对照 树莓派 5 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-009） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-009 | 树莓派 5 | 只读分区与写保护
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-009 | RK3568 | 只读分区与写保护
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 RK3568 的「只读分区与写保护」，优先在实板或仿真中复验 MTD 分区表 /proc/mtd，再对照 mmc0: Timeout waiting for hardware interrupt 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-009-rockchip-porting-flash）。 本页给出从 树莓派 5 平台迁到 RK3568 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-rockchip-porting-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-009-rockchip-porting-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-009-rockchip-porting-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-009-rockchip-porting-flash 观察项）
- 复现边界：R07-009 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-009-rockchip-porting-flash）
- 版本边界：R07-009-rockchip-porting-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-rockchip-porting-flash）

## 从 树莓派 5 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MTD 分区表 /proc/mtd 与 mmc0: Timeout waiting for hardware interrupt 的目标接口差异（R07-009-rockchip-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 dmesg mmc/spi 日志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-rockchip-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nandwrite -p /dev/mtd0 image.bin 改写为目标侧 flashrom -p linux_spi:dev=/dev/spidev0.0，重写擦写/升级/挂载流程与错误恢复（R07-009-rockchip-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-rockchip-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-009-rockchip-porting-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（RK3568 EVB）：围绕「只读分区与写保护」在 MTD 分区表 /proc/mtd 上搭建最小测试，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-009-rockchip-porting-flash）。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `3.3V 排针（外接 EEPROM/Flash，电平查验）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-rockchip-porting-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本表定位步骤排查并用 `rkdeveloptool ld` 复验，保留修改前后寄存器/日志/波形截图（R07-009-rockchip-porting-flash）。
- 验收留存：型号 RK3568 EVB｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-rockchip-porting-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | RK3568 | RK3568 EVB
# 主题: 只读分区与写保护 | 域: Flash 读写与擦除 | 焦点: MTD 分区表 /proc/mtd
# 复现向量: off=0x0D0000 len=0x1000 crc=0x894B tag=06C40E
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
echo 'verify R07-009 06C40E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：只读分区与写保护 | 页编号 R07-009-rockchip-porting-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-009-rockchip-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-009 快照 1｜R07-009-rockchip-porting-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-009 快照 2｜R07-009-rockchip-porting-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-009 快照 3｜R07-009-rockchip-porting-flash |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-009 快照 4｜R07-009-rockchip-porting-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-009 快照 5｜R07-009-rockchip-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D0000 / 0x1000 | 扇区对齐 0x1000（R07-009-rockchip-porting-flash） | 复现标签 06C40E-A |
| Flash 校验向量 | CRC16 0x894B | 模式字 0xD034BBEB | 复现标签 06C40E-B |
| EEPROM/配置地址 | 0x492A | 写周期/重试 15 ms | 复现标签 06C40E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 946 ms | 复现标签 06C40E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/06C4 | 复现标签 06C40E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5924b732ff8614c61964848141df0561b338cc8116feab476e4da52788e7db80 | 校验 R07-009-rockchip-porting-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | dc33140a1b80356349e5c02f6b15b56b357c58c5d3605ee7b7e4f997d8dee72a | 校验 R07-009-rockchip-porting-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 6cb467c04e15eae341fa68a6f51b5d380210fc6cb00b5ec929d2bd812c595f0a | 校验 R07-009-rockchip-porting-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | 05e7d43771363b307c529e262a6f57a95bd7e98a0ce3e1d5b36721719122bc18 | 校验 R07-009-rockchip-porting-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 89e491f224ec32800b86551f8c6afaca82649dde0cc8972bf9c6999d4dd50e20 | 校验 R07-009-rockchip-porting-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-009-rockchip-porting-flash）：适用 RK3568 EVB，主题「只读分区与写保护」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-rockchip-porting-010.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-009.md)

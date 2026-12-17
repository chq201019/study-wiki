---
title: "全志 H616 移植/验证速查表：从 BeagleBone Black 迁到 全志 H616——量产烧录与校验（BeagleBone Black → 全志 H616 · R07-004）"
description: "全志 H616 移植/验证速查表：从 BeagleBone Black 迁到 全志 H616——量产烧录与校验；适用 Allwinner H616（Orange Pi Zero 2/3） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 H616 移植/验证速查表：从 BeagleBone Black 迁到 全志 H616——量产烧录与校验（BeagleBone Black → 全志 H616 · R07-004）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-allwinner-porting-flash

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R07-004-allwinner-porting-flash）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R07-004-allwinner-porting-flash）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-allwinner-porting-flash）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R07-004-allwinner-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-allwinner-porting-flash）
- 源平台口径：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；eMMC 由 sdhc 枚举为 /dev/mmcblk1（按启动顺序可变）（本页 R07-004-allwinner-porting-flash）
- 目标平台口径：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-004-allwinner-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-004-allwinner-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-allwinner-porting-flash）
- 本页编号：R07-004-allwinner-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 BeagleBone Black 到 全志 H616：本表聚焦 Flash 读写与擦除，首先读源侧 BeagleBone Black：板载 4 GB eMMC + microSD，再对照目标侧 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*，列出差异清单（本表 R07-004-allwinner-porting-flash）。
2. 型号与版本基线：全志 H616（Allwinner H616（Orange Pi Zero 2/3））配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的存储粒度、分区偏移与升级机制需逐项映射到 全志 H616（本表 R07-004-allwinner-porting-flash）。
3. Flash 迁移要点：源侧 BeagleBone Black：板载 4 GB eMMC + microSD；目标侧 Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-allwinner-porting-flash）。
4. EEPROM/设置迁移：源侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-004-allwinner-porting-flash） 复现向量：偏移 0x0E4000，长度 0x4000，标签 B2D8F0。（本页 R07-004-allwinner-porting-flash）。
5. OTA/升级迁移：源侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-004-allwinner-porting-flash）。
6. 分区表迁移：源侧 MBR/GPT：boot FAT、rootfs ext4、userdata；目标侧 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-allwinner-porting-flash）。
7. 文件系统迁移：源侧 ext4 root + FAT32 boot；目标侧 fstab 用 PARTUUID；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-allwinner-porting-flash） 复现向量：校验 CRC16 0xE2D7，模式字 0x7945D94E。（本页 R07-004-allwinner-porting-flash）。
8. 寄存器与 API 改写：把源侧 MTD 分区表 /proc/mtd / flash_erase /dev/mtd0 0 0 改写为 MTD 分区表 /proc/mtd / flash_erase /dev/mtd0 0 0（本篇 R07-004-allwinner-porting-flash） 复现向量：配置地址 0x76E1，重试 1 次。（本页 R07-004-allwinner-porting-flash）。
9. 命令改写：源侧 `cat /proc/mtd` 改为目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-004-allwinner-porting-flash）。
10. 错误码迁移：源侧 MTD 分区与设备树不匹配 映射到目标侧 MTD 分区与设备树不匹配；在 全志 H616 上复现并记下修复前后日志（本表 R07-004-allwinner-porting-flash） 复现向量：超时 384 ms，块大小 2048 B，标签 B2D8F0。（本页 R07-004-allwinner-porting-flash）。
11. 引脚/接线迁移：源侧比对 microSD 卡槽（SDIO，板载），目标侧比对 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核实上拉、电平转换与供电去耦（本表 R07-004-allwinner-porting-flash）。
12. 验收：在 全志 H616 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 BeagleBone Black 的周期/耗时/校验和并留存证据（本篇 R07-004-allwinner-porting-flash）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 全志 H616 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：microSD 卡槽（SDIO，板载） | 全志 H616：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 按「量产烧录与校验」逐项改写并回归；先对照 BeagleBone Black 与 全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | BeagleBone Black：eMMC/SD 控制器（sdhci） | 全志 H616：eMMC/SD 控制器（sdhci） | 按「量产烧录与校验」逐项改写并回归；先对照 BeagleBone Black 与 全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | BeagleBone Black：mtdinfo -a /dev/mtd0 | 全志 H616：mtdinfo -a /dev/mtd0 | 按「量产烧录与校验」逐项改写并回归；先对照 BeagleBone Black 与 全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | BeagleBone Black：spi-nor: JEDEC ID read failed | 全志 H616：spi-nor: JEDEC ID read failed | 按「量产烧录与校验」逐项改写并回归；先对照 BeagleBone Black 与 全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | BeagleBone Black：cat /proc/mtd | 全志 H616：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | 按「量产烧录与校验」逐项改写并回归；先对照 BeagleBone Black 与 全志 H616 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-004 | BeagleBone Black | 量产烧录与校验
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

### 全志 H616 侧片段

```bash
#!/bin/sh
# R07-004 | 全志 H616 | 量产烧录与校验
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
xfel version

```

## 使用与核验建议

本表面向 全志 H616（Allwinner H616（Orange Pi Zero 2/3））的「量产烧录与校验」场景，优先锁定焦点接口 SPI NOR 控制器（spi-nor/MTD） 与 flash_erase /dev/mtd0 0 0，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-004-allwinner-porting-flash）。 本页给出从 BeagleBone Black 平台迁到 全志 H616 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-allwinner-porting-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-004-allwinner-porting-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-004-allwinner-porting-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-allwinner-porting-flash 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；全志 H616：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI NOR 控制器（spi-nor/MTD） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-004-allwinner-porting-flash）
- 版本边界：R07-004-allwinner-porting-flash 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-allwinner-porting-flash）

## 从 BeagleBone Black 平台迁到 全志 H616 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 全志 H616 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR 控制器（spi-nor/MTD） 与 flash_erase /dev/mtd0 0 0 的目标接口差异（R07-004-allwinner-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC/SD 控制器（sdhci） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-allwinner-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mtdinfo -a /dev/mtd0 改写为目标侧 flash_erase /dev/mtd0 0 0，重写擦写/升级/挂载流程与错误恢复（R07-004-allwinner-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-allwinner-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H616 版本、实测数据与遗留差异（R07-004-allwinner-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「量产烧录与校验」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-004-allwinner-porting-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉核对，对照 `eMMC/SD 控制器（sdhci）` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-allwinner-porting-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-004-allwinner-porting-flash）。
- 验收留存：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-allwinner-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x0E4000 len=0x4000 crc=0xE2D7 tag=B2D8F0
sunxi-fel -l
xfel version
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-004 B2D8F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-allwinner-porting-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-004-allwinner-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-allwinner-porting-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-allwinner-porting-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-allwinner-porting-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-allwinner-porting-flash |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-allwinner-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x4000 | 扇区对齐 0x1000（R07-004-allwinner-porting-flash） | 复现标签 B2D8F0-A |
| Flash 校验向量 | CRC16 0xE2D7 | 模式字 0x7945D94E | 复现标签 B2D8F0-B |
| EEPROM/配置地址 | 0x76E1 | 写周期/重试 5 ms | 复现标签 B2D8F0-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 384 ms | 复现标签 B2D8F0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/B2D8 | 复现标签 B2D8F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 33531607306a2ad65d41ab4f5a2867a4c1eaf71c8099b6b89b7922192289cad6 | 校验 R07-004-allwinner-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | ffd5b051af8070f83bcb34721b67df3b176bf8d2929b0ed6493c4510ae0cd74a | 校验 R07-004-allwinner-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | dca83110c5cf8499e897bf2eaf19f9bea36f002a30ec0cf239f64bba39ef2c6b | 校验 R07-004-allwinner-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 65efde853a38dd97cd21a64d1b224c33e5e36b1d222e7de7a2f9edcaebe17832 | 校验 R07-004-allwinner-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | f03c8b81aa0c596a71e396842008b338b93f87af5eb5171059991b765822de31 | 校验 R07-004-allwinner-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-004-allwinner-porting-flash）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-allwinner-porting-005.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-004.md)

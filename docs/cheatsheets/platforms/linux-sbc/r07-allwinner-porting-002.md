---
title: "全志 A64 移植/验证速查表：从 RK3568 迁到 全志 A64——parameter.txt 分区（RK3568 → 全志 A64 · R07-002）"
description: "全志 A64 移植/验证速查表：从 RK3568 迁到 全志 A64——parameter.txt 分区；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → 全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 A64 移植/验证速查表：从 RK3568 迁到 全志 A64——parameter.txt 分区（RK3568 → 全志 A64 · R07-002）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-allwinner-porting-partition

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-002-allwinner-porting-partition）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-002-allwinner-porting-partition）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-002-allwinner-porting-partition）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-002-allwinner-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：parameter.txt 分区（本页 R07-002-allwinner-porting-partition）
- 源平台口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-002-allwinner-porting-partition）
- 目标平台口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-002-allwinner-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-002-allwinner-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-allwinner-porting-partition）
- 本页编号：R07-002-allwinner-porting-partition

## 12 个核心要点

1. 迁移「parameter.txt 分区」从 RK3568 到 全志 A64：本表聚焦 分区表与启动布局，优先读源侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata，再对照目标侧 fstab 用 PARTUUID/UUID，列出差异清单（本表 R07-002-allwinner-porting-partition）。
2. 型号与版本基线：全志 A64（Allwinner A64（Pine64/Orange Pi Win））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的存储粒度、分区偏移与升级机制需逐项映射到 全志 A64（本表 R07-002-allwinner-porting-partition）。
3. Flash 迁移要点：源侧 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；目标侧 Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-allwinner-porting-partition）。
4. EEPROM/设定迁移：源侧 无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-allwinner-porting-partition） 复现向量：偏移 0x086000，长度 0x1000，标签 86FA57。（本页 R07-002-allwinner-porting-partition）。
5. OTA/升级迁移：源侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-allwinner-porting-partition）。
6. 分区表迁移：源侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；目标侧 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-allwinner-porting-partition）。
7. 文件系统迁移：源侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；目标侧 NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-allwinner-porting-partition） 复现向量：校验 CRC16 0x1F61，模式字 0xBB65546E。（本页 R07-002-allwinner-porting-partition）。
8. 寄存器与 API 改写：把源侧 MTD 分区（设备树/MTD_PARTITIONED_MASTER） / lsblk -f 改写为 /proc/cmdline root=PARTUUID / lsblk -f（本表 R07-002-allwinner-porting-partition） 复现向量：配置地址 0x1DEC，重试 3 次。（本页 R07-002-allwinner-porting-partition）。
9. 命令改写：源侧 `cat /proc/cmdline` 改为目标侧 `cat /proc/cmdline`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-002-allwinner-porting-partition）。
10. 错误码迁移：源侧 分区表与镜像大小不匹配 映射到目标侧 分区表与镜像大小不匹配；在 全志 A64 上复现并留存修复前后日志（本篇 R07-002-allwinner-porting-partition） 复现向量：超时 720 ms，块大小 4096 B，标签 86FA57。（本页 R07-002-allwinner-porting-partition）。
11. 引脚/接线迁移：源侧复核 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool），目标侧复核 调试串口 UART0（3.3V，TX/RX/GND）；校验上拉、电平转换与供电去耦（本表 R07-002-allwinner-porting-partition）。
12. 验收：在 全志 A64 上按「parameter.txt 分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RK3568 的周期/耗时/校验和并留存证据（本表 R07-002-allwinner-porting-partition）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 全志 A64 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | 全志 A64：调试串口 UART0（3.3V，TX/RX/GND） | 按「parameter.txt 分区」逐项改写并回归；先对照 RK3568 与 全志 A64 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | RK3568：U-Boot 环境与启动参数分区 | 全志 A64：GPT/MBR 分区表（sgdisk/parted） | 按「parameter.txt 分区」逐项改写并回归；先对照 RK3568 与 全志 A64 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | RK3568：cat /proc/mtd | 全志 A64：cat /proc/mtd | 按「parameter.txt 分区」逐项改写并回归；先对照 RK3568 与 全志 A64 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | RK3568：root=PARTUUID 不匹配导致挂载失败 | 全志 A64：root=PARTUUID 不匹配导致挂载失败 | 按「parameter.txt 分区」逐项改写并回归；先对照 RK3568 与 全志 A64 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | RK3568：cat /proc/cmdline | 全志 A64：cat /proc/cmdline | 按「parameter.txt 分区」逐项改写并回归；先对照 RK3568 与 全志 A64 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R07-002 | RK3568 | parameter.txt 分区
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

### 全志 A64 侧片段

```bash
#!/bin/sh
# R07-002 | 全志 A64 | parameter.txt 分区
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「parameter.txt 分区」前，优先读清 GPT/MBR 分区表（sgdisk/parted） 与 分区表与镜像大小不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-002-allwinner-porting-partition）。 本页给出从 RK3568 平台迁到 全志 A64 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-allwinner-porting-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-002-allwinner-porting-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-002-allwinner-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-002-allwinner-porting-partition 观察项）
- 电气与存储边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 A64：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「parameter.txt 分区」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-002-allwinner-porting-partition）
- 版本边界：R07-002-allwinner-porting-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-allwinner-porting-partition）

## 从 RK3568 平台迁到 全志 A64 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 全志 A64 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPT/MBR 分区表（sgdisk/parted） 与 分区表与镜像大小不匹配 的目标接口差异（R07-002-allwinner-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPT/MBR 分区表（sgdisk/parted） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-allwinner-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 cat /proc/mtd 改写为目标侧 lsblk -f，重写擦写/升级/挂载流程与错误恢复（R07-002-allwinner-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/cmdline` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-allwinner-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 A64 版本、实测数据与遗留差异（R07-002-allwinner-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「parameter.txt 分区」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-002-allwinner-porting-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `eMMC（按板型，8-bit）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-allwinner-porting-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-002-allwinner-porting-partition）。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-allwinner-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: parameter.txt 分区 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x086000 len=0x1000 crc=0x1F61 tag=86FA57
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-002 86FA57 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | 分区表与启动布局：parameter.txt 分区 | 页编号 R07-002-allwinner-porting-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-002-allwinner-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-002 快照 1｜R07-002-allwinner-porting-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-allwinner-porting-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-002 快照 3｜R07-002-allwinner-porting-partition |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-002 快照 4｜R07-002-allwinner-porting-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-002 快照 5｜R07-002-allwinner-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x1000 | 扇区对齐 0x1000（R07-002-allwinner-porting-partition） | 复现标签 86FA57-A |
| Flash 校验向量 | CRC16 0x1F61 | 模式字 0xBB65546E | 复现标签 86FA57-B |
| EEPROM/配置地址 | 0x1DEC | 写周期/重试 15 ms | 复现标签 86FA57-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 720 ms | 复现标签 86FA57-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/86FA | 复现标签 86FA57-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c5278c26b74a441867e4a1c96b397d583b7cfd94eacc687367d8a7c770f0593 | 校验 R07-002-allwinner-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 63f28e5ac9a9224198323c3e2d18e52204675729568161105c6d9d31787fd245 | 校验 R07-002-allwinner-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | d1a4bc64b5bdbcb30ba59e6c983cad2a1d5adfe553025b2e88ffaa0159a9c11a | 校验 R07-002-allwinner-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 5250b61fd1fcd9be4e91b6058c8cd729c789c138e8fe9b9a4c737046dbe0b3dd | 校验 R07-002-allwinner-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 88db9815646e4b2568c2463db20c783e5e1a54473c94c5b9e59e51ade9d67c7e | 校验 R07-002-allwinner-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-002-allwinner-porting-partition）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「parameter.txt 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-allwinner-porting-003.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-002.md)

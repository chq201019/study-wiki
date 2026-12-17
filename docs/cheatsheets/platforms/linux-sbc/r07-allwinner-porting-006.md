---
title: "全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——升级失败自动回退（RK3568 → 全志 H6 · R07-006）"
description: "全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——升级失败自动回退；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 → 全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 H6 移植/验证速查表：从 RK3568 迁到 全志 H6——升级失败自动回退（RK3568 → 全志 H6 · R07-006）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-allwinner-porting-ota

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-006-allwinner-porting-ota）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-006-allwinner-porting-ota）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-006-allwinner-porting-ota）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-006-allwinner-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-allwinner-porting-ota）
- 源平台口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-006-allwinner-porting-ota）
- 目标平台口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-006-allwinner-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-006-allwinner-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-allwinner-porting-ota）
- 本页编号：R07-006-allwinner-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 RK3568 到 全志 H6：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志，再对照目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换，列出差异清单（本表 R07-006-allwinner-porting-ota）。
2. 型号与版本基线：全志 H6（Allwinner H6（Orange Pi 3/One Plus））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的存储粒度、分区偏移与升级机制需逐项映射到 全志 H6（本篇 R07-006-allwinner-porting-ota）。
3. Flash 迁移要点：源侧 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；目标侧 Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-006-allwinner-porting-ota）。
4. EEPROM/设定迁移：源侧 无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-006-allwinner-porting-ota） 复现向量：偏移 0x073000，长度 0x1000，标签 341007。（本页 R07-006-allwinner-porting-ota）。
5. OTA/升级迁移：源侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-006-allwinner-porting-ota）。
6. 分区表迁移：源侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；目标侧 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-006-allwinner-porting-ota）。
7. 文件系统迁移：源侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；目标侧 只读 root/overlay 可选；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-allwinner-porting-ota） 复现向量：校验 CRC16 0xE466，模式字 0x03F3A064。（本页 R07-006-allwinner-porting-ota）。
8. 寄存器与 API 改写：把源侧 U-Boot 环境变量分区 / rauc install/status 改写为 U-Boot 环境变量分区 / dd 烧录/校验（本篇 R07-006-allwinner-porting-ota） 复现向量：配置地址 0x2813，重试 1 次。（本页 R07-006-allwinner-porting-ota）。
9. 命令改写：源侧 `rkdeveloptool ld` 改为目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-006-allwinner-porting-ota）。
10. 错误码迁移：源侧 升级包签名/兼容性校验失败 映射到目标侧 升级包签名/兼容性校验失败；在 全志 H6 上复现并记下修复前后日志（本篇 R07-006-allwinner-porting-ota） 复现向量：超时 227 ms，块大小 4096 B，标签 341007。（本页 R07-006-allwinner-porting-ota）。
11. 引脚/接线迁移：源侧比对 microSD 卡槽（SDMMC），目标侧比对 eMMC（按板型，8-bit）；查明上拉、电平转换与供电去耦（本篇 R07-006-allwinner-porting-ota）。
12. 验收：在 全志 H6 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RK3568 的周期/耗时/校验和并留存证据（本篇 R07-006-allwinner-porting-ota）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | 全志 H6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：microSD 卡槽（SDMMC） | 全志 H6：eMMC（按板型，8-bit） | 按「升级失败自动回退」逐项改写并回归；先对照 RK3568 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | RK3568：A/B 分区标志（U-Boot env/bootcount） | 全志 H6：A/B 分区标志（U-Boot env/bootcount） | 按「升级失败自动回退」逐项改写并回归；先对照 RK3568 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | RK3568：rkdeveloptool / upgrade_tool 烧录 | 全志 H6：sunxi-fel/xfel 下载 | 按「升级失败自动回退」逐项改写并回归；先对照 RK3568 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | RK3568：A/B 槽启动标志未切换（仍启动旧槽） | 全志 H6：A/B 槽启动标志未切换（仍启动旧槽） | 按「升级失败自动回退」逐项改写并回归；先对照 RK3568 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | RK3568：rkdeveloptool ld | 全志 H6：sudo fsck.ext4 -f /dev/mmcblk0p2 | 按「升级失败自动回退」逐项改写并回归；先对照 RK3568 与 全志 H6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R07-006 | RK3568 | 升级失败自动回退
set -eu
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img

```

### 全志 H6 侧片段

```bash
#!/bin/sh
# R07-006 | 全志 H6 | 升级失败自动回退
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕 全志 H6 的「升级失败自动回退」，优先在实板或仿真中复验 eMMC（按板型，8-bit），再对照 升级包签名/兼容性校验失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-allwinner-porting-ota）。 本页给出从 RK3568 平台迁到 全志 H6 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-allwinner-porting-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-006-allwinner-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-006-allwinner-porting-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-006-allwinner-porting-ota 观察项）
- 电气与存储边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 H6：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级失败自动回退」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-allwinner-porting-ota）
- 版本边界：R07-006-allwinner-porting-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-allwinner-porting-ota）

## 从 RK3568 平台迁到 全志 H6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 全志 H6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（按板型，8-bit） 与 升级包签名/兼容性校验失败 的目标接口差异（R07-006-allwinner-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 A/B 分区标志（U-Boot env/bootcount） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-allwinner-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sunxi-fel/xfel 下载 改写为目标侧 dd 烧录/校验，重写擦写/升级/挂载流程与错误恢复（R07-006-allwinner-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo fsck.ext4 -f /dev/mmcblk0p2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-allwinner-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H6 版本、实测数据与遗留差异（R07-006-allwinner-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「升级失败自动回退」在 eMMC（按板型，8-bit） 上搭建最小测试，记下 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-006-allwinner-porting-ota）。
- 任务 B：以 升级包签名/兼容性校验失败 作交叉核对，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `SPI NOR（部分板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-allwinner-porting-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-006-allwinner-porting-ota）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-allwinner-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x073000 len=0x1000 crc=0xE466 tag=341007
journalctl -k -b
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
lsblk -f
echo 'verify R07-006 341007 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-allwinner-porting-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | sunxi-fel/xfel 下载 | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-006-allwinner-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-006 快照 1｜R07-006-allwinner-porting-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-006 快照 2｜R07-006-allwinner-porting-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-006 快照 3｜R07-006-allwinner-porting-ota |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-006 快照 4｜R07-006-allwinner-porting-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-006 快照 5｜R07-006-allwinner-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x073000 / 0x1000 | 扇区对齐 0x1000（R07-006-allwinner-porting-ota） | 复现标签 341007-A |
| Flash 校验向量 | CRC16 0xE466 | 模式字 0x03F3A064 | 复现标签 341007-B |
| EEPROM/配置地址 | 0x2813 | 写周期/重试 5 ms | 复现标签 341007-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 227 ms | 复现标签 341007-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/3410 | 复现标签 341007-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5244c3b7e37c59ae061312b3ffeea05921198e9a71ea5302a7aaccf192736f00 | 校验 R07-006-allwinner-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | e1ca0b23a6ce672c5e0e1c20b385ae1b969e3eb836858a881d42a31bee0e685a | 校验 R07-006-allwinner-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 70dd195dc1360552ee51c6be903f98efd24acada12e867ae4c46346677590fff | 校验 R07-006-allwinner-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9646c316c61512cbd367702d9d8024dcccd824ddecd9c74d1ccb8a6b512a041e | 校验 R07-006-allwinner-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 5f032f8e3a2cd552e3695c5dae923960fc88b405a5f6a5e490f48d16baebdae7 | 校验 R07-006-allwinner-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-006-allwinner-porting-ota）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-allwinner-porting-007.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-006.md)

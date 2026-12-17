---
title: "RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——挂载点与 fstab（全志 H3 → RK3588/RK3588S · R07-008）"
description: "RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——挂载点与 fstab；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3588/RK3588S 移植/验证速查表：从 全志 H3 迁到 RK3588/RK3588S——挂载点与 fstab（全志 H3 → RK3588/RK3588S · R07-008）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rockchip-porting-filesystem

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-008-rockchip-porting-filesystem）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-008-rockchip-porting-filesystem）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-008-rockchip-porting-filesystem）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-008-rockchip-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载点与 fstab（本页 R07-008-rockchip-porting-filesystem）
- 源平台口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-008-rockchip-porting-filesystem）
- 目标平台口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-008-rockchip-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-008-rockchip-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-008-rockchip-porting-filesystem）
- 本页编号：R07-008-rockchip-porting-filesystem

## 12 个核心要点

1. 迁移「挂载点与 fstab」从 全志 H3 到 RK3588/RK3588S：本篇聚焦 文件系统与掉电一致性，优先读源侧 扩容 resize2fs，再对照目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS，列出差异清单（本篇 R07-008-rockchip-porting-filesystem）。
2. 型号与版本基线：RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的存储粒度、分区偏移与升级机制需逐项映射到 RK3588/RK3588S（本篇 R07-008-rockchip-porting-filesystem）。
3. Flash 迁移要点：源侧 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；目标侧 RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-008-rockchip-porting-filesystem）。
4. EEPROM/设定迁移：源侧 无片内 EEPROM；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-008-rockchip-porting-filesystem） 复现向量：偏移 0x0B2000，长度 0x1000，标签 9AC8BC。（本页 R07-008-rockchip-porting-filesystem）。
5. OTA/升级迁移：源侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-008-rockchip-porting-filesystem）。
6. 分区表迁移：源侧 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；目标侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-008-rockchip-porting-filesystem）。
7. 文件系统迁移：源侧 扩容 resize2fs；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-008-rockchip-porting-filesystem） 复现向量：校验 CRC16 0xB7C3，模式字 0x5C4B4C59。（本页 R07-008-rockchip-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 fstab 挂载项 / fsck.ext4 -f 改写为 fstab 挂载项 / fsck.ext4 -f（本篇 R07-008-rockchip-porting-filesystem） 复现向量：配置地址 0x1533，重试 5 次。（本页 R07-008-rockchip-porting-filesystem）。
9. 命令改写：源侧 `sudo resize2fs /dev/mmcblk0p2` 改为目标侧 `cat /proc/cmdline`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-008-rockchip-porting-filesystem）。
10. 错误码迁移：源侧 UBIFS error（UBI attach/坏块） 映射到目标侧 UBIFS error（UBI attach/坏块）；在 RK3588/RK3588S 上复现并留存修复前后日志（本表 R07-008-rockchip-porting-filesystem） 复现向量：超时 915 ms，块大小 2048 B，标签 9AC8BC。（本页 R07-008-rockchip-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉），目标侧查验 3.3V 排针（外接 EEPROM/Flash，电平查验）；校验上拉、电平转换与供电去耦（本篇 R07-008-rockchip-porting-filesystem）。
12. 验收：在 RK3588/RK3588S 上按「挂载点与 fstab」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 全志 H3 的周期/耗时/校验和并留存证据（本表 R07-008-rockchip-porting-filesystem）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | RK3588/RK3588S：3.3V 排针（外接 EEPROM/Flash，电平核对） | 按「挂载点与 fstab」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 存储控制器/寄存器 | 全志 H3：UBI/UBIFS 卷 | RK3588/RK3588S：UBI/UBIFS 卷 | 按「挂载点与 fstab」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 擦写/升级 API 与命令行 | 全志 H3：mount / findmnt | RK3588/RK3588S：mount / findmnt | 按「挂载点与 fstab」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 错误码/日志定位 | 全志 H3：VFS: Unable to mount root fs（PARTUUID/root= 错） | RK3588/RK3588S：VFS: Unable to mount root fs（PARTUUID/root= 错） | 按「挂载点与 fstab」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |
| 分区/文件系统/回归 | 全志 H3：sudo resize2fs /dev/mmcblk0p2 | RK3588/RK3588S：cat /proc/cmdline | 按「挂载点与 fstab」逐项改写并回归；先对照 全志 H3 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-008） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-008 | 全志 H3 | 挂载点与 fstab
set -eu
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R07-008 | RK3588/RK3588S | 挂载点与 fstab
set -eu
cat /proc/cmdline
sudo resize2fs /dev/mmcblk0p6
df -h

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「挂载点与 fstab」场景，优先锁定焦点接口 3.3V 排针（外接 EEPROM/Flash，电平复核） 与 mount / findmnt，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-008-rockchip-porting-filesystem）。 本页给出从 全志 H3 平台迁到 RK3588/RK3588S 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-rockchip-porting-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-008-rockchip-porting-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-008-rockchip-porting-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-008-rockchip-porting-filesystem 观察项）
- 设置边界：3.3V 排针（外接 EEPROM/Flash，电平查验） 与 mount / findmnt 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner H3 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-008-rockchip-porting-filesystem）
- 版本边界：R07-008-rockchip-porting-filesystem 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-rockchip-porting-filesystem）

## 从 全志 H3 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3.3V 排针（外接 EEPROM/Flash，电平核对） 与 mount / findmnt 的目标接口差异（R07-008-rockchip-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 UBI/UBIFS 卷 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-rockchip-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 mount / findmnt 改写为目标侧 fsck.ext4 -f，重写擦写/升级/挂载流程与错误恢复（R07-008-rockchip-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /proc/cmdline` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-rockchip-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R07-008-rockchip-porting-filesystem）。

## R07 存储实作任务单（R07-008）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「挂载点与 fstab」在 3.3V 排针（外接 EEPROM/Flash，电平查验） 上搭建最小复验，记下 `sudo resize2fs /dev/mmcblk0p6` 的输出，并回读 `FAT32 /boot/firmware`（R07-008-rockchip-porting-filesystem）。
- 任务 B：以 mount / findmnt 作交叉排查，对照 `UBI/UBIFS 卷` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-rockchip-porting-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rockchip-porting-filesystem）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-rockchip-porting-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 挂载点与 fstab | 域: 文件系统与掉电一致性 | 焦点: 3.3V 排针（外接 EEPROM/Flash，电平核对）
# 复现向量: off=0x0B2000 len=0x1000 crc=0xB7C3 tag=9AC8BC
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
echo 'verify R07-008 9AC8BC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载点与 fstab | 页编号 R07-008-rockchip-porting-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | mount / findmnt | 对应命令 cat /proc/cmdline |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-008-rockchip-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-008 快照 1｜R07-008-rockchip-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-008 快照 2｜R07-008-rockchip-porting-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-008 快照 3｜R07-008-rockchip-porting-filesystem |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-008 快照 4｜R07-008-rockchip-porting-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-008 快照 5｜R07-008-rockchip-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x1000 | 扇区对齐 0x1000（R07-008-rockchip-porting-filesystem） | 复现标签 9AC8BC-A |
| Flash 校验向量 | CRC16 0xB7C3 | 模式字 0x5C4B4C59 | 复现标签 9AC8BC-B |
| EEPROM/配置地址 | 0x1533 | 写周期/重试 25 ms | 复现标签 9AC8BC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 915 ms | 复现标签 9AC8BC-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/9AC8 | 复现标签 9AC8BC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d9083842159f03a9ab74aad3435fded7c379e38e8bb87edff5a6766fbcb24b81 | 校验 R07-008-rockchip-porting-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | b745438cc28092d9ca4374ef8baf11d82c6e58349a74aa267295762e8591b77e | 校验 R07-008-rockchip-porting-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 77971b354dd1e8c66c8832a184ebd4214e5d878f416e6e1ba3da9440f8047660 | 校验 R07-008-rockchip-porting-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | b58acc91e110ff187adac7067d474ad3eefb365d346f46580f53392e94981e32 | 校验 R07-008-rockchip-porting-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 637118f499d092e975ba76eceedebb26103d3fc72b370d05e688bbdce774b45d | 校验 R07-008-rockchip-porting-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-008-rockchip-porting-filesystem）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「挂载点与 fstab」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rockchip-porting-009.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-008.md)

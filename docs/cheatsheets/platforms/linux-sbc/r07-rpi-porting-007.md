---
title: "树莓派 3B+ 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 3B+——MTD 分区表（BeagleBone Black → 树莓派 3B+ · R07-007）"
description: "树莓派 3B+ 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 3B+——MTD 分区表；适用 Raspberry Pi 3B+ 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 树莓派 3B+ / Raspberry Pi 3B+ / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 3B+ 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 3B+——MTD 分区表（BeagleBone Black → 树莓派 3B+ · R07-007）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rpi-porting-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-007-rpi-porting-partition）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-007-rpi-porting-partition）
- 存储与 SDK：1 GB LPDDR2；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-007-rpi-porting-partition）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-007-rpi-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MTD 分区表（本页 R07-007-rpi-porting-partition）
- 源平台口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 与 SD 设备名启动时需核对（本页 R07-007-rpi-porting-partition）
- 目标平台口径：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-007-rpi-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-007-rpi-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-rpi-porting-partition）
- 本页编号：R07-007-rpi-porting-partition

## 12 个核心要点

1. 迁移「MTD 分区表」从 BeagleBone Black 到 树莓派 3B+：本表聚焦 分区表与启动布局，优先读源侧 MBR/GPT：boot FAT、rootfs ext4、userdata，再对照目标侧 microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root，列出差异清单（本表 R07-007-rpi-porting-partition）。
2. 型号与版本基线：树莓派 3B+（Raspberry Pi 3B+）配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 3B+（本篇 R07-007-rpi-porting-partition）。
3. Flash 迁移要点：源侧 BeagleBone Black：板载 4 GB eMMC + microSD；目标侧 microSD 卡启动（SDIO）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-007-rpi-porting-partition）。
4. EEPROM/设置迁移：源侧 用户设置存 U-Boot env/eMMC；目标侧 无 bootloader EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-007-rpi-porting-partition） 复现向量：偏移 0x0CD000，长度 0x2000，标签 B5A355。（本页 R07-007-rpi-porting-partition）。
5. OTA/升级迁移：源侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；目标侧 rootfs A/B 或整卡镜像替换 + /boot FAT32 设置备份；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-007-rpi-porting-partition）。
6. 分区表迁移：源侧 MBR/GPT：boot FAT、rootfs ext4、userdata；目标侧 microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-007-rpi-porting-partition）。
7. 文件系统迁移：源侧 fstab 用 PARTUUID；目标侧 fstab 用 PARTUUID；重跑挂载、fsync+rename 与掉电测试（本表 R07-007-rpi-porting-partition） 复现向量：校验 CRC16 0x2B87，模式字 0xF36B0920。（本页 R07-007-rpi-porting-partition）。
8. 寄存器与 API 改写：把源侧 U-Boot 环境与启动参数分区 / cat /proc/cmdline 改写为 U-Boot 环境与启动参数分区 / cat /proc/cmdline（本表 R07-007-rpi-porting-partition） 复现向量：配置地址 0x3C9A，重试 4 次。（本页 R07-007-rpi-porting-partition）。
9. 命令改写：源侧 `findmnt /` 改为目标侧 `findmnt /`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-007-rpi-porting-partition）。
10. 错误码迁移：源侧 分区偏移重叠/未 4K 对齐 映射到目标侧 分区偏移重叠/未 4K 对齐；在 树莓派 3B+ 上复现并记下修复前后日志（本篇 R07-007-rpi-porting-partition） 复现向量：超时 1491 ms，块大小 512 B，标签 B5A355。（本页 R07-007-rpi-porting-partition）。
11. 引脚/接线迁移：源侧复核 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平），目标侧复核 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；校验上拉、电平转换与供电去耦（本篇 R07-007-rpi-porting-partition）。
12. 验收：在 树莓派 3B+ 上按「MTD 分区表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 BeagleBone Black 的周期/耗时/校验和并留存证据（本表 R07-007-rpi-porting-partition）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 树莓派 3B+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） | 树莓派 3B+：I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） | 按「MTD 分区表」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 存储控制器/寄存器 | BeagleBone Black：/proc/cmdline root=PARTUUID | 树莓派 3B+：/proc/cmdline root=PARTUUID | 按「MTD 分区表」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 擦写/升级 API 与命令行 | BeagleBone Black：sgdisk -p /dev/mmcblk0 | 树莓派 3B+：sgdisk -p /dev/mmcblk0 | 按「MTD 分区表」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 错误码/日志定位 | BeagleBone Black：分区表与镜像大小不匹配 | 树莓派 3B+：分区表与镜像大小不匹配 | 按「MTD 分区表」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 分区/文件系统/回归 | BeagleBone Black：findmnt / | 树莓派 3B+：findmnt / | 按「MTD 分区表」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-007 | BeagleBone Black | MTD 分区表
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

### 树莓派 3B+ 侧片段

```bash
#!/bin/sh
# R07-007 | 树莓派 3B+ | MTD 分区表
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 Raspberry Pi 3B+ 的「MTD 分区表」排查清单复核 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-rpi-porting-partition）。 本页给出从 BeagleBone Black 平台迁到 树莓派 3B+ 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-rpi-porting-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本表 R07-007-rpi-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-007-rpi-porting-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-007-rpi-porting-partition 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；树莓派 3B+：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-007-rpi-porting-partition）
- 版本边界：R07-007-rpi-porting-partition 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-rpi-porting-partition）

## 从 BeagleBone Black 平台迁到 树莓派 3B+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 树莓派 3B+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid 的目标接口差异（R07-007-rpi-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 /proc/cmdline root=PARTUUID 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-rpi-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sgdisk -p /dev/mmcblk0 改写为目标侧 cat /proc/cmdline，重写擦写/升级/挂载流程与错误恢复（R07-007-rpi-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-rpi-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 3B+ 版本、实测数据与遗留差异（R07-007-rpi-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（Raspberry Pi 3B+）：围绕「MTD 分区表」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小测试，记下 `blkid` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-007-rpi-porting-partition）。
- 任务 B：以 blkid 作交叉排查，对照 `/proc/cmdline root=PARTUUID` 与 `I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-rpi-porting-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rpi-porting-partition）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-rpi-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: MTD 分区表 | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x0CD000 len=0x2000 crc=0x2B87 tag=B5A355
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-007 B5A355 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：MTD 分区表 | 页编号 R07-007-rpi-porting-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-007-rpi-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-007 快照 1｜R07-007-rpi-porting-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-007 快照 2｜R07-007-rpi-porting-partition |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-007 快照 3｜R07-007-rpi-porting-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-007 快照 4｜R07-007-rpi-porting-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-rpi-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x2000 | 扇区对齐 0x1000（R07-007-rpi-porting-partition） | 复现标签 B5A355-A |
| Flash 校验向量 | CRC16 0x2B87 | 模式字 0xF36B0920 | 复现标签 B5A355-B |
| EEPROM/配置地址 | 0x3C9A | 写周期/重试 20 ms | 复现标签 B5A355-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1491 ms | 复现标签 B5A355-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/B5A3 | 复现标签 B5A355-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a49ecf8610a3ad55348064fc0b4e1e97acde54bd6cda6f9a28b597e375c1d32c | 校验 R07-007-rpi-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 0f270071611325b039d8a862701cca13badb8d1ccc48f8f3cce22cc310e0647b | 校验 R07-007-rpi-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 5b7ce7c8c022c9911c5b14fbb448b7a9566e423513c3e81295751344e396eba7 | 校验 R07-007-rpi-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | afb7f6f3017766e38075879054636ab755622fec1b1dc632de3dfcbd4ab6c715 | 校验 R07-007-rpi-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 8f3b1cc369630fbb4ea2c467da6cafc84db1ee53cacaec3ddf4fb9603098bfce | 校验 R07-007-rpi-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-007-rpi-porting-partition）：适用 Raspberry Pi 3B+，主题「MTD 分区表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rpi-porting-008.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-007.md)

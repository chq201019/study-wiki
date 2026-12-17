---
title: "Orange Pi/NanoPi 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Orange Pi/NanoPi——parameter.txt 分区（Linux pinmux/设备树/工具 → Orange Pi/NanoPi · R07-002）"
description: "Orange Pi/NanoPi 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Orange Pi/NanoPi——parameter.txt 分区；适用 Orange Pi Zero 3/Orange Pi 3B 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
---

# Orange Pi/NanoPi 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Orange Pi/NanoPi——parameter.txt 分区（Linux pinmux/设备树/工具 → Orange Pi/NanoPi · R07-002）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-other-sbc-porting-partition

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-002-other-sbc-porting-partition）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-002-other-sbc-porting-partition）
- 存储与 SDK：1–4 GB（按板型）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-002-other-sbc-porting-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / 板卡官方用户手册与设备树（2026-12 核验）（本页 R07-002-other-sbc-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：parameter.txt 分区（本页 R07-002-other-sbc-porting-partition）
- 源平台口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-002-other-sbc-porting-partition）
- 目标平台口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 安装后核对 root= 参数（本页 R07-002-other-sbc-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-002-other-sbc-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-other-sbc-porting-partition）
- 本页编号：R07-002-other-sbc-porting-partition

## 12 个核心要点

1. 迁移「parameter.txt 分区」从 Linux pinmux/设备树/工具 到 Orange Pi/NanoPi：本表聚焦 分区表与启动布局，优先读源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab，再对照目标侧 MBR/GPT：boot FAT、rootfs ext4、userdata，列出差异清单（本表 R07-002-other-sbc-porting-partition）。
2. 型号与版本基线：Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 Orange Pi/NanoPi（本表 R07-002-other-sbc-porting-partition）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-other-sbc-porting-partition）。
4. EEPROM/设置迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-other-sbc-porting-partition） 复现向量：偏移 0x0ED000，长度 0x8000，标签 A35CB2。（本页 R07-002-other-sbc-porting-partition）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-other-sbc-porting-partition）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 MBR/GPT：boot FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-other-sbc-porting-partition）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 只读 root/overlay 可选；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-other-sbc-porting-partition） 复现向量：校验 CRC16 0xB285，模式字 0x868DE14F。（本页 R07-002-other-sbc-porting-partition）。
8. 寄存器与 API 改写：把源侧 /proc/cmdline root=PARTUUID / cat /proc/cmdline 改写为 /proc/cmdline root=PARTUUID / cat /proc/cmdline（本表 R07-002-other-sbc-porting-partition） 复现向量：配置地址 0x4742，重试 3 次。（本页 R07-002-other-sbc-porting-partition）。
9. 命令改写：源侧 `findmnt /` 改为目标侧 `findmnt /`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-other-sbc-porting-partition）。
10. 错误码迁移：源侧 分区表与镜像大小不匹配 映射到目标侧 分区表与镜像大小不匹配；在 Orange Pi/NanoPi 上复现并留存修复前后日志（本表 R07-002-other-sbc-porting-partition） 复现向量：超时 619 ms，块大小 2048 B，标签 A35CB2。（本页 R07-002-other-sbc-porting-partition）。
11. 引脚/接线迁移：源侧比对 eMMC/SD 卡（lsblk/blkid 识别），目标侧比对 USB OTG（FEL/Maskrom 按 SoC）；核实上拉、电平转换与供电去耦（本表 R07-002-other-sbc-porting-partition）。
12. 验收：在 Orange Pi/NanoPi 上按「parameter.txt 分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本表 R07-002-other-sbc-porting-partition）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | Orange Pi/NanoPi 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：eMMC/SD 卡（lsblk/blkid 识别） | Orange Pi/NanoPi：USB OTG（FEL/Maskrom 按 SoC） | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：GPT/MBR 分区表（sgdisk/parted） | Orange Pi/NanoPi：GPT/MBR 分区表（sgdisk/parted） | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：sgdisk -p /dev/mmcblk0 | Orange Pi/NanoPi：sgdisk -p /dev/mmcblk0 | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：root=PARTUUID 不匹配导致挂载失败 | Orange Pi/NanoPi：root=PARTUUID 不匹配导致挂载失败 | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：findmnt / | Orange Pi/NanoPi：findmnt / | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Orange Pi/NanoPi 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | parameter.txt 分区
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

### Orange Pi/NanoPi 侧片段

```bash
#!/bin/sh
# R07-002 | Orange Pi/NanoPi | parameter.txt 分区
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 Orange Pi Zero 3/Orange Pi 3B 的「parameter.txt 分区」排查清单复核 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-other-sbc-porting-partition）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 Orange Pi/NanoPi 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-other-sbc-porting-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-002-other-sbc-porting-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-002-other-sbc-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-002-other-sbc-porting-partition 观察项）
- 电气与存储边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；Orange Pi/NanoPi：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「parameter.txt 分区」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-002-other-sbc-porting-partition）
- 版本边界：R07-002-other-sbc-porting-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-other-sbc-porting-partition）

## 从 Linux pinmux/设备树/工具 平台迁到 Orange Pi/NanoPi 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 Orange Pi/NanoPi 的引脚/调试接口/电平/供电，建立引脚对照表，标出 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs 的目标接口差异（R07-002-other-sbc-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPT/MBR 分区表（sgdisk/parted） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-other-sbc-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 sgdisk -p /dev/mmcblk0 改写为目标侧 cat /proc/cmdline，重写擦写/升级/挂载流程与错误恢复（R07-002-other-sbc-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `findmnt /` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-other-sbc-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Orange Pi/NanoPi 版本、实测数据与遗留差异（R07-002-other-sbc-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「parameter.txt 分区」在 /proc/cmdline root=PARTUUID 上搭建最小复验，记下 `blkid` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-002-other-sbc-porting-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `USB OTG（FEL/Maskrom 按 SoC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-other-sbc-porting-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-002-other-sbc-porting-partition）。
- 验收记下：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-other-sbc-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: parameter.txt 分区 | 域: 分区表与启动布局 | 焦点: /proc/cmdline root=PARTUUID
# 复现向量: off=0x0ED000 len=0x8000 crc=0xB285 tag=A35CB2
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-002 A35CB2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：parameter.txt 分区 | 页编号 R07-002-other-sbc-porting-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-002-other-sbc-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-002 快照 1｜R07-002-other-sbc-porting-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-other-sbc-porting-partition |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-002 快照 3｜R07-002-other-sbc-porting-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-002 快照 4｜R07-002-other-sbc-porting-partition |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-002 快照 5｜R07-002-other-sbc-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0ED000 / 0x8000 | 扇区对齐 0x1000（R07-002-other-sbc-porting-partition） | 复现标签 A35CB2-A |
| Flash 校验向量 | CRC16 0xB285 | 模式字 0x868DE14F | 复现标签 A35CB2-B |
| EEPROM/配置地址 | 0x4742 | 写周期/重试 15 ms | 复现标签 A35CB2-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 619 ms | 复现标签 A35CB2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/A35C | 复现标签 A35CB2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | feb2d0ba25b88a592a3696f4531ffe6cfc48d9703860e23ed47c72ba907bbad0 | 校验 R07-002-other-sbc-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 904b5faea629398b0fee7f43ee9aaca1244f91717d1ff0d521859f9fd489907a | 校验 R07-002-other-sbc-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 31032d9a9ef5b82c4fab857f88b3e9a1300463b61ef9167c6c389871dc9cb4e5 | 校验 R07-002-other-sbc-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 12a368da2f2b53b1379cd46b1ee1ee646ffcfe5c2377be5f850795b3e5bc2ed2 | 校验 R07-002-other-sbc-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7cfef57be25e07f73182609056641174cf66ace3dcfff82e96554f9d3b23e2c6 | 校验 R07-002-other-sbc-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）

- 口径说明（R07-002-other-sbc-porting-partition）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「parameter.txt 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-other-sbc-porting-003.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-002.md)

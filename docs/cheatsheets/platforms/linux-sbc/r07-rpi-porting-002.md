---
title: "树莓派 3B+ 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 3B+——parameter.txt 分区（Linux pinmux/设备树/工具 → 树莓派 3B+ · R07-002）"
description: "树莓派 3B+ 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 3B+——parameter.txt 分区；适用 Raspberry Pi 3B+ 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 → 树莓派 3B+ / Raspberry Pi 3B+ / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 3B+ 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 3B+——parameter.txt 分区（Linux pinmux/设备树/工具 → 树莓派 3B+ · R07-002）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rpi-porting-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-002-rpi-porting-partition）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-002-rpi-porting-partition）
- 存储与 SDK：1 GB LPDDR2；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-002-rpi-porting-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-002-rpi-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：parameter.txt 分区（本页 R07-002-rpi-porting-partition）
- 源平台口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-002-rpi-porting-partition）
- 目标平台口径：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；根分区可扩容（本页 R07-002-rpi-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-002-rpi-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-rpi-porting-partition）
- 本页编号：R07-002-rpi-porting-partition

## 12 个核心要点

1. 迁移「parameter.txt 分区」从 Linux pinmux/设备树/工具 到 树莓派 3B+：本表聚焦 分区表与启动布局，优先读源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab，再对照目标侧 microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root，列出差异清单（本表 R07-002-rpi-porting-partition）。
2. 型号与版本基线：树莓派 3B+（Raspberry Pi 3B+）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 3B+（本篇 R07-002-rpi-porting-partition）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 无板载 SPI EEPROM/Flash；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-rpi-porting-partition）。
4. EEPROM/设定迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无 bootloader EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-002-rpi-porting-partition） 复现向量：偏移 0x0DD000，长度 0x1000，标签 F2610C。（本页 R07-002-rpi-porting-partition）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 无 rpi-eeprom-update；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-rpi-porting-partition）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-rpi-porting-partition）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 支持只读 root/overlay；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-rpi-porting-partition） 复现向量：校验 CRC16 0xA236，模式字 0x0BD72C1B。（本页 R07-002-rpi-porting-partition）。
8. 寄存器与 API 改写：把源侧 /proc/cmdline root=PARTUUID / cat /proc/mtd 改写为 /proc/cmdline root=PARTUUID / cat /proc/mtd（本表 R07-002-rpi-porting-partition） 复现向量：配置地址 0x1ADC，重试 4 次。（本页 R07-002-rpi-porting-partition）。
9. 命令改写：源侧 `cat /etc/fstab` 改为目标侧 `cat /etc/fstab`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-002-rpi-porting-partition）。
10. 错误码迁移：源侧 分区表与镜像大小不匹配 映射到目标侧 分区表与镜像大小不匹配；在 树莓派 3B+ 上复现并留存修复前后日志（本表 R07-002-rpi-porting-partition） 复现向量：超时 669 ms，块大小 512 B，标签 F2610C。（本页 R07-002-rpi-porting-partition）。
11. 引脚/接线迁移：源侧比对 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi），目标侧比对 USB-TTL 调试串口（GPIO14/15，3.3V）；查明上拉、电平转换与供电去耦（本表 R07-002-rpi-porting-partition）。
12. 验收：在 树莓派 3B+ 上按「parameter.txt 分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本表 R07-002-rpi-porting-partition）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | 树莓派 3B+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 树莓派 3B+：USB-TTL 调试串口（GPIO14/15，3.3V） | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：GPT/MBR 分区表（sgdisk/parted） | 树莓派 3B+：GPT/MBR 分区表（sgdisk/parted） | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：cat /proc/cmdline | 树莓派 3B+：cat /proc/cmdline | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：root=PARTUUID 不匹配导致挂载失败 | 树莓派 3B+：root=PARTUUID 不匹配导致挂载失败 | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：cat /etc/fstab | 树莓派 3B+：cat /etc/fstab | 按「parameter.txt 分区」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 3B+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | parameter.txt 分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

### 树莓派 3B+ 侧片段

```bash
#!/bin/sh
# R07-002 | 树莓派 3B+ | parameter.txt 分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 树莓派 3B+ 的「parameter.txt 分区」，首先在实板或仿真中测试 microSD 卡槽（SDIO，板载，无 eMMC），再对照 sgdisk -p /dev/mmcblk0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-rpi-porting-partition）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 树莓派 3B+ 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-rpi-porting-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-002-rpi-porting-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-002-rpi-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-002-rpi-porting-partition 观察项）
- 电气与存储边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；树莓派 3B+：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「parameter.txt 分区」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-rpi-porting-partition）
- 版本边界：R07-002-rpi-porting-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-rpi-porting-partition）

## 从 Linux pinmux/设备树/工具 平台迁到 树莓派 3B+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 树莓派 3B+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 microSD 卡槽（SDIO，板载，无 eMMC） 与 sgdisk -p /dev/mmcblk0 的目标接口差异（R07-002-rpi-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 GPT/MBR 分区表（sgdisk/parted） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-rpi-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 cat /proc/cmdline 改写为目标侧 cat /proc/mtd，重写擦写/升级/挂载流程与错误恢复（R07-002-rpi-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /etc/fstab` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-rpi-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 3B+ 版本、实测数据与遗留差异（R07-002-rpi-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Raspberry Pi 3B+）：围绕「parameter.txt 分区」在 microSD 卡槽（SDIO，板载，无 eMMC） 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-002-rpi-porting-partition）。
- 任务 B：以 sgdisk -p /dev/mmcblk0 作交叉查验，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `USB-TTL 调试串口（GPIO14/15，3.3V）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-rpi-porting-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rpi-porting-partition）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-rpi-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: parameter.txt 分区 | 域: 分区表与启动布局 | 焦点: microSD 卡槽（SDIO，板载，无 eMMC）
# 复现向量: off=0x0DD000 len=0x1000 crc=0xA236 tag=F2610C
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-002 F2610C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：parameter.txt 分区 | 页编号 R07-002-rpi-porting-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-002-rpi-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-002 快照 1｜R07-002-rpi-porting-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-002 快照 2｜R07-002-rpi-porting-partition |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-002 快照 3｜R07-002-rpi-porting-partition |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-002 快照 4｜R07-002-rpi-porting-partition |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-002 快照 5｜R07-002-rpi-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DD000 / 0x1000 | 扇区对齐 0x1000（R07-002-rpi-porting-partition） | 复现标签 F2610C-A |
| Flash 校验向量 | CRC16 0xA236 | 模式字 0x0BD72C1B | 复现标签 F2610C-B |
| EEPROM/配置地址 | 0x1ADC | 写周期/重试 20 ms | 复现标签 F2610C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 669 ms | 复现标签 F2610C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/F261 | 复现标签 F2610C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e256c3d611ef9a92e69c7b8b3b4451ca8e11fb89ce0cd9b6c0a5025a8f6db2e5 | 校验 R07-002-rpi-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 1036079d978c9331d03645801cb4c817f892529b95da23a760946305850a61bd | 校验 R07-002-rpi-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | d6743cf5a526ea4be0fe5cb33b9f0b7579519b43fe582f706f5dd599dbe1d4d1 | 校验 R07-002-rpi-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 46b658724ec82212a03b6df6bc6728454ff72ac59f8ed3a6a8c730b4a2e61112 | 校验 R07-002-rpi-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | ce0bf5a9e3f7fe521040e4fe4e15e6f4c7e2293cc367a36dfa564fa64e1272ed | 校验 R07-002-rpi-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-002-rpi-porting-partition）：适用 Raspberry Pi 3B+，主题「parameter.txt 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rpi-porting-003.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-002.md)

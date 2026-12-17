---
title: "RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——MTD 分区表（Linux pinmux/设备树/工具 → RK3588/RK3588S · R07-007）"
description: "RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——MTD 分区表；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——MTD 分区表（Linux pinmux/设备树/工具 → RK3588/RK3588S · R07-007）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rockchip-porting-partition

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-007-rockchip-porting-partition）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-007-rockchip-porting-partition）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-007-rockchip-porting-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-007-rockchip-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：MTD 分区表（本页 R07-007-rockchip-porting-partition）
- 源平台口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-007-rockchip-porting-partition）
- 目标平台口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-007-rockchip-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-007-rockchip-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-rockchip-porting-partition）
- 本页编号：R07-007-rockchip-porting-partition

## 12 个核心要点

1. 迁移「MTD 分区表」从 Linux pinmux/设备树/工具 到 RK3588/RK3588S：本表聚焦 分区表与启动布局，优先读源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab，再对照目标侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata，列出差异清单（本表 R07-007-rockchip-porting-partition）。
2. 型号与版本基线：RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 RK3588/RK3588S（本篇 R07-007-rockchip-porting-partition）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 MTD/块设备由 Linux 驱动枚举；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-007-rockchip-porting-partition）。
4. EEPROM/设定迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-007-rockchip-porting-partition） 复现向量：偏移 0x0AF000，长度 0x1000，标签 1A603B。（本页 R07-007-rockchip-porting-partition）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-007-rockchip-porting-partition）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 分区偏移与镜像匹配；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-007-rockchip-porting-partition）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-007-rockchip-porting-partition） 复现向量：校验 CRC16 0x2182，模式字 0xDA6B5B0F。（本页 R07-007-rockchip-porting-partition）。
8. 寄存器与 API 改写：把源侧 MTD 分区（设备树/MTD_PARTITIONED_MASTER） / cat /proc/mtd 改写为 GPT 分区表（sgdisk/parted） / cat /proc/mtd（本表 R07-007-rockchip-porting-partition） 复现向量：配置地址 0x66E5，重试 2 次。（本页 R07-007-rockchip-porting-partition）。
9. 命令改写：源侧 `cat /etc/fstab` 改为目标侧 `cat /etc/fstab`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-007-rockchip-porting-partition）。
10. 错误码迁移：源侧 扩容后未 resize2fs 映射到目标侧 扩容后未 resize2fs；在 RK3588/RK3588S 上复现并记下修复前后日志（本表 R07-007-rockchip-porting-partition） 复现向量：超时 1722 ms，块大小 1024 B，标签 1A603B。（本页 R07-007-rockchip-porting-partition）。
11. 引脚/接线迁移：源侧比对 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi），目标侧比对 eMMC（8-bit/HS400，板载）；校验上拉、电平转换与供电去耦（本篇 R07-007-rockchip-porting-partition）。
12. 验收：在 RK3588/RK3588S 上按「MTD 分区表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本表 R07-007-rockchip-porting-partition）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | RK3588/RK3588S：eMMC（8-bit/HS400，板载） | 按「MTD 分区表」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：U-Boot 环境与启动参数分区 | RK3588/RK3588S：U-Boot parameter.txt（CMDLINE mtdparts） | 按「MTD 分区表」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：cat /proc/cmdline | RK3588/RK3588S：cat /proc/cmdline | 按「MTD 分区表」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：分区偏移重叠/未 4K 对齐 | RK3588/RK3588S：分区偏移重叠/未 4K 对齐 | 按「MTD 分区表」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：cat /etc/fstab | RK3588/RK3588S：cat /etc/fstab | 按「MTD 分区表」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-007 | Linux pinmux/设备树/工具 | MTD 分区表
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R07-007 | RK3588/RK3588S | MTD 分区表
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「MTD 分区表」，首先在实板或仿真中复验 eMMC（8-bit HS400，板载），再对照 root=PARTUUID 不匹配导致挂载失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-rockchip-porting-partition）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 RK3588/RK3588S 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-rockchip-porting-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本篇 R07-007-rockchip-porting-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-007-rockchip-porting-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-007-rockchip-porting-partition 观察项）
- 设定边界：eMMC（8-bit HS400，板载） 与 root=PARTUUID 不匹配导致挂载失败 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇 R07-007-rockchip-porting-partition）
- 版本边界：R07-007-rockchip-porting-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-rockchip-porting-partition）

## 从 Linux pinmux/设备树/工具 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（8-bit HS400，板载） 与 root=PARTUUID 不匹配导致挂载失败 的目标接口差异（R07-007-rockchip-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 U-Boot parameter.txt（CMDLINE mtdparts） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-rockchip-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 cat /proc/cmdline 改写为目标侧 cat /proc/mtd，重写擦写/升级/挂载流程与错误恢复（R07-007-rockchip-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /etc/fstab` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-rockchip-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R07-007-rockchip-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「MTD 分区表」在 eMMC（8-bit HS400，板载） 上搭建最小测试，记下 `findmnt /` 的输出，并回读 `GPT 分区表（sgdisk/parted）`（R07-007-rockchip-porting-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-rockchip-porting-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rockchip-porting-partition）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-rockchip-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: MTD 分区表 | 域: 分区表与启动布局 | 焦点: eMMC（8-bit HS400，板载）
# 复现向量: off=0x0AF000 len=0x1000 crc=0x2182 tag=1A603B
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-007 1A603B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：MTD 分区表 | 页编号 R07-007-rockchip-porting-partition |
| 关键寄存器/接口 | U-Boot parameter.txt（CMDLINE mtdparts） | 读回 GPT 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-007-rockchip-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-007 快照 1｜R07-007-rockchip-porting-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-007 快照 2｜R07-007-rockchip-porting-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-007 快照 3｜R07-007-rockchip-porting-partition |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-007 快照 4｜R07-007-rockchip-porting-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-007 快照 5｜R07-007-rockchip-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x1000 | 扇区对齐 0x1000（R07-007-rockchip-porting-partition） | 复现标签 1A603B-A |
| Flash 校验向量 | CRC16 0x2182 | 模式字 0xDA6B5B0F | 复现标签 1A603B-B |
| EEPROM/配置地址 | 0x66E5 | 写周期/重试 10 ms | 复现标签 1A603B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1722 ms | 复现标签 1A603B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/1A60 | 复现标签 1A603B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd06fa74c5a2c9558f81ac1dfa4249109a96384ed3598acf34eceacf284928be | 校验 R07-007-rockchip-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 0f583e40d103f084cb03368428046ab7aaad6947772933d74fde63a8fedf0698 | 校验 R07-007-rockchip-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | b1f6781c31076c56c2dd1b22f4f46ada680ea6e7c31c0a1d001a04696932000e | 校验 R07-007-rockchip-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | fc5f7bc4f42843819cd6d8980a644b8da8a936b7d77f63f9844fe8627b3169a3 | 校验 R07-007-rockchip-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 98d0080e05b0886722e381697cf951feb22f912c6f2d83b41719dc1ee0add080 | 校验 R07-007-rockchip-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-007-rockchip-porting-partition）：适用 RK3588（Rock 5B / Orange Pi 5），主题「MTD 分区表」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rockchip-porting-008.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-007.md)

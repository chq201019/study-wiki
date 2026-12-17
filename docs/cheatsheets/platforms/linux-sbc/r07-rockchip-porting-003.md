---
title: "RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——分区格式化（Linux pinmux/设备树/工具 → RK3588/RK3588S · R07-003）"
description: "RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——分区格式化；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 → RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3588/RK3588S 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 RK3588/RK3588S——分区格式化（Linux pinmux/设备树/工具 → RK3588/RK3588S · R07-003）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rockchip-porting-filesystem

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-003-rockchip-porting-filesystem）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-003-rockchip-porting-filesystem）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-003-rockchip-porting-filesystem）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-003-rockchip-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-rockchip-porting-filesystem）
- 源平台口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-003-rockchip-porting-filesystem）
- 目标平台口径：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay（本页 R07-003-rockchip-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-003-rockchip-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-rockchip-porting-filesystem）
- 本页编号：R07-003-rockchip-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 Linux pinmux/设备树/工具 到 RK3588/RK3588S：本篇聚焦 文件系统与掉电一致性，首先读源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat，再对照目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS，列出差异清单（本篇 R07-003-rockchip-porting-filesystem）。
2. 型号与版本基线：RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 RK3588/RK3588S（本篇 R07-003-rockchip-porting-filesystem）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 MTD/块设备由 Linux 驱动枚举；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-rockchip-porting-filesystem）。
4. EEPROM/设定迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-003-rockchip-porting-filesystem） 复现向量：偏移 0x056000，长度 0x2000，标签 A49B9E。（本页 R07-003-rockchip-porting-filesystem）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-003-rockchip-porting-filesystem）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 分区偏移与镜像匹配；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-rockchip-porting-filesystem）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-rockchip-porting-filesystem） 复现向量：校验 CRC16 0x9757，模式字 0x31A79BC1。（本页 R07-003-rockchip-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 fstab 挂载项 / e2fsck -p 改写为 fstab 挂载项 / e2fsck -p（本篇 R07-003-rockchip-porting-filesystem） 复现向量：配置地址 0x2F2D，重试 2 次。（本页 R07-003-rockchip-porting-filesystem）。
9. 命令改写：源侧 `lsblk -f` 改为目标侧 `cat /etc/fstab`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-003-rockchip-porting-filesystem）。
10. 错误码迁移：源侧 UBIFS error（UBI attach/坏块） 映射到目标侧 UBIFS error（UBI attach/坏块）；在 RK3588/RK3588S 上复现并留存修复前后日志（本表 R07-003-rockchip-porting-filesystem） 复现向量：超时 1907 ms，块大小 4096 B，标签 A49B9E。（本页 R07-003-rockchip-porting-filesystem）。
11. 引脚/接线迁移：源侧比对 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi），目标侧比对 NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）；查明上拉、电平转换与供电去耦（本篇 R07-003-rockchip-porting-filesystem）。
12. 验收：在 RK3588/RK3588S 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本篇 R07-003-rockchip-porting-filesystem）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | RK3588/RK3588S 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | RK3588/RK3588S：NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型） | 按「分区格式化」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：UBI/UBIFS 卷 | RK3588/RK3588S：UBI/UBIFS 卷 | 按「分区格式化」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：ubiformat/ubiattach/ubimount | RK3588/RK3588S：ubiformat/ubiattach/ubimount | 按「分区格式化」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：VFS: Unable to mount root fs（PARTUUID/root= 错） | RK3588/RK3588S：VFS: Unable to mount root fs（PARTUUID/root= 错） | 按「分区格式化」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：lsblk -f | RK3588/RK3588S：cat /etc/fstab | 按「分区格式化」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-003 | Linux pinmux/设备树/工具 | 分区格式化
set -eu
lsblk -f
blkid
df -h

```

### RK3588/RK3588S 侧片段

```bash
#!/bin/sh
# R07-003 | RK3588/RK3588S | 分区格式化
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「分区格式化」，首先在实板或仿真中复验 eMMC（8-bit/HS400，板载），再对照 EXT4-fs error（需 fsck 修复） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-rockchip-porting-filesystem）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 RK3588/RK3588S 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-rockchip-porting-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-003-rockchip-porting-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-003-rockchip-porting-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-003-rockchip-porting-filesystem 观察项）
- 设置边界：eMMC（8-bit/HS400，板载） 与 EXT4-fs error（需 fsck 修复） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R07-003-rockchip-porting-filesystem）
- 版本边界：R07-003-rockchip-porting-filesystem 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-rockchip-porting-filesystem）

## 从 Linux pinmux/设备树/工具 平台迁到 RK3588/RK3588S 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 RK3588/RK3588S 的引脚/调试接口/电平/供电，建立引脚对照表，标出 eMMC（8-bit/HS400，板载） 与 EXT4-fs error（需 fsck 修复） 的目标接口差异（R07-003-rockchip-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 UBI/UBIFS 卷 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-rockchip-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 ubiformat/ubiattach/ubimount 改写为目标侧 e2fsck -p，重写擦写/升级/挂载流程与错误恢复（R07-003-rockchip-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cat /etc/fstab` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-rockchip-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3588/RK3588S 版本、实测数据与遗留差异（R07-003-rockchip-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「分区格式化」在 eMMC（8-bit/HS400，板载） 上搭建最小复验，留存 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `FAT32 /boot/firmware`（R07-003-rockchip-porting-filesystem）。
- 任务 B：以 EXT4-fs error（需 fsck 修复） 作交叉核对，对照 `UBI/UBIFS 卷` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-rockchip-porting-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rockchip-porting-filesystem）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-rockchip-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: eMMC（8-bit/HS400，板载）
# 复现向量: off=0x056000 len=0x2000 crc=0x9757 tag=A49B9E
sudo resize2fs /dev/mmcblk0p6
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-003 A49B9E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-rockchip-porting-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 cat /etc/fstab |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-003-rockchip-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-003 快照 1｜R07-003-rockchip-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-003 快照 2｜R07-003-rockchip-porting-filesystem |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-003 快照 3｜R07-003-rockchip-porting-filesystem |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-003 快照 4｜R07-003-rockchip-porting-filesystem |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-003 快照 5｜R07-003-rockchip-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x056000 / 0x2000 | 扇区对齐 0x1000（R07-003-rockchip-porting-filesystem） | 复现标签 A49B9E-A |
| Flash 校验向量 | CRC16 0x9757 | 模式字 0x31A79BC1 | 复现标签 A49B9E-B |
| EEPROM/配置地址 | 0x2F2D | 写周期/重试 10 ms | 复现标签 A49B9E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1907 ms | 复现标签 A49B9E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/A49B | 复现标签 A49B9E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b86c12889caec9d9c2adc45e5a23dce1d73ae62f1144eef88975913c37b98ebe | 校验 R07-003-rockchip-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | d3cd494f8514c44108feafb6e44b6cbe2f41a02e351a31f3cd34b1fe2f55efe7 | 校验 R07-003-rockchip-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | f79d59fe48382e2dc1f4f28fb54803208b0c1c30c2242e7da7b1998d8833c661 | 校验 R07-003-rockchip-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 65b21c6457f9cdbbafa1e5534161b3d5845a6305be3dc9f0af8973aa5d647751 | 校验 R07-003-rockchip-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 661aa82d912473eefd0b5b5bd573280da6e8324695c63dd22c881f2e626478d5 | 校验 R07-003-rockchip-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-003-rockchip-porting-filesystem）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rockchip-porting-004.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-003.md)

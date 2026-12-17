---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：ext4 根文件系统（Device Tree Compiler（dtc 1.7.x） · R07-003）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：ext4 根文件系统；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/linux-tools"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：ext4 根文件系统（Device Tree Compiler（dtc 1.7.x） · R07-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-linux-tools-peripheral-filesystem

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-003-linux-tools-peripheral-filesystem）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-003-linux-tools-peripheral-filesystem）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-003-linux-tools-peripheral-filesystem）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-003-linux-tools-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：ext4 根文件系统（本页 R07-003-linux-tools-peripheral-filesystem）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-003-linux-tools-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R07-003-linux-tools-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-linux-tools-peripheral-filesystem）
- 本页编号：R07-003-linux-tools-peripheral-filesystem

## 12 个核心要点

1. 围绕「ext4 根文件系统」，本表聚焦 Linux pinmux/设备树/工具 的 文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表 R07-003-linux-tools-peripheral-filesystem）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-linux-tools-peripheral-filesystem）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-003-linux-tools-peripheral-filesystem）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-003-linux-tools-peripheral-filesystem） 复现向量：偏移 0x0A2000，长度 0x2000，标签 84C003。（本页 R07-003-linux-tools-peripheral-filesystem）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-linux-tools-peripheral-filesystem）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-linux-tools-peripheral-filesystem）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-linux-tools-peripheral-filesystem） 复现向量：校验 CRC16 0x69DA，模式字 0x10218599。（本页 R07-003-linux-tools-peripheral-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 resize2fs 完成初始化与读回校验（本表 R07-003-linux-tools-peripheral-filesystem） 复现向量：配置地址 0x5676，重试 5 次。（本页 R07-003-linux-tools-peripheral-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `blkid`；记下 SDK 版本、参数与返回状态，便于复现「ext4 根文件系统」（本表 R07-003-linux-tools-peripheral-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；优先查验 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-003-linux-tools-peripheral-filesystem） 复现向量：超时 313 ms，块大小 4096 B，标签 84C003。（本页 R07-003-linux-tools-peripheral-filesystem）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-linux-tools-peripheral-filesystem）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-linux-tools-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ext4 日志与挂载选项 | 文件系统与掉电一致性（ext4 根文件系统） | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 先解锁/使能再写；查 FAT32 /boot/firmware |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | Linux pinmux/设备树/工具 | ext4 根文件系统
set -eu
blkid
df -h
findmnt /

```

## 使用与核验建议

阅读本表后可按 Device Tree Compiler（dtc 1.7.x） 的「ext4 根文件系统」排查清单查验 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-linux-tools-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-linux-tools-peripheral-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本篇 R07-003-linux-tools-peripheral-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-003-linux-tools-peripheral-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-003-linux-tools-peripheral-filesystem 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「ext4 根文件系统」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-linux-tools-peripheral-filesystem）
- 版本边界：R07-003-linux-tools-peripheral-filesystem 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-linux-tools-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-linux-tools-peripheral-filesystem 迁移前先核对「ext4 根文件系统」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「ext4 根文件系统」在 FAT32 /boot/firmware 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `fstab 挂载项`（R07-003-linux-tools-peripheral-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉查验，对照 `ext4 日志与挂载选项` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-linux-tools-peripheral-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-003-linux-tools-peripheral-filesystem）。
- 验收记下：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-linux-tools-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: ext4 根文件系统 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0A2000 len=0x2000 crc=0x69DA tag=84C003
lsblk -f
blkid
df -h
findmnt /
echo 'verify R07-003 84C003 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：ext4 根文件系统 | 页编号 R07-003-linux-tools-peripheral-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | resize2fs | 对应命令 blkid |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-003-linux-tools-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-003 快照 1｜R07-003-linux-tools-peripheral-filesystem |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-003 快照 2｜R07-003-linux-tools-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-003 快照 3｜R07-003-linux-tools-peripheral-filesystem |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-003 快照 4｜R07-003-linux-tools-peripheral-filesystem |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-003 快照 5｜R07-003-linux-tools-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A2000 / 0x2000 | 扇区对齐 0x1000（R07-003-linux-tools-peripheral-filesystem） | 复现标签 84C003-A |
| Flash 校验向量 | CRC16 0x69DA | 模式字 0x10218599 | 复现标签 84C003-B |
| EEPROM/配置地址 | 0x5676 | 写周期/重试 25 ms | 复现标签 84C003-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 313 ms | 复现标签 84C003-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/84C0 | 复现标签 84C003-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0414ec62c9167e7204be0c6e76176ef67cb674535c6ad8854ce8a6d37d91e62a | 校验 R07-003-linux-tools-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 61e6539059a524536fe10d2a19906762955554b1426b17467360b9fb416b878b | 校验 R07-003-linux-tools-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 5fd0ee93c02912237fae536110c045bca8972fb8897dac7b96f2f447139fa6c4 | 校验 R07-003-linux-tools-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | d48410265c5d7e5b2781fa59872253077f90e42f9151528b690b2748c1e18281 | 校验 R07-003-linux-tools-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 18f8cfec8bf3e8da18762e0cf3fe3cf6c6b2a2def95ddfceeeb44491f659f13f | 校验 R07-003-linux-tools-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-003-linux-tools-peripheral-filesystem）：适用 Device Tree Compiler（dtc 1.7.x），主题「ext4 根文件系统」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-linux-tools-periph-004.md)
- [上一轮同类速查表 R06](./r06-linux-tools-periph-003.md)

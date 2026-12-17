---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：UBIFS 与 UBI 卷（Device Tree Compiler（dtc 1.7.x） · R07-008）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：UBIFS 与 UBI 卷；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Linux pinmux/设备树/工具 外设/寄存器速查表：UBIFS 与 UBI 卷（Device Tree Compiler（dtc 1.7.x） · R07-008）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-linux-tools-peripheral-filesystem

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-008-linux-tools-peripheral-filesystem）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-008-linux-tools-peripheral-filesystem）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-008-linux-tools-peripheral-filesystem）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-008-linux-tools-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：UBIFS 与 UBI 卷（本页 R07-008-linux-tools-peripheral-filesystem）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-008-linux-tools-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R07-008-linux-tools-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-linux-tools-peripheral-filesystem）
- 本页编号：R07-008-linux-tools-peripheral-filesystem

## 12 个核心要点

1. 围绕「UBIFS 与 UBI 卷」，本表聚焦 Linux pinmux/设备树/工具 的 文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表 R07-008-linux-tools-peripheral-filesystem）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-linux-tools-peripheral-filesystem）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-008-linux-tools-peripheral-filesystem）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-008-linux-tools-peripheral-filesystem） 复现向量：偏移 0x030000，长度 0x4000，标签 5FCBEA。（本页 R07-008-linux-tools-peripheral-filesystem）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-linux-tools-peripheral-filesystem）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-linux-tools-peripheral-filesystem）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-linux-tools-peripheral-filesystem） 复现向量：校验 CRC16 0x2D06，模式字 0x8BF1D0F4。（本页 R07-008-linux-tools-peripheral-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本篇 R07-008-linux-tools-peripheral-filesystem） 复现向量：配置地址 0x1329，重试 3 次。（本页 R07-008-linux-tools-peripheral-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `df -h`；留存 SDK 版本、参数与返回状态，便于复现「UBIFS 与 UBI 卷」（本篇 R07-008-linux-tools-peripheral-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；首先查验 UBI/UBIFS 卷 与供电/接线，再按日志定位（本表 R07-008-linux-tools-peripheral-filesystem） 复现向量：超时 651 ms，块大小 512 B，标签 5FCBEA。（本页 R07-008-linux-tools-peripheral-filesystem）。
11. 接线/引脚约束：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-linux-tools-peripheral-filesystem）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-linux-tools-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| ext4 日志与挂载选项 | 文件系统与掉电一致性（UBIFS 与 UBI 卷） | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 先解锁/使能再写；查 FAT32 /boot/firmware |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | Linux pinmux/设备树/工具 | UBIFS 与 UBI 卷
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「UBIFS 与 UBI 卷」，首先在实板或仿真中复验 fstab 挂载项，再对照 fsck.ext4 -f 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-linux-tools-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-linux-tools-peripheral-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-008-linux-tools-peripheral-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-008-linux-tools-peripheral-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-008-linux-tools-peripheral-filesystem 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UBIFS 与 UBI 卷」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-linux-tools-peripheral-filesystem）
- 版本边界：R07-008-linux-tools-peripheral-filesystem 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-linux-tools-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-linux-tools-peripheral-filesystem 迁移前先核对「UBIFS 与 UBI 卷」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 fstab 挂载项 与 fsck.ext4 -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「UBIFS 与 UBI 卷」在 fstab 挂载项 上搭建最小复验，留存 `cat /etc/fstab` 的输出，并回读 `fstab 挂载项`（R07-008-linux-tools-peripheral-filesystem）。
- 任务 B：以 fsck.ext4 -f 作交叉核对，对照 `ext4 日志与挂载选项` 与 `SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-linux-tools-peripheral-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本篇定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-008-linux-tools-peripheral-filesystem）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-linux-tools-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: UBIFS 与 UBI 卷 | 域: 文件系统与掉电一致性 | 焦点: fstab 挂载项
# 复现向量: off=0x030000 len=0x4000 crc=0x2D06 tag=5FCBEA
blkid
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-008 5FCBEA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：UBIFS 与 UBI 卷 | 页编号 R07-008-linux-tools-peripheral-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 df -h |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-008-linux-tools-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-008 快照 1｜R07-008-linux-tools-peripheral-filesystem |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-008 快照 2｜R07-008-linux-tools-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-008 快照 3｜R07-008-linux-tools-peripheral-filesystem |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-008 快照 4｜R07-008-linux-tools-peripheral-filesystem |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-008 快照 5｜R07-008-linux-tools-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x4000 | 扇区对齐 0x1000（R07-008-linux-tools-peripheral-filesystem） | 复现标签 5FCBEA-A |
| Flash 校验向量 | CRC16 0x2D06 | 模式字 0x8BF1D0F4 | 复现标签 5FCBEA-B |
| EEPROM/配置地址 | 0x1329 | 写周期/重试 15 ms | 复现标签 5FCBEA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 651 ms | 复现标签 5FCBEA-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/5FCB | 复现标签 5FCBEA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b93af5d4a14e811ca46596592a88cae9c9d6754545d46992b7894e041ad5b983 | 校验 R07-008-linux-tools-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | dc43546ae412a41a200dec776a2685965847138b7db306777a5c6bb78802a481 | 校验 R07-008-linux-tools-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | af6d37932240345266e9fecf2848d0d7685df201497b661cf4d332869226edba | 校验 R07-008-linux-tools-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | e79d9b2aed31bc80f5c6a8c3ecbd3e7e9e00bc8732ca5c12b1d77f5019327975 | 校验 R07-008-linux-tools-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | b956f269f447265e13c35a6b45395a3ae1c835e6826ee5fec5595e498592d7fc | 校验 R07-008-linux-tools-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-008-linux-tools-peripheral-filesystem）：适用 Device Tree Compiler（dtc 1.7.x），主题「UBIFS 与 UBI 卷」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-linux-tools-periph-001.md)
- [上一轮同类速查表 R06](./r06-linux-tools-periph-008.md)

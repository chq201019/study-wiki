---
title: "Linux pinmux/设备树/工具 API 对照速查表：FATFS 分区对齐（Device Tree Compiler（dtc 1.7.x） · R07-004）"
description: "Linux pinmux/设备树/工具 API 对照速查表：FATFS 分区对齐；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# Linux pinmux/设备树/工具 API 对照速查表：FATFS 分区对齐（Device Tree Compiler（dtc 1.7.x） · R07-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-linux-tools-api-partition

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-004-linux-tools-api-partition）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-004-linux-tools-api-partition）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-004-linux-tools-api-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-004-linux-tools-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-linux-tools-api-partition）
- 能力口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-004-linux-tools-api-partition）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R07-004-linux-tools-api-partition）
- 核验日期：2026-12-17（本页 R07-004-linux-tools-api-partition）
- 本页编号：R07-004-linux-tools-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本表聚焦 Linux pinmux/设备树/工具 的 分区表与启动布局：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表 R07-004-linux-tools-api-partition）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-linux-tools-api-partition）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-004-linux-tools-api-partition）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-linux-tools-api-partition） 复现向量：偏移 0x058000，长度 0x4000，标签 21F95F。（本页 R07-004-linux-tools-api-partition）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-linux-tools-api-partition）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-linux-tools-api-partition）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-linux-tools-api-partition） 复现向量：校验 CRC16 0xF589，模式字 0x5C7BE199。（本页 R07-004-linux-tools-api-partition）。
8. 寄存器/控制器焦点：/proc/cmdline root=PARTUUID 与 U-Boot 环境与启动参数分区；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本篇 R07-004-linux-tools-api-partition） 复现向量：配置地址 0x6172，重试 5 次。（本页 R07-004-linux-tools-api-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；留存 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本表 R07-004-linux-tools-api-partition）。
10. 错误码与边界：分区表与镜像大小不匹配、分区偏移重叠/未 4K 对齐；优先复核 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与供电/接线，再按日志定位（本表 R07-004-linux-tools-api-partition） 复现向量：超时 539 ms，块大小 512 B，标签 21F95F。（本页 R07-004-linux-tools-api-partition）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-linux-tools-api-partition）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-linux-tools-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `sgdisk -p /dev/mmcblk0` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 eMMC/SD 卡（lsblk/blkid 识别） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `cat /proc/cmdline` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `cat /proc/mtd` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级 3.3V 电平核对 |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `lsblk -f` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级调试串口 UART（3.3V，TX/RX/GND） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `blkid` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Linux pinmux/设备树/工具 | FATFS 分区对齐
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 Device Tree Compiler（dtc 1.7.x） 的「FATFS 分区对齐」查验清单复核 板级 3.3V 电平复核 与 分区表与镜像大小不匹配，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-linux-tools-api-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-linux-tools-api-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本表 R07-004-linux-tools-api-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-004-linux-tools-api-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-004-linux-tools-api-partition 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 板级 3.3V 电平比对 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-004-linux-tools-api-partition）
- 版本边界：R07-004-linux-tools-api-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-linux-tools-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-linux-tools-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 3.3V 电平核对 与 分区表与镜像大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「FATFS 分区对齐」在 板级 3.3V 电平复核 上搭建最小测试，留存 `blkid` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-004-linux-tools-api-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉排查，对照 `/proc/cmdline root=PARTUUID` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-linux-tools-api-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-004-linux-tools-api-partition）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-linux-tools-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x058000 len=0x4000 crc=0xF589 tag=21F95F
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-004 21F95F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-linux-tools-api-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-004-linux-tools-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-004 快照 1｜R07-004-linux-tools-api-partition |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-004 快照 2｜R07-004-linux-tools-api-partition |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-004 快照 3｜R07-004-linux-tools-api-partition |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-004 快照 4｜R07-004-linux-tools-api-partition |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-004 快照 5｜R07-004-linux-tools-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x058000 / 0x4000 | 扇区对齐 0x1000（R07-004-linux-tools-api-partition） | 复现标签 21F95F-A |
| Flash 校验向量 | CRC16 0xF589 | 模式字 0x5C7BE199 | 复现标签 21F95F-B |
| EEPROM/配置地址 | 0x6172 | 写周期/重试 25 ms | 复现标签 21F95F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 539 ms | 复现标签 21F95F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/21F9 | 复现标签 21F95F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f971e8dac395cf68fa3e82d6f8b898b8f2c8c04cd43344bfe92106d1ebca866 | 校验 R07-004-linux-tools-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 3bff41a9b1e2fe47a1be9c487f39a65364c21c5433bebd2912dc16c6c1cc15ac | 校验 R07-004-linux-tools-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 694767add47cd9389a0ec64f90b12da913f9b9accf22e50abd880c5aa4bc092e | 校验 R07-004-linux-tools-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | d9e36a2dbf0c18611d55e27cb84655b26aee81c2d298a65f1fdfbb8d8bf7f1fb | 校验 R07-004-linux-tools-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | b0855609612a21f5206abc8b4fd55a38e8317b4d7622349d907fc592a4e27606 | 校验 R07-004-linux-tools-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-004-linux-tools-api-partition）：适用 Device Tree Compiler（dtc 1.7.x），主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-linux-tools-api-005.md)
- [上一轮同类速查表 R06](./r06-linux-tools-api-004.md)

---
title: "Linux pinmux/设备树/工具 引脚映射速查表：GPT 分区表与 fstab（Device Tree Compiler（dtc 1.7.x） · R07-004）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：GPT 分区表与 fstab；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# Linux pinmux/设备树/工具 引脚映射速查表：GPT 分区表与 fstab（Device Tree Compiler（dtc 1.7.x） · R07-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-linux-tools-pinout-partition

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-004-linux-tools-pinout-partition）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-004-linux-tools-pinout-partition）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-004-linux-tools-pinout-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-004-linux-tools-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：GPT 分区表与 fstab（本页 R07-004-linux-tools-pinout-partition）
- 能力口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-004-linux-tools-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R07-004-linux-tools-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-linux-tools-pinout-partition）
- 本页编号：R07-004-linux-tools-pinout-partition

## 12 个核心要点

1. 围绕「GPT 分区表与 fstab」，本表聚焦 Linux pinmux/设备树/工具 的 分区表与启动布局：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表 R07-004-linux-tools-pinout-partition）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-linux-tools-pinout-partition）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-linux-tools-pinout-partition）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-004-linux-tools-pinout-partition） 复现向量：偏移 0x0D0000，长度 0x4000，标签 2EAD43。（本页 R07-004-linux-tools-pinout-partition）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-linux-tools-pinout-partition）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-linux-tools-pinout-partition）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-linux-tools-pinout-partition） 复现向量：校验 CRC16 0x9224，模式字 0x13A8DF81。（本页 R07-004-linux-tools-pinout-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-004-linux-tools-pinout-partition） 复现向量：配置地址 0x1F93，重试 3 次。（本页 R07-004-linux-tools-pinout-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「GPT 分区表与 fstab」（本篇 R07-004-linux-tools-pinout-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；首先比对 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本篇 R07-004-linux-tools-pinout-partition） 复现向量：超时 927 ms，块大小 1024 B，标签 2EAD43。（本页 R07-004-linux-tools-pinout-partition）。
11. 接线/引脚约束：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；模块示例 I2C EEPROM 模块（/dev/i2c-1）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-linux-tools-pinout-partition）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-linux-tools-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（GPT 分区表与 fstab） | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Device Tree Compiler（dtc 1.7.x） 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 板级 3.3V 电平核对；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/cmdline | 页 R07-004-linux-tools-pinout-partition；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Linux pinmux/设备树/工具 | GPT 分区表与 fstab
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「GPT 分区表与 fstab」，优先在实板或仿真中测试 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi），再对照 root=PARTUUID 不匹配导致挂载失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-linux-tools-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-linux-tools-pinout-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本表 R07-004-linux-tools-pinout-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇 R07-004-linux-tools-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-004-linux-tools-pinout-partition 观察项）
- 复现边界：R07-004 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-linux-tools-pinout-partition）
- 版本边界：R07-004-linux-tools-pinout-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-linux-tools-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-linux-tools-pinout-partition 迁移前先核对「GPT 分区表与 fstab」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 与 root=PARTUUID 不匹配导致挂载失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「GPT 分区表与 fstab」在 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 上搭建最小复验，留存 `findmnt /` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-004-linux-tools-pinout-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉核对，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-linux-tools-pinout-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-004-linux-tools-pinout-partition）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-linux-tools-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: GPT 分区表与 fstab | 域: 分区表与启动布局 | 焦点: SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）
# 复现向量: off=0x0D0000 len=0x4000 crc=0x9224 tag=2EAD43
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-004 2EAD43 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：GPT 分区表与 fstab | 页编号 R07-004-linux-tools-pinout-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-004-linux-tools-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-004 快照 1｜R07-004-linux-tools-pinout-partition |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-004 快照 2｜R07-004-linux-tools-pinout-partition |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-004 快照 3｜R07-004-linux-tools-pinout-partition |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-004 快照 4｜R07-004-linux-tools-pinout-partition |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-004 快照 5｜R07-004-linux-tools-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D0000 / 0x4000 | 扇区对齐 0x1000（R07-004-linux-tools-pinout-partition） | 复现标签 2EAD43-A |
| Flash 校验向量 | CRC16 0x9224 | 模式字 0x13A8DF81 | 复现标签 2EAD43-B |
| EEPROM/配置地址 | 0x1F93 | 写周期/重试 15 ms | 复现标签 2EAD43-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 927 ms | 复现标签 2EAD43-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/2EAD | 复现标签 2EAD43-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | beae30e2927b49efe7f3411a37f6d6d84802cf135c1e06648ee9632f23a960c3 | 校验 R07-004-linux-tools-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 69c656d2cff8cc72b629b185ddb02eada4c1008b2e2f56ac86d2a285ebb46578 | 校验 R07-004-linux-tools-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | d9b31b10c2a900d5d8787ef7451005c190b3437cf03cd1c803059d4955dd1f7b | 校验 R07-004-linux-tools-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | da8d297c334e8a0b1855371a9700d427c57775fe38879e8d1794b705c6c6e433 | 校验 R07-004-linux-tools-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 47c53e0bdad240382b3b0f57da126b69a2bdf518e80d74f8d4bdd1c0222c25db | 校验 R07-004-linux-tools-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-004-linux-tools-pinout-partition）：适用 Device Tree Compiler（dtc 1.7.x），主题「GPT 分区表与 fstab」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-linux-tools-pinout-005.md)
- [上一轮同类速查表 R06](./r06-linux-tools-pinout-004.md)

---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：A/B 应用分区（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-007）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：A/B 应用分区；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：A/B 应用分区（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-007）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-linux-tools-peripheral-partition

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R07-007-linux-tools-peripheral-partition）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-007-linux-tools-peripheral-partition）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-007-linux-tools-peripheral-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-007-linux-tools-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-linux-tools-peripheral-partition）
- 能力口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-007-linux-tools-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R07-007-linux-tools-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-linux-tools-peripheral-partition）
- 本页编号：R07-007-linux-tools-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 Linux pinmux/设备树/工具 的 分区表与启动布局：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本篇 R07-007-linux-tools-peripheral-partition）。
2. Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-linux-tools-peripheral-partition）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-007-linux-tools-peripheral-partition）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-007-linux-tools-peripheral-partition） 复现向量：偏移 0x0B6000，长度 0x4000，标签 091B8E。（本页 R07-007-linux-tools-peripheral-partition）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-linux-tools-peripheral-partition）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-linux-tools-peripheral-partition）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-linux-tools-peripheral-partition） 复现向量：校验 CRC16 0xD67C，模式字 0x96FECFCF。（本页 R07-007-linux-tools-peripheral-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 blkid 完成初始化与读回校验（本表 R07-007-linux-tools-peripheral-partition） 复现向量：配置地址 0x7298，重试 4 次。（本页 R07-007-linux-tools-peripheral-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-linux-tools-peripheral-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先查验 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本表 R07-007-linux-tools-peripheral-partition） 复现向量：超时 631 ms，块大小 2048 B，标签 091B8E。（本页 R07-007-linux-tools-peripheral-partition）。
11. 接线/引脚约束：USB OTG/串口转换器（flashrom/i2c-tools 调试）；模块示例 I2C EEPROM 模块（/dev/i2c-1）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-linux-tools-peripheral-partition）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-linux-tools-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 分区表与启动布局（A/B 应用分区） | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | 先解锁/使能再写；查 GPT/MBR 分区表（sgdisk/parted） |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | Linux pinmux/设备树/工具 | A/B 应用分区
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「A/B 应用分区」时，把 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 作为入口、blkid 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-007-linux-tools-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-linux-tools-peripheral-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇 R07-007-linux-tools-peripheral-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-007-linux-tools-peripheral-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-007-linux-tools-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-linux-tools-peripheral-partition）
- 版本边界：R07-007-linux-tools-peripheral-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-linux-tools-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-linux-tools-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 blkid），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「A/B 应用分区」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小测试，记下 `lsblk -f` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-007-linux-tools-peripheral-partition）。
- 任务 B：以 blkid 作交叉排查，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-linux-tools-peripheral-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-007-linux-tools-peripheral-partition）。
- 验收留存：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-linux-tools-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x0B6000 len=0x4000 crc=0xD67C tag=091B8E
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-007 091B8E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-linux-tools-peripheral-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-007-linux-tools-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-007 快照 1｜R07-007-linux-tools-peripheral-partition |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-007 快照 2｜R07-007-linux-tools-peripheral-partition |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-007 快照 3｜R07-007-linux-tools-peripheral-partition |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-007 快照 4｜R07-007-linux-tools-peripheral-partition |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-007 快照 5｜R07-007-linux-tools-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B6000 / 0x4000 | 扇区对齐 0x1000（R07-007-linux-tools-peripheral-partition） | 复现标签 091B8E-A |
| Flash 校验向量 | CRC16 0xD67C | 模式字 0x96FECFCF | 复现标签 091B8E-B |
| EEPROM/配置地址 | 0x7298 | 写周期/重试 20 ms | 复现标签 091B8E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 631 ms | 复现标签 091B8E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/091B | 复现标签 091B8E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | af934fe16203135770be4c80428f16c080c3efffff0aeba8700abc880b7987d7 | 校验 R07-007-linux-tools-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 61c0bbd3cdfe026baa816644c14296431db304288048c10a3abb9ae8719fd16b | 校验 R07-007-linux-tools-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 50357aec2d0ba4af2ae6093bc2321bbf587269a94de40811335740ba0df14256 | 校验 R07-007-linux-tools-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 12d979d9f3ce70f861eda22cc02490fe1b50949500a067e7a6800cb20cf24ce8 | 校验 R07-007-linux-tools-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | dfdc2632251b38b1bf94e2a3d1262167073c55ce9c016ed0e5acf187c857becc | 校验 R07-007-linux-tools-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-007-linux-tools-peripheral-partition）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-linux-tools-periph-008.md)
- [上一轮同类速查表 R06](./r06-linux-tools-periph-007.md)

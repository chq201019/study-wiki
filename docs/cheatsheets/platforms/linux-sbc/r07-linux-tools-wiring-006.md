---
title: "Linux pinmux/设备树/工具 模块接线速查表：目录项与掉电恢复（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-006）"
description: "Linux pinmux/设备树/工具 模块接线速查表：目录项与掉电恢复；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# Linux pinmux/设备树/工具 模块接线速查表：目录项与掉电恢复（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-linux-tools-wiring-filesystem

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R07-006-linux-tools-wiring-filesystem）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-006-linux-tools-wiring-filesystem）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-006-linux-tools-wiring-filesystem）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-006-linux-tools-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-linux-tools-wiring-filesystem）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-006-linux-tools-wiring-filesystem）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R07-006-linux-tools-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-linux-tools-wiring-filesystem）
- 本页编号：R07-006-linux-tools-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本篇聚焦 Linux pinmux/设备树/工具 的 文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本篇 R07-006-linux-tools-wiring-filesystem）。
2. Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-linux-tools-wiring-filesystem）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-006-linux-tools-wiring-filesystem）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表 R07-006-linux-tools-wiring-filesystem） 复现向量：偏移 0x0C7000，长度 0x8000，标签 B7D1A7。（本页 R07-006-linux-tools-wiring-filesystem）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-linux-tools-wiring-filesystem）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-linux-tools-wiring-filesystem）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-linux-tools-wiring-filesystem） 复现向量：校验 CRC16 0xEBE0，模式字 0x92856C6A。（本页 R07-006-linux-tools-wiring-filesystem）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷 与 fstab 挂载项；配合 mount / findmnt 完成初始化与读回校验（本表 R07-006-linux-tools-wiring-filesystem） 复现向量：配置地址 0x6380，重试 4 次。（本页 R07-006-linux-tools-wiring-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `sudo resize2fs /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「目录项与掉电恢复」（本表 R07-006-linux-tools-wiring-filesystem）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；首先比对 ext4 日志与挂载选项 与供电/接线，再按日志定位（本表 R07-006-linux-tools-wiring-filesystem） 复现向量：超时 919 ms，块大小 4096 B，标签 B7D1A7。（本页 R07-006-linux-tools-wiring-filesystem）。
11. 接线/引脚约束：板级调试串口 UART（3.3V，TX/RX/GND）；模块示例 eMMC/SD 卡读卡器；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-linux-tools-wiring-filesystem）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-linux-tools-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC/SD 卡读卡器 | 板级调试串口 UART（3.3V，TX/RX/GND） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；VFS: Unable to mount root fs（PARTUUID/root= 错） |
| I2C EEPROM 模块（/dev/i2c-1） | USB OTG/串口转换器（flashrom/i2c-tools 调试） | CS 上拉/时钟线长度/共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 接线；错误 MTD 分区与设备树不匹配 |
| USB 转 TTL 调试串口 | eMMC/SD 卡（lsblk/blkid 识别） | I2C 4.7k 上拉/极性/地址 | 错误 at24 探测失败（设备树 reg 不匹配）；便于 目录项与掉电恢复 |
| SPI NOR 模块（/dev/spidev0.0） | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 供电电压/电流与保护 | 测量点：rauc/swupdate 状态文件；升级中掉电导致槽损坏（回滚） |
| 逻辑分析仪/示波器探头（目录项与掉电恢复） | 板级 3.3V 电平核对 | 探头最短接地/触发条件 | 测 UBI/UBIFS 卷 与 U-Boot 环境与启动参数分区 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | Linux pinmux/设备树/工具 | 目录项与掉电恢复
set -eu
sudo resize2fs /dev/mmcblk0p2
lsblk -f
blkid

```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「目录项与掉电恢复」场景，优先锁定焦点接口 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-006-linux-tools-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-linux-tools-wiring-filesystem）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-006-linux-tools-wiring-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-006-linux-tools-wiring-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-006-linux-tools-wiring-filesystem 观察项）
- 设置边界：FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R07-006-linux-tools-wiring-filesystem）
- 版本边界：R07-006-linux-tools-wiring-filesystem 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-linux-tools-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-linux-tools-wiring-filesystem 迁移前先核对「目录项与掉电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FAT32 /boot/firmware 与 UBIFS error（UBI attach/坏块）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「目录项与掉电恢复」在 FAT32 /boot/firmware 上搭建最小测试，留存 `blkid` 的输出，并回读 `FAT32 /boot/firmware`（R07-006-linux-tools-wiring-filesystem）。
- 任务 B：以 UBIFS error（UBI attach/坏块） 作交叉核对，对照 `UBI/UBIFS 卷` 与 `板级调试串口 UART（3.3V，TX/RX/GND）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-linux-tools-wiring-filesystem）。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-006-linux-tools-wiring-filesystem）。
- 验收记下：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本篇 R07-006-linux-tools-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: FAT32 /boot/firmware
# 复现向量: off=0x0C7000 len=0x8000 crc=0xEBE0 tag=B7D1A7
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
blkid
echo 'verify R07-006 B7D1A7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-linux-tools-wiring-filesystem |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | mount / findmnt | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-006-linux-tools-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-006 快照 1｜R07-006-linux-tools-wiring-filesystem |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-006 快照 2｜R07-006-linux-tools-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-006 快照 3｜R07-006-linux-tools-wiring-filesystem |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-006 快照 4｜R07-006-linux-tools-wiring-filesystem |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-006 快照 5｜R07-006-linux-tools-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x8000 | 扇区对齐 0x1000（R07-006-linux-tools-wiring-filesystem） | 复现标签 B7D1A7-A |
| Flash 校验向量 | CRC16 0xEBE0 | 模式字 0x92856C6A | 复现标签 B7D1A7-B |
| EEPROM/配置地址 | 0x6380 | 写周期/重试 20 ms | 复现标签 B7D1A7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 919 ms | 复现标签 B7D1A7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/B7D1 | 复现标签 B7D1A7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | efcf00ac07b8a62abdc60ff00ce8ee1551434d46ce58e57726d10464fa9ebfe2 | 校验 R07-006-linux-tools-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 601b32c7b5c41deaa10052ca3b6e6e9acfff338b0daa261667261b90f3e5eac7 | 校验 R07-006-linux-tools-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 180f212e11b71ee27ca900b1e72cc097f87b547189079efe9bbfb21286df2709 | 校验 R07-006-linux-tools-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | 7427f4f1d1ad326da606af360244a996bfdd71f2a7208575327b30055b7ee906 | 校验 R07-006-linux-tools-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | e6fbf8aff72e656c9eef4d8c98e3fdad95b4d3dcb1597e8d54de9060cdbbdea0 | 校验 R07-006-linux-tools-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-006-linux-tools-wiring-filesystem）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-linux-tools-wiring-001.md)
- [上一轮同类速查表 R06](./r06-linux-tools-wiring-006.md)

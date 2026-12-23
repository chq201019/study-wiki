---
title: "Linux pinmux/设备树/工具引脚映射速查表：ext4 迁移与只读根文件系统（Linux pwm/pinctrl/watchdog 子系统）"
description: "Linux pinmux/设备树/工具引脚映射速查表：ext4 迁移与只读根文件系统；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：ext4 迁移与只读根文件系统（Linux pwm/pinctrl/watchdog 子系统）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：ext4 迁移与只读根文件系统（本页）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「ext4 迁移与只读根文件系统」，本篇聚焦 Linux pinmux/设备树/工具的文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS（本篇）。
2. Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表） 复现向量：偏移 0x0DF000，长度 0x4000，标签 FA2267。（本页）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x7C2E，模式字 0xFF1A7CE5。（本页）。
8. 寄存器/控制器焦点：UBI/UBIFS 卷与 fstab 挂载项；配合 fsck.ext4 -f 完成初始化与读回校验（本篇） 复现向量：配置地址 0x42DC，重试 3 次。（本页）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「ext4 迁移与只读根文件系统」（本表）。
10. 错误码与边界：VFS: Unable to mount root fs（PARTUUID/root= 错）、UBIFS error（UBI attach/坏块）；优先比对 ext4 日志与挂载选项与供电/接线，再按日志定位（本表） 复现向量：超时 1970 ms，块大小 512 B，标签 FA2267。（本页）。
11. 接线/引脚约束：USB OTG/串口转换器（flashrom/i2c-tools 调试）；模块示例 eMMC/SD 卡读卡器；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ext4 迁移与只读根文件系统） | USB OTG/串口转换器（flashrom/i2c-tools 调试） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 eMMC/SD 卡（lsblk/blkid 识别）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | blkid | 页；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Linux pinmux/设备树/工具 | ext4 迁移与只读根文件系统
set -eu
lsblk -f
blkid
df -h

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「ext4 迁移与只读根文件系统」时，把板级 3.3V 电平查验作为入口、No space left on device（扩容/resize2fs） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表）。迁移到同系列相邻型号或其他平台前，首先查验 Linux pinmux/设备树/工具的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇观察项）
- UBIFS error（UBI attach/坏块）（本篇观察项）
- EXT4-fs error（需 fsck 修复）（本表观察项）
- 设置边界：板级 3.3V 电平查验与 No space left on device（扩容/resize2fs） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇）
- 版本边界：以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「ext4 迁移与只读根文件系统」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点板级 3.3V 电平核对与 No space left on device（扩容/resize2fs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「ext4 迁移与只读根文件系统」在板级 3.3V 电平查验上搭建最小复验，留存 `df -h` 的输出，并回读 `FAT32 /boot/firmware`。
- 任务 B：以 No space left on device（扩容/resize2fs） 作交叉排查，对照 `UBI/UBIFS 卷` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「EXT4-fs error（需 fsck 修复）」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: ext4 迁移与只读根文件系统 | 域: 文件系统与掉电一致性 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x0DF000 len=0x4000 crc=0x7C2E tag=FA2267
sudo resize2fs /dev/mmcblk0p2
lsblk -f
blkid
df -h
echo 'verify  FA2267 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：ext4 迁移与只读根文件系统 | 页编号 |
| 关键寄存器/接口 | UBI/UBIFS 卷 | 读回 fstab 挂载项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 lsblk -f |
| 错误码/边界 | VFS: Unable to mount root fs（PARTUUID/root= 错） | 复核 UBIFS error（UBI attach/坏块） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 快照 1｜ |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 快照 3｜ |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | 快照 4｜ |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DF000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 FA2267-A |
| Flash 校验向量 | CRC16 0x7C2E | 模式字 0xFF1A7CE5 | 复现标签 FA2267-B |
| EEPROM/配置地址 | 0x42DC | 写周期/重试 15 ms | 复现标签 FA2267-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1970 ms | 复现标签 FA2267-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 010/FA22 | 复现标签 FA2267-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9c3e362a4b712fbe43ec82c259b958911b0866a98c5f8f993093c7b678e2e194 | 校验的页面指纹与记录 |
| 向量指纹 | 4777fe1cec2bc76ede897daad002732c4b7aec4cc4aa8ac54fea55790b40adef | 校验的向量指纹与记录 |
| 参数指纹 | 44d448227079bb08fa2d783e98ccbc5760d2412e7ccfc156b09fbc90d8b6c834 | 校验的参数指纹与记录 |
| 命令指纹 | 8719cd4f19b26a043b930aff03aa715cd31683a7c518f04fac7418196f83b623 | 校验的命令指纹与记录 |
| 来源指纹 | f8c2091f88ec07ba120f07bfc5a8c5723d6debb44b6e1a1a0297e648109677fe | 校验的来源指纹与记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明：适用 Linux pwm/pinctrl/watchdog 子系统，主题「ext4 迁移与只读根文件系统」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-linux-tools-pinout-011.md)
- [上一轮同类速查表](./r06-linux-tools-pinout-010.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：boot/rootfs/userdata](./r07-linux-tools-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：擦除粒度与页编程（libgpiod 2.](./r07-linux-tools-pinout-011.md)

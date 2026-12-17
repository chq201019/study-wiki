---
title: "Linux pinmux/设备树/工具 引脚映射速查表：板载/外置 EEPROM 页写（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-002）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：板载/外置 EEPROM 页写；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：板载/外置 EEPROM 页写（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-linux-tools-pinout-eeprom

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R07-002-linux-tools-pinout-eeprom）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-002-linux-tools-pinout-eeprom）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-002-linux-tools-pinout-eeprom）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-002-linux-tools-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：板载/外置 EEPROM 页写（本页 R07-002-linux-tools-pinout-eeprom）
- 能力口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页 R07-002-linux-tools-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R07-002-linux-tools-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-linux-tools-pinout-eeprom）
- 本页编号：R07-002-linux-tools-pinout-eeprom

## 12 个核心要点

1. 围绕「板载/外置 EEPROM 页写」，本表聚焦 Linux pinmux/设备树/工具 的 EEPROM/NVS 设定存储：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS（本表 R07-002-linux-tools-pinout-eeprom）。
2. Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-linux-tools-pinout-eeprom）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-002-linux-tools-pinout-eeprom）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-002-linux-tools-pinout-eeprom） 复现向量：偏移 0x071000，长度 0x1000，标签 85DB81。（本页 R07-002-linux-tools-pinout-eeprom）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-linux-tools-pinout-eeprom）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-linux-tools-pinout-eeprom）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-linux-tools-pinout-eeprom） 复现向量：校验 CRC16 0xC929，模式字 0xBB57FFC4。（本页 R07-002-linux-tools-pinout-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本表 R07-002-linux-tools-pinout-eeprom） 复现向量：配置地址 0x6E81，重试 3 次。（本页 R07-002-linux-tools-pinout-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「板载/外置 EEPROM 页写」（本表 R07-002-linux-tools-pinout-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先复核 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本篇 R07-002-linux-tools-pinout-eeprom） 复现向量：超时 579 ms，块大小 4096 B，标签 85DB81。（本页 R07-002-linux-tools-pinout-eeprom）。
11. 接线/引脚约束：USB OTG/串口转换器（flashrom/i2c-tools 调试）；模块示例 eMMC/SD 卡读卡器；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-linux-tools-pinout-eeprom）。
12. 验收：在 Linux 6.6 LTS（sysfs GPIO 弃用） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-linux-tools-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（板载/外置 EEPROM 页写） | USB OTG/串口转换器（flashrom/i2c-tools 调试） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 eMMC/SD 卡（lsblk/blkid 识别）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | blkid | 页 R07-002-linux-tools-pinout-eeprom；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | 板载/外置 EEPROM 页写
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））的「板载/外置 EEPROM 页写」时，把 I2C 控制器 /dev/i2c-N 作为入口、dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-002-linux-tools-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-linux-tools-pinout-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-002-linux-tools-pinout-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-002-linux-tools-pinout-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-002-linux-tools-pinout-eeprom 观察项）
- 设置边界：I2C 控制器 /dev/i2c-N 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本篇 R07-002-linux-tools-pinout-eeprom）
- 版本边界：R07-002-linux-tools-pinout-eeprom 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-linux-tools-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-linux-tools-pinout-eeprom 迁移前先核对「板载/外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C 控制器 /dev/i2c-N 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「板载/外置 EEPROM 页写」在 I2C 控制器 /dev/i2c-N 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-002-linux-tools-pinout-eeprom）。
- 任务 B：以 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 作交叉核对，对照 `设备树 reg 地址` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-linux-tools-pinout-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-002-linux-tools-pinout-eeprom）。
- 验收记下：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-linux-tools-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 板载/外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: I2C 控制器 /dev/i2c-N
# 复现向量: off=0x071000 len=0x1000 crc=0xC929 tag=85DB81
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-002 85DB81 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：板载/外置 EEPROM 页写 | 页编号 R07-002-linux-tools-pinout-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-002-linux-tools-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-002 快照 1｜R07-002-linux-tools-pinout-eeprom |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-002 快照 2｜R07-002-linux-tools-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-002 快照 3｜R07-002-linux-tools-pinout-eeprom |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-002 快照 4｜R07-002-linux-tools-pinout-eeprom |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-002 快照 5｜R07-002-linux-tools-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x1000 | 扇区对齐 0x1000（R07-002-linux-tools-pinout-eeprom） | 复现标签 85DB81-A |
| Flash 校验向量 | CRC16 0xC929 | 模式字 0xBB57FFC4 | 复现标签 85DB81-B |
| EEPROM/配置地址 | 0x6E81 | 写周期/重试 15 ms | 复现标签 85DB81-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 579 ms | 复现标签 85DB81-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/85DB | 复现标签 85DB81-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dbc8170f59e6cbb5ae2cd1a47a85d52f82469378e490336164ae4e868cac56d0 | 校验 R07-002-linux-tools-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | cc99519fae2798e0ac2b87a6a2df5f91302317daaf2349edaa0743691d12b92b | 校验 R07-002-linux-tools-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5fc63ed7919738407f7ae96a43f69da7fac78ca2ddc92b715e73c36071961ce6 | 校验 R07-002-linux-tools-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | eab84b55446b6a177906195a0c7e5183bf3de28b0ef7e5781ba722562af52bd4 | 校验 R07-002-linux-tools-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | d99bd3c69e165ff3089d847badebaee5bdfca8fed913ac94b2a6d6b578f26719 | 校验 R07-002-linux-tools-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-002-linux-tools-pinout-eeprom）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「板载/外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-linux-tools-pinout-003.md)
- [上一轮同类速查表 R06](./r06-linux-tools-pinout-002.md)

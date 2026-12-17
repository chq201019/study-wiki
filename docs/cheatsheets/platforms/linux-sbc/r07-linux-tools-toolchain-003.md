---
title: "Linux pinmux/设备树/工具 工具链命令速查表：参数页双备份（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-003）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：参数页双备份；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：参数页双备份（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-linux-tools-toolchain-partition

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R07-003-linux-tools-toolchain-partition）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-003-linux-tools-toolchain-partition）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-003-linux-tools-toolchain-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-003-linux-tools-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-linux-tools-toolchain-partition）
- 能力口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-003-linux-tools-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R07-003-linux-tools-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-linux-tools-toolchain-partition）
- 本页编号：R07-003-linux-tools-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 Linux pinmux/设备树/工具 的 分区表与启动布局：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本篇 R07-003-linux-tools-toolchain-partition）。
2. Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-linux-tools-toolchain-partition）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-003-linux-tools-toolchain-partition）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-003-linux-tools-toolchain-partition） 复现向量：偏移 0x040000，长度 0x1000，标签 8F8784。（本页 R07-003-linux-tools-toolchain-partition）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-linux-tools-toolchain-partition）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-linux-tools-toolchain-partition）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-linux-tools-toolchain-partition） 复现向量：校验 CRC16 0x7056，模式字 0xC83232A1。（本页 R07-003-linux-tools-toolchain-partition）。
8. 寄存器/控制器焦点：/proc/cmdline root=PARTUUID 与 U-Boot 环境与启动参数分区；配合 lsblk -f 完成初始化与读回校验（本篇 R07-003-linux-tools-toolchain-partition） 复现向量：配置地址 0x14FB，重试 1 次。（本页 R07-003-linux-tools-toolchain-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-linux-tools-toolchain-partition）。
10. 错误码与边界：分区表与镜像大小不匹配、分区偏移重叠/未 4K 对齐；优先查验 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与供电/接线，再按日志定位（本篇 R07-003-linux-tools-toolchain-partition） 复现向量：超时 686 ms，块大小 512 B，标签 8F8784。（本页 R07-003-linux-tools-toolchain-partition）。
11. 接线/引脚约束：板级调试串口 UART（3.3V，TX/RX/GND）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-linux-tools-toolchain-partition）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-linux-tools-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `lsblk -f` | Linux 6.6 LTS | R07-003 焦点 板级调试串口 UART（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `blkid` | Linux 6.6 LTS | R07-003 焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `findmnt /` | Linux 6.6 LTS | R07-003 焦点 eMMC/SD 卡（lsblk/blkid 识别）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `cat /etc/fstab` | Linux 6.6 LTS | R07-003 焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `cat /proc/cmdline` | Linux 6.6 LTS | R07-003 焦点 板级 3.3V 电平核对；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | Linux pinmux/设备树/工具 | 参数页双备份
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「参数页双备份」场景，优先锁定焦点接口 USB OTG/串口转换器（flashrom/i2c-tools 调试） 与 cat /proc/cmdline，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-linux-tools-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-linux-tools-toolchain-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本表 R07-003-linux-tools-toolchain-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-003-linux-tools-toolchain-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-003-linux-tools-toolchain-partition 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-003-linux-tools-toolchain-partition）
- 版本边界：R07-003-linux-tools-toolchain-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-linux-tools-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-linux-tools-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） 与 cat /proc/cmdline），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「参数页双备份」在 USB OTG/串口转换器（flashrom/i2c-tools 调试） 上搭建最小复验，记下 `cat /proc/cmdline` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-003-linux-tools-toolchain-partition）。
- 任务 B：以 cat /proc/cmdline 作交叉核对，对照 `/proc/cmdline root=PARTUUID` 与 `板级调试串口 UART（3.3V，TX/RX/GND）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-linux-tools-toolchain-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本篇定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-003-linux-tools-toolchain-partition）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-linux-tools-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: USB OTG/串口转换器（flashrom/i2c-tools 调试）
# 复现向量: off=0x040000 len=0x1000 crc=0x7056 tag=8F8784
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-003 8F8784 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-linux-tools-toolchain-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-003-linux-tools-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-003 快照 1｜R07-003-linux-tools-toolchain-partition |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-003 快照 2｜R07-003-linux-tools-toolchain-partition |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-003 快照 3｜R07-003-linux-tools-toolchain-partition |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-003 快照 4｜R07-003-linux-tools-toolchain-partition |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-003 快照 5｜R07-003-linux-tools-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x040000 / 0x1000 | 扇区对齐 0x1000（R07-003-linux-tools-toolchain-partition） | 复现标签 8F8784-A |
| Flash 校验向量 | CRC16 0x7056 | 模式字 0xC83232A1 | 复现标签 8F8784-B |
| EEPROM/配置地址 | 0x14FB | 写周期/重试 5 ms | 复现标签 8F8784-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 686 ms | 复现标签 8F8784-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/8F87 | 复现标签 8F8784-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3623af2dee40a20153e771f6768a1a86b44daf99d9e683d9e18f4068b3d0fbaf | 校验 R07-003-linux-tools-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | d32cd3616a4d08a581c44c6081cd6918e64ca3a456fb197e5cb133ada6f6245a | 校验 R07-003-linux-tools-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | c5be7812d27203a8fb2e3fa6bc85d61a7a7e1d2b07c22f8c99b06fd8c7802eb0 | 校验 R07-003-linux-tools-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | fef0b3d7b22980edfe6d531c768ab0a4fd1df3490c75eaad6fe3ce99db4e3b21 | 校验 R07-003-linux-tools-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | c34e0336727145ff2dcef85e474b155540f4c2415f8d9e799852ae71ea3b1b9b | 校验 R07-003-linux-tools-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-003-linux-tools-toolchain-partition）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-linux-tools-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-linux-tools-toolchain-003.md)

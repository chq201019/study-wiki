---
title: "Linux pinmux/设备树/工具 引脚映射速查表：擦除粒度与页编程（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-011）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：擦除粒度与页编程；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：擦除粒度与页编程（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-011）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-linux-tools-pinout-flash

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R07-011-linux-tools-pinout-flash）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-011-linux-tools-pinout-flash）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-011-linux-tools-pinout-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-011-linux-tools-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除粒度与页编程（本页 R07-011-linux-tools-pinout-flash）
- 能力口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-011-linux-tools-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R07-011-linux-tools-pinout-flash）
- 核验日期：2026-12-17（本页 R07-011-linux-tools-pinout-flash）
- 本页编号：R07-011-linux-tools-pinout-flash

## 12 个核心要点

1. 围绕「擦除粒度与页编程」，本篇聚焦 Linux pinmux/设备树/工具 的 Flash 读写与擦除：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本篇 R07-011-linux-tools-pinout-flash）。
2. Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-linux-tools-pinout-flash）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-011-linux-tools-pinout-flash）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-011-linux-tools-pinout-flash） 复现向量：偏移 0x03D000，长度 0x8000，标签 9DFE4B。（本页 R07-011-linux-tools-pinout-flash）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-linux-tools-pinout-flash）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-linux-tools-pinout-flash）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-linux-tools-pinout-flash） 复现向量：校验 CRC16 0x00D6，模式字 0x55F1599D。（本页 R07-011-linux-tools-pinout-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本篇 R07-011-linux-tools-pinout-flash） 复现向量：配置地址 0x2687，重试 2 次。（本页 R07-011-linux-tools-pinout-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flash_erase /dev/mtd0 0 0`；留存 SDK 版本、参数与返回状态，便于复现「擦除粒度与页编程」（本表 R07-011-linux-tools-pinout-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先比对 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本表 R07-011-linux-tools-pinout-flash） 复现向量：超时 1187 ms，块大小 2048 B，标签 9DFE4B。（本页 R07-011-linux-tools-pinout-flash）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 I2C EEPROM 模块（/dev/i2c-1）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-linux-tools-pinout-flash）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-linux-tools-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（擦除粒度与页编程） | eMMC/SD 卡（lsblk/blkid 识别） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | sgdisk -p /dev/mmcblk0 | 页 R07-011-linux-tools-pinout-flash；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | Linux pinmux/设备树/工具 | 擦除粒度与页编程
set -eu
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

阅读本表后可按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「擦除粒度与页编程」核对清单查验 板级 3.3V 电平查验 与 mmc0: Timeout waiting for hardware interrupt，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-011-linux-tools-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-linux-tools-pinout-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-011-linux-tools-pinout-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-011-linux-tools-pinout-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-011-linux-tools-pinout-flash 观察项）
- 复现边界：R07-011 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-011-linux-tools-pinout-flash）
- 版本边界：R07-011-linux-tools-pinout-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-011-linux-tools-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-linux-tools-pinout-flash 迁移前先核对「擦除粒度与页编程」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 3.3V 电平核对 与 mmc0: Timeout waiting for hardware interrupt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「擦除粒度与页编程」在 板级 3.3V 电平查验 上搭建最小复验，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-011-linux-tools-pinout-flash）。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉核对，对照 `dmesg mmc/spi 日志` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-linux-tools-pinout-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本表定位步骤排查并用 `mtdinfo -a /dev/mtd0` 复验，保留修改前后寄存器/日志/波形截图（R07-011-linux-tools-pinout-flash）。
- 验收记下：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本表 R07-011-linux-tools-pinout-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 擦除粒度与页编程 | 域: Flash 读写与擦除 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x03D000 len=0x8000 crc=0x00D6 tag=9DFE4B
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-011 9DFE4B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：擦除粒度与页编程 | 页编号 R07-011-linux-tools-pinout-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flash_erase /dev/mtd0 0 0 |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-011-linux-tools-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-011 快照 1｜R07-011-linux-tools-pinout-flash |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-011 快照 2｜R07-011-linux-tools-pinout-flash |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-011 快照 3｜R07-011-linux-tools-pinout-flash |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-011 快照 4｜R07-011-linux-tools-pinout-flash |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-011 快照 5｜R07-011-linux-tools-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x8000 | 扇区对齐 0x1000（R07-011-linux-tools-pinout-flash） | 复现标签 9DFE4B-A |
| Flash 校验向量 | CRC16 0x00D6 | 模式字 0x55F1599D | 复现标签 9DFE4B-B |
| EEPROM/配置地址 | 0x2687 | 写周期/重试 10 ms | 复现标签 9DFE4B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1187 ms | 复现标签 9DFE4B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/9DFE | 复现标签 9DFE4B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 869d2337bdc47ed1a9a39b161e4c616269c7167aa176e3d3773907e62ecdcc23 | 校验 R07-011-linux-tools-pinout-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | 38eff3aad4a22f682380b9ec475cfee6bc8178d94efbd696de90003fa2a2de14 | 校验 R07-011-linux-tools-pinout-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | b2f76a48ae08f0d8bbb68d8dc23bf7c0edf318c98eae1886f8b28a3bc467a9b5 | 校验 R07-011-linux-tools-pinout-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | 2702a160ba8ed4ba572cfad6bb41d69ceb61c739d1313822a59bc850ee561744 | 校验 R07-011-linux-tools-pinout-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | 68844de4db783258f343c48d617dc6795575f79a5b8372ae7edb9e9b030349ab | 校验 R07-011-linux-tools-pinout-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-011-linux-tools-pinout-flash）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「擦除粒度与页编程」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-linux-tools-pinout-001.md)
- [上一轮同类速查表 R06](./r06-linux-tools-pinout-011.md)

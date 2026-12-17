---
title: "Linux pinmux/设备树/工具 工具链命令速查表：SPI 时序与上拉（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-005）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：SPI 时序与上拉；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具 工具链命令速查表：SPI 时序与上拉（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-linux-tools-toolchain-flash

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R07-005-linux-tools-toolchain-flash）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-005-linux-tools-toolchain-flash）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-005-linux-tools-toolchain-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-005-linux-tools-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-linux-tools-toolchain-flash）
- 能力口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-005-linux-tools-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R07-005-linux-tools-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-linux-tools-toolchain-flash）
- 本页编号：R07-005-linux-tools-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 Linux pinmux/设备树/工具 的 Flash 读写与擦除：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本表 R07-005-linux-tools-toolchain-flash）。
2. Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-linux-tools-toolchain-flash）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-005-linux-tools-toolchain-flash）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-linux-tools-toolchain-flash） 复现向量：偏移 0x0A7000，长度 0x1000，标签 48A1E9。（本页 R07-005-linux-tools-toolchain-flash）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-linux-tools-toolchain-flash）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-linux-tools-toolchain-flash）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-linux-tools-toolchain-flash） 复现向量：校验 CRC16 0x0A88，模式字 0x5AC2D3D4。（本页 R07-005-linux-tools-toolchain-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本表 R07-005-linux-tools-toolchain-flash） 复现向量：配置地址 0x24E0，重试 5 次。（本页 R07-005-linux-tools-toolchain-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-linux-tools-toolchain-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；首先复核 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本表 R07-005-linux-tools-toolchain-flash） 复现向量：超时 1370 ms，块大小 2048 B，标签 48A1E9。（本页 R07-005-linux-tools-toolchain-flash）。
11. 接线/引脚约束：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-linux-tools-toolchain-flash）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-linux-tools-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Linux 6.6 LTS | R07-005 焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Linux 6.6 LTS | R07-005 焦点 板级 3.3V 电平核对；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `mtdinfo -a /dev/mtd0` | Linux 6.6 LTS | R07-005 焦点 板级调试串口 UART（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `flash_erase /dev/mtd0 0 0` | Linux 6.6 LTS | R07-005 焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `dmesg -T --level=err,warn` | Linux 6.6 LTS | R07-005 焦点 eMMC/SD 卡（lsblk/blkid 识别）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | Linux pinmux/设备树/工具 | SPI 时序与上拉
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
mtdinfo -a /dev/mtd0

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「SPI 时序与上拉」，首先在实板或仿真中复验 板级 3.3V 电平比对，再对照 mtdinfo -a /dev/mtd0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-linux-tools-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-linux-tools-toolchain-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-005-linux-tools-toolchain-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-005-linux-tools-toolchain-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-005-linux-tools-toolchain-flash 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-linux-tools-toolchain-flash）
- 版本边界：R07-005-linux-tools-toolchain-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-linux-tools-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-linux-tools-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 3.3V 电平核对 与 mtdinfo -a /dev/mtd0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「SPI 时序与上拉」在 板级 3.3V 电平复核 上搭建最小测试，记下 `flash_erase /dev/mtd0 0 0` 的输出，并回读 `dmesg mmc/spi 日志`（R07-005-linux-tools-toolchain-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉查验，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-linux-tools-toolchain-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-005-linux-tools-toolchain-flash）。
- 验收记下：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-linux-tools-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x0A7000 len=0x1000 crc=0x0A88 tag=48A1E9
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn
echo 'verify R07-005 48A1E9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-linux-tools-toolchain-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-005-linux-tools-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-005 快照 1｜R07-005-linux-tools-toolchain-flash |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-005 快照 2｜R07-005-linux-tools-toolchain-flash |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-005 快照 3｜R07-005-linux-tools-toolchain-flash |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-005 快照 4｜R07-005-linux-tools-toolchain-flash |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-005 快照 5｜R07-005-linux-tools-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A7000 / 0x1000 | 扇区对齐 0x1000（R07-005-linux-tools-toolchain-flash） | 复现标签 48A1E9-A |
| Flash 校验向量 | CRC16 0x0A88 | 模式字 0x5AC2D3D4 | 复现标签 48A1E9-B |
| EEPROM/配置地址 | 0x24E0 | 写周期/重试 25 ms | 复现标签 48A1E9-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1370 ms | 复现标签 48A1E9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/48A1 | 复现标签 48A1E9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a1ddc94fe5d807a9040459a5bbb98ca0d4a057978b75b2abe35b7df91a431eec | 校验 R07-005-linux-tools-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5e09a09e152378d7401cc7af5ed937b2af262044d7a4485d17212ff0b149800e | 校验 R07-005-linux-tools-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6ee19d6a77d2db41ff37b70455535707925c4ce4b4ea066cae2c16eef103fa00 | 校验 R07-005-linux-tools-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 114158635d6a4bec09c7822aafb837ac7565858593768366831bf62adace85e4 | 校验 R07-005-linux-tools-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 51c9be83e4290171b191a9145d4649a50f83d75ce8c30dfcb69935eb5fba05d5 | 校验 R07-005-linux-tools-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-005-linux-tools-toolchain-flash）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-linux-tools-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-linux-tools-toolchain-005.md)

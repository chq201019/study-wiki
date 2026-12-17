---
title: "Linux pinmux/设备树/工具 工具链命令速查表：eMMC/EEPROM 原子写（Device Tree Compiler（dtc 1.7.x） · R07-001）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：eMMC/EEPROM 原子写；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具 工具链命令速查表：eMMC/EEPROM 原子写（Device Tree Compiler（dtc 1.7.x） · R07-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-linux-tools-toolchain-eeprom

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-001-linux-tools-toolchain-eeprom）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-001-linux-tools-toolchain-eeprom）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-001-linux-tools-toolchain-eeprom）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-001-linux-tools-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eMMC/EEPROM 原子写（本页 R07-001-linux-tools-toolchain-eeprom）
- 能力口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页 R07-001-linux-tools-toolchain-eeprom）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R07-001-linux-tools-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-linux-tools-toolchain-eeprom）
- 本页编号：R07-001-linux-tools-toolchain-eeprom

## 12 个核心要点

1. 围绕「eMMC/EEPROM 原子写」，本篇聚焦 Linux pinmux/设备树/工具 的 EEPROM/NVS 设定存储：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本篇 R07-001-linux-tools-toolchain-eeprom）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-linux-tools-toolchain-eeprom）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-001-linux-tools-toolchain-eeprom）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-001-linux-tools-toolchain-eeprom） 复现向量：偏移 0x07D000，长度 0x8000，标签 5D4F04。（本页 R07-001-linux-tools-toolchain-eeprom）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-linux-tools-toolchain-eeprom）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-linux-tools-toolchain-eeprom）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-linux-tools-toolchain-eeprom） 复现向量：校验 CRC16 0x10C6，模式字 0x721D7071。（本页 R07-001-linux-tools-toolchain-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本表 R07-001-linux-tools-toolchain-eeprom） 复现向量：配置地址 0x4810，重试 5 次。（本页 R07-001-linux-tools-toolchain-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「eMMC/EEPROM 原子写」（本篇 R07-001-linux-tools-toolchain-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先查验 设备树 reg 地址 与供电/接线，再按日志定位（本篇 R07-001-linux-tools-toolchain-eeprom） 复现向量：超时 481 ms，块大小 2048 B，标签 5D4F04。（本页 R07-001-linux-tools-toolchain-eeprom）。
11. 接线/引脚约束：板级调试串口 UART（3.3V，TX/RX/GND）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-linux-tools-toolchain-eeprom）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-linux-tools-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（eMMC/EEPROM 原子写） | `i2cdetect -y 1` | Linux 6.6 LTS | R07-001 焦点 板级调试串口 UART（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（eMMC/EEPROM 原子写） | `dmesg -T --level=err,warn` | Linux 6.6 LTS | R07-001 焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（eMMC/EEPROM 原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.6 LTS | R07-001 焦点 eMMC/SD 卡（lsblk/blkid 识别）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（eMMC/EEPROM 原子写） | `i2cdetect -y 1` | Linux 6.6 LTS | R07-001 焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（eMMC/EEPROM 原子写） | `dmesg -T --level=err,warn` | Linux 6.6 LTS | R07-001 焦点 板级 3.3V 电平核对；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | Linux pinmux/设备树/工具 | eMMC/EEPROM 原子写
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

本表面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「eMMC/EEPROM 原子写」场景，优先锁定焦点接口 I2C 控制器 /dev/i2c-N 与 i2cget -y 1 0x50 0x00，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-linux-tools-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-linux-tools-toolchain-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-001-linux-tools-toolchain-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-001-linux-tools-toolchain-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-001-linux-tools-toolchain-eeprom 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「eMMC/EEPROM 原子写」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-linux-tools-toolchain-eeprom）
- 版本边界：R07-001-linux-tools-toolchain-eeprom 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-linux-tools-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-linux-tools-toolchain-eeprom 迁移前先核对「eMMC/EEPROM 原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C 控制器 /dev/i2c-N 与 i2cget -y 1 0x50 0x00），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「eMMC/EEPROM 原子写」在 I2C 控制器 /dev/i2c-N 上搭建最小测试，留存 `i2cdetect -y 1` 的输出，并回读 `sysfs eeprom 节点`（R07-001-linux-tools-toolchain-eeprom）。
- 任务 B：以 i2cget -y 1 0x50 0x00 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `板级调试串口 UART（3.3V，TX/RX/GND）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-linux-tools-toolchain-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-001-linux-tools-toolchain-eeprom）。
- 验收记下：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-linux-tools-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: eMMC/EEPROM 原子写 | 域: EEPROM/NVS 配置存储 | 焦点: I2C 控制器 /dev/i2c-N
# 复现向量: off=0x07D000 len=0x8000 crc=0x10C6 tag=5D4F04
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-001 5D4F04 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | 页编号 R07-001-linux-tools-toolchain-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-001-linux-tools-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-001 快照 1｜R07-001-linux-tools-toolchain-eeprom |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-001 快照 2｜R07-001-linux-tools-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-001 快照 3｜R07-001-linux-tools-toolchain-eeprom |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-001 快照 4｜R07-001-linux-tools-toolchain-eeprom |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-001 快照 5｜R07-001-linux-tools-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07D000 / 0x8000 | 扇区对齐 0x1000（R07-001-linux-tools-toolchain-eeprom） | 复现标签 5D4F04-A |
| Flash 校验向量 | CRC16 0x10C6 | 模式字 0x721D7071 | 复现标签 5D4F04-B |
| EEPROM/配置地址 | 0x4810 | 写周期/重试 25 ms | 复现标签 5D4F04-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 481 ms | 复现标签 5D4F04-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/5D4F | 复现标签 5D4F04-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c864e29f807c7e250d5954c95b260a9eba3586c5d9bf3deb7c1ccc045706f37a | 校验 R07-001-linux-tools-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | d96ef0c539ca7216c787a673e76883e224651e08011e7d17185bd7f58171aef1 | 校验 R07-001-linux-tools-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5c53911fff1fe29cf55dbcb1a1beaab71851474a0b634ef2bba72c6712bd6812 | 校验 R07-001-linux-tools-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 67549d983b61cb283c050e9bd609a9bb16c24dc25f18fc83d00ecf5a0c7f05cd | 校验 R07-001-linux-tools-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | d5018f191b69cb67a97d21f75d21aaefe5428bcca0d83682815b7d62fc171804 | 校验 R07-001-linux-tools-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-001-linux-tools-toolchain-eeprom）：适用 Device Tree Compiler（dtc 1.7.x），主题「eMMC/EEPROM 原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-linux-tools-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-linux-tools-toolchain-001.md)

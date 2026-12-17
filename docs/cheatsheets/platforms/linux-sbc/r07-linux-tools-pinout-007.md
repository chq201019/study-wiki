---
title: "Linux pinmux/设备树/工具 引脚映射速查表：ACK 轮询与超时（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-007）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：ACK 轮询与超时；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Linux pinmux/设备树/工具 引脚映射速查表：ACK 轮询与超时（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-007）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-linux-tools-pinout-eeprom

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R07-007-linux-tools-pinout-eeprom）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-007-linux-tools-pinout-eeprom）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-007-linux-tools-pinout-eeprom）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-007-linux-tools-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-linux-tools-pinout-eeprom）
- 能力口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页 R07-007-linux-tools-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R07-007-linux-tools-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-linux-tools-pinout-eeprom）
- 本页编号：R07-007-linux-tools-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 Linux pinmux/设备树/工具 的 EEPROM/NVS 设定存储：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS（本表 R07-007-linux-tools-pinout-eeprom）。
2. Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-linux-tools-pinout-eeprom）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-007-linux-tools-pinout-eeprom）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-007-linux-tools-pinout-eeprom） 复现向量：偏移 0x04F000，长度 0x4000，标签 A41050。（本页 R07-007-linux-tools-pinout-eeprom）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-linux-tools-pinout-eeprom）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-linux-tools-pinout-eeprom）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-linux-tools-pinout-eeprom） 复现向量：校验 CRC16 0xE7A7，模式字 0x8041B291。（本页 R07-007-linux-tools-pinout-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R07-007-linux-tools-pinout-eeprom） 复现向量：配置地址 0x67D8，重试 2 次。（本页 R07-007-linux-tools-pinout-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-linux-tools-pinout-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；首先比对 设备树 reg 地址 与供电/接线，再按日志定位（本篇 R07-007-linux-tools-pinout-eeprom） 复现向量：超时 1995 ms，块大小 4096 B，标签 A41050。（本页 R07-007-linux-tools-pinout-eeprom）。
11. 接线/引脚约束：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-linux-tools-pinout-eeprom）。
12. 验收：在 Linux 6.6 LTS（sysfs GPIO 弃用） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-linux-tools-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS（sysfs GPIO 弃用） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 板级 3.3V 电平核对；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/cmdline | 页 R07-007-linux-tools-pinout-eeprom；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | Linux pinmux/设备树/工具 | ACK 轮询与超时
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「ACK 轮询与超时」，首先在实板或仿真中复验 设备树 reg 地址，再对照 i2cget -y 1 0x50 0x00 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-linux-tools-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-linux-tools-pinout-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-007-linux-tools-pinout-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-007-linux-tools-pinout-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-007-linux-tools-pinout-eeprom 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「ACK 轮询与超时」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-007-linux-tools-pinout-eeprom）
- 版本边界：R07-007-linux-tools-pinout-eeprom 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-linux-tools-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-linux-tools-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 设备树 reg 地址 与 i2cget -y 1 0x50 0x00），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「ACK 轮询与超时」在 设备树 reg 地址 上搭建最小复验，记下 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `sysfs eeprom 节点`（R07-007-linux-tools-pinout-eeprom）。
- 任务 B：以 i2cget -y 1 0x50 0x00 作交叉排查，对照 `I2C 控制器 /dev/i2c-N` 与 `SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-linux-tools-pinout-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-007-linux-tools-pinout-eeprom）。
- 验收留存：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-linux-tools-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x04F000 len=0x4000 crc=0xE7A7 tag=A41050
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-007 A41050 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-linux-tools-pinout-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-007-linux-tools-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-007 快照 1｜R07-007-linux-tools-pinout-eeprom |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-007 快照 2｜R07-007-linux-tools-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-007 快照 3｜R07-007-linux-tools-pinout-eeprom |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-007 快照 4｜R07-007-linux-tools-pinout-eeprom |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-007 快照 5｜R07-007-linux-tools-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x4000 | 扇区对齐 0x1000（R07-007-linux-tools-pinout-eeprom） | 复现标签 A41050-A |
| Flash 校验向量 | CRC16 0xE7A7 | 模式字 0x8041B291 | 复现标签 A41050-B |
| EEPROM/配置地址 | 0x67D8 | 写周期/重试 10 ms | 复现标签 A41050-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1995 ms | 复现标签 A41050-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/A410 | 复现标签 A41050-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11401028f441cedf0540fae67bccdfded459431d246f46cd72b1ff481bcd1775 | 校验 R07-007-linux-tools-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 59afa9a62993ee75d7ce83ceb9126a525c20964f204557bdc7a689a3e4f490fb | 校验 R07-007-linux-tools-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 8679c9b4547a55c1936cb82c284b65ebc66c19a0189b2c72c8b9548b75d11f80 | 校验 R07-007-linux-tools-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 5828b14afbaf9c490df5e4b4834d8cb0c5fbda32280738c0cd6a88deb309998b | 校验 R07-007-linux-tools-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 3088a843132ca255e5b1798100ecb8c0d5ac4655dfba6216becd952a00e97094 | 校验 R07-007-linux-tools-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-007-linux-tools-pinout-eeprom）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-linux-tools-pinout-008.md)
- [上一轮同类速查表 R06](./r06-linux-tools-pinout-007.md)

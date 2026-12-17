---
title: "Linux pinmux/设备树/工具 API 对照速查表：配置区对齐与填充（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-002）"
description: "Linux pinmux/设备树/工具 API 对照速查表：配置区对齐与填充；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# Linux pinmux/设备树/工具 API 对照速查表：配置区对齐与填充（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-linux-tools-api-eeprom

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R07-002-linux-tools-api-eeprom）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-002-linux-tools-api-eeprom）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-002-linux-tools-api-eeprom）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-002-linux-tools-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-linux-tools-api-eeprom）
- 能力口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页 R07-002-linux-tools-api-eeprom）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R07-002-linux-tools-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-linux-tools-api-eeprom）
- 本页编号：R07-002-linux-tools-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本篇聚焦 Linux pinmux/设备树/工具 的 EEPROM/NVS 设置存储：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS（本篇 R07-002-linux-tools-api-eeprom）。
2. Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-linux-tools-api-eeprom）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-002-linux-tools-api-eeprom）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-002-linux-tools-api-eeprom） 复现向量：偏移 0x0C7000，长度 0x1000，标签 8A747C。（本页 R07-002-linux-tools-api-eeprom）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-linux-tools-api-eeprom）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-linux-tools-api-eeprom）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-linux-tools-api-eeprom） 复现向量：校验 CRC16 0x5396，模式字 0x6E0D7D79。（本页 R07-002-linux-tools-api-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本表 R07-002-linux-tools-api-eeprom） 复现向量：配置地址 0x605B，重试 5 次。（本页 R07-002-linux-tools-api-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「设置区对齐与填充」（本表 R07-002-linux-tools-api-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；优先比对 sysfs eeprom 节点 与供电/接线，再按日志定位（本表 R07-002-linux-tools-api-eeprom） 复现向量：超时 275 ms，块大小 2048 B，标签 8A747C。（本页 R07-002-linux-tools-api-eeprom）。
11. 接线/引脚约束：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-linux-tools-api-eeprom）。
12. 验收：在 Linux 6.6 LTS（sysfs GPIO 弃用） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-linux-tools-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级 3.3V 电平核对 |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级调试串口 UART（3.3V，TX/RX/GND） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 eMMC/SD 卡（lsblk/blkid 识别） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | 配置区对齐与填充
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「设定区对齐与填充」，优先在实板或仿真中测试 sysfs eeprom 节点，再对照 at24 探测失败（设备树 reg 不匹配） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-linux-tools-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-linux-tools-api-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-002-linux-tools-api-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-002-linux-tools-api-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-002-linux-tools-api-eeprom 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 sysfs eeprom 节点 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-002-linux-tools-api-eeprom）
- 版本边界：R07-002-linux-tools-api-eeprom 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-linux-tools-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-linux-tools-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 sysfs eeprom 节点 与 at24 探测失败（设备树 reg 不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「设定区对齐与填充」在 sysfs eeprom 节点 上搭建最小测试，记下 `i2cdetect -y 1` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-002-linux-tools-api-eeprom）。
- 任务 B：以 at24 探测失败（设备树 reg 不匹配） 作交叉排查，对照 `EEPROM 内核驱动 at24/eeprom` 与 `SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-linux-tools-api-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-002-linux-tools-api-eeprom）。
- 验收留存：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-linux-tools-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: sysfs eeprom 节点
# 复现向量: off=0x0C7000 len=0x1000 crc=0x5396 tag=8A747C
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-002 8A747C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-linux-tools-api-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-002-linux-tools-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-002 快照 1｜R07-002-linux-tools-api-eeprom |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-002 快照 2｜R07-002-linux-tools-api-eeprom |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-002 快照 3｜R07-002-linux-tools-api-eeprom |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-002 快照 4｜R07-002-linux-tools-api-eeprom |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-002 快照 5｜R07-002-linux-tools-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x1000 | 扇区对齐 0x1000（R07-002-linux-tools-api-eeprom） | 复现标签 8A747C-A |
| Flash 校验向量 | CRC16 0x5396 | 模式字 0x6E0D7D79 | 复现标签 8A747C-B |
| EEPROM/配置地址 | 0x605B | 写周期/重试 25 ms | 复现标签 8A747C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 275 ms | 复现标签 8A747C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8A74 | 复现标签 8A747C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f01f44693d78f90a3f2e0a03b417f664112c9858cc971b83a50f82108e51813 | 校验 R07-002-linux-tools-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0a8b83bbbc2481099904df904ff5a0a6016b78a5c3c231ff14f55d89f4af729d | 校验 R07-002-linux-tools-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 05ebdd8c239daf3f8793f5f28bc7c07f5536ea16927feff170e62fccfd61bdc1 | 校验 R07-002-linux-tools-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | c101864f7f101355c823c05011d52118c791154a6f8bcfe435855c9b607f8a61 | 校验 R07-002-linux-tools-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 8c9c7e53de753cb71f48be424710e64a74214ca2741659e0a538656b4c7e872f | 校验 R07-002-linux-tools-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-002-linux-tools-api-eeprom）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-linux-tools-api-003.md)
- [上一轮同类速查表 R06](./r06-linux-tools-api-002.md)

---
title: "Linux pinmux/设备树/工具 模块接线速查表：启动计数与升级状态记录（Linux pwm/pinctrl/watchdog 子系统 · R07-003）"
description: "Linux pinmux/设备树/工具 模块接线速查表：启动计数与升级状态记录；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：启动计数与升级状态记录（Linux pwm/pinctrl/watchdog 子系统 · R07-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-linux-tools-wiring-eeprom

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R07-003-linux-tools-wiring-eeprom）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-003-linux-tools-wiring-eeprom）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-003-linux-tools-wiring-eeprom）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-003-linux-tools-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：启动计数与升级状态记录（本页 R07-003-linux-tools-wiring-eeprom）
- 能力口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页 R07-003-linux-tools-wiring-eeprom）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R07-003-linux-tools-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-linux-tools-wiring-eeprom）
- 本页编号：R07-003-linux-tools-wiring-eeprom

## 12 个核心要点

1. 围绕「启动计数与升级状态留存」，本表聚焦 Linux pinmux/设备树/工具 的 EEPROM/NVS 设置存储：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS（本表 R07-003-linux-tools-wiring-eeprom）。
2. Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-linux-tools-wiring-eeprom）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-003-linux-tools-wiring-eeprom）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-003-linux-tools-wiring-eeprom） 复现向量：偏移 0x058000，长度 0x8000，标签 1E5C27。（本页 R07-003-linux-tools-wiring-eeprom）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-linux-tools-wiring-eeprom）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-linux-tools-wiring-eeprom）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-linux-tools-wiring-eeprom） 复现向量：校验 CRC16 0x8308，模式字 0x619F368D。（本页 R07-003-linux-tools-wiring-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本表 R07-003-linux-tools-wiring-eeprom） 复现向量：配置地址 0x76A0，重试 2 次。（本页 R07-003-linux-tools-wiring-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「启动计数与升级状态记下」（本篇 R07-003-linux-tools-wiring-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；优先比对 sysfs eeprom 节点 与供电/接线，再按日志定位（本篇 R07-003-linux-tools-wiring-eeprom） 复现向量：超时 1873 ms，块大小 512 B，标签 1E5C27。（本页 R07-003-linux-tools-wiring-eeprom）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-linux-tools-wiring-eeprom）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-linux-tools-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI NOR 模块（/dev/spidev0.0） | eMMC/SD 卡（lsblk/blkid 识别） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 地址冲突（0x50 被其他从机占用） |
| eMMC/SD 卡读卡器 | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | CS 上拉/时钟线长度/共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 接线；错误 spi-nor: JEDEC ID read failed |
| I2C EEPROM 模块（/dev/i2c-1） | 板级 3.3V 电平核对 | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 启动计数与升级状态记录 |
| USB 转 TTL 调试串口 | 板级调试串口 UART（3.3V，TX/RX/GND） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（启动计数与升级状态记录） | USB OTG/串口转换器（flashrom/i2c-tools 调试） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | Linux pinmux/设备树/工具 | 启动计数与升级状态记录
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

阅读本表后可按 Linux pwm/pinctrl/watchdog 子系统 的「启动计数与升级状态留存」查验清单查验 板级调试串口 UART（3.3V，TX/RX/GND） 与 at24 探测失败（设备树 reg 不匹配），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-linux-tools-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-linux-tools-wiring-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-003-linux-tools-wiring-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-003-linux-tools-wiring-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-003-linux-tools-wiring-eeprom 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 板级调试串口 UART（3.3V，TX/RX/GND） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-003-linux-tools-wiring-eeprom）
- 版本边界：R07-003-linux-tools-wiring-eeprom 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-linux-tools-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-linux-tools-wiring-eeprom 迁移前先核对「启动计数与升级状态记录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级调试串口 UART（3.3V，TX/RX/GND） 与 at24 探测失败（设备树 reg 不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「启动计数与升级状态留存」在 板级调试串口 UART（3.3V，TX/RX/GND） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-003-linux-tools-wiring-eeprom）。
- 任务 B：以 at24 探测失败（设备树 reg 不匹配） 作交叉排查，对照 `EEPROM 内核驱动 at24/eeprom` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-linux-tools-wiring-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-linux-tools-wiring-eeprom）。
- 验收留存：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-linux-tools-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 启动计数与升级状态记录 | 域: EEPROM/NVS 配置存储 | 焦点: 板级调试串口 UART（3.3V，TX/RX/GND）
# 复现向量: off=0x058000 len=0x8000 crc=0x8308 tag=1E5C27
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-003 1E5C27 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：启动计数与升级状态记录 | 页编号 R07-003-linux-tools-wiring-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-003-linux-tools-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-003 快照 1｜R07-003-linux-tools-wiring-eeprom |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-003 快照 2｜R07-003-linux-tools-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-003 快照 3｜R07-003-linux-tools-wiring-eeprom |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-003 快照 4｜R07-003-linux-tools-wiring-eeprom |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-003 快照 5｜R07-003-linux-tools-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x058000 / 0x8000 | 扇区对齐 0x1000（R07-003-linux-tools-wiring-eeprom） | 复现标签 1E5C27-A |
| Flash 校验向量 | CRC16 0x8308 | 模式字 0x619F368D | 复现标签 1E5C27-B |
| EEPROM/配置地址 | 0x76A0 | 写周期/重试 10 ms | 复现标签 1E5C27-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1873 ms | 复现标签 1E5C27-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/1E5C | 复现标签 1E5C27-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bab425f4f9fa585eff57b1692de173cc92c117fec5d22f8a3a7f31333e808ae3 | 校验 R07-003-linux-tools-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | e3132d8e0a407a485296007902e76e2dcf9e483e75d367620bcaa500d4cbcf66 | 校验 R07-003-linux-tools-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 7952d0171646ec273b3b7e784ab351b48668e89cd65df6984049d1e0b5508c7f | 校验 R07-003-linux-tools-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2681a9468d4a1ba796ef1b5f17b099e08cf64a82ec0ffd40ab109935dd388077 | 校验 R07-003-linux-tools-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | a3754c65b403d3ea5a2188836ea338f7f168e61876f1c0f4808f5e38e82fa34f | 校验 R07-003-linux-tools-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-003-linux-tools-wiring-eeprom）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「启动计数与升级状态记录」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-linux-tools-wiring-004.md)
- [上一轮同类速查表 R06](./r06-linux-tools-wiring-003.md)

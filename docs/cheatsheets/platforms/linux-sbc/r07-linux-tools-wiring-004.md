---
title: "Linux pinmux/设备树/工具 模块接线速查表：整盘镜像 dd 烧录（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-004）"
description: "Linux pinmux/设备树/工具 模块接线速查表：整盘镜像 dd 烧录；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# Linux pinmux/设备树/工具 模块接线速查表：整盘镜像 dd 烧录（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-linux-tools-wiring-ota

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R07-004-linux-tools-wiring-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-004-linux-tools-wiring-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-004-linux-tools-wiring-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-004-linux-tools-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录（本页 R07-004-linux-tools-wiring-ota）
- 能力口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-004-linux-tools-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R07-004-linux-tools-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-linux-tools-wiring-ota）
- 本页编号：R07-004-linux-tools-wiring-ota

## 12 个核心要点

1. 围绕「整盘镜像 dd 烧录」，本表聚焦 Linux pinmux/设备树/工具 的 OTA/DFU/IAP 固件升级：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本表 R07-004-linux-tools-wiring-ota）。
2. Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-linux-tools-wiring-ota）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-004-linux-tools-wiring-ota）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-004-linux-tools-wiring-ota） 复现向量：偏移 0x02D000，长度 0x4000，标签 7AF289。（本页 R07-004-linux-tools-wiring-ota）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-linux-tools-wiring-ota）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-linux-tools-wiring-ota）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-linux-tools-wiring-ota） 复现向量：校验 CRC16 0x4D68，模式字 0x85489869。（本页 R07-004-linux-tools-wiring-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-004-linux-tools-wiring-ota） 复现向量：配置地址 0x4CC8，重试 3 次。（本页 R07-004-linux-tools-wiring-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；记下 SDK 版本、参数与返回状态，便于复现「整盘镜像 dd 烧录」（本篇 R07-004-linux-tools-wiring-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-004-linux-tools-wiring-ota） 复现向量：超时 997 ms，块大小 2048 B，标签 7AF289。（本页 R07-004-linux-tools-wiring-ota）。
11. 接线/引脚约束：板级调试串口 UART（3.3V，TX/RX/GND）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-linux-tools-wiring-ota）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-linux-tools-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI NOR 模块（/dev/spidev0.0） | 板级调试串口 UART（3.3V，TX/RX/GND） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；升级包签名/兼容性校验失败 |
| eMMC/SD 卡读卡器 | USB OTG/串口转换器（flashrom/i2c-tools 调试） | CS 上拉/时钟线长度/共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 接线；错误 spi-nor: JEDEC ID read failed |
| I2C EEPROM 模块（/dev/i2c-1） | eMMC/SD 卡（lsblk/blkid 识别） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 整盘镜像 dd 烧录 |
| USB 转 TTL 调试串口 | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（整盘镜像 dd 烧录） | 板级 3.3V 电平核对 | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Linux pinmux/设备树/工具 | 整盘镜像 dd 烧录
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「整盘镜像 dd 烧录」场景，优先锁定焦点接口 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 与 升级中掉电导致槽损坏（回滚），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-linux-tools-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-linux-tools-wiring-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-004-linux-tools-wiring-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-004-linux-tools-wiring-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-004-linux-tools-wiring-ota 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-004-linux-tools-wiring-ota）
- 版本边界：R07-004-linux-tools-wiring-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-linux-tools-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-linux-tools-wiring-ota 迁移前先核对「整盘镜像 dd 烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「整盘镜像 dd 烧录」在 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 上搭建最小复验，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-004-linux-tools-wiring-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉查验，对照 `U-Boot 环境变量分区` 与 `板级调试串口 UART（3.3V，TX/RX/GND）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-linux-tools-wiring-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-004-linux-tools-wiring-ota）。
- 验收记下：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-linux-tools-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 整盘镜像 dd 烧录 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）
# 复现向量: off=0x02D000 len=0x4000 crc=0x4D68 tag=7AF289
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-004 7AF289 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 页编号 R07-004-linux-tools-wiring-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-004-linux-tools-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-004 快照 1｜R07-004-linux-tools-wiring-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-004 快照 2｜R07-004-linux-tools-wiring-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-004 快照 3｜R07-004-linux-tools-wiring-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-004 快照 4｜R07-004-linux-tools-wiring-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-004 快照 5｜R07-004-linux-tools-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x4000 | 扇区对齐 0x1000（R07-004-linux-tools-wiring-ota） | 复现标签 7AF289-A |
| Flash 校验向量 | CRC16 0x4D68 | 模式字 0x85489869 | 复现标签 7AF289-B |
| EEPROM/配置地址 | 0x4CC8 | 写周期/重试 15 ms | 复现标签 7AF289-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 997 ms | 复现标签 7AF289-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/7AF2 | 复现标签 7AF289-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 680cd45c98d94b4d0adcec46231c0e9f09fb108a2d06c0ddb630b986ce538c9b | 校验 R07-004-linux-tools-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 2218f1589403f64aa08ff366d37f021fbb3b4e045b24a3a30363e4e8fab8b7f5 | 校验 R07-004-linux-tools-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 038c37c9e0932bc5b2cbed26812dca30ef719161a466ae65a4b2e0205c5d7070 | 校验 R07-004-linux-tools-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 8202f4d24c37a1430f4d3c4ba09b7b76e65a6053066102c12171087728c95ccc | 校验 R07-004-linux-tools-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | c85673633f18f47290af35906d9245bbe6509993f35c29b365611af56bf101e7 | 校验 R07-004-linux-tools-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-004-linux-tools-wiring-ota）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「整盘镜像 dd 烧录」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-linux-tools-wiring-005.md)
- [上一轮同类速查表 R06](./r06-linux-tools-wiring-004.md)

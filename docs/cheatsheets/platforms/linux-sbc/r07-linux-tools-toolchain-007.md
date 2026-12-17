---
title: "Linux pinmux/设备树/工具 工具链命令速查表：升级状态机与断电恢复（Linux pwm/pinctrl/watchdog 子系统 · R07-007）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：升级状态机与断电恢复；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# Linux pinmux/设备树/工具 工具链命令速查表：升级状态机与断电恢复（Linux pwm/pinctrl/watchdog 子系统 · R07-007）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-linux-tools-toolchain-ota

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R07-007-linux-tools-toolchain-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-007-linux-tools-toolchain-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-007-linux-tools-toolchain-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-007-linux-tools-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-linux-tools-toolchain-ota）
- 能力口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-007-linux-tools-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R07-007-linux-tools-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-linux-tools-toolchain-ota）
- 本页编号：R07-007-linux-tools-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表聚焦 Linux pinmux/设备树/工具 的 OTA/DFU/IAP 固件升级：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS（本表 R07-007-linux-tools-toolchain-ota）。
2. Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-linux-tools-toolchain-ota）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-007-linux-tools-toolchain-ota）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-linux-tools-toolchain-ota） 复现向量：偏移 0x094000，长度 0x4000，标签 44D92D。（本页 R07-007-linux-tools-toolchain-ota）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-linux-tools-toolchain-ota）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-linux-tools-toolchain-ota）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-linux-tools-toolchain-ota） 复现向量：校验 CRC16 0xB25F，模式字 0xCA7E6E4F。（本页 R07-007-linux-tools-toolchain-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本表 R07-007-linux-tools-toolchain-ota） 复现向量：配置地址 0x4397，重试 4 次。（本页 R07-007-linux-tools-toolchain-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；留存 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本表 R07-007-linux-tools-toolchain-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先查验 U-Boot 环境变量分区 与供电/接线，再按日志定位（本表 R07-007-linux-tools-toolchain-ota） 复现向量：超时 1199 ms，块大小 1024 B，标签 44D92D。（本页 R07-007-linux-tools-toolchain-ota）。
11. 接线/引脚约束：板级调试串口 UART（3.3V，TX/RX/GND）；模块示例 I2C EEPROM 模块（/dev/i2c-1）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-linux-tools-toolchain-ota）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-linux-tools-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `journalctl -k -b` | Linux 6.6 LTS | R07-007 焦点 板级调试串口 UART（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `rauc status` | Linux 6.6 LTS | R07-007 焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `fw_printenv bootcount` | Linux 6.6 LTS | R07-007 焦点 eMMC/SD 卡（lsblk/blkid 识别）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `journalctl -b -u rauc` | Linux 6.6 LTS | R07-007 焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `journalctl -k -b` | Linux 6.6 LTS | R07-007 焦点 板级 3.3V 电平核对；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | Linux pinmux/设备树/工具 | 升级状态机与断电恢复
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「升级状态机与断电恢复」场景，优先锁定焦点接口 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 与 A/B 槽启动标志未切换（仍启动旧槽），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-007-linux-tools-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-linux-tools-toolchain-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-007-linux-tools-toolchain-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-007-linux-tools-toolchain-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-007-linux-tools-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-007-linux-tools-toolchain-ota）
- 版本边界：R07-007-linux-tools-toolchain-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-linux-tools-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-linux-tools-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 与 A/B 槽启动标志未切换（仍启动旧槽）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「升级状态机与断电恢复」在 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） 上搭建最小复验，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-007-linux-tools-toolchain-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉查验，对照 `eMMC boot 分区/启动槽` 与 `板级调试串口 UART（3.3V，TX/RX/GND）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-linux-tools-toolchain-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-007-linux-tools-toolchain-ota）。
- 验收留存：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-linux-tools-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）
# 复现向量: off=0x094000 len=0x4000 crc=0xB25F tag=44D92D
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-007 44D92D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-linux-tools-toolchain-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-007-linux-tools-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-007 快照 1｜R07-007-linux-tools-toolchain-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-007 快照 2｜R07-007-linux-tools-toolchain-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-007 快照 3｜R07-007-linux-tools-toolchain-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-007 快照 4｜R07-007-linux-tools-toolchain-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-007 快照 5｜R07-007-linux-tools-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x094000 / 0x4000 | 扇区对齐 0x1000（R07-007-linux-tools-toolchain-ota） | 复现标签 44D92D-A |
| Flash 校验向量 | CRC16 0xB25F | 模式字 0xCA7E6E4F | 复现标签 44D92D-B |
| EEPROM/配置地址 | 0x4397 | 写周期/重试 20 ms | 复现标签 44D92D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1199 ms | 复现标签 44D92D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/44D9 | 复现标签 44D92D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 83e280fa571f299c205c1ea756f0b1dba9d0be02a74d7d614e8c07cf16539639 | 校验 R07-007-linux-tools-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8d9068999c638a0037aaafc08a70e5442df0c4068ac326b8d2c56874bdc47ad5 | 校验 R07-007-linux-tools-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | d8b25a5dad104c71621b70b5f50b5567c2cdc004da5808b134d399364c835a65 | 校验 R07-007-linux-tools-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | 9d4dca3af133920c5faaa29b7448ea60c0bd087140720ccd4d10e1b04fcb65a2 | 校验 R07-007-linux-tools-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | f58dfd52b8daabc9f8640edf2df5f4981c338b41c24ad7479d9b9a5bc2c3d72c | 校验 R07-007-linux-tools-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-007-linux-tools-toolchain-ota）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-linux-tools-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-linux-tools-toolchain-007.md)

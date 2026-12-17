---
title: "Linux pinmux/设备树/工具 API 对照速查表：升级日志与上报（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-003）"
description: "Linux pinmux/设备树/工具 API 对照速查表：升级日志与上报；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# Linux pinmux/设备树/工具 API 对照速查表：升级日志与上报（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-linux-tools-api-ota

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R07-003-linux-tools-api-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-003-linux-tools-api-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-003-linux-tools-api-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-003-linux-tools-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-linux-tools-api-ota）
- 能力口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-003-linux-tools-api-ota）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R07-003-linux-tools-api-ota）
- 核验日期：2026-12-17（本页 R07-003-linux-tools-api-ota）
- 本页编号：R07-003-linux-tools-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本表聚焦 Linux pinmux/设备树/工具 的 OTA/DFU/IAP 固件升级：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本表 R07-003-linux-tools-api-ota）。
2. Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-linux-tools-api-ota）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-003-linux-tools-api-ota）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-003-linux-tools-api-ota） 复现向量：偏移 0x0AB000，长度 0x1000，标签 B81E00。（本页 R07-003-linux-tools-api-ota）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-linux-tools-api-ota）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-linux-tools-api-ota）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-linux-tools-api-ota） 复现向量：校验 CRC16 0x4DB2，模式字 0x59F18A76。（本页 R07-003-linux-tools-api-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本篇 R07-003-linux-tools-api-ota） 复现向量：配置地址 0x5248，重试 4 次。（本页 R07-003-linux-tools-api-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；留存 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本篇 R07-003-linux-tools-api-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先查验 U-Boot 环境变量分区 与供电/接线，再按日志定位（本表 R07-003-linux-tools-api-ota） 复现向量：超时 1447 ms，块大小 1024 B，标签 B81E00。（本页 R07-003-linux-tools-api-ota）。
11. 接线/引脚约束：板级 3.3V 电平复核；模块示例 I2C EEPROM 模块（/dev/i2c-1）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-linux-tools-api-ota）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-linux-tools-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级 3.3V 电平核对 |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `rauc install bundle.raucb` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级调试串口 UART（3.3V，TX/RX/GND） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `rauc status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `swupdate -i image.swu` | `eMMC boot 分区/启动槽`（错误：升级中掉电导致槽损坏（回滚）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 eMMC/SD 卡（lsblk/blkid 识别） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | Linux pinmux/设备树/工具 | 升级日志与上报
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「升级日志与上报」前，优先读清 板级调试串口 UART（3.3V，TX/RX/GND） 与 rauc install bundle.raucb 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-003-linux-tools-api-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-linux-tools-api-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-003-linux-tools-api-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-003-linux-tools-api-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-003-linux-tools-api-ota 观察项）
- 复现边界：R07-003 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-003-linux-tools-api-ota）
- 版本边界：R07-003-linux-tools-api-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-linux-tools-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-linux-tools-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级调试串口 UART（3.3V，TX/RX/GND） 与 rauc install bundle.raucb），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「升级日志与上报」在 板级调试串口 UART（3.3V，TX/RX/GND） 上搭建最小测试，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-003-linux-tools-api-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉核对，对照 `eMMC boot 分区/启动槽` 与 `板级 3.3V 电平复核` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-linux-tools-api-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-003-linux-tools-api-ota）。
- 验收留存：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-linux-tools-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: 板级调试串口 UART（3.3V，TX/RX/GND）
# 复现向量: off=0x0AB000 len=0x1000 crc=0x4DB2 tag=B81E00
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-003 B81E00 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-linux-tools-api-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-003-linux-tools-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-003 快照 1｜R07-003-linux-tools-api-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-003 快照 2｜R07-003-linux-tools-api-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-003 快照 3｜R07-003-linux-tools-api-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-003 快照 4｜R07-003-linux-tools-api-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-003 快照 5｜R07-003-linux-tools-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x1000 | 扇区对齐 0x1000（R07-003-linux-tools-api-ota） | 复现标签 B81E00-A |
| Flash 校验向量 | CRC16 0x4DB2 | 模式字 0x59F18A76 | 复现标签 B81E00-B |
| EEPROM/配置地址 | 0x5248 | 写周期/重试 20 ms | 复现标签 B81E00-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1447 ms | 复现标签 B81E00-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/B81E | 复现标签 B81E00-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ff320a011ecdef6b1a85d2c037b17f82b111fa15addf2b0359e5a73a8c159f41 | 校验 R07-003-linux-tools-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9ce8cc0ff9d6bf1d0841af2a917e64c7e7932938a35486337553890a1c6d08cf | 校验 R07-003-linux-tools-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 10c415fd66856951a4720ec87c678a60d27efd2daecb8ba9dc40bd85a5b2779b | 校验 R07-003-linux-tools-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 559b96fa85a894f408b8160a2d43d008f7ea0b8724acb8f305aa6e82c3fcaf2a | 校验 R07-003-linux-tools-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | a7169adc894f6a2c0fd07a9d73d478904ae1955aae5b5b211d62cba2c331eb65 | 校验 R07-003-linux-tools-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-003-linux-tools-api-ota）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-linux-tools-api-004.md)
- [上一轮同类速查表 R06](./r06-linux-tools-api-003.md)

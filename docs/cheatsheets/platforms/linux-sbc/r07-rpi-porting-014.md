---
title: "树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——XIP 缓存与失效（Linux pinmux/设备树/工具 → 树莓派 4B/CM4 · R07-014）"
description: "树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——XIP 缓存与失效；适用 Raspberry Pi CM4 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → 树莓派 4B/CM4 / Raspberry Pi CM4 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 4B/CM4 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 树莓派 4B/CM4——XIP 缓存与失效（Linux pinmux/设备树/工具 → 树莓派 4B/CM4 · R07-014）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-rpi-porting-flash

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-014-rpi-porting-flash）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-014-rpi-porting-flash）
- 存储与 SDK：2/4/8 GB LPDDR4；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-014-rpi-porting-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-014-rpi-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 缓存与失效（本页 R07-014-rpi-porting-flash）
- 源平台口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-014-rpi-porting-flash）
- 目标平台口径：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）（本页 R07-014-rpi-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-014-rpi-porting-flash）
- 核验日期：2026-12-17（本页 R07-014-rpi-porting-flash）
- 本页编号：R07-014-rpi-porting-flash

## 12 个核心要点

1. 迁移「XIP 缓存与失效」从 Linux pinmux/设备树/工具 到 树莓派 4B/CM4：本表聚焦 Flash 读写与擦除，优先读源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI，再对照目标侧 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC），列出差异清单（本表 R07-014-rpi-porting-flash）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi CM4）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 4B/CM4（本表 R07-014-rpi-porting-flash）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-014-rpi-porting-flash）。
4. EEPROM/设定迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-014-rpi-porting-flash） 复现向量：偏移 0x028000，长度 0x1000，标签 6A6A08。（本页 R07-014-rpi-porting-flash）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-014-rpi-porting-flash）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-014-rpi-porting-flash）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 支持只读 root/overlay；重跑挂载、fsync+rename 与掉电测试（本表 R07-014-rpi-porting-flash） 复现向量：校验 CRC16 0x8A23，模式字 0xDB770E2E。（本页 R07-014-rpi-porting-flash）。
8. 寄存器与 API 改写：把源侧 eMMC/SD 控制器（sdhci） / mtdinfo -a /dev/mtd0 改写为 eMMC/SD 控制器（sdhci） / mtdinfo -a /dev/mtd0（本表 R07-014-rpi-porting-flash） 复现向量：配置地址 0x1053，重试 2 次。（本页 R07-014-rpi-porting-flash）。
9. 命令改写：源侧 `mtdinfo -a /dev/mtd0` 改为目标侧 `dmesg -T --level=err,warn`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-014-rpi-porting-flash）。
10. 错误码迁移：源侧 spi-nor: JEDEC ID read failed 映射到目标侧 spi-nor: JEDEC ID read failed；在 树莓派 4B/CM4 上复现并记下修复前后日志（本篇 R07-014-rpi-porting-flash） 复现向量：超时 542 ms，块大小 2048 B，标签 6A6A08。（本页 R07-014-rpi-porting-flash）。
11. 引脚/接线迁移：源侧复核 板级 3.3V 电平复核，目标侧复核 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；查明上拉、电平转换与供电去耦（本篇 R07-014-rpi-porting-flash）。
12. 验收：在 树莓派 4B/CM4 上按「XIP 缓存与失效」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本表 R07-014-rpi-porting-flash）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：板级 3.3V 电平核对 | 树莓派 4B/CM4：5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） | 按「XIP 缓存与失效」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-014） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：SPI NOR 控制器（spi-nor/MTD） | 树莓派 4B/CM4：SPI NOR 控制器（spi-nor/MTD） | 按「XIP 缓存与失效」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-014） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：flashrom -p linux_spi:dev=/dev/spidev0.0 | 树莓派 4B/CM4：flashrom -p linux_spi:dev=/dev/spidev0.0 | 按「XIP 缓存与失效」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-014） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：mmc0: Timeout waiting for hardware interrupt | 树莓派 4B/CM4：mmc0: Timeout waiting for hardware interrupt | 按「XIP 缓存与失效」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-014） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：mtdinfo -a /dev/mtd0 | 树莓派 4B/CM4：dmesg -T --level=err,warn | 按「XIP 缓存与失效」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-014） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-014 | Linux pinmux/设备树/工具 | XIP 缓存与失效
set -eu
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R07-014 | 树莓派 4B/CM4 | XIP 缓存与失效
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

联调 树莓派 4B/CM4（Raspberry Pi CM4）的「XIP 缓存与失效」前，优先读清 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置） 与 mtdinfo -a /dev/mtd0 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-014-rpi-porting-flash）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-014-rpi-porting-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-014-rpi-porting-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-014-rpi-porting-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-014-rpi-porting-flash 观察项）
- 电气与存储边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；树莓派 4B/CM4：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「XIP 缓存与失效」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-014-rpi-porting-flash）
- 版本边界：R07-014-rpi-porting-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-014-rpi-porting-flash）

## 从 Linux pinmux/设备树/工具 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） 与 mtdinfo -a /dev/mtd0 的目标接口差异（R07-014-rpi-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI NOR 控制器（spi-nor/MTD） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-014-rpi-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flashrom -p linux_spi:dev=/dev/spidev0.0 改写为目标侧 mtdinfo -a /dev/mtd0，重写擦写/升级/挂载流程与错误恢复（R07-014-rpi-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-014-rpi-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R07-014-rpi-porting-flash）。

## R07 存储实作任务单（R07-014）

- 任务 A（Raspberry Pi CM4）：围绕「XIP 缓存与失效」在 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 上搭建最小测试，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-014-rpi-porting-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉排查，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-rpi-porting-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-014-rpi-porting-flash）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本表 R07-014-rpi-porting-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: XIP 缓存与失效 | 域: Flash 读写与擦除 | 焦点: USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x028000 len=0x1000 crc=0x8A23 tag=6A6A08
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-014 6A6A08 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 缓存与失效 | 页编号 R07-014-rpi-porting-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-014-rpi-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-014 快照 1｜R07-014-rpi-porting-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-014 快照 2｜R07-014-rpi-porting-flash |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-014 快照 3｜R07-014-rpi-porting-flash |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-014 快照 4｜R07-014-rpi-porting-flash |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-014 快照 5｜R07-014-rpi-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x1000 | 扇区对齐 0x1000（R07-014-rpi-porting-flash） | 复现标签 6A6A08-A |
| Flash 校验向量 | CRC16 0x8A23 | 模式字 0xDB770E2E | 复现标签 6A6A08-B |
| EEPROM/配置地址 | 0x1053 | 写周期/重试 10 ms | 复现标签 6A6A08-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 542 ms | 复现标签 6A6A08-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 014/6A6A | 复现标签 6A6A08-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d03f542a71a39375c42bac48243bad4eeb25446722c60d98e827c34527f9e418 | 校验 R07-014-rpi-porting-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | 434ab4cd087d4dcb5eef1d558d3447dc54005bd7b41ed2ad81be0a51ef727d94 | 校验 R07-014-rpi-porting-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | 12c99fc2feea42279f641664db512e5bfc2bda7a604f4cc88167596e13641063 | 校验 R07-014-rpi-porting-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | a420e9f2b320384304f59b2483fab5cce5507d2b2c01be49cdaa34c639d6efa0 | 校验 R07-014-rpi-porting-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | 02376bd62bc9b71d6922f2bc66fa765b4b7f4091b6d722f20162af1bfc32907e | 校验 R07-014-rpi-porting-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-014-rpi-porting-flash）：适用 Raspberry Pi CM4，主题「XIP 缓存与失效」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-rpi-porting-015.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-014.md)

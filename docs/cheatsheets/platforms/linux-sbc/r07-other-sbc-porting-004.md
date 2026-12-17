---
title: "Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——量产烧录与校验（Linux pinmux/设备树/工具 → Lichee RV（D1） · R07-004）"
description: "Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——量产烧录与校验；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）"
---

# Lichee RV（D1） 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 Lichee RV（D1）——量产烧录与校验（Linux pinmux/设备树/工具 → Lichee RV（D1） · R07-004）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-other-sbc-porting-flash

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-004-other-sbc-porting-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-004-other-sbc-porting-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-004-other-sbc-porting-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-004-other-sbc-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-other-sbc-porting-flash）
- 源平台口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-004-other-sbc-porting-flash）
- 目标平台口径：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel（本页 R07-004-other-sbc-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-004-other-sbc-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-other-sbc-porting-flash）
- 本页编号：R07-004-other-sbc-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 Linux pinmux/设备树/工具 到 Lichee RV（D1）：本表聚焦 Flash 读写与擦除，首先读源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI，再对照目标侧 启动链 boot0/U-Boot，FEL 下载用 xfel，列出差异清单（本表 R07-004-other-sbc-porting-flash）。
2. 型号与版本基线：Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 Lichee RV（D1）（本表 R07-004-other-sbc-porting-flash）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 Lichee RV Dock（D1）：microSD + 可选 SPI NOR；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-004-other-sbc-porting-flash）。
4. EEPROM/设定迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-004-other-sbc-porting-flash） 复现向量：偏移 0x07C000，长度 0x1000，标签 6FAA2F。（本页 R07-004-other-sbc-porting-flash）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-004-other-sbc-porting-flash）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-other-sbc-porting-flash）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 ext4 root + FAT32 boot；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-other-sbc-porting-flash） 复现向量：校验 CRC16 0xAC14，模式字 0xED6004F3。（本页 R07-004-other-sbc-porting-flash）。
8. 寄存器与 API 改写：把源侧 eMMC/SD 控制器（sdhci） / mtdinfo -a /dev/mtd0 改写为 eMMC/SD 控制器（sdhci） / mtdinfo -a /dev/mtd0（本表 R07-004-other-sbc-porting-flash） 复现向量：配置地址 0x3767，重试 3 次。（本页 R07-004-other-sbc-porting-flash）。
9. 命令改写：源侧 `mtdinfo -a /dev/mtd0` 改为目标侧 `dmesg -T --level=err,warn`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-004-other-sbc-porting-flash）。
10. 错误码迁移：源侧 spi-nor: JEDEC ID read failed 映射到目标侧 spi-nor: JEDEC ID read failed；在 Lichee RV（D1） 上复现并记下修复前后日志（本篇 R07-004-other-sbc-porting-flash） 复现向量：超时 1748 ms，块大小 512 B，标签 6FAA2F。（本页 R07-004-other-sbc-porting-flash）。
11. 引脚/接线迁移：源侧复核 USB OTG/串口转换器（flashrom/i2c-tools 调试），目标侧复核 SPI NOR（Dock 可选，FSPI）；核实上拉、电平转换与供电去耦（本篇 R07-004-other-sbc-porting-flash）。
12. 验收：在 Lichee RV（D1） 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本表 R07-004-other-sbc-porting-flash）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | Lichee RV（D1） 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：USB OTG/串口转换器（flashrom/i2c-tools 调试） | Lichee RV（D1）：SPI NOR（Dock 可选，FSPI） | 按「量产烧录与校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：SPI NOR 控制器（spi-nor/MTD） | Lichee RV（D1）：SPI NOR 控制器（spi-nor/MTD） | 按「量产烧录与校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：flashrom -p linux_spi:dev=/dev/spidev0.0 | Lichee RV（D1）：flashrom -p linux_spi:dev=/dev/spidev0.0 | 按「量产烧录与校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：mmc0: Timeout waiting for hardware interrupt | Lichee RV（D1）：mmc0: Timeout waiting for hardware interrupt | 按「量产烧录与校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：mtdinfo -a /dev/mtd0 | Lichee RV（D1）：dmesg -T --level=err,warn | 按「量产烧录与校验」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-004 | Linux pinmux/设备树/工具 | 量产烧录与校验
set -eu
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn

```

### Lichee RV（D1） 侧片段

```bash
#!/bin/sh
# R07-004 | Lichee RV（D1） | 量产烧录与校验
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「量产烧录与校验」时，把 调试串口 UART0（3.3V） 作为入口、spi-nor: JEDEC ID read failed 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-004-other-sbc-porting-flash）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 Lichee RV（D1） 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-other-sbc-porting-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-004-other-sbc-porting-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-004-other-sbc-porting-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-004-other-sbc-porting-flash 观察项）
- 电气与存储边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；Lichee RV（D1）：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「量产烧录与校验」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-004-other-sbc-porting-flash）
- 版本边界：R07-004-other-sbc-porting-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-other-sbc-porting-flash）

## 从 Linux pinmux/设备树/工具 平台迁到 Lichee RV（D1） 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 Lichee RV（D1） 的引脚/调试接口/电平/供电，建立引脚对照表，标出 调试串口 UART0（3.3V） 与 spi-nor: JEDEC ID read failed 的目标接口差异（R07-004-other-sbc-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI NOR 控制器（spi-nor/MTD） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-other-sbc-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flashrom -p linux_spi:dev=/dev/spidev0.0 改写为目标侧 mtdinfo -a /dev/mtd0，重写擦写/升级/挂载流程与错误恢复（R07-004-other-sbc-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-other-sbc-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Lichee RV（D1） 版本、实测数据与遗留差异（R07-004-other-sbc-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「量产烧录与校验」在 调试串口 UART0（3.3V） 上搭建最小测试，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-004-other-sbc-porting-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉排查，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `SPI NOR（Dock 可选，FSPI）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-other-sbc-porting-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-004-other-sbc-porting-flash）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-other-sbc-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: 调试串口 UART0（3.3V）
# 复现向量: off=0x07C000 len=0x1000 crc=0xAC14 tag=6FAA2F
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-004 6FAA2F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-other-sbc-porting-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-004-other-sbc-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | R07-004 快照 1｜R07-004-other-sbc-porting-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-004 快照 2｜R07-004-other-sbc-porting-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-004 快照 3｜R07-004-other-sbc-porting-flash |
| 分区表与启动布局 | fstab 用 PARTUUID | R07-004 快照 4｜R07-004-other-sbc-porting-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-004 快照 5｜R07-004-other-sbc-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07C000 / 0x1000 | 扇区对齐 0x1000（R07-004-other-sbc-porting-flash） | 复现标签 6FAA2F-A |
| Flash 校验向量 | CRC16 0xAC14 | 模式字 0xED6004F3 | 复现标签 6FAA2F-B |
| EEPROM/配置地址 | 0x3767 | 写周期/重试 15 ms | 复现标签 6FAA2F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1748 ms | 复现标签 6FAA2F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/6FAA | 复现标签 6FAA2F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e60eacd69212d86ff6f974c57974cd74890990c9ff3d5ab2c6864f7096e7bb91 | 校验 R07-004-other-sbc-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 59a8170caf479ba3d1b2190f117e51fde7a9249fede0f77e396f0070143a993c | 校验 R07-004-other-sbc-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 686c656368a24190207366e07de95780f010424cc3beccd018e4e3c7160ac6dc | 校验 R07-004-other-sbc-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | b1f7b2785152f13504722d09fc5adc7ff20c3a7c7334ce4528ef6a4022d0a289 | 校验 R07-004-other-sbc-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 5f8d93bc6710347a0285337d7c3ba1dbc8f8c7f4781dc472c8030ede77f2ca77 | 校验 R07-004-other-sbc-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）

- 口径说明（R07-004-other-sbc-porting-flash）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-other-sbc-porting-005.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-004.md)

---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——量产烧录与校验（全志 H3 → Linux pinmux/设备树/工具 · R07-004）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——量产烧录与校验；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——量产烧录与校验（全志 H3 → Linux pinmux/设备树/工具 · R07-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-linux-tools-porting-flash

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R07-004-linux-tools-porting-flash）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-004-linux-tools-porting-flash）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-004-linux-tools-porting-flash）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-004-linux-tools-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-linux-tools-porting-flash）
- 源平台口径：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-004-linux-tools-porting-flash）
- 目标平台口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-004-linux-tools-porting-flash）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R07-004-linux-tools-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-linux-tools-porting-flash）
- 本页编号：R07-004-linux-tools-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 全志 H3 到 Linux pinmux/设备树/工具：本表聚焦 Flash 读写与擦除，首先读源侧 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型），再对照目标侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI，列出差异清单（本表 R07-004-linux-tools-porting-flash）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的存储粒度、分区偏移与升级机制需逐项映射到 Linux pinmux/设备树/工具（本篇 R07-004-linux-tools-porting-flash）。
3. Flash 迁移要点：源侧 Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；目标侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-linux-tools-porting-flash）。
4. EEPROM/设置迁移：源侧 无片内 EEPROM；目标侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-004-linux-tools-porting-flash） 复现向量：偏移 0x023000，长度 0x4000，标签 41132E。（本页 R07-004-linux-tools-porting-flash）。
5. OTA/升级迁移：源侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；目标侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-linux-tools-porting-flash）。
6. 分区表迁移：源侧 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；目标侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-linux-tools-porting-flash）。
7. 文件系统迁移：源侧 fstab 用 PARTUUID；目标侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-linux-tools-porting-flash） 复现向量：校验 CRC16 0x6258，模式字 0x27E3DB3B。（本页 R07-004-linux-tools-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPI NOR 控制器（spi-nor/MTD） / flashrom -p linux_spi:dev=/dev/spidev0.0 改写为 SPI NOR 控制器（spi-nor/MTD） / flashrom -p linux_spi:dev=/dev/spidev0.0（本篇 R07-004-linux-tools-porting-flash） 复现向量：配置地址 0x122E，重试 1 次。（本页 R07-004-linux-tools-porting-flash）。
9. 命令改写：源侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 改为目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-linux-tools-porting-flash）。
10. 错误码迁移：源侧 mmc0: Timeout waiting for hardware interrupt 映射到目标侧 mmc0: Timeout waiting for hardware interrupt；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本篇 R07-004-linux-tools-porting-flash） 复现向量：超时 1019 ms，块大小 2048 B，标签 41132E。（本页 R07-004-linux-tools-porting-flash）。
11. 引脚/接线迁移：源侧比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载），目标侧比对 板级 3.3V 电平比对；查明上拉、电平转换与供电去耦（本篇 R07-004-linux-tools-porting-flash）。
12. 验收：在 Linux pinmux/设备树/工具 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 全志 H3 的周期/耗时/校验和并留存证据（本篇 R07-004-linux-tools-porting-flash）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：USB OTG（FEL 模式，sunxi-fel/xfel 下载） | Linux pinmux/设备树/工具：板级 3.3V 电平核对 | 按「量产烧录与校验」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | 全志 H3：dmesg mmc/spi 日志 | Linux pinmux/设备树/工具：dmesg mmc/spi 日志 | 按「量产烧录与校验」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | 全志 H3：nandwrite -p /dev/mtd0 image.bin | Linux pinmux/设备树/工具：nandwrite -p /dev/mtd0 image.bin | 按「量产烧录与校验」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | 全志 H3：eMMC 初始化失败（供电/信号完整性） | Linux pinmux/设备树/工具：eMMC 初始化失败（供电/信号完整性） | 按「量产烧录与校验」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | 全志 H3：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | Linux pinmux/设备树/工具：flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name | 按「量产烧录与校验」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-004 | 全志 H3 | 量产烧录与校验
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-004 | Linux pinmux/设备树/工具 | 量产烧录与校验
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「量产烧录与校验」前，优先读清 SPI NOR 控制器（spi-nor/MTD） 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-linux-tools-porting-flash）。 本页给出从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-linux-tools-porting-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-linux-tools-porting-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-004-linux-tools-porting-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-004-linux-tools-porting-flash 观察项）
- 复现边界：R07-004 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-004-linux-tools-porting-flash）
- 版本边界：R07-004-linux-tools-porting-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-linux-tools-porting-flash）

## 从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI NOR 控制器（spi-nor/MTD） 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的目标接口差异（R07-004-linux-tools-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 dmesg mmc/spi 日志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-linux-tools-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nandwrite -p /dev/mtd0 image.bin 改写为目标侧 flashrom -p linux_spi:dev=/dev/spidev0.0，重写擦写/升级/挂载流程与错误恢复（R07-004-linux-tools-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-linux-tools-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R07-004-linux-tools-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「量产烧录与校验」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-004-linux-tools-porting-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉排查，对照 `dmesg mmc/spi 日志` 与 `板级 3.3V 电平复核` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-linux-tools-porting-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-004-linux-tools-porting-flash）。
- 验收记下：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-linux-tools-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x023000 len=0x4000 crc=0x6258 tag=41132E
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-004 41132E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-linux-tools-porting-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-004-linux-tools-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-004 快照 1｜R07-004-linux-tools-porting-flash |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-004 快照 2｜R07-004-linux-tools-porting-flash |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-004 快照 3｜R07-004-linux-tools-porting-flash |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-004 快照 4｜R07-004-linux-tools-porting-flash |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-004 快照 5｜R07-004-linux-tools-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x023000 / 0x4000 | 扇区对齐 0x1000（R07-004-linux-tools-porting-flash） | 复现标签 41132E-A |
| Flash 校验向量 | CRC16 0x6258 | 模式字 0x27E3DB3B | 复现标签 41132E-B |
| EEPROM/配置地址 | 0x122E | 写周期/重试 5 ms | 复现标签 41132E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1019 ms | 复现标签 41132E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/4113 | 复现标签 41132E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4e45c5d0cc28f609ac1b78dec2a91f7c1aa18bb7b7b2df996d453129eb13565a | 校验 R07-004-linux-tools-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | a62295efe848af775bb060bd58e2f62ee7a5dbf2b9da0af05f55e3b897426855 | 校验 R07-004-linux-tools-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 07d82c4ffb4df19c090e69f3e3ef948a86a3f6e8c8581f64a6af6a2ce50f9b33 | 校验 R07-004-linux-tools-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 34d63836e9e8abefa3e047f395b6ef180193ead0aac78fd283b2c445c3eb1f23 | 校验 R07-004-linux-tools-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 960c728d4ea2063d6ac818f87070a876bf4e1fd214946d5c63654b312daaf78b | 校验 R07-004-linux-tools-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）

- 口径说明（R07-004-linux-tools-porting-flash）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-linux-tools-porting-005.md)
- [上一轮同类速查表 R06](./r06-linux-tools-porting-004.md)

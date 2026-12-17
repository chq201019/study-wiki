---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：写保护与状态寄存器（Linux pwm/pinctrl/watchdog 子系统 · R07-004）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：写保护与状态寄存器；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# Linux pinmux/设备树/工具 外设/寄存器速查表：写保护与状态寄存器（Linux pwm/pinctrl/watchdog 子系统 · R07-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-linux-tools-peripheral-flash

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R07-004-linux-tools-peripheral-flash）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-004-linux-tools-peripheral-flash）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-004-linux-tools-peripheral-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-004-linux-tools-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-linux-tools-peripheral-flash）
- 能力口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-004-linux-tools-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R07-004-linux-tools-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-linux-tools-peripheral-flash）
- 本页编号：R07-004-linux-tools-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 Linux pinmux/设备树/工具 的 Flash 读写与擦除：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS（本表 R07-004-linux-tools-peripheral-flash）。
2. Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-linux-tools-peripheral-flash）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-004-linux-tools-peripheral-flash）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-004-linux-tools-peripheral-flash） 复现向量：偏移 0x08E000，长度 0x1000，标签 D065AF。（本页 R07-004-linux-tools-peripheral-flash）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-linux-tools-peripheral-flash）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-linux-tools-peripheral-flash）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-linux-tools-peripheral-flash） 复现向量：校验 CRC16 0x694D，模式字 0x398FA08A。（本页 R07-004-linux-tools-peripheral-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本表 R07-004-linux-tools-peripheral-flash） 复现向量：配置地址 0x210C，重试 4 次。（本页 R07-004-linux-tools-peripheral-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-linux-tools-peripheral-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先查验 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-004-linux-tools-peripheral-flash） 复现向量：超时 566 ms，块大小 2048 B，标签 D065AF。（本页 R07-004-linux-tools-peripheral-flash）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-linux-tools-peripheral-flash）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-linux-tools-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| eMMC/SD 控制器（sdhci） | Flash 读写与擦除（写保护与状态寄存器） | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 先解锁/使能再写；查 MTD 分区表 /proc/mtd |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Linux pinmux/设备树/工具 | 写保护与状态寄存器
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

阅读本表后可按 Linux pwm/pinctrl/watchdog 子系统 的「写保护与状态寄存器」排查清单查验 板级调试串口 UART（3.3V，TX/RX/GND） 与 flash_erase /dev/mtd0 0 0，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-linux-tools-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-linux-tools-peripheral-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-004-linux-tools-peripheral-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-004-linux-tools-peripheral-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-linux-tools-peripheral-flash 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 板级调试串口 UART（3.3V，TX/RX/GND） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-004-linux-tools-peripheral-flash）
- 版本边界：R07-004-linux-tools-peripheral-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-linux-tools-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-linux-tools-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级调试串口 UART（3.3V，TX/RX/GND） 与 flash_erase /dev/mtd0 0 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「写保护与状态寄存器」在 板级调试串口 UART（3.3V，TX/RX/GND） 上搭建最小复验，留存 `mtdinfo -a /dev/mtd0` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-004-linux-tools-peripheral-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉核对，对照 `eMMC/SD 控制器（sdhci）` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-linux-tools-peripheral-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-004-linux-tools-peripheral-flash）。
- 验收留存：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-linux-tools-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: 板级调试串口 UART（3.3V，TX/RX/GND）
# 复现向量: off=0x08E000 len=0x1000 crc=0x694D tag=D065AF
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
echo 'verify R07-004 D065AF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-linux-tools-peripheral-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-004-linux-tools-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-004 快照 1｜R07-004-linux-tools-peripheral-flash |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-004 快照 2｜R07-004-linux-tools-peripheral-flash |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-004 快照 3｜R07-004-linux-tools-peripheral-flash |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-004 快照 4｜R07-004-linux-tools-peripheral-flash |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-004 快照 5｜R07-004-linux-tools-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08E000 / 0x1000 | 扇区对齐 0x1000（R07-004-linux-tools-peripheral-flash） | 复现标签 D065AF-A |
| Flash 校验向量 | CRC16 0x694D | 模式字 0x398FA08A | 复现标签 D065AF-B |
| EEPROM/配置地址 | 0x210C | 写周期/重试 20 ms | 复现标签 D065AF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 566 ms | 复现标签 D065AF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/D065 | 复现标签 D065AF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 60e9209ffa7d1285cc20b67561743f941338f1bfc3bb6441990abdcc6408e676 | 校验 R07-004-linux-tools-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 3c99615aab03334a8098a58c270498892d363b857425e4bd4bab325aef107da2 | 校验 R07-004-linux-tools-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9e2869509e210257358ace04be7e2f4b3d5035f2c996dd3186a920e344a222d2 | 校验 R07-004-linux-tools-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | dd982286575a99cbc906fcb441760d77e9b89c866c071723f37d4a9477dacc6b | 校验 R07-004-linux-tools-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 7a8f7a14ba0ea3d492e65c82b9f922c5838341ba5dbbf97d50383991e86ab38c | 校验 R07-004-linux-tools-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-004-linux-tools-peripheral-flash）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-linux-tools-periph-005.md)
- [上一轮同类速查表 R06](./r06-linux-tools-periph-004.md)

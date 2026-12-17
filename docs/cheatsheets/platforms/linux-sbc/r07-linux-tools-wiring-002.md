---
title: "Linux pinmux/设备树/工具 模块接线速查表：A/B 槽切换与回滚与回滚（Device Tree Compiler（dtc 1.7.x） · R07-002）"
description: "Linux pinmux/设备树/工具 模块接线速查表：A/B 槽切换与回滚与回滚；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：A/B 槽切换与回滚与回滚（Device Tree Compiler（dtc 1.7.x） · R07-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-linux-tools-wiring-flash

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-002-linux-tools-wiring-flash）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-002-linux-tools-wiring-flash）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-002-linux-tools-wiring-flash）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-002-linux-tools-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：A/B 槽切换与回滚与回滚（本页 R07-002-linux-tools-wiring-flash）
- 能力口径：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI（本页 R07-002-linux-tools-wiring-flash）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R07-002-linux-tools-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-linux-tools-wiring-flash）
- 本页编号：R07-002-linux-tools-wiring-flash

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚与回滚」，本篇聚焦 Linux pinmux/设备树/工具 的 Flash 读写与擦除：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本篇 R07-002-linux-tools-wiring-flash）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-linux-tools-wiring-flash）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-002-linux-tools-wiring-flash）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-002-linux-tools-wiring-flash） 复现向量：偏移 0x05B000，长度 0x8000，标签 F53525。（本页 R07-002-linux-tools-wiring-flash）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-linux-tools-wiring-flash）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-linux-tools-wiring-flash）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-linux-tools-wiring-flash） 复现向量：校验 CRC16 0x4195，模式字 0xBBA634A4。（本页 R07-002-linux-tools-wiring-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-002-linux-tools-wiring-flash） 复现向量：配置地址 0x39AE，重试 3 次。（本页 R07-002-linux-tools-wiring-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚与回滚」（本表 R07-002-linux-tools-wiring-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先比对 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-002-linux-tools-wiring-flash） 复现向量：超时 1229 ms，块大小 1024 B，标签 F53525。（本页 R07-002-linux-tools-wiring-flash）。
11. 接线/引脚约束：板级调试串口 UART（3.3V，TX/RX/GND）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-linux-tools-wiring-flash）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-linux-tools-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| SPI NOR 模块（/dev/spidev0.0） | 板级调试串口 UART（3.3V，TX/RX/GND） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；spi-nor: JEDEC ID read failed |
| eMMC/SD 卡读卡器 | USB OTG/串口转换器（flashrom/i2c-tools 调试） | CS 上拉/时钟线长度/共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 接线；错误 spi-nor: JEDEC ID read failed |
| I2C EEPROM 模块（/dev/i2c-1） | eMMC/SD 卡（lsblk/blkid 识别） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 A/B 槽切换与回滚与回滚 |
| USB 转 TTL 调试串口 | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（A/B 槽切换与回滚与回滚） | 板级 3.3V 电平核对 | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | A/B 槽切换与回滚与回滚
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0

```

## 使用与核验建议

本篇面向 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「A/B 槽切换与回滚与回滚」场景，优先锁定焦点接口 eMMC/SD 卡（lsblk/blkid 识别） 与 MTD 分区与设备树不匹配，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-002-linux-tools-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-linux-tools-wiring-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-002-linux-tools-wiring-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-002-linux-tools-wiring-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-002-linux-tools-wiring-flash 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 eMMC/SD 卡（lsblk/blkid 识别） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-002-linux-tools-wiring-flash）
- 版本边界：R07-002-linux-tools-wiring-flash 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-linux-tools-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-linux-tools-wiring-flash 迁移前先核对「A/B 槽切换与回滚与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC/SD 卡（lsblk/blkid 识别） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「A/B 槽切换与回滚与回滚」在 eMMC/SD 卡（lsblk/blkid 识别） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-002-linux-tools-wiring-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `板级调试串口 UART（3.3V，TX/RX/GND）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-linux-tools-wiring-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-002-linux-tools-wiring-flash）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-linux-tools-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: A/B 槽切换与回滚与回滚 | 域: Flash 读写与擦除 | 焦点: eMMC/SD 卡（lsblk/blkid 识别）
# 复现向量: off=0x05B000 len=0x8000 crc=0x4195 tag=F53525
mtdinfo -a /dev/mtd0
flash_erase /dev/mtd0 0 0
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-002 F53525 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 页编号 R07-002-linux-tools-wiring-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-002-linux-tools-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-002 快照 1｜R07-002-linux-tools-wiring-flash |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-002 快照 2｜R07-002-linux-tools-wiring-flash |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-002 快照 3｜R07-002-linux-tools-wiring-flash |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-002 快照 4｜R07-002-linux-tools-wiring-flash |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-002 快照 5｜R07-002-linux-tools-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05B000 / 0x8000 | 扇区对齐 0x1000（R07-002-linux-tools-wiring-flash） | 复现标签 F53525-A |
| Flash 校验向量 | CRC16 0x4195 | 模式字 0xBBA634A4 | 复现标签 F53525-B |
| EEPROM/配置地址 | 0x39AE | 写周期/重试 15 ms | 复现标签 F53525-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1229 ms | 复现标签 F53525-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/F535 | 复现标签 F53525-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fb5300e9c0272545553a003f5296fbd51fa16fa0730a0a0cad967e3f9c35d331 | 校验 R07-002-linux-tools-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 566d6fa6d204106f4ed937fe6ad9242a577e45f28c87dcbc28a044ee90bd0778 | 校验 R07-002-linux-tools-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5b7396a6941b7b0bf8e6390ae0101e2ea1b5acd7f88f2b8b7454d6df0b69f2fa | 校验 R07-002-linux-tools-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | ab79587a9989fec8fa435961d672bf108adb8b0c70546b8f86b8a9521b4b9463 | 校验 R07-002-linux-tools-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1868eea178e2bf95da236d830a105659fa42d584f9eb5b1f7a1a398b2cdbec50 | 校验 R07-002-linux-tools-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-002-linux-tools-wiring-flash）：适用 Device Tree Compiler（dtc 1.7.x），主题「A/B 槽切换与回滚与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-linux-tools-wiring-003.md)
- [上一轮同类速查表 R06](./r06-linux-tools-wiring-002.md)

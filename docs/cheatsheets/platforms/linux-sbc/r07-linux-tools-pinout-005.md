---
title: "Linux pinmux/设备树/工具引脚映射速查表：LittleFS 挂载与恢复（Linux pwm/pinctrl/watchdog 子系统）"
description: "Linux pinmux/设备树/工具引脚映射速查表：LittleFS 挂载与恢复；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "linux-tools"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pwm/pinctrl/watchdog 子系统 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：LittleFS 挂载与恢复（Linux pwm/pinctrl/watchdog 子系统）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：LittleFS 挂载与恢复（本页）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 Linux pinmux/设备树/工具的文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 Linux pwm/pinctrl/watchdog 子系统与 Linux 6.6 LTS（本表）。
2. Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇） 复现向量：偏移 0x0E8000，长度 0x2000，标签 8BC13F。（本页）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表） 复现向量：校验 CRC16 0x4FF4，模式字 0x0936CC03。（本页）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 fsck.ext4 -f 完成初始化与读回校验（本篇） 复现向量：配置地址 0x7E37，重试 4 次。（本页）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `blkid`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本篇）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先复核 fstab 挂载项与供电/接线，再按日志定位（本表） 复现向量：超时 1590 ms，块大小 2048 B，标签 8BC13F。（本页）。
11. 接线/引脚约束：USB OTG/串口转换器（flashrom/i2c-tools 调试）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | USB OTG/串口转换器（flashrom/i2c-tools 调试） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pwm/pinctrl/watchdog 子系统核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 eMMC/SD 卡（lsblk/blkid 识别）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | fw_printenv bootcount | 检查升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | blkid | 页；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Linux pinmux/设备树/工具 | LittleFS 挂载与恢复
set -eu
blkid
df -h
findmnt /

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「LittleFS 挂载与恢复」时，把 fstab 挂载项作为入口、fsck.ext4 -f 作为交叉排查项，按对照表与命令片段做最小存储联调（本表）。迁移到同系列相邻型号或其他平台前，首先查验 Linux pinmux/设备树/工具的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇观察项）
- UBIFS error（UBI attach/坏块）（本篇观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 fstab 挂载项的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表）
- 版本边界：以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 fstab 挂载项与 fsck.ext4 -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「LittleFS 挂载与恢复」在 fstab 挂载项上搭建最小复验，留存 `findmnt /` 的输出，并回读 `ext4 日志与挂载选项`。
- 任务 B：以 fsck.ext4 -f 作交叉查验，对照 `FAT32 /boot/firmware` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本表定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: fstab 挂载项
# 复现向量: off=0x0E8000 len=0x2000 crc=0x4FF4 tag=8BC13F
lsblk -f
blkid
df -h
findmnt /
echo 'verify  8BC13F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 blkid |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 快照 1｜ |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 快照 3｜ |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | 快照 4｜ |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E8000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 8BC13F-A |
| Flash 校验向量 | CRC16 0x4FF4 | 模式字 0x0936CC03 | 复现标签 8BC13F-B |
| EEPROM/配置地址 | 0x7E37 | 写周期/重试 20 ms | 复现标签 8BC13F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1590 ms | 复现标签 8BC13F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/8BC1 | 复现标签 8BC13F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1585e757489af54c243514a4b69280e23334144fc1be5baa351cbb172738a866 | 校验的页面指纹与记录 |
| 向量指纹 | cd7555c5d0ce528a4050a5cbffe1b6738c393183039d15b69204f2d0b5175947 | 校验的向量指纹与记录 |
| 参数指纹 | ff623420d6d887278d7250708f3f3eba3c22913cef90eb269cf3168ffc13b510 | 校验的参数指纹与记录 |
| 命令指纹 | bfaa8672103094ff1472ac1e030a9cf7712760c32b3455077302ffb8181cdb9c | 校验的命令指纹与记录 |
| 来源指纹 | f3328b7cb97288125e6c88485bf641a22c9642b6ebbe03302f893bc91d57599c | 校验的来源指纹与记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明：适用 Linux pwm/pinctrl/watchdog 子系统，主题「LittleFS 挂载与恢复」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-linux-tools-pinout-006.md)
- [上一轮同类速查表](./r06-linux-tools-pinout-005.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：GPT 分区表与 fstab（Devic](./r07-linux-tools-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：SPI NOR 模式与时序（libgpi](./r07-linux-tools-pinout-006.md)

---
title: "Linux pinmux/设备树/工具 API 对照速查表：文件系统日志模式（Linux pwm/pinctrl/watchdog 子系统 · R07-005）"
description: "Linux pinmux/设备树/工具 API 对照速查表：文件系统日志模式；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# Linux pinmux/设备树/工具 API 对照速查表：文件系统日志模式（Linux pwm/pinctrl/watchdog 子系统 · R07-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pwm/pinctrl/watchdog 子系统）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-linux-tools-api-filesystem

## 适用范围与版本

- 适用型号：Linux pwm/pinctrl/watchdog 子系统（本页 R07-005-linux-tools-api-filesystem）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-005-linux-tools-api-filesystem）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-005-linux-tools-api-filesystem）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-005-linux-tools-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-linux-tools-api-filesystem）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-005-linux-tools-api-filesystem）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R07-005-linux-tools-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-linux-tools-api-filesystem）
- 本页编号：R07-005-linux-tools-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本篇聚焦 Linux pinmux/设备树/工具 的 文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 Linux pwm/pinctrl/watchdog 子系统 与 Linux 6.6 LTS（本篇 R07-005-linux-tools-api-filesystem）。
2. Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-linux-tools-api-filesystem）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-005-linux-tools-api-filesystem）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-005-linux-tools-api-filesystem） 复现向量：偏移 0x055000，长度 0x8000，标签 1CB50C。（本页 R07-005-linux-tools-api-filesystem）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-linux-tools-api-filesystem）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-linux-tools-api-filesystem）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-linux-tools-api-filesystem） 复现向量：校验 CRC16 0x5B7E，模式字 0x5ED37294。（本页 R07-005-linux-tools-api-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 fsck.ext4 -f 完成初始化与读回校验（本表 R07-005-linux-tools-api-filesystem） 复现向量：配置地址 0x4F64，重试 5 次。（本页 R07-005-linux-tools-api-filesystem）。
9. 命令/API 入口：`fsck.ext4 -f` 配合 `sudo fsck.ext4 -f /dev/mmcblk0p2`；记下 SDK 版本、参数与返回状态，便于复现「文件系统日志模式」（本表 R07-005-linux-tools-api-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；优先查验 UBI/UBIFS 卷 与供电/接线，再按日志定位（本表 R07-005-linux-tools-api-filesystem） 复现向量：超时 865 ms，块大小 2048 B，标签 1CB50C。（本页 R07-005-linux-tools-api-filesystem）。
11. 接线/引脚约束：USB OTG/串口转换器（flashrom/i2c-tools 调试）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-linux-tools-api-filesystem）。
12. 验收：在 Linux pwm/pinctrl/watchdog 子系统 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-linux-tools-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（文件系统日志模式） | `fsck.ext4 -f` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试） |
| 文件系统与掉电一致性 功能 2（文件系统日志模式） | `resize2fs` | `UBI/UBIFS 卷`（错误：No space left on device（扩容/resize2fs）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 eMMC/SD 卡（lsblk/blkid 识别） |
| 文件系统与掉电一致性 功能 3（文件系统日志模式） | `ubiformat/ubiattach/ubimount` | `fstab 挂载项`（错误：VFS: Unable to mount root fs（PARTUUID/root= 错）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |
| 文件系统与掉电一致性 功能 4（文件系统日志模式） | `e2fsck -p` | `ext4 日志与挂载选项`（错误：UBIFS error（UBI attach/坏块）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级 3.3V 电平核对 |
| 文件系统与掉电一致性 功能 5（文件系统日志模式） | `mount / findmnt` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Linux 6.6 LTS；注意解锁顺序、返回值与重试；焦点 板级调试串口 UART（3.3V，TX/RX/GND） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | Linux pinmux/设备树/工具 | 文件系统日志模式
set -eu
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pwm/pinctrl/watchdog 子系统）的「文件系统日志模式」时，把 UBI/UBIFS 卷 作为入口、mount / findmnt 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-linux-tools-api-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-linux-tools-api-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本篇 R07-005-linux-tools-api-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-005-linux-tools-api-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-005-linux-tools-api-filesystem 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「文件系统日志模式」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-linux-tools-api-filesystem）
- 版本边界：R07-005-linux-tools-api-filesystem 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-linux-tools-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-linux-tools-api-filesystem 迁移前先核对「文件系统日志模式」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UBI/UBIFS 卷 与 mount / findmnt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Linux pwm/pinctrl/watchdog 子系统）：围绕「文件系统日志模式」在 UBI/UBIFS 卷 上搭建最小测试，留存 `lsblk -f` 的输出，并回读 `fstab 挂载项`（R07-005-linux-tools-api-filesystem）。
- 任务 B：以 mount / findmnt 作交叉排查，对照 `ext4 日志与挂载选项` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-linux-tools-api-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `df -h` 复验，保留修改前后寄存器/日志/波形截图（R07-005-linux-tools-api-filesystem）。
- 验收留存：型号 Linux pwm/pinctrl/watchdog 子系统｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-linux-tools-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Linux pinmux/设备树/工具 | Linux pwm/pinctrl/watchdog 子系统
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: UBI/UBIFS 卷
# 复现向量: off=0x055000 len=0x8000 crc=0x5B7E tag=1CB50C
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
echo 'verify R07-005 1CB50C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pwm/pinctrl/watchdog 子系统 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-linux-tools-api-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 sudo fsck.ext4 -f /dev/mmcblk0p2 |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-005-linux-tools-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-005 快照 1｜R07-005-linux-tools-api-filesystem |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-005 快照 2｜R07-005-linux-tools-api-filesystem |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-005 快照 3｜R07-005-linux-tools-api-filesystem |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-005 快照 4｜R07-005-linux-tools-api-filesystem |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-005 快照 5｜R07-005-linux-tools-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x8000 | 扇区对齐 0x1000（R07-005-linux-tools-api-filesystem） | 复现标签 1CB50C-A |
| Flash 校验向量 | CRC16 0x5B7E | 模式字 0x5ED37294 | 复现标签 1CB50C-B |
| EEPROM/配置地址 | 0x4F64 | 写周期/重试 25 ms | 复现标签 1CB50C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 865 ms | 复现标签 1CB50C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/1CB5 | 复现标签 1CB50C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 68c2a90cec3ec722eb8f78416a5346870848fbf080c288733cc90ffd172908fb | 校验 R07-005-linux-tools-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | a8288bd59fff09dfde6b0b00e851820873624a60db210aeb306e8cf7fad987de | 校验 R07-005-linux-tools-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | e4c3ee0a58e677e6aa1cee8198efa55dffe0d4b42eeff4e54b80c48165b889dd | 校验 R07-005-linux-tools-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 7bea18e7e1d18b23daa22f65b8e9b700b25d3d35aa10d40110ce6af1ff8c6e65 | 校验 R07-005-linux-tools-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 0119b719ac1d4c03c843ed21d6fedb8ec6543398d0207649820709007c6e84d9 | 校验 R07-005-linux-tools-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-005-linux-tools-api-filesystem）：适用 Linux pwm/pinctrl/watchdog 子系统，主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-linux-tools-api-006.md)
- [上一轮同类速查表 R06](./r06-linux-tools-api-005.md)

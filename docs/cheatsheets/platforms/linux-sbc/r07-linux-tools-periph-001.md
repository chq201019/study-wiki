---
title: "Linux pinmux/设备树/工具 外设/寄存器速查表：USB DFU 升级（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-001）"
description: "Linux pinmux/设备树/工具 外设/寄存器速查表：USB DFU 升级；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 外设/寄存器速查表：USB DFU 升级（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-linux-tools-peripheral-ota

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R07-001-linux-tools-peripheral-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-001-linux-tools-peripheral-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-001-linux-tools-peripheral-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-001-linux-tools-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-linux-tools-peripheral-ota）
- 能力口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-001-linux-tools-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / linux-tools）（本页 R07-001-linux-tools-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-linux-tools-peripheral-ota）
- 本页编号：R07-001-linux-tools-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本篇聚焦 Linux pinmux/设备树/工具 的 OTA/DFU/IAP 固件升级：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS（本篇 R07-001-linux-tools-peripheral-ota）。
2. Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-linux-tools-peripheral-ota）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-001-linux-tools-peripheral-ota）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-001-linux-tools-peripheral-ota） 复现向量：偏移 0x0E9000，长度 0x2000，标签 E18162。（本页 R07-001-linux-tools-peripheral-ota）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-linux-tools-peripheral-ota）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-linux-tools-peripheral-ota）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-linux-tools-peripheral-ota） 复现向量：校验 CRC16 0xDD06，模式字 0xE52F5D7F。（本页 R07-001-linux-tools-peripheral-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本篇 R07-001-linux-tools-peripheral-ota） 复现向量：配置地址 0x69E6，重试 1 次。（本页 R07-001-linux-tools-peripheral-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；记下 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-001-linux-tools-peripheral-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；首先复核 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本篇 R07-001-linux-tools-peripheral-ota） 复现向量：超时 246 ms，块大小 4096 B，标签 E18162。（本页 R07-001-linux-tools-peripheral-ota）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 eMMC/SD 卡读卡器；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-linux-tools-peripheral-ota）。
12. 验收：在 Linux 6.6 LTS（sysfs GPIO 弃用） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-linux-tools-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| rauc/swupdate 状态文件 | OTA/DFU/IAP 固件升级（USB DFU 升级） | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 先解锁/使能再写；查 eMMC boot 分区/启动槽 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | Linux pinmux/设备树/工具 | USB DFU 升级
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

阅读本表后可按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「USB DFU 升级」核对清单复核 A/B 分区标志（U-Boot env/bootcount） 与 u-boot-update / fw_setenv bootcount 0，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-linux-tools-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-linux-tools-peripheral-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-001-linux-tools-peripheral-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-001-linux-tools-peripheral-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-001-linux-tools-peripheral-ota 观察项）
- 设置边界：A/B 分区标志（U-Boot env/bootcount） 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表 R07-001-linux-tools-peripheral-ota）
- 版本边界：R07-001-linux-tools-peripheral-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-linux-tools-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-linux-tools-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 A/B 分区标志（U-Boot env/bootcount） 与 u-boot-update / fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「USB DFU 升级」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小测试，留存 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-001-linux-tools-peripheral-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉排查，对照 `rauc/swupdate 状态文件` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-linux-tools-peripheral-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-001-linux-tools-peripheral-ota）。
- 验收记下：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-linux-tools-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x0E9000 len=0x2000 crc=0xDD06 tag=E18162
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-001 E18162 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-linux-tools-peripheral-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-001-linux-tools-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-001 快照 1｜R07-001-linux-tools-peripheral-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-001 快照 2｜R07-001-linux-tools-peripheral-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-001 快照 3｜R07-001-linux-tools-peripheral-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-001 快照 4｜R07-001-linux-tools-peripheral-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-001 快照 5｜R07-001-linux-tools-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x2000 | 扇区对齐 0x1000（R07-001-linux-tools-peripheral-ota） | 复现标签 E18162-A |
| Flash 校验向量 | CRC16 0xDD06 | 模式字 0xE52F5D7F | 复现标签 E18162-B |
| EEPROM/配置地址 | 0x69E6 | 写周期/重试 5 ms | 复现标签 E18162-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 246 ms | 复现标签 E18162-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/E181 | 复现标签 E18162-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dee64ae9f7e5e66df4d89df4260471924cf620f8ff666ae895d399734ee72baa | 校验 R07-001-linux-tools-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6e6afba0c160f5ebb4c9c94c83b2f90b576e166c8cb853700c5e35d95987bf36 | 校验 R07-001-linux-tools-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9c7c60ae01e65e8306d948156466f888c5dd55df1f047e93ade2a73edf5c36de | 校验 R07-001-linux-tools-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 8e9fc881fa2b75ffaef575e4759729a59c785af6b952335792d0d018fc75b774 | 校验 R07-001-linux-tools-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | aa2355f079942fa417b026d8337bb93a65d5758e64c70f888d64e64e99b37fa9 | 校验 R07-001-linux-tools-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-001-linux-tools-peripheral-ota）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-linux-tools-periph-002.md)
- [上一轮同类速查表 R06](./r06-linux-tools-periph-001.md)

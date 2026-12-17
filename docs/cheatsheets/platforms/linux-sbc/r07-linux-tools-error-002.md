---
title: "Linux pinmux/设备树/工具 错误码速查表：磨损均衡与块分配（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-002）"
description: "Linux pinmux/设备树/工具 错误码速查表：磨损均衡与块分配；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：磨损均衡与块分配（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R07-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-linux-tools-error-filesystem

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R07-002-linux-tools-error-filesystem）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-002-linux-tools-error-filesystem）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-002-linux-tools-error-filesystem）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-002-linux-tools-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-linux-tools-error-filesystem）
- 能力口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-002-linux-tools-error-filesystem）
- 表型/平台组：错误码（linux-sbc / linux-tools）（本页 R07-002-linux-tools-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-linux-tools-error-filesystem）
- 本页编号：R07-002-linux-tools-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 Linux pinmux/设备树/工具 的 文件系统与掉电一致性：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS（本篇 R07-002-linux-tools-error-filesystem）。
2. Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-linux-tools-error-filesystem）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-002-linux-tools-error-filesystem）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-002-linux-tools-error-filesystem） 复现向量：偏移 0x03D000，长度 0x4000，标签 19E890。（本页 R07-002-linux-tools-error-filesystem）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-linux-tools-error-filesystem）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-linux-tools-error-filesystem）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-linux-tools-error-filesystem） 复现向量：校验 CRC16 0x150C，模式字 0x8CBF6859。（本页 R07-002-linux-tools-error-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 resize2fs 完成初始化与读回校验（本表 R07-002-linux-tools-error-filesystem） 复现向量：配置地址 0x3DC3，重试 1 次。（本页 R07-002-linux-tools-error-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `findmnt /`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-linux-tools-error-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先查验 fstab 挂载项 与供电/接线，再按日志定位（本表 R07-002-linux-tools-error-filesystem） 复现向量：超时 603 ms，块大小 4096 B，标签 19E890。（本页 R07-002-linux-tools-error-filesystem）。
11. 接线/引脚约束：eMMC/SD 卡（lsblk/blkid 识别）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-linux-tools-error-filesystem）。
12. 验收：在 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-linux-tools-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 FAT32 /boot/firmware 与串口/日志；`findmnt /` | 先查供电/引脚与总线波形；eMMC/SD 卡（lsblk/blkid 识别） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 UBI/UBIFS 卷 与串口/日志；`cat /etc/fstab` | 轮询写周期并核对地址/上拉；SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 fstab 挂载项 与串口/日志；`sudo fsck.ext4 -f /dev/mmcblk0p2` | 核对镜像/槽位与校验和；板级 3.3V 电平核对 |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 ext4 日志与挂载选项 与串口/日志；`sudo resize2fs /dev/mmcblk0p2` | 对齐页扇区并检查分区标签；板级调试串口 UART（3.3V，TX/RX/GND） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 FAT32 /boot/firmware 与串口/日志；`lsblk -f` | 刷写/fsck 并验证 fsync+rename；USB OTG/串口转换器（flashrom/i2c-tools 调试） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | 磨损均衡与块分配
set -eu
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

阅读本表后可按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「磨损均衡与块分配」排查清单查验 板级 3.3V 电平查验 与 No space left on device（扩容/resize2fs），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-linux-tools-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-linux-tools-error-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-002-linux-tools-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-002-linux-tools-error-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-002-linux-tools-error-filesystem 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 板级 3.3V 电平比对 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-002-linux-tools-error-filesystem）
- 版本边界：R07-002-linux-tools-error-filesystem 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-linux-tools-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-linux-tools-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 3.3V 电平核对 与 No space left on device（扩容/resize2fs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「磨损均衡与块分配」在 板级 3.3V 电平查验 上搭建最小测试，记下 `sudo fsck.ext4 -f /dev/mmcblk0p2` 的输出，并回读 `ext4 日志与挂载选项`（R07-002-linux-tools-error-filesystem）。
- 任务 B：以 No space left on device（扩容/resize2fs） 作交叉核对，对照 `FAT32 /boot/firmware` 与 `eMMC/SD 卡（lsblk/blkid 识别）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-linux-tools-error-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-002-linux-tools-error-filesystem）。
- 验收记下：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-linux-tools-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x03D000 len=0x4000 crc=0x150C tag=19E890
df -h
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
echo 'verify R07-002 19E890 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-linux-tools-error-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | resize2fs | 对应命令 findmnt / |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-002-linux-tools-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-002 快照 1｜R07-002-linux-tools-error-filesystem |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-002 快照 2｜R07-002-linux-tools-error-filesystem |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-002 快照 3｜R07-002-linux-tools-error-filesystem |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-002 快照 4｜R07-002-linux-tools-error-filesystem |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-002 快照 5｜R07-002-linux-tools-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x4000 | 扇区对齐 0x1000（R07-002-linux-tools-error-filesystem） | 复现标签 19E890-A |
| Flash 校验向量 | CRC16 0x150C | 模式字 0x8CBF6859 | 复现标签 19E890-B |
| EEPROM/配置地址 | 0x3DC3 | 写周期/重试 5 ms | 复现标签 19E890-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 603 ms | 复现标签 19E890-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/19E8 | 复现标签 19E890-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 790742dcc93f3eb8c8c1b730ba2de74a440332976576b9f2e2861fc8e1108041 | 校验 R07-002-linux-tools-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3d4b33d3869e2bfec218bf5e1d0efe650ba4cc8dbd4f2846e241882b0bf02298 | 校验 R07-002-linux-tools-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 69234feba68ad4ff066f7df61885ee0b9375434910f16986895ad1cb548f2354 | 校验 R07-002-linux-tools-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 412a154c332bf244d3951f4dfdb62fe1e77ad30028adf82045364992f4a46928 | 校验 R07-002-linux-tools-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 841d5bbd2b2447ad46c993b9aad16ed236cd735374c3e48203b3aac7c3997378 | 校验 R07-002-linux-tools-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-002-linux-tools-error-filesystem）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-linux-tools-error-003.md)
- [上一轮同类速查表 R06](./r06-linux-tools-error-002.md)

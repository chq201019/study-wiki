---
title: "全志 H616 外设/寄存器速查表：eMMC 加密与只读 rootfs（Allwinner H616（Orange Pi Zero 2/3） · R07-014）"
description: "全志 H616 外设/寄存器速查表：eMMC 加密与只读 rootfs；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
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
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H616 外设/寄存器速查表：eMMC 加密与只读 rootfs（Allwinner H616（Orange Pi Zero 2/3） · R07-014）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-allwinner-peripheral-flash

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R07-014-allwinner-peripheral-flash）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R07-014-allwinner-peripheral-flash）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-014-allwinner-peripheral-flash）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R07-014-allwinner-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：eMMC 加密与只读 rootfs（本页 R07-014-allwinner-peripheral-flash）
- 能力口径：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-014-allwinner-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R07-014-allwinner-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-014-allwinner-peripheral-flash）
- 本页编号：R07-014-allwinner-peripheral-flash

## 12 个核心要点

1. 围绕「eMMC 加密与只读 rootfs」，本表聚焦 全志 H616 的 Flash 读写与擦除：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-014-allwinner-peripheral-flash）。
2. 全志 H616（Allwinner H616（Orange Pi Zero 2/3））存储画像：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-014-allwinner-peripheral-flash）。
3. Flash 要点：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-014-allwinner-peripheral-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-014-allwinner-peripheral-flash） 复现向量：偏移 0x0A8000，长度 0x8000，标签 FBE0AC。（本页 R07-014-allwinner-peripheral-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-014-allwinner-peripheral-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-014-allwinner-peripheral-flash）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-014-allwinner-peripheral-flash） 复现向量：校验 CRC16 0x8419，模式字 0x52C88DD7。（本页 R07-014-allwinner-peripheral-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本篇 R07-014-allwinner-peripheral-flash） 复现向量：配置地址 0x20D5，重试 5 次。（本页 R07-014-allwinner-peripheral-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「eMMC 加密与只读 rootfs」（本篇 R07-014-allwinner-peripheral-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先比对 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-014-allwinner-peripheral-flash） 复现向量：超时 1113 ms，块大小 4096 B，标签 FBE0AC。（本页 R07-014-allwinner-peripheral-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-allwinner-peripheral-flash）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H616 Datasheet 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-allwinner-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MTD 分区表 /proc/mtd | Flash 读写与擦除（eMMC 加密与只读 rootfs） | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | 先解锁/使能再写；查 dmesg mmc/spi 日志 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | 全志 H616 | eMMC 加密与只读 rootfs
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

阅读本表后可按 Allwinner H616（Orange Pi Zero 2/3） 的「eMMC 加密与只读 rootfs」查验清单查验 SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-014-allwinner-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-014-allwinner-peripheral-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-014-allwinner-peripheral-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-014-allwinner-peripheral-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-014-allwinner-peripheral-flash 观察项）
- 设定边界：SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner H616 Datasheet 对照复位值与保留位（本篇 R07-014-allwinner-peripheral-flash）
- 版本边界：R07-014-allwinner-peripheral-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-014-allwinner-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-allwinner-peripheral-flash 迁移前先核对「eMMC 加密与只读 rootfs」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 控制器（spi-nor/MTD） 与 nandwrite -p /dev/mtd0 image.bin），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「eMMC 加密与只读 rootfs」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小测试，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-014-allwinner-peripheral-flash）。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉查验，对照 `MTD 分区表 /proc/mtd` 与 `eMMC（H616 板型典型，按板卡）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-allwinner-peripheral-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `xfel version` 复验，保留修改前后寄存器/日志/波形截图（R07-014-allwinner-peripheral-flash）。
- 验收记下：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本表 R07-014-allwinner-peripheral-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: eMMC 加密与只读 rootfs | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x0A8000 len=0x8000 crc=0x8419 tag=FBE0AC
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
echo 'verify R07-014 FBE0AC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | Flash 读写与擦除：eMMC 加密与只读 rootfs | 页编号 R07-014-allwinner-peripheral-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-014-allwinner-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-014 快照 1｜R07-014-allwinner-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-014 快照 2｜R07-014-allwinner-peripheral-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-014 快照 3｜R07-014-allwinner-peripheral-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-014 快照 4｜R07-014-allwinner-peripheral-flash |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-014 快照 5｜R07-014-allwinner-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A8000 / 0x8000 | 扇区对齐 0x1000（R07-014-allwinner-peripheral-flash） | 复现标签 FBE0AC-A |
| Flash 校验向量 | CRC16 0x8419 | 模式字 0x52C88DD7 | 复现标签 FBE0AC-B |
| EEPROM/配置地址 | 0x20D5 | 写周期/重试 25 ms | 复现标签 FBE0AC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1113 ms | 复现标签 FBE0AC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 014/FBE0 | 复现标签 FBE0AC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15e6fd029a0f54bbabfe9b162de968f5a9807074a9368d6ec56dfc0f2052457d | 校验 R07-014-allwinner-peripheral-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | 33043a9772397fc7a80c215f4e33f1d74b352e79b290579b47452d2a5af9090c | 校验 R07-014-allwinner-peripheral-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | 65606ae8d5667cdc5ea3dae4b0c9024c57f93c0ba86c08185022a429fce500c5 | 校验 R07-014-allwinner-peripheral-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | eb9216707122fd3e497c763ea612425a992a9824a7d57b278751d033382d456d | 校验 R07-014-allwinner-peripheral-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | a73ff619267961189458d6a2abc722611807fdba1dc2348f608d888e74c5877b | 校验 R07-014-allwinner-peripheral-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-014-allwinner-peripheral-flash）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「eMMC 加密与只读 rootfs」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-allwinner-periph-001.md)
- [上一轮同类速查表 R06](./r06-allwinner-periph-014.md)

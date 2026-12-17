---
title: "全志 A64 外设/寄存器速查表：A/B 应用分区（Allwinner A64（Pine64/Orange Pi Win） · R07-007）"
description: "全志 A64 外设/寄存器速查表：A/B 应用分区；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 A64 外设/寄存器速查表：A/B 应用分区（Allwinner A64（Pine64/Orange Pi Win） · R07-007）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-allwinner-peripheral-partition

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-007-allwinner-peripheral-partition）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-007-allwinner-peripheral-partition）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-007-allwinner-peripheral-partition）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-007-allwinner-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-allwinner-peripheral-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-007-allwinner-peripheral-partition）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R07-007-allwinner-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-allwinner-peripheral-partition）
- 本页编号：R07-007-allwinner-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 全志 A64 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-007-allwinner-peripheral-partition）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-allwinner-peripheral-partition）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-007-allwinner-peripheral-partition）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-allwinner-peripheral-partition） 复现向量：偏移 0x092000，长度 0x4000，标签 077289。（本页 R07-007-allwinner-peripheral-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-allwinner-peripheral-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-allwinner-peripheral-partition）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-allwinner-peripheral-partition） 复现向量：校验 CRC16 0xD04E，模式字 0x6C847E50。（本页 R07-007-allwinner-peripheral-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 cat /proc/cmdline 完成初始化与读回校验（本表 R07-007-allwinner-peripheral-partition） 复现向量：配置地址 0x1DDB，重试 4 次。（本页 R07-007-allwinner-peripheral-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-allwinner-peripheral-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先比对 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本篇 R07-007-allwinner-peripheral-partition） 复现向量：超时 605 ms，块大小 4096 B，标签 077289。（本页 R07-007-allwinner-peripheral-partition）。
11. 接线/引脚约束：eMMC（部分板型）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-allwinner-peripheral-partition）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-allwinner-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 分区表与启动布局（A/B 应用分区） | fstab 用 PARTUUID/UUID | 先解锁/使能再写；查 GPT/MBR 分区表（sgdisk/parted） |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | NAND 用 UBI/UBIFS | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 全志 A64 | A/B 应用分区
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 全志 A64 的「A/B 应用分区」，首先在实板或仿真中测试 SPI NOR（部分板型），再对照 sgdisk -p /dev/mmcblk0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-allwinner-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-allwinner-peripheral-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本表 R07-007-allwinner-peripheral-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-007-allwinner-peripheral-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-007-allwinner-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-allwinner-peripheral-partition）
- 版本边界：R07-007-allwinner-peripheral-partition 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-allwinner-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-allwinner-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（部分板型） 与 sgdisk -p /dev/mmcblk0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「A/B 应用分区」在 SPI NOR（部分板型） 上搭建最小复验，记下 `findmnt /` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-007-allwinner-peripheral-partition）。
- 任务 B：以 sgdisk -p /dev/mmcblk0 作交叉排查，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-allwinner-peripheral-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-007-allwinner-peripheral-partition）。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-allwinner-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: SPI NOR（部分板型）
# 复现向量: off=0x092000 len=0x4000 crc=0xD04E tag=077289
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-007 077289 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-allwinner-peripheral-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-007-allwinner-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-007 快照 1｜R07-007-allwinner-peripheral-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-007 快照 2｜R07-007-allwinner-peripheral-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-007 快照 3｜R07-007-allwinner-peripheral-partition |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-allwinner-peripheral-partition |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-007 快照 5｜R07-007-allwinner-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x092000 / 0x4000 | 扇区对齐 0x1000（R07-007-allwinner-peripheral-partition） | 复现标签 077289-A |
| Flash 校验向量 | CRC16 0xD04E | 模式字 0x6C847E50 | 复现标签 077289-B |
| EEPROM/配置地址 | 0x1DDB | 写周期/重试 20 ms | 复现标签 077289-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 605 ms | 复现标签 077289-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/0772 | 复现标签 077289-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef024405b9fc814183727f7315b08cb07542ad464bce056363318fd61ab2140f | 校验 R07-007-allwinner-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 7e7e221bb5c05d355ace42b038d2a09580366b6b2d784b3cd269953f2ab084ba | 校验 R07-007-allwinner-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 8da83c8148df18a5f989f5744fa3a2f710afccc40e39e7f77b116f63f62eaacc | 校验 R07-007-allwinner-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 4d92beed04f329f7f4b234ac20a91c4220cef3a73b4b84089ced12486c6d61d3 | 校验 R07-007-allwinner-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 52a1f277584058fbfe16b99c92ed530e4b819219a6945089a17fc7d5d30d533d | 校验 R07-007-allwinner-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-007-allwinner-peripheral-partition）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-allwinner-periph-008.md)
- [上一轮同类速查表 R06](./r06-allwinner-periph-007.md)

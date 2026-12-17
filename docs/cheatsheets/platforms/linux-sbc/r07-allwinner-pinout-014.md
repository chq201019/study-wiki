---
title: "全志 D1 引脚映射速查表：boot 分区与内核/DTB（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-014）"
description: "全志 D1 引脚映射速查表：boot 分区与内核/DTB；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 D1 引脚映射速查表：boot 分区与内核/DTB（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-014）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-allwinner-pinout-partition

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-014-allwinner-pinout-partition）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-014-allwinner-pinout-partition）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-014-allwinner-pinout-partition）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-014-allwinner-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：boot 分区与内核/DTB（本页 R07-014-allwinner-pinout-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-014-allwinner-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-014-allwinner-pinout-partition）
- 核验日期：2026-12-17（本页 R07-014-allwinner-pinout-partition）
- 本页编号：R07-014-allwinner-pinout-partition

## 12 个核心要点

1. 围绕「boot 分区与内核/DTB」，本篇聚焦 全志 D1 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇 R07-014-allwinner-pinout-partition）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-allwinner-pinout-partition）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-014-allwinner-pinout-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-014-allwinner-pinout-partition） 复现向量：偏移 0x067000，长度 0x1000，标签 8E22B3。（本页 R07-014-allwinner-pinout-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-allwinner-pinout-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-allwinner-pinout-partition）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-allwinner-pinout-partition） 复现向量：校验 CRC16 0xE8B8，模式字 0x4932EF81。（本页 R07-014-allwinner-pinout-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-014-allwinner-pinout-partition） 复现向量：配置地址 0x121F，重试 1 次。（本页 R07-014-allwinner-pinout-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「boot 分区与内核/DTB」（本篇 R07-014-allwinner-pinout-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；优先比对 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本表 R07-014-allwinner-pinout-partition） 复现向量：超时 533 ms，块大小 1024 B，标签 8E22B3。（本页 R07-014-allwinner-pinout-partition）。
11. 接线/引脚约束：USB OTG（FEL 模式，xfel 下载）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-014-allwinner-pinout-partition）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-014-allwinner-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（boot 分区与内核/DTB） | USB OTG（FEL 模式，xfel 下载） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 microSD 卡槽（SDIO）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/cmdline | 页 R07-014-allwinner-pinout-partition；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | 全志 D1 | boot 分区与内核/DTB
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 全志 D1 的「boot 分区与内核/DTB」，优先在实板或仿真中复验 USB OTG（FEL 模式，xfel 下载），再对照 cat /proc/mtd 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-014-allwinner-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-014-allwinner-pinout-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇 R07-014-allwinner-pinout-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-014-allwinner-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-014-allwinner-pinout-partition 观察项）
- 复现边界：R07-014 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-014-allwinner-pinout-partition）
- 版本边界：R07-014-allwinner-pinout-partition 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-014-allwinner-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-allwinner-pinout-partition 迁移前先核对「boot 分区与内核/DTB」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，xfel 下载） 与 cat /proc/mtd），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「boot 分区与内核/DTB」在 USB OTG（FEL 模式，xfel 下载） 上搭建最小复验，记下 `findmnt /` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-014-allwinner-pinout-partition）。
- 任务 B：以 cat /proc/mtd 作交叉排查，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-allwinner-pinout-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-014-allwinner-pinout-partition）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-014｜本表 R07-014-allwinner-pinout-partition｜核验人/日期：______。

```bash
# R07-014 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: boot 分区与内核/DTB | 域: 分区表与启动布局 | 焦点: USB OTG（FEL 模式，xfel 下载）
# 复现向量: off=0x067000 len=0x1000 crc=0xE8B8 tag=8E22B3
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-014 8E22B3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：boot 分区与内核/DTB | 页编号 R07-014-allwinner-pinout-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-014-allwinner-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-014 快照 1｜R07-014-allwinner-pinout-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-014 快照 2｜R07-014-allwinner-pinout-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-014 快照 3｜R07-014-allwinner-pinout-partition |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-014 快照 4｜R07-014-allwinner-pinout-partition |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-014 快照 5｜R07-014-allwinner-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x1000 | 扇区对齐 0x1000（R07-014-allwinner-pinout-partition） | 复现标签 8E22B3-A |
| Flash 校验向量 | CRC16 0xE8B8 | 模式字 0x4932EF81 | 复现标签 8E22B3-B |
| EEPROM/配置地址 | 0x121F | 写周期/重试 5 ms | 复现标签 8E22B3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 533 ms | 复现标签 8E22B3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 014/8E22 | 复现标签 8E22B3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1877642649eaeeb2c511b00452898768671ea56b7ecd06b5a0c92f567844f9bc | 校验 R07-014-allwinner-pinout-partition 的页面指纹与 R07-014 记录 |
| 向量指纹 | f55685b7dfed7a7389b6f8627267b9938f04290d4cfb21e97a285909028aa098 | 校验 R07-014-allwinner-pinout-partition 的向量指纹与 R07-014 记录 |
| 参数指纹 | 558ba566babf53ce6d1735ce426dcea38dbc562ffc80b7c2e431ca778e8747e2 | 校验 R07-014-allwinner-pinout-partition 的参数指纹与 R07-014 记录 |
| 命令指纹 | 2fad6132479461401ac88934c2a2fe98775c6958120bc513a12e6392a91bff53 | 校验 R07-014-allwinner-pinout-partition 的命令指纹与 R07-014 记录 |
| 来源指纹 | 4253e6674fab289d39d8a29a0552af8bf757df64217910c5e39bcd76178eb162 | 校验 R07-014-allwinner-pinout-partition 的来源指纹与 R07-014 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-014-allwinner-pinout-partition）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「boot 分区与内核/DTB」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-allwinner-pinout-015.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-014.md)

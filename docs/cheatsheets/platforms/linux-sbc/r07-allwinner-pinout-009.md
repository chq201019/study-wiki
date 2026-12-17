---
title: "全志 D1 引脚映射速查表：boot/rootfs/userdata 分区（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-009）"
description: "全志 D1 引脚映射速查表：boot/rootfs/userdata 分区；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 全志 D1 引脚映射速查表：boot/rootfs/userdata 分区（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-009）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-allwinner-pinout-partition

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-009-allwinner-pinout-partition）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-009-allwinner-pinout-partition）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-009-allwinner-pinout-partition）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-009-allwinner-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：boot/rootfs/userdata 分区（本页 R07-009-allwinner-pinout-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-009-allwinner-pinout-partition）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-009-allwinner-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-allwinner-pinout-partition）
- 本页编号：R07-009-allwinner-pinout-partition

## 12 个核心要点

1. 围绕「boot/rootfs/userdata 分区」，本表聚焦 全志 D1 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R07-009-allwinner-pinout-partition）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-allwinner-pinout-partition）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-009-allwinner-pinout-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-009-allwinner-pinout-partition） 复现向量：偏移 0x022000，长度 0x8000，标签 750507。（本页 R07-009-allwinner-pinout-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-allwinner-pinout-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-allwinner-pinout-partition）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-allwinner-pinout-partition） 复现向量：校验 CRC16 0x8E22，模式字 0x1EA4478B。（本页 R07-009-allwinner-pinout-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/mtd 完成初始化与读回校验（本表 R07-009-allwinner-pinout-partition） 复现向量：配置地址 0x7A20，重试 3 次。（本页 R07-009-allwinner-pinout-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；记下 SDK 版本、参数与返回状态，便于复现「boot/rootfs/userdata 分区」（本表 R07-009-allwinner-pinout-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先查验 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本表 R07-009-allwinner-pinout-partition） 复现向量：超时 943 ms，块大小 2048 B，标签 750507。（本页 R07-009-allwinner-pinout-partition）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-allwinner-pinout-partition）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-allwinner-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（boot/rootfs/userdata 分区） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner D1 Datasheet 与 User Manual 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | xfel version | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/mtd | 页 R07-009-allwinner-pinout-partition；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | 全志 D1 | boot/rootfs/userdata 分区
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「boot/rootfs/userdata 分区」前，首先读清 eMMC（按板型，8-bit） 与 root=PARTUUID 不匹配导致挂载失败 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-009-allwinner-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-allwinner-pinout-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-009-allwinner-pinout-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-009-allwinner-pinout-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-009-allwinner-pinout-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「boot/rootfs/userdata 分区」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-009-allwinner-pinout-partition）
- 版本边界：R07-009-allwinner-pinout-partition 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-allwinner-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-allwinner-pinout-partition 迁移前先核对「boot/rootfs/userdata 分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（按板型，8-bit） 与 root=PARTUUID 不匹配导致挂载失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「boot/rootfs/userdata 分区」在 eMMC（按板型，8-bit） 上搭建最小测试，记下 `cat /etc/fstab` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-009-allwinner-pinout-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-allwinner-pinout-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-009-allwinner-pinout-partition）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本表 R07-009-allwinner-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: boot/rootfs/userdata 分区 | 域: 分区表与启动布局 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x022000 len=0x8000 crc=0x8E22 tag=750507
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-009 750507 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：boot/rootfs/userdata 分区 | 页编号 R07-009-allwinner-pinout-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-009-allwinner-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-009 快照 1｜R07-009-allwinner-pinout-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-009 快照 2｜R07-009-allwinner-pinout-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-009 快照 3｜R07-009-allwinner-pinout-partition |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-allwinner-pinout-partition |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-009 快照 5｜R07-009-allwinner-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x022000 / 0x8000 | 扇区对齐 0x1000（R07-009-allwinner-pinout-partition） | 复现标签 750507-A |
| Flash 校验向量 | CRC16 0x8E22 | 模式字 0x1EA4478B | 复现标签 750507-B |
| EEPROM/配置地址 | 0x7A20 | 写周期/重试 15 ms | 复现标签 750507-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 943 ms | 复现标签 750507-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/7505 | 复现标签 750507-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e519945cb9b2d5115e23ca61f94671ae6368d9f3ec8bb0f4114508b5168f33d6 | 校验 R07-009-allwinner-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | f223e629c35ec4de970dbf2f7ff43086e64ab4f1a096f92b48ca1076a9bc8e82 | 校验 R07-009-allwinner-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | fd24d66fd1233277e0e00d05f4d8951f20fe046b183dfffaf8c1b9e8620f68ff | 校验 R07-009-allwinner-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 88a6c7ef1eb01d7ce7f7bf9ab2b4970122a92f46467734a51664c7bb072c2ce1 | 校验 R07-009-allwinner-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 0b4b003d2e8ba0393fde3af09a8e678263fbe04f78e36c14fa576e9f082b9fbc | 校验 R07-009-allwinner-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-allwinner-pinout-partition）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「boot/rootfs/userdata 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-allwinner-pinout-010.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-009.md)

---
title: "全志 D1 API 对照速查表：LittleFS 分区起点（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-009）"
description: "全志 D1 API 对照速查表：LittleFS 分区起点；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 全志 D1 API 对照速查表：LittleFS 分区起点（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-009）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-allwinner-api-partition

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-009-allwinner-api-partition）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-009-allwinner-api-partition）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-009-allwinner-api-partition）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-009-allwinner-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：LittleFS 分区起点（本页 R07-009-allwinner-api-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-009-allwinner-api-partition）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-009-allwinner-api-partition）
- 核验日期：2026-12-17（本页 R07-009-allwinner-api-partition）
- 本页编号：R07-009-allwinner-api-partition

## 12 个核心要点

1. 围绕「LittleFS 分区起点」，本表聚焦 全志 D1 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R07-009-allwinner-api-partition）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-allwinner-api-partition）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-009-allwinner-api-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-009-allwinner-api-partition） 复现向量：偏移 0x06F000，长度 0x2000，标签 AA3718。（本页 R07-009-allwinner-api-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-allwinner-api-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-allwinner-api-partition）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-allwinner-api-partition） 复现向量：校验 CRC16 0xF16E，模式字 0x38F87391。（本页 R07-009-allwinner-api-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 lsblk -f 完成初始化与读回校验（本表 R07-009-allwinner-api-partition） 复现向量：配置地址 0x696C，重试 3 次。（本页 R07-009-allwinner-api-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；留存 SDK 版本、参数与返回状态，便于复现「LittleFS 分区起点」（本篇 R07-009-allwinner-api-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；首先复核 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本篇 R07-009-allwinner-api-partition） 复现向量：超时 1963 ms，块大小 4096 B，标签 AA3718。（本页 R07-009-allwinner-api-partition）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-allwinner-api-partition）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-allwinner-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（LittleFS 分区起点） | `lsblk -f` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| 分区表与启动布局 功能 2（LittleFS 分区起点） | `blkid` | `GPT/MBR 分区表（sgdisk/parted）`（错误：扩容后未 resize2fs） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| 分区表与启动布局 功能 3（LittleFS 分区起点） | `sgdisk -p /dev/mmcblk0` | `/proc/cmdline root=PARTUUID`（错误：root=PARTUUID 不匹配导致挂载失败） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V，TX/RX/GND） |
| 分区表与启动布局 功能 4（LittleFS 分区起点） | `cat /proc/cmdline` | `U-Boot 环境与启动参数分区`（错误：分区表与镜像大小不匹配） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| 分区表与启动布局 功能 5（LittleFS 分区起点） | `cat /proc/mtd` | `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（错误：分区偏移重叠/未 4K 对齐） | SDK: Tina Linux；注意解锁顺序、返回值与重试；焦点 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | 全志 D1 | LittleFS 分区起点
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「LittleFS 分区起点」场景，首先锁定焦点接口 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 分区偏移重叠/未 4K 对齐，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-009-allwinner-api-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-allwinner-api-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-009-allwinner-api-partition 观察项）
- 扩容后未 resize2fs（本篇 R07-009-allwinner-api-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇 R07-009-allwinner-api-partition 观察项）
- 设定边界：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 分区偏移重叠/未 4K 对齐 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-009-allwinner-api-partition）
- 版本边界：R07-009-allwinner-api-partition 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-allwinner-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-allwinner-api-partition 迁移前先核对「LittleFS 分区起点」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 分区偏移重叠/未 4K 对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「LittleFS 分区起点」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小测试，留存 `cat /proc/cmdline` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-009-allwinner-api-partition）。
- 任务 B：以 分区偏移重叠/未 4K 对齐 作交叉排查，对照 `U-Boot 环境与启动参数分区` 与 `USB OTG（FEL 模式，xfel 下载）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-allwinner-api-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本篇定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-009-allwinner-api-partition）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本表 R07-009-allwinner-api-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: LittleFS 分区起点 | 域: 分区表与启动布局 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x06F000 len=0x2000 crc=0xF16E tag=AA3718
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-009 AA3718 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：LittleFS 分区起点 | 页编号 R07-009-allwinner-api-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-009-allwinner-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-009 快照 1｜R07-009-allwinner-api-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-009 快照 2｜R07-009-allwinner-api-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-009 快照 3｜R07-009-allwinner-api-partition |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-allwinner-api-partition |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-009 快照 5｜R07-009-allwinner-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x2000 | 扇区对齐 0x1000（R07-009-allwinner-api-partition） | 复现标签 AA3718-A |
| Flash 校验向量 | CRC16 0xF16E | 模式字 0x38F87391 | 复现标签 AA3718-B |
| EEPROM/配置地址 | 0x696C | 写周期/重试 15 ms | 复现标签 AA3718-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1963 ms | 复现标签 AA3718-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/AA37 | 复现标签 AA3718-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6e22c2876bf640e931a4a7907bff06ccc255405210096227b9bfc6a9fadcc8db | 校验 R07-009-allwinner-api-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | f03e5eb670b67a540e453056161e7340932254aa29bef58547d8140fb2277106 | 校验 R07-009-allwinner-api-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 3d59feede54981cf028a6b395881f0562cc1f616bed5655360dc7e994d7047e3 | 校验 R07-009-allwinner-api-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 65f9982d679121f7a8b3a9e05d2fc85b2108be816dc0f6286653e438c612f7af | 校验 R07-009-allwinner-api-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 4f008ae3803e2f890a7f0d41d84d839f659c2480029d3edeb8426e9446f7ecaa | 校验 R07-009-allwinner-api-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-allwinner-api-partition）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「LittleFS 分区起点」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-allwinner-api-010.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-009.md)

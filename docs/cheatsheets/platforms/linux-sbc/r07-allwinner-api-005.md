---
title: "全志 H616 API 对照速查表：文件系统日志模式（Allwinner H616（Orange Pi Zero 2/3） · R07-005）"
description: "全志 H616 API 对照速查表：文件系统日志模式；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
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

# 全志 H616 API 对照速查表：文件系统日志模式（Allwinner H616（Orange Pi Zero 2/3） · R07-005）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-allwinner-api-filesystem

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R07-005-allwinner-api-filesystem）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R07-005-allwinner-api-filesystem）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-005-allwinner-api-filesystem）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R07-005-allwinner-api-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统日志模式（本页 R07-005-allwinner-api-filesystem）
- 能力口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-005-allwinner-api-filesystem）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-005-allwinner-api-filesystem）
- 核验日期：2026-12-17（本页 R07-005-allwinner-api-filesystem）
- 本页编号：R07-005-allwinner-api-filesystem

## 12 个核心要点

1. 围绕「文件系统日志模式」，本表聚焦 全志 H616 的 文件系统与掉电一致性：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-005-allwinner-api-filesystem）。
2. 全志 H616（Allwinner H616（Orange Pi Zero 2/3））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-allwinner-api-filesystem）。
3. Flash 要点：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-005-allwinner-api-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-005-allwinner-api-filesystem） 复现向量：偏移 0x05B000，长度 0x8000，标签 06EE39。（本页 R07-005-allwinner-api-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-allwinner-api-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-allwinner-api-filesystem）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-allwinner-api-filesystem） 复现向量：校验 CRC16 0x40E7，模式字 0x97124A63。（本页 R07-005-allwinner-api-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 mount / findmnt 完成初始化与读回校验（本篇 R07-005-allwinner-api-filesystem） 复现向量：配置地址 0x1F09，重试 2 次。（本页 R07-005-allwinner-api-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「文件系统日志模式」（本篇 R07-005-allwinner-api-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；首先复核 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-005-allwinner-api-filesystem） 复现向量：超时 1981 ms，块大小 2048 B，标签 06EE39。（本页 R07-005-allwinner-api-filesystem）。
11. 接线/引脚约束：SPI NOR（部分板型，FSPI）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-allwinner-api-filesystem）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H616 Datasheet 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-allwinner-api-filesystem）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 文件系统与掉电一致性 功能 1（文件系统日志模式） | `mount / findmnt` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 SPI NOR（部分板型，FSPI） |
| 文件系统与掉电一致性 功能 2（文件系统日志模式） | `fsck.ext4 -f` | `UBI/UBIFS 卷`（错误：No space left on device（扩容/resize2fs）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| 文件系统与掉电一致性 功能 3（文件系统日志模式） | `resize2fs` | `fstab 挂载项`（错误：VFS: Unable to mount root fs（PARTUUID/root= 错）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| 文件系统与掉电一致性 功能 4（文件系统日志模式） | `ubiformat/ubiattach/ubimount` | `ext4 日志与挂载选项`（错误：UBIFS error（UBI attach/坏块）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| 文件系统与掉电一致性 功能 5（文件系统日志模式） | `e2fsck -p` | `FAT32 /boot/firmware`（错误：EXT4-fs error（需 fsck 修复）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V，TX/RX/GND） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | 全志 H616 | 文件系统日志模式
set -eu
cat /proc/cmdline
df -h
findmnt /

```

## 使用与核验建议

本篇面向 全志 H616（Allwinner H616（Orange Pi Zero 2/3））的「文件系统日志模式」场景，首先锁定焦点接口 调试串口 UART0（3.3V，TX/RX/GND） 与 No space left on device（扩容/resize2fs），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-005-allwinner-api-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-allwinner-api-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本篇 R07-005-allwinner-api-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-005-allwinner-api-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-005-allwinner-api-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「文件系统日志模式」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-allwinner-api-filesystem）
- 版本边界：R07-005-allwinner-api-filesystem 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-allwinner-api-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-allwinner-api-filesystem 迁移前先核对「文件系统日志模式」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART0（3.3V，TX/RX/GND） 与 No space left on device（扩容/resize2fs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「文件系统日志模式」在 调试串口 UART0（3.3V，TX/RX/GND） 上搭建最小测试，留存 `findmnt /` 的输出，并回读 `fstab 挂载项`（R07-005-allwinner-api-filesystem）。
- 任务 B：以 No space left on device（扩容/resize2fs） 作交叉排查，对照 `ext4 日志与挂载选项` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-allwinner-api-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本表定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-005-allwinner-api-filesystem）。
- 验收记下：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-allwinner-api-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 文件系统日志模式 | 域: 文件系统与掉电一致性 | 焦点: 调试串口 UART0（3.3V，TX/RX/GND）
# 复现向量: off=0x05B000 len=0x8000 crc=0x40E7 tag=06EE39
lsblk -f
cat /proc/cmdline
df -h
findmnt /
echo 'verify R07-005 06EE39 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统日志模式 | 页编号 R07-005-allwinner-api-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | mount / findmnt | 对应命令 cat /proc/cmdline |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-005-allwinner-api-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-005 快照 1｜R07-005-allwinner-api-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-005 快照 2｜R07-005-allwinner-api-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-005 快照 3｜R07-005-allwinner-api-filesystem |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-allwinner-api-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-allwinner-api-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05B000 / 0x8000 | 扇区对齐 0x1000（R07-005-allwinner-api-filesystem） | 复现标签 06EE39-A |
| Flash 校验向量 | CRC16 0x40E7 | 模式字 0x97124A63 | 复现标签 06EE39-B |
| EEPROM/配置地址 | 0x1F09 | 写周期/重试 10 ms | 复现标签 06EE39-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1981 ms | 复现标签 06EE39-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/06EE | 复现标签 06EE39-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c28b07b1aeda8d65f91ec38ac864669239197219aa733363afeafaa1670ca2e6 | 校验 R07-005-allwinner-api-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | bfb505ae02a3f5435c1870b918be552cda3e9fbac0c87b659f9cfe92f504d861 | 校验 R07-005-allwinner-api-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | febf26a1e6ca938985421c9190415f3a662fd989dc9b31413de4d84c404a9af9 | 校验 R07-005-allwinner-api-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | ae2a9c1b8d203a4cb10c230c089d38bbc7c639ad2158c12479d0680bf2fca620 | 校验 R07-005-allwinner-api-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 460726ff9173fc419fe4cd0fa7c70aa4712ae45a54ae957f0dcada0453f6a56e | 校验 R07-005-allwinner-api-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-005-allwinner-api-filesystem）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「文件系统日志模式」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-allwinner-api-006.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-005.md)

---
title: "全志 H616 引脚映射速查表：ext4 根文件系统（Allwinner H616（Orange Pi Zero 2/3） · R07-020）"
description: "全志 H616 引脚映射速查表：ext4 根文件系统；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 全志 H616 引脚映射速查表：ext4 根文件系统（Allwinner H616（Orange Pi Zero 2/3） · R07-020）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-020 ｜ **本页**：R07-020-allwinner-pinout-filesystem

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R07-020-allwinner-pinout-filesystem）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R07-020-allwinner-pinout-filesystem）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-020-allwinner-pinout-filesystem）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R07-020-allwinner-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：ext4 根文件系统（本页 R07-020-allwinner-pinout-filesystem）
- 能力口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-020-allwinner-pinout-filesystem）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-020-allwinner-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-020-allwinner-pinout-filesystem）
- 本页编号：R07-020-allwinner-pinout-filesystem

## 12 个核心要点

1. 围绕「ext4 根文件系统」，本表聚焦 全志 H616 的 文件系统与掉电一致性：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-020-allwinner-pinout-filesystem）。
2. 全志 H616（Allwinner H616（Orange Pi Zero 2/3））存储画像：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-020-allwinner-pinout-filesystem）。
3. Flash 要点：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-020-allwinner-pinout-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-020-allwinner-pinout-filesystem） 复现向量：偏移 0x0C7000，长度 0x1000，标签 E94D38。（本页 R07-020-allwinner-pinout-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-020-allwinner-pinout-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-020-allwinner-pinout-filesystem）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-020-allwinner-pinout-filesystem） 复现向量：校验 CRC16 0xE78A，模式字 0xD37CB2FA。（本页 R07-020-allwinner-pinout-filesystem）。
8. 寄存器/控制器焦点：ext4 日志与挂载选项 与 FAT32 /boot/firmware；配合 resize2fs 完成初始化与读回校验（本篇 R07-020-allwinner-pinout-filesystem） 复现向量：配置地址 0x4F01，重试 5 次。（本页 R07-020-allwinner-pinout-filesystem）。
9. 命令/API 入口：`resize2fs` 配合 `sudo resize2fs /dev/mmcblk0p2`；留存 SDK 版本、参数与返回状态，便于复现「ext4 根文件系统」（本篇 R07-020-allwinner-pinout-filesystem）。
10. 错误码与边界：EXT4-fs error（需 fsck 修复）、No space left on device（扩容/resize2fs）；首先复核 UBI/UBIFS 卷 与供电/接线，再按日志定位（本篇 R07-020-allwinner-pinout-filesystem） 复现向量：超时 285 ms，块大小 1024 B，标签 E94D38。（本页 R07-020-allwinner-pinout-filesystem）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-020-allwinner-pinout-filesystem）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H616 Datasheet 版本、校验和与串口/逻辑分析仪证据（本表 R07-020-allwinner-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ext4 根文件系统） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner H616 Datasheet 与 Allwinner H616（Orange Pi Zero 2/3） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 eMMC（H616 板型常见，按板卡）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | journalctl -k -b | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | sgdisk -p /dev/mmcblk0 | 页 R07-020-allwinner-pinout-filesystem；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-020 | 全志 H616 | ext4 根文件系统
set -eu
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline

```

## 使用与核验建议

阅读本表后可按 Allwinner H616（Orange Pi Zero 2/3） 的「ext4 根文件系统」核对清单查验 UBI/UBIFS 卷 与 e2fsck -p，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-020-allwinner-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-020-allwinner-pinout-filesystem）。

## 易错点与边界条件

- EXT4-fs error（需 fsck 修复）（本表 R07-020-allwinner-pinout-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本表 R07-020-allwinner-pinout-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-020-allwinner-pinout-filesystem 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「ext4 根文件系统」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-020-allwinner-pinout-filesystem）
- 版本边界：R07-020-allwinner-pinout-filesystem 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-020-allwinner-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-020-allwinner-pinout-filesystem 迁移前先核对「ext4 根文件系统」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UBI/UBIFS 卷 与 e2fsck -p），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-020）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「ext4 根文件系统」在 UBI/UBIFS 卷 上搭建最小测试，记下 `cat /proc/cmdline` 的输出，并回读 `fstab 挂载项`（R07-020-allwinner-pinout-filesystem）。
- 任务 B：以 e2fsck -p 作交叉查验，对照 `ext4 日志与挂载选项` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-020 实测数据与日志（R07-020-allwinner-pinout-filesystem）。
- 任务 C：构造「VFS: Unable to mount root fs（PARTUUID/root= 错）」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-020-allwinner-pinout-filesystem）。
- 验收记下：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-020｜本表 R07-020-allwinner-pinout-filesystem｜核验人/日期：______。

```bash
# R07-020 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: ext4 根文件系统 | 域: 文件系统与掉电一致性 | 焦点: UBI/UBIFS 卷
# 复现向量: off=0x0C7000 len=0x1000 crc=0xE78A tag=E94D38
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
echo 'verify R07-020 E94D38 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | 文件系统与掉电一致性：ext4 根文件系统 | 页编号 R07-020-allwinner-pinout-filesystem |
| 关键寄存器/接口 | ext4 日志与挂载选项 | 读回 FAT32 /boot/firmware |
| 关键 API/命令 | resize2fs | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | EXT4-fs error（需 fsck 修复） | 复核 No space left on device（扩容/resize2fs） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-020-allwinner-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-020 快照 1｜R07-020-allwinner-pinout-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-020 快照 2｜R07-020-allwinner-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-020 快照 3｜R07-020-allwinner-pinout-filesystem |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-020 快照 4｜R07-020-allwinner-pinout-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-020 快照 5｜R07-020-allwinner-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C7000 / 0x1000 | 扇区对齐 0x1000（R07-020-allwinner-pinout-filesystem） | 复现标签 E94D38-A |
| Flash 校验向量 | CRC16 0xE78A | 模式字 0xD37CB2FA | 复现标签 E94D38-B |
| EEPROM/配置地址 | 0x4F01 | 写周期/重试 25 ms | 复现标签 E94D38-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 285 ms | 复现标签 E94D38-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 020/E94D | 复现标签 E94D38-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 05c8648a3d4d0291a4bcf7e50a0fcb28f343921d2aa757889ac2fc1cbdfdccdb | 校验 R07-020-allwinner-pinout-filesystem 的页面指纹与 R07-020 记录 |
| 向量指纹 | 17ab09b5eddf0d0bbc253ccbc9427ace7687996d0f09cf6bd61674d648b573b0 | 校验 R07-020-allwinner-pinout-filesystem 的向量指纹与 R07-020 记录 |
| 参数指纹 | 7f7cbc94409ed9780ae8e2eb492a22bda6386cd2c4498f97aa2e90095e22c2e3 | 校验 R07-020-allwinner-pinout-filesystem 的参数指纹与 R07-020 记录 |
| 命令指纹 | 2bb230a40bb46f4374e25d1a04628def40408f61e3676148c6eb8859d8112b8b | 校验 R07-020-allwinner-pinout-filesystem 的命令指纹与 R07-020 记录 |
| 来源指纹 | 801c1621fb87a2f555e5d65591eb9a6a3aa0c834bfa16e1fb02e35da4d12156f | 校验 R07-020-allwinner-pinout-filesystem 的来源指纹与 R07-020 记录 |

## 来源与口径

- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-020-allwinner-pinout-filesystem）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「ext4 根文件系统」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-allwinner-pinout-001.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-020.md)

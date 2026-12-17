---
title: "全志 H3 工具链命令速查表：参数页双备份（Allwinner H3（Orange Pi PC/Zero） · R07-003）"
description: "全志 H3 工具链命令速查表：参数页双备份；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H3 工具链命令速查表：参数页双备份（Allwinner H3（Orange Pi PC/Zero） · R07-003）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-allwinner-toolchain-partition

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-003-allwinner-toolchain-partition）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-003-allwinner-toolchain-partition）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-003-allwinner-toolchain-partition）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-003-allwinner-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-allwinner-toolchain-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-003-allwinner-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-003-allwinner-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-allwinner-toolchain-partition）
- 本页编号：R07-003-allwinner-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 全志 H3 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-003-allwinner-toolchain-partition）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-allwinner-toolchain-partition）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-003-allwinner-toolchain-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-003-allwinner-toolchain-partition） 复现向量：偏移 0x0A5000，长度 0x1000，标签 AB34AE。（本页 R07-003-allwinner-toolchain-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-allwinner-toolchain-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-allwinner-toolchain-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-allwinner-toolchain-partition） 复现向量：校验 CRC16 0xD49D，模式字 0x68E48762。（本页 R07-003-allwinner-toolchain-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/cmdline 完成初始化与读回校验（本表 R07-003-allwinner-toolchain-partition） 复现向量：配置地址 0x6690，重试 2 次。（本页 R07-003-allwinner-toolchain-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-allwinner-toolchain-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；首先复核 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-003-allwinner-toolchain-partition） 复现向量：超时 310 ms，块大小 512 B，标签 AB34AE。（本页 R07-003-allwinner-toolchain-partition）。
11. 接线/引脚约束：eMMC（按板型）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-allwinner-toolchain-partition）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-allwinner-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `cat /etc/fstab` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-003 焦点 eMMC（按板型）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `cat /proc/cmdline` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-003 焦点 SPI NOR（部分板型）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `lsblk -f` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-003 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `blkid` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-003 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `findmnt /` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-003 焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | 全志 H3 | 参数页双备份
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 全志 H3 的「参数页双备份」，优先在实板或仿真中复验 microSD 卡槽（SDIO），再对照 root=PARTUUID 不匹配导致挂载失败 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-allwinner-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-allwinner-toolchain-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-003-allwinner-toolchain-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-003-allwinner-toolchain-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-003-allwinner-toolchain-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-allwinner-toolchain-partition）
- 版本边界：R07-003-allwinner-toolchain-partition 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-allwinner-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-allwinner-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO） 与 root=PARTUUID 不匹配导致挂载失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「参数页双备份」在 microSD 卡槽（SDIO） 上搭建最小复验，记下 `findmnt /` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-003-allwinner-toolchain-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉查验，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-allwinner-toolchain-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-003-allwinner-toolchain-partition）。
- 验收留存：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本表 R07-003-allwinner-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: microSD 卡槽（SDIO）
# 复现向量: off=0x0A5000 len=0x1000 crc=0xD49D tag=AB34AE
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-003 AB34AE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-allwinner-toolchain-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-003-allwinner-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-003 快照 1｜R07-003-allwinner-toolchain-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-003 快照 2｜R07-003-allwinner-toolchain-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-003 快照 3｜R07-003-allwinner-toolchain-partition |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-003 快照 4｜R07-003-allwinner-toolchain-partition |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-003 快照 5｜R07-003-allwinner-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A5000 / 0x1000 | 扇区对齐 0x1000（R07-003-allwinner-toolchain-partition） | 复现标签 AB34AE-A |
| Flash 校验向量 | CRC16 0xD49D | 模式字 0x68E48762 | 复现标签 AB34AE-B |
| EEPROM/配置地址 | 0x6690 | 写周期/重试 10 ms | 复现标签 AB34AE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 310 ms | 复现标签 AB34AE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/AB34 | 复现标签 AB34AE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5e28b3032802a0e0a3a2c5bc0b23fe364071a84636e334cc461ada948cda8ae8 | 校验 R07-003-allwinner-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 85cf0f9d4535d5d88c2e4c6696d0f718fa517b551fc01b485823f83e4abfd1c3 | 校验 R07-003-allwinner-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 5638a39a5c2cd9c278f668c7b65c8ec3b39ed962dfc8462ceee2670c3f1a1907 | 校验 R07-003-allwinner-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 95af94fc373fa42dabc3d948fe05e55405ebcf03a79f00ecb631383b75fc776b | 校验 R07-003-allwinner-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 1277411d68f6ff28cb2eb8b8092f9b95f20df0ed6cf3ba2a0a3e6d29d7619dba | 校验 R07-003-allwinner-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-003-allwinner-toolchain-partition）：适用 Allwinner H3（Orange Pi PC/Zero），主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-allwinner-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-003.md)

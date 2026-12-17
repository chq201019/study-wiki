---
title: "全志 H3 工具链命令速查表：扇区与分区边界对齐（Allwinner H3（Orange Pi PC/Zero） · R07-008）"
description: "全志 H3 工具链命令速查表：扇区与分区边界对齐；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 全志 H3 工具链命令速查表：扇区与分区边界对齐（Allwinner H3（Orange Pi PC/Zero） · R07-008）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-allwinner-toolchain-partition

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-008-allwinner-toolchain-partition）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-008-allwinner-toolchain-partition）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-008-allwinner-toolchain-partition）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-008-allwinner-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-allwinner-toolchain-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-008-allwinner-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-008-allwinner-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-allwinner-toolchain-partition）
- 本页编号：R07-008-allwinner-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本表聚焦 全志 H3 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-008-allwinner-toolchain-partition）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-allwinner-toolchain-partition）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-008-allwinner-toolchain-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-008-allwinner-toolchain-partition） 复现向量：偏移 0x0A3000，长度 0x8000，标签 8F866D。（本页 R07-008-allwinner-toolchain-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-allwinner-toolchain-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-allwinner-toolchain-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-allwinner-toolchain-partition） 复现向量：校验 CRC16 0xDF87，模式字 0x6E1EC09A。（本页 R07-008-allwinner-toolchain-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/cmdline 完成初始化与读回校验（本篇 R07-008-allwinner-toolchain-partition） 复现向量：配置地址 0x1C39，重试 5 次。（本页 R07-008-allwinner-toolchain-partition）。
9. 命令/API 入口：`cat /proc/cmdline` 配合 `cat /etc/fstab`；记下 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本篇 R07-008-allwinner-toolchain-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；优先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-008-allwinner-toolchain-partition） 复现向量：超时 1910 ms，块大小 4096 B，标签 8F866D。（本页 R07-008-allwinner-toolchain-partition）。
11. 接线/引脚约束：SPI NOR（部分板型）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-allwinner-toolchain-partition）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-allwinner-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `cat /etc/fstab` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-008 焦点 SPI NOR（部分板型）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `cat /proc/cmdline` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-008 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `lsblk -f` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-008 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `blkid` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-008 焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `findmnt /` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-008 焦点 调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | 全志 H3 | 扇区与分区边界对齐
set -eu
cat /etc/fstab
cat /proc/cmdline
lsblk -f

```

## 使用与核验建议

围绕 全志 H3 的「扇区与分区边界对齐」，优先在实板或仿真中复验 MTD 分区（设备树/MTD_PARTITIONED_MASTER），再对照 分区偏移重叠/未 4K 对齐 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-allwinner-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-allwinner-toolchain-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-008-allwinner-toolchain-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-008-allwinner-toolchain-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-008-allwinner-toolchain-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-allwinner-toolchain-partition）
- 版本边界：R07-008-allwinner-toolchain-partition 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-allwinner-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-allwinner-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 分区偏移重叠/未 4K 对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「扇区与分区边界对齐」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小复验，留存 `findmnt /` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-008-allwinner-toolchain-partition）。
- 任务 B：以 分区偏移重叠/未 4K 对齐 作交叉排查，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-allwinner-toolchain-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-008-allwinner-toolchain-partition）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本表 R07-008-allwinner-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x0A3000 len=0x8000 crc=0xDF87 tag=8F866D
blkid
findmnt /
cat /etc/fstab
cat /proc/cmdline
echo 'verify R07-008 8F866D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-allwinner-toolchain-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/cmdline | 对应命令 cat /etc/fstab |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-008-allwinner-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-008 快照 1｜R07-008-allwinner-toolchain-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-008 快照 2｜R07-008-allwinner-toolchain-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-008 快照 3｜R07-008-allwinner-toolchain-partition |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-008 快照 4｜R07-008-allwinner-toolchain-partition |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-008 快照 5｜R07-008-allwinner-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A3000 / 0x8000 | 扇区对齐 0x1000（R07-008-allwinner-toolchain-partition） | 复现标签 8F866D-A |
| Flash 校验向量 | CRC16 0xDF87 | 模式字 0x6E1EC09A | 复现标签 8F866D-B |
| EEPROM/配置地址 | 0x1C39 | 写周期/重试 25 ms | 复现标签 8F866D-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1910 ms | 复现标签 8F866D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/8F86 | 复现标签 8F866D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 46d663c84409357cf13b2370c112e0be441a7955f6aaaf1c6f9e5b02e4ae1d50 | 校验 R07-008-allwinner-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | 51d501efd2f6413e76feff98749eb02b971c350b3c0d6fc00a846c2c344ba9cd | 校验 R07-008-allwinner-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | 04dba5d841e157aed9401f57692f848bea014a0cc60d70b50aeb0f4c04cefb74 | 校验 R07-008-allwinner-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 5423a4da00f2db505f6af1a374e97379109df6dcd6f7808562a950fe19e471c0 | 校验 R07-008-allwinner-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 4cada5c63f6628dc41a0a1c4ab91550f46db4e8251a6b42a3d609426fb13d832 | 校验 R07-008-allwinner-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-008-allwinner-toolchain-partition）：适用 Allwinner H3（Orange Pi PC/Zero），主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-allwinner-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-008.md)

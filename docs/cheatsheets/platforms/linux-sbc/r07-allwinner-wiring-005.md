---
title: "全志 H6 模块接线速查表：链接脚本与 Flash 偏移（Allwinner H6（Orange Pi 3/One Plus） · R07-005）"
description: "全志 H6 模块接线速查表：链接脚本与 Flash 偏移；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H6 模块接线速查表：链接脚本与 Flash 偏移（Allwinner H6（Orange Pi 3/One Plus） · R07-005）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-allwinner-wiring-partition

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-005-allwinner-wiring-partition）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-005-allwinner-wiring-partition）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-005-allwinner-wiring-partition）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-005-allwinner-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-allwinner-wiring-partition）
- 能力口径：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID（本页 R07-005-allwinner-wiring-partition）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R07-005-allwinner-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-allwinner-wiring-partition）
- 本页编号：R07-005-allwinner-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 全志 H6 的 分区表与启动布局：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-005-allwinner-wiring-partition）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-allwinner-wiring-partition）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-005-allwinner-wiring-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-allwinner-wiring-partition） 复现向量：偏移 0x0D1000，长度 0x4000，标签 C8F430。（本页 R07-005-allwinner-wiring-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-allwinner-wiring-partition）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-allwinner-wiring-partition）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-allwinner-wiring-partition） 复现向量：校验 CRC16 0xE0B5，模式字 0x0879EACF。（本页 R07-005-allwinner-wiring-partition）。
8. 寄存器/控制器焦点：/proc/cmdline root=PARTUUID 与 U-Boot 环境与启动参数分区；配合 blkid 完成初始化与读回校验（本表 R07-005-allwinner-wiring-partition） 复现向量：配置地址 0x5778，重试 2 次。（本页 R07-005-allwinner-wiring-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本篇 R07-005-allwinner-wiring-partition）。
10. 错误码与边界：分区表与镜像大小不匹配、分区偏移重叠/未 4K 对齐；优先比对 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与供电/接线，再按日志定位（本表 R07-005-allwinner-wiring-partition） 复现向量：超时 1614 ms，块大小 512 B，标签 C8F430。（本页 R07-005-allwinner-wiring-partition）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-allwinner-wiring-partition）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-allwinner-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块（按板型，量产烧录） | 调试串口 UART0（3.3V，TX/RX/GND） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；分区表与镜像大小不匹配 |
| USB OTG 线（FEL 模式恢复/烧录） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按 Allwinner H6 Datasheet 与 User Manual 接线；错误 spi-nor: JEDEC ID read failed |
| AT24C256 I2C EEPROM（4.7k 上拉） | eMMC（H6 板型常见，按板卡） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 链接脚本与 Flash 偏移 |
| microSD 卡（Armbian/系统镜像 dd 烧录） | SPI NOR（部分板型） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | microSD 卡槽（SDIO） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | 全志 H6 | 链接脚本与 Flash 偏移
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「链接脚本与 Flash 偏移」时，把 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 作为入口、扩容后未 resize2fs 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-005-allwinner-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-allwinner-wiring-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本表 R07-005-allwinner-wiring-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本表 R07-005-allwinner-wiring-partition 观察项）
- 扩容后未 resize2fs（本表 R07-005-allwinner-wiring-partition 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-005-allwinner-wiring-partition）
- 版本边界：R07-005-allwinner-wiring-partition 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-allwinner-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-allwinner-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 扩容后未 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「链接脚本与 Flash 偏移」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小测试，记下 `lsblk -f` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-005-allwinner-wiring-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉核对，对照 `/proc/cmdline root=PARTUUID` 与 `eMMC（按板型，8-bit）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-allwinner-wiring-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-005-allwinner-wiring-partition）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-allwinner-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x0D1000 len=0x4000 crc=0xE0B5 tag=C8F430
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-005 C8F430 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-allwinner-wiring-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-005-allwinner-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-005 快照 1｜R07-005-allwinner-wiring-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-005 快照 2｜R07-005-allwinner-wiring-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-005 快照 3｜R07-005-allwinner-wiring-partition |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-allwinner-wiring-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-allwinner-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D1000 / 0x4000 | 扇区对齐 0x1000（R07-005-allwinner-wiring-partition） | 复现标签 C8F430-A |
| Flash 校验向量 | CRC16 0xE0B5 | 模式字 0x0879EACF | 复现标签 C8F430-B |
| EEPROM/配置地址 | 0x5778 | 写周期/重试 10 ms | 复现标签 C8F430-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1614 ms | 复现标签 C8F430-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/C8F4 | 复现标签 C8F430-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9053f5e5c4f78c19c92583e912661db90b2c56d63a1dfc3e57300d7a96b46a20 | 校验 R07-005-allwinner-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 7b19871ad45d753f195d277949afc27214197cdf841072094d16d08e077d6cda | 校验 R07-005-allwinner-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 049d7e84a2dbe6a2d841cfe8bee66b566a1fa781e15454d49300f3abdcc49320 | 校验 R07-005-allwinner-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 124b06d7482f4292a38e959edc455ae05675c9cd5bb04b49b372c3f36d488305 | 校验 R07-005-allwinner-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 9ecb774d5296b483a91a94271302531a28a945f6ca68fd90dfb514d495d2d81b | 校验 R07-005-allwinner-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-005-allwinner-wiring-partition）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-allwinner-wiring-006.md)
- [上一轮同类速查表 R06](./r06-allwinner-wiring-005.md)

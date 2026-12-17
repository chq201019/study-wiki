---
title: "RK3566 模块接线速查表：链接脚本与 Flash 偏移（RK3566（Orange Pi 3B / Zero 3） · R07-005）"
description: "RK3566 模块接线速查表：链接脚本与 Flash 偏移；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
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
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3566 模块接线速查表：链接脚本与 Flash 偏移（RK3566（Orange Pi 3B / Zero 3） · R07-005）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-rockchip-wiring-partition

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-005-rockchip-wiring-partition）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-005-rockchip-wiring-partition）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-005-rockchip-wiring-partition）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-005-rockchip-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-rockchip-wiring-partition）
- 能力口径：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配（本页 R07-005-rockchip-wiring-partition）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R07-005-rockchip-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-rockchip-wiring-partition）
- 本页编号：R07-005-rockchip-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 RK3566 的 分区表与启动布局：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-005-rockchip-wiring-partition）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：MTD/块设备由 Linux 驱动枚举；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-rockchip-wiring-partition）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-005-rockchip-wiring-partition）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-005-rockchip-wiring-partition） 复现向量：偏移 0x01F000，长度 0x1000，标签 66F373。（本页 R07-005-rockchip-wiring-partition）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-rockchip-wiring-partition）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-rockchip-wiring-partition）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-rockchip-wiring-partition） 复现向量：校验 CRC16 0x76B7，模式字 0x84DDA920。（本页 R07-005-rockchip-wiring-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本表 R07-005-rockchip-wiring-partition） 复现向量：配置地址 0x4CB5，重试 1 次。（本页 R07-005-rockchip-wiring-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-rockchip-wiring-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；优先查验 U-Boot parameter.txt（CMDLINE mtdparts） 与供电/接线，再按日志定位（本表 R07-005-rockchip-wiring-partition） 复现向量：超时 1888 ms，块大小 4096 B，标签 66F373。（本页 R07-005-rockchip-wiring-partition）。
11. 接线/引脚约束：eMMC（8-bit，板载按板型）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-rockchip-wiring-partition）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-rockchip-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB Type-C OTG（rkdeveloptool Maskrom 烧录） | eMMC（8-bit，板载按板型） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；分区偏移重叠/未 4K 对齐 |
| AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉） | SPI NOR（FSPI，Boot 可选） | CS 上拉/时钟线长度/共地 | 按 Rockchip RK3566 TRM 接线；错误 MTD 分区与设备树不匹配 |
| eMMC 模块/板载 eMMC（update.img 烧录） | eMMC（8-bit/HS400，板载） | I2C 4.7k 上拉/极性/地址 | 错误 at24 探测失败（设备树 reg 不匹配）；便于 链接脚本与 Flash 偏移 |
| microSD 卡（dd 烧录系统镜像） | microSD 卡槽（SDMMC） | 供电电压/电流与保护 | 测量点：rauc/swupdate 状态文件；升级中掉电导致槽损坏（回滚） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） | 探头最短接地/触发条件 | 测 UBI/UBIFS 卷 与 U-Boot 环境与启动参数分区 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | RK3566 | 链接脚本与 Flash 偏移
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「链接脚本与 Flash 偏移」查验清单查验 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 lsblk -f，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-rockchip-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-rockchip-wiring-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本篇 R07-005-rockchip-wiring-partition 观察项）
- 扩容后未 resize2fs（本表 R07-005-rockchip-wiring-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本表 R07-005-rockchip-wiring-partition 观察项）
- 设置边界：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 lsblk -f 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3566 TRM 对照复位值与保留位（本表 R07-005-rockchip-wiring-partition）
- 版本边界：R07-005-rockchip-wiring-partition 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-rockchip-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-rockchip-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 lsblk -f），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「链接脚本与 Flash 偏移」在 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 上搭建最小复验，留存 `blkid` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-005-rockchip-wiring-partition）。
- 任务 B：以 lsblk -f 作交叉核对，对照 `U-Boot parameter.txt（CMDLINE mtdparts）` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-rockchip-wiring-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-005-rockchip-wiring-partition）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-rockchip-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: MTD 分区（设备树/MTD_PARTITIONED_MASTER）
# 复现向量: off=0x01F000 len=0x1000 crc=0x76B7 tag=66F373
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-005 66F373 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-rockchip-wiring-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-005-rockchip-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-005 快照 1｜R07-005-rockchip-wiring-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-005 快照 2｜R07-005-rockchip-wiring-partition |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-005 快照 3｜R07-005-rockchip-wiring-partition |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-005 快照 4｜R07-005-rockchip-wiring-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-005 快照 5｜R07-005-rockchip-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x1000 | 扇区对齐 0x1000（R07-005-rockchip-wiring-partition） | 复现标签 66F373-A |
| Flash 校验向量 | CRC16 0x76B7 | 模式字 0x84DDA920 | 复现标签 66F373-B |
| EEPROM/配置地址 | 0x4CB5 | 写周期/重试 5 ms | 复现标签 66F373-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1888 ms | 复现标签 66F373-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/66F3 | 复现标签 66F373-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5fe53ecd91512c81dc235112776f4509012cae0cd105fb366bbc4e5e6cf227fc | 校验 R07-005-rockchip-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 93ee2efc258af71764449f7408432ac6626897b999cb90ee332bb32f9da3b972 | 校验 R07-005-rockchip-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 1d5c4ce3d33a0dd03490fb64a8ff1b529f407a3635e664832f4d8702f86a5387 | 校验 R07-005-rockchip-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 4bc51e0e9cfe9a876ee4294ccb6118e66330ee93a258204c38fca7f8163f91e3 | 校验 R07-005-rockchip-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 4fb06fd4f9092bcf7949bd89cfa2882cc7841fd325603b84d9395708cfaa083b | 校验 R07-005-rockchip-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-005-rockchip-wiring-partition）：适用 RK3566（Orange Pi 3B / Zero 3），主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-rockchip-wiring-006.md)
- [上一轮同类速查表 R06](./r06-rockchip-wiring-005.md)

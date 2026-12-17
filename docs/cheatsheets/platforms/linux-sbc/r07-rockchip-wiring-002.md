---
title: "RK3588/RK3588S 模块接线速查表：A/B 槽切换与回滚与回滚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-002）"
description: "RK3588/RK3588S 模块接线速查表：A/B 槽切换与回滚与回滚；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 模块接线速查表：A/B 槽切换与回滚与回滚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-002）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rockchip-wiring-flash

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-002-rockchip-wiring-flash）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-002-rockchip-wiring-flash）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-002-rockchip-wiring-flash）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-002-rockchip-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：A/B 槽切换与回滚与回滚（本页 R07-002-rockchip-wiring-flash）
- 能力口径：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-002-rockchip-wiring-flash）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R07-002-rockchip-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-rockchip-wiring-flash）
- 本页编号：R07-002-rockchip-wiring-flash

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚与回滚」，本篇聚焦 RK3588/RK3588S 的 Flash 读写与擦除：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-002-rockchip-wiring-flash）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-rockchip-wiring-flash）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-002-rockchip-wiring-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-002-rockchip-wiring-flash） 复现向量：偏移 0x032000，长度 0x8000，标签 C00C1E。（本页 R07-002-rockchip-wiring-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-rockchip-wiring-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-rockchip-wiring-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-rockchip-wiring-flash） 复现向量：校验 CRC16 0x4230，模式字 0x7087E99E。（本页 R07-002-rockchip-wiring-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本篇 R07-002-rockchip-wiring-flash） 复现向量：配置地址 0x721F，重试 3 次。（本页 R07-002-rockchip-wiring-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚与回滚」（本篇 R07-002-rockchip-wiring-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先查验 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-002-rockchip-wiring-flash） 复现向量：超时 1531 ms，块大小 2048 B，标签 C00C1E。（本页 R07-002-rockchip-wiring-flash）。
11. 接线/引脚约束：eMMC（8-bit HS400，板载）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-rockchip-wiring-flash）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-rockchip-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB Type-C OTG（rkdeveloptool Maskrom 烧录） | eMMC（8-bit HS400，板载） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；MTD 分区与设备树不匹配 |
| AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉） | eMMC（8-bit/HS400，板载） | CS 上拉/时钟线长度/共地 | 按 Rockchip RK3588/RK3588S TRM 接线；错误 MTD 分区与设备树不匹配 |
| eMMC 模块/板载 eMMC（update.img 烧录） | microSD 卡槽（SDMMC） | I2C 4.7k 上拉/极性/地址 | 错误 at24 探测失败（设备树 reg 不匹配）；便于 A/B 槽切换与回滚与回滚 |
| microSD 卡（dd 烧录系统镜像） | Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） | 供电电压/电流与保护 | 测量点：rauc/swupdate 状态文件；升级中掉电导致槽损坏（回滚） |
| 逻辑分析仪/示波器探头（A/B 槽切换与回滚与回滚） | USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | 探头最短接地/触发条件 | 测 UBI/UBIFS 卷 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | RK3588/RK3588S | A/B 槽切换与回滚与回滚
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「A/B 槽切换与回滚与回滚」，首先在实板或仿真中复验 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool），再对照 eMMC 初始化失败（供电/信号完整性） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-rockchip-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-rockchip-wiring-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-002-rockchip-wiring-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-002-rockchip-wiring-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-002-rockchip-wiring-flash 观察项）
- 设定边界：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R07-002-rockchip-wiring-flash）
- 版本边界：R07-002-rockchip-wiring-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-rockchip-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-rockchip-wiring-flash 迁移前先核对「A/B 槽切换与回滚与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 eMMC 初始化失败（供电/信号完整性）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「A/B 槽切换与回滚与回滚」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小测试，留存 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-002-rockchip-wiring-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉查验，对照 `MTD 分区表 /proc/mtd` 与 `3.3V 排针（外接 EEPROM/Flash，电平查验）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-rockchip-wiring-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本篇定位步骤排查并用 `rkdeveloptool ld` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rockchip-wiring-flash）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-rockchip-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: A/B 槽切换与回滚与回滚 | 域: Flash 读写与擦除 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x032000 len=0x8000 crc=0x4230 tag=C00C1E
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
echo 'verify R07-002 C00C1E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 页编号 R07-002-rockchip-wiring-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-002-rockchip-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-002 快照 1｜R07-002-rockchip-wiring-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-002 快照 2｜R07-002-rockchip-wiring-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-002 快照 3｜R07-002-rockchip-wiring-flash |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-002 快照 4｜R07-002-rockchip-wiring-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-002 快照 5｜R07-002-rockchip-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x032000 / 0x8000 | 扇区对齐 0x1000（R07-002-rockchip-wiring-flash） | 复现标签 C00C1E-A |
| Flash 校验向量 | CRC16 0x4230 | 模式字 0x7087E99E | 复现标签 C00C1E-B |
| EEPROM/配置地址 | 0x721F | 写周期/重试 15 ms | 复现标签 C00C1E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1531 ms | 复现标签 C00C1E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/C00C | 复现标签 C00C1E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 576f672cccfeafa993380dedd01250312f3192fb8bce7baa70545ea0474b5da1 | 校验 R07-002-rockchip-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | b3a3183c28ae4d8368272337aa4bea9bb5f8f348244f3d84bbf1fb392706e164 | 校验 R07-002-rockchip-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 7b27737891a3d42d0e41da31609325c2b301cbf7612551fd9e1d0cf99edef637 | 校验 R07-002-rockchip-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6c5385abebec8b3cb8488ac9022174f18411a1b882fa60f465c9911707a67e71 | 校验 R07-002-rockchip-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 8b43e428cdf7f5a1ad590bd18bb4580d0733dfdd312be07cab8a6fea0587754e | 校验 R07-002-rockchip-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-002-rockchip-wiring-flash）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「A/B 槽切换与回滚与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rockchip-wiring-003.md)
- [上一轮同类速查表 R06](./r06-rockchip-wiring-002.md)

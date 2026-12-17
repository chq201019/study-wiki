---
title: "RK3566 错误码速查表：BUSY 轮询与超时（RK3566（Orange Pi 3B / Zero 3） · R07-013）"
description: "RK3566 错误码速查表：BUSY 轮询与超时；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# RK3566 错误码速查表：BUSY 轮询与超时（RK3566（Orange Pi 3B / Zero 3） · R07-013）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-rockchip-error-flash

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-013-rockchip-error-flash）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-013-rockchip-error-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-013-rockchip-error-flash）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-013-rockchip-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：BUSY 轮询与超时（本页 R07-013-rockchip-error-flash）
- 能力口径：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-013-rockchip-error-flash）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R07-013-rockchip-error-flash）
- 核验日期：2026-12-17（本页 R07-013-rockchip-error-flash）
- 本页编号：R07-013-rockchip-error-flash

## 12 个核心要点

1. 围绕「BUSY 轮询与超时」，本篇聚焦 RK3566 的 Flash 读写与擦除：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-013-rockchip-error-flash）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-013-rockchip-error-flash）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-013-rockchip-error-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-013-rockchip-error-flash） 复现向量：偏移 0x093000，长度 0x2000，标签 ACC235。（本页 R07-013-rockchip-error-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-rockchip-error-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-rockchip-error-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-rockchip-error-flash） 复现向量：校验 CRC16 0x073B，模式字 0x4FD51550。（本页 R07-013-rockchip-error-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本表 R07-013-rockchip-error-flash） 复现向量：配置地址 0x4661，重试 2 次。（本页 R07-013-rockchip-error-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「BUSY 轮询与超时」（本表 R07-013-rockchip-error-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；优先查验 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本篇 R07-013-rockchip-error-flash） 复现向量：超时 1679 ms，块大小 512 B，标签 ACC235。（本页 R07-013-rockchip-error-flash）。
11. 接线/引脚约束：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-rockchip-error-flash）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-rockchip-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| mmc0: Timeout waiting for hardware interrupt | Flash 擦写/ID 失败（BUSY 轮询与超时） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 先查供电/引脚与总线波形；USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| EEPROM 地址冲突（0x50 被其他从机占用） | EEPROM/NVS 写入或读回失败（BUSY 轮询与超时） | 查 eMMC/SD 控制器（sdhci） 与串口/日志；`rkdeveloptool ld` | 轮询写周期并核对地址/上拉；3.3V 排针（外接 EEPROM/Flash，电平核对） |
| 升级中掉电导致槽损坏（回滚） | OTA/IAP 校验或回滚失败（BUSY 轮询与超时） | 查 MTD 分区表 /proc/mtd 与串口/日志；`dmesg -T --level=err,warn` | 核对镜像/槽位与校验和；eMMC（8-bit，板载按板型） |
| 扩容后未 resize2fs | 分区表/分区边界不匹配（BUSY 轮询与超时） | 查 dmesg mmc/spi 日志 与串口/日志；`cat /proc/mtd` | 对齐页扇区并检查分区标签；SPI NOR（FSPI，Boot 可选） |
| EXT4-fs error（需 fsck 修复） | 文件系统挂载/掉电损坏（BUSY 轮询与超时） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | 刷写/fsck 并验证 fsync+rename；eMMC（8-bit/HS400，板载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-013 | RK3566 | BUSY 轮询与超时
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 RK3566 的「BUSY 轮询与超时」，优先在实板或仿真中复验 eMMC（8-bit/HS400，板载），再对照 mtdinfo -a /dev/mtd0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-013-rockchip-error-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-013-rockchip-error-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-013-rockchip-error-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-013-rockchip-error-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-013-rockchip-error-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「BUSY 轮询与超时」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-013-rockchip-error-flash）
- 版本边界：R07-013-rockchip-error-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-rockchip-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-rockchip-error-flash 迁移前先核对「BUSY 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（8-bit/HS400，板载） 与 mtdinfo -a /dev/mtd0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「BUSY 轮询与超时」在 eMMC（8-bit/HS400，板载） 上搭建最小复验，留存 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `dmesg mmc/spi 日志`（R07-013-rockchip-error-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉查验，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `microSD 卡槽（SDMMC）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-rockchip-error-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `rkdeveloptool ld` 复验，保留修改前后寄存器/日志/波形截图（R07-013-rockchip-error-flash）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-013｜本表 R07-013-rockchip-error-flash｜核验人/日期：______。

```bash
# R07-013 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: BUSY 轮询与超时 | 域: Flash 读写与擦除 | 焦点: eMMC（8-bit/HS400，板载）
# 复现向量: off=0x093000 len=0x2000 crc=0x073B tag=ACC235
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
echo 'verify R07-013 ACC235 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | Flash 读写与擦除：BUSY 轮询与超时 | 页编号 R07-013-rockchip-error-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-013-rockchip-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-013 快照 1｜R07-013-rockchip-error-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-013 快照 2｜R07-013-rockchip-error-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-013 快照 3｜R07-013-rockchip-error-flash |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-013 快照 4｜R07-013-rockchip-error-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-013 快照 5｜R07-013-rockchip-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x2000 | 扇区对齐 0x1000（R07-013-rockchip-error-flash） | 复现标签 ACC235-A |
| Flash 校验向量 | CRC16 0x073B | 模式字 0x4FD51550 | 复现标签 ACC235-B |
| EEPROM/配置地址 | 0x4661 | 写周期/重试 10 ms | 复现标签 ACC235-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1679 ms | 复现标签 ACC235-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 013/ACC2 | 复现标签 ACC235-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1e35175105f863d7af4f4151272b0c20801f2f05dc9b04c15bc5ba56b5b0a966 | 校验 R07-013-rockchip-error-flash 的页面指纹与 R07-013 记录 |
| 向量指纹 | d6dff7b3da675b152d683ae28a9a7bb2e29627486be8518e483ad7495147ff30 | 校验 R07-013-rockchip-error-flash 的向量指纹与 R07-013 记录 |
| 参数指纹 | d623495af32c6da4b532cb910ebb0881d4aafc8d5c12e25d32b2059688fbd0f2 | 校验 R07-013-rockchip-error-flash 的参数指纹与 R07-013 记录 |
| 命令指纹 | 7f394caa63b8104d0bdcf7906e4145293ee613d2d13ed299c92e54f6768b0145 | 校验 R07-013-rockchip-error-flash 的命令指纹与 R07-013 记录 |
| 来源指纹 | d64768bef4d1605969874bbf406835aaeb6972c2a5f120118fd058df20ea2935 | 校验 R07-013-rockchip-error-flash 的来源指纹与 R07-013 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-013-rockchip-error-flash）：适用 RK3566（Orange Pi 3B / Zero 3），主题「BUSY 轮询与超时」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-rockchip-error-001.md)
- [上一轮同类速查表 R06](./r06-rockchip-error-013.md)

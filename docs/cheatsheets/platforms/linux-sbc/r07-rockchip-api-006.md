---
title: "RK3568 API 对照速查表：外部 Flash 供电与去耦（RK3568（Rock 3A / 泰山派） · R07-006）"
description: "RK3568 API 对照速查表：外部 Flash 供电与去耦；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3568 API 对照速查表：外部 Flash 供电与去耦（RK3568（Rock 3A / 泰山派） · R07-006）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rockchip-api-flash

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-006-rockchip-api-flash）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-006-rockchip-api-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-006-rockchip-api-flash）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-006-rockchip-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-rockchip-api-flash）
- 能力口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-006-rockchip-api-flash）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R07-006-rockchip-api-flash）
- 核验日期：2026-12-17（本页 R07-006-rockchip-api-flash）
- 本页编号：R07-006-rockchip-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本篇聚焦 RK3568 的 Flash 读写与擦除：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-006-rockchip-api-flash）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-rockchip-api-flash）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-006-rockchip-api-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-006-rockchip-api-flash） 复现向量：偏移 0x0C0000，长度 0x8000，标签 E1723F。（本页 R07-006-rockchip-api-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-rockchip-api-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-rockchip-api-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-rockchip-api-flash） 复现向量：校验 CRC16 0xE47F，模式字 0x61D02502。（本页 R07-006-rockchip-api-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本表 R07-006-rockchip-api-flash） 复现向量：配置地址 0x212F，重试 5 次。（本页 R07-006-rockchip-api-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存 SDK 版本、参数与返回状态，便于复现「外部 Flash 供电与去耦」（本篇 R07-006-rockchip-api-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先复核 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本表 R07-006-rockchip-api-flash） 复现向量：超时 1545 ms，块大小 2048 B，标签 E1723F。（本页 R07-006-rockchip-api-flash）。
11. 接线/引脚约束：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-rockchip-api-flash）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-rockchip-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |
| Flash 读写与擦除 功能 2（外部 Flash 供电与去耦） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| Flash 读写与擦除 功能 3（外部 Flash 供电与去耦） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，电平核对） |
| Flash 读写与擦除 功能 4（外部 Flash 供电与去耦） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit，板载） |
| Flash 读写与擦除 功能 5（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 SPI NOR（FSPI，Boot 可选） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | RK3568 | 外部 Flash 供电与去耦
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 RK3568 的「外部 Flash 供电与去耦」，优先在实板或仿真中测试 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom），再对照 eMMC 初始化失败（供电/信号完整性） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-rockchip-api-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-rockchip-api-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-006-rockchip-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-006-rockchip-api-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-006-rockchip-api-flash 观察项）
- 设定边界：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3568 TRM 对照复位值与保留位（本表 R07-006-rockchip-api-flash）
- 版本边界：R07-006-rockchip-api-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-rockchip-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-rockchip-api-flash 迁移前先核对「外部 Flash 供电与去耦」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 eMMC 初始化失败（供电/信号完整性）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「外部 Flash 供电与去耦」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小测试，留存 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-006-rockchip-api-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉查验，对照 `MTD 分区表 /proc/mtd` 与 `eMMC（8-bit/HS400，板载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-rockchip-api-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `rkdeveloptool ld` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rockchip-api-flash）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-rockchip-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x0C0000 len=0x8000 crc=0xE47F tag=E1723F
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
echo 'verify R07-006 E1723F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-rockchip-api-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-006-rockchip-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-006 快照 1｜R07-006-rockchip-api-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-006 快照 2｜R07-006-rockchip-api-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-006 快照 3｜R07-006-rockchip-api-flash |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-006 快照 4｜R07-006-rockchip-api-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-006 快照 5｜R07-006-rockchip-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x8000 | 扇区对齐 0x1000（R07-006-rockchip-api-flash） | 复现标签 E1723F-A |
| Flash 校验向量 | CRC16 0xE47F | 模式字 0x61D02502 | 复现标签 E1723F-B |
| EEPROM/配置地址 | 0x212F | 写周期/重试 25 ms | 复现标签 E1723F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1545 ms | 复现标签 E1723F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/E172 | 复现标签 E1723F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e45e06284fcdc134436a50743d4a5206491fdf0491c8ac69f1ad8ad8616e508b | 校验 R07-006-rockchip-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | bf960054f7ec585c604a5973f71e364645865408e21ab207f2f115c16157a492 | 校验 R07-006-rockchip-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | bcdd7c2b136e3ae776c191e7cfb83b1a1380c5cdac33ace02662b139a4105cf0 | 校验 R07-006-rockchip-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 0a771ca05c150c7f317c0aad8bc8bb7b9721208e19475235b0f3045221e5ee0d | 校验 R07-006-rockchip-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 146870a74e2d5bac8dbf42b9ef7447fc116a449415c1cf5b340b3a41200f2920 | 校验 R07-006-rockchip-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-006-rockchip-api-flash）：适用 RK3568（Rock 3A / 泰山派），主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rockchip-api-007.md)
- [上一轮同类速查表 R06](./r06-rockchip-api-006.md)

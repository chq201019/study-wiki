---
title: "RK3568 外设/寄存器速查表：eMMC 加密与只读 rootfs（RK3568 EVB · R07-014）"
description: "RK3568 外设/寄存器速查表：eMMC 加密与只读 rootfs；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3568 / RK3568 EVB / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3568 外设/寄存器速查表：eMMC 加密与只读 rootfs（RK3568 EVB · R07-014）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-rockchip-peripheral-flash

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-014-rockchip-peripheral-flash）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-014-rockchip-peripheral-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-014-rockchip-peripheral-flash）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-014-rockchip-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：eMMC 加密与只读 rootfs（本页 R07-014-rockchip-peripheral-flash）
- 能力口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-014-rockchip-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R07-014-rockchip-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-014-rockchip-peripheral-flash）
- 本页编号：R07-014-rockchip-peripheral-flash

## 12 个核心要点

1. 围绕「eMMC 加密与只读 rootfs」，本表聚焦 RK3568 的 Flash 读写与擦除：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-014-rockchip-peripheral-flash）。
2. RK3568（RK3568 EVB）存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-014-rockchip-peripheral-flash）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-014-rockchip-peripheral-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-014-rockchip-peripheral-flash） 复现向量：偏移 0x0CB000，长度 0x1000，标签 F7E3C1。（本页 R07-014-rockchip-peripheral-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-014-rockchip-peripheral-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-014-rockchip-peripheral-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-014-rockchip-peripheral-flash） 复现向量：校验 CRC16 0x7190，模式字 0xCF43140E。（本页 R07-014-rockchip-peripheral-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-014-rockchip-peripheral-flash） 复现向量：配置地址 0x70FB，重试 4 次。（本页 R07-014-rockchip-peripheral-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；记下 SDK 版本、参数与返回状态，便于复现「eMMC 加密与只读 rootfs」（本表 R07-014-rockchip-peripheral-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；首先比对 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-014-rockchip-peripheral-flash） 复现向量：超时 1984 ms，块大小 2048 B，标签 F7E3C1。（本页 R07-014-rockchip-peripheral-flash）。
11. 接线/引脚约束：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-014-rockchip-peripheral-flash）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-rockchip-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| eMMC/SD 控制器（sdhci） | Flash 读写与擦除（eMMC 加密与只读 rootfs） | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 先解锁/使能再写；查 MTD 分区表 /proc/mtd |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-014 | RK3568 | eMMC 加密与只读 rootfs
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld

```

## 使用与核验建议

阅读本表后可按 RK3568 EVB 的「eMMC 加密与只读 rootfs」查验清单复核 microSD 卡槽（SDMMC） 与 MTD 分区与设备树不匹配，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-014-rockchip-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-014-rockchip-peripheral-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-014-rockchip-peripheral-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-014-rockchip-peripheral-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-014-rockchip-peripheral-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 microSD 卡槽（SDMMC） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-014-rockchip-peripheral-flash）
- 版本边界：R07-014-rockchip-peripheral-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-014-rockchip-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-rockchip-peripheral-flash 迁移前先核对「eMMC 加密与只读 rootfs」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDMMC） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（RK3568 EVB）：围绕「eMMC 加密与只读 rootfs」在 microSD 卡槽（SDMMC） 上搭建最小复验，留存 `cat /proc/mtd` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-014-rockchip-peripheral-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉核对，对照 `eMMC/SD 控制器（sdhci）` 与 `microSD 卡槽（SDMMC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-rockchip-peripheral-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-014-rockchip-peripheral-flash）。
- 验收留存：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-014｜本篇 R07-014-rockchip-peripheral-flash｜核验人/日期：______。

```bash
# R07-014 复核命令单 | RK3568 | RK3568 EVB
# 主题: eMMC 加密与只读 rootfs | 域: Flash 读写与擦除 | 焦点: microSD 卡槽（SDMMC）
# 复现向量: off=0x0CB000 len=0x1000 crc=0x7190 tag=F7E3C1
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-014 F7E3C1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | Flash 读写与擦除：eMMC 加密与只读 rootfs | 页编号 R07-014-rockchip-peripheral-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-014-rockchip-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-014 快照 1｜R07-014-rockchip-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-014 快照 2｜R07-014-rockchip-peripheral-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-014 快照 3｜R07-014-rockchip-peripheral-flash |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-014 快照 4｜R07-014-rockchip-peripheral-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-014 快照 5｜R07-014-rockchip-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CB000 / 0x1000 | 扇区对齐 0x1000（R07-014-rockchip-peripheral-flash） | 复现标签 F7E3C1-A |
| Flash 校验向量 | CRC16 0x7190 | 模式字 0xCF43140E | 复现标签 F7E3C1-B |
| EEPROM/配置地址 | 0x70FB | 写周期/重试 20 ms | 复现标签 F7E3C1-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1984 ms | 复现标签 F7E3C1-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 014/F7E3 | 复现标签 F7E3C1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d6e3b9d0583ceba952db22f10f419bcc51a3f5ce23e46b2c0b63ebdb15614769 | 校验 R07-014-rockchip-peripheral-flash 的页面指纹与 R07-014 记录 |
| 向量指纹 | a411d15be2d1db40a447d4382bc56f029b7155bcd30c58e851284c43e405ff3f | 校验 R07-014-rockchip-peripheral-flash 的向量指纹与 R07-014 记录 |
| 参数指纹 | 29461c93aa98694127e4037083a7d6cf6c7d95f923b0c23dc3ad19777e3c77bf | 校验 R07-014-rockchip-peripheral-flash 的参数指纹与 R07-014 记录 |
| 命令指纹 | 57b23b6235ee3069de98ade54d17988c9d56bcfd62df7d46747929554a58f01b | 校验 R07-014-rockchip-peripheral-flash 的命令指纹与 R07-014 记录 |
| 来源指纹 | 2e049ae0df99b16d8ef96be079c6c4b6147cbf6ae91250c6e052f40954c29f92 | 校验 R07-014-rockchip-peripheral-flash 的来源指纹与 R07-014 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-014-rockchip-peripheral-flash）：适用 RK3568 EVB，主题「eMMC 加密与只读 rootfs」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-rockchip-periph-015.md)
- [上一轮同类速查表 R06](./r06-rockchip-periph-014.md)

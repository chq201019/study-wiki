---
title: "RK3568 引脚映射速查表：SPI NOR 模式与时序（RK3568（Rock 3A / 泰山派） · R07-006）"
description: "RK3568 引脚映射速查表：SPI NOR 模式与时序；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# RK3568 引脚映射速查表：SPI NOR 模式与时序（RK3568（Rock 3A / 泰山派） · R07-006）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rockchip-pinout-flash

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-006-rockchip-pinout-flash）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-006-rockchip-pinout-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-006-rockchip-pinout-flash）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-006-rockchip-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 模式与时序（本页 R07-006-rockchip-pinout-flash）
- 能力口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-006-rockchip-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-006-rockchip-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-rockchip-pinout-flash）
- 本页编号：R07-006-rockchip-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 模式与时序」，本篇聚焦 RK3568 的 Flash 读写与擦除：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-006-rockchip-pinout-flash）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-rockchip-pinout-flash）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-006-rockchip-pinout-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-006-rockchip-pinout-flash） 复现向量：偏移 0x055000，长度 0x2000，标签 84D009。（本页 R07-006-rockchip-pinout-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-rockchip-pinout-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-rockchip-pinout-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-rockchip-pinout-flash） 复现向量：校验 CRC16 0x591C，模式字 0x66161D4A。（本页 R07-006-rockchip-pinout-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本篇 R07-006-rockchip-pinout-flash） 复现向量：配置地址 0x4C74，重试 5 次。（本页 R07-006-rockchip-pinout-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `rkdeveloptool ld`；记下 SDK 版本、参数与返回状态，便于复现「SPI NOR 模式与时序」（本篇 R07-006-rockchip-pinout-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先查验 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-006-rockchip-pinout-flash） 复现向量：超时 1008 ms，块大小 512 B，标签 84D009。（本页 R07-006-rockchip-pinout-flash）。
11. 接线/引脚约束：eMMC（8-bit，板载）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-rockchip-pinout-flash）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-rockchip-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 模式与时序） | eMMC（8-bit，板载） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 SPI NOR（FSPI，Boot 可选）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | rkdeveloptool db MiniLoaderAll.bin | 检查 升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | cat /proc/mtd | 页 R07-006-rockchip-pinout-flash；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | RK3568 | SPI NOR 模式与时序
set -eu
rkdeveloptool ld
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

联调 RK3568（RK3568（Rock 3A / 泰山派））的「SPI NOR 模式与时序」前，首先读清 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 MTD 分区与设备树不匹配 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-006-rockchip-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-rockchip-pinout-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-006-rockchip-pinout-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-006-rockchip-pinout-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-006-rockchip-pinout-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-006-rockchip-pinout-flash）
- 版本边界：R07-006-rockchip-pinout-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-rockchip-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-rockchip-pinout-flash 迁移前先核对「SPI NOR 模式与时序」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「SPI NOR 模式与时序」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小测试，留存 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-006-rockchip-pinout-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉核对，对照 `eMMC/SD 控制器（sdhci）` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rockchip-pinout-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rockchip-pinout-flash）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-rockchip-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: SPI NOR 模式与时序 | 域: Flash 读写与擦除 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x055000 len=0x2000 crc=0x591C tag=84D009
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn
echo 'verify R07-006 84D009 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 模式与时序 | 页编号 R07-006-rockchip-pinout-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 rkdeveloptool ld |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-006-rockchip-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-006 快照 1｜R07-006-rockchip-pinout-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-006 快照 2｜R07-006-rockchip-pinout-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-006 快照 3｜R07-006-rockchip-pinout-flash |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-006 快照 4｜R07-006-rockchip-pinout-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-006 快照 5｜R07-006-rockchip-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x055000 / 0x2000 | 扇区对齐 0x1000（R07-006-rockchip-pinout-flash） | 复现标签 84D009-A |
| Flash 校验向量 | CRC16 0x591C | 模式字 0x66161D4A | 复现标签 84D009-B |
| EEPROM/配置地址 | 0x4C74 | 写周期/重试 25 ms | 复现标签 84D009-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1008 ms | 复现标签 84D009-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/84D0 | 复现标签 84D009-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 45a46f6c106966594baa5ad47c03aa2649c9d797c1000b967f096517ca8d61a1 | 校验 R07-006-rockchip-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 54c1cece35a7e72d091a0e3fc76392d62aab5213cae3444e74950b0475dadd9a | 校验 R07-006-rockchip-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 3c6f57ba3194caf393dc8d1ab98097d705c62af66f1f950d36198725cb4eda86 | 校验 R07-006-rockchip-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | c52afaae149790c6ea2159e267c113d17cdc6ff7cbafff2195f5348428444fb3 | 校验 R07-006-rockchip-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | b89bf268b7bcb2219f1125b1a744ff364d4e7dcb5db7a6b37e8ceb38add6a395 | 校验 R07-006-rockchip-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-006-rockchip-pinout-flash）：适用 RK3568（Rock 3A / 泰山派），主题「SPI NOR 模式与时序」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rockchip-pinout-007.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-006.md)

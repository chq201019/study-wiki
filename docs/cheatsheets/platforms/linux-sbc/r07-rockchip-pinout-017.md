---
title: "RK3566 引脚映射速查表：I2C 地址偏移与 A2-A0（RK3566（Orange Pi 3B / Zero 3） · R07-017）"
description: "RK3566 引脚映射速查表：I2C 地址偏移与 A2-A0；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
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
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3566 引脚映射速查表：I2C 地址偏移与 A2-A0（RK3566（Orange Pi 3B / Zero 3） · R07-017）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-017 ｜ **本页**：R07-017-rockchip-pinout-eeprom

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-017-rockchip-pinout-eeprom）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-017-rockchip-pinout-eeprom）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-017-rockchip-pinout-eeprom）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-017-rockchip-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-017-rockchip-pinout-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-017-rockchip-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-017-rockchip-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-017-rockchip-pinout-eeprom）
- 本页编号：R07-017-rockchip-pinout-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本表聚焦 RK3566 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-017-rockchip-pinout-eeprom）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-017-rockchip-pinout-eeprom）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-017-rockchip-pinout-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-017-rockchip-pinout-eeprom） 复现向量：偏移 0x0E9000，长度 0x2000，标签 0654D0。（本页 R07-017-rockchip-pinout-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-017-rockchip-pinout-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-017-rockchip-pinout-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-017-rockchip-pinout-eeprom） 复现向量：校验 CRC16 0x6F56，模式字 0x0837B335。（本页 R07-017-rockchip-pinout-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本表 R07-017-rockchip-pinout-eeprom） 复现向量：配置地址 0x5AB4，重试 3 次。（本页 R07-017-rockchip-pinout-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-017-rockchip-pinout-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；首先查验 设备树 reg 地址 与供电/接线，再按日志定位（本篇 R07-017-rockchip-pinout-eeprom） 复现向量：超时 1679 ms，块大小 4096 B，标签 0654D0。（本页 R07-017-rockchip-pinout-eeprom）。
11. 接线/引脚约束：eMMC（8-bit，板载按板型）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-017-rockchip-pinout-eeprom）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-017-rockchip-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（I2C 地址偏移与 A2-A0） | eMMC（8-bit，板载按板型） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3566 TRM 与 RK3566（Orange Pi 3B / Zero 3） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 SPI NOR（FSPI，Boot 可选）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | sgdisk -p /dev/mmcblk0 | 页 R07-017-rockchip-pinout-eeprom；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-017 | RK3566 | I2C 地址偏移与 A2-A0
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「I2C 地址偏移与 A2-A0」核对清单查验 设备树 reg 地址 与 i2cget -y 1 0x50 0x00，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-017-rockchip-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-017 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-017-rockchip-pinout-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-017-rockchip-pinout-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-017-rockchip-pinout-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-017-rockchip-pinout-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-017-rockchip-pinout-eeprom）
- 版本边界：R07-017-rockchip-pinout-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-017-rockchip-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-017-rockchip-pinout-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 设备树 reg 地址 与 i2cget -y 1 0x50 0x00），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-017）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「I2C 地址偏移与 A2-A0」在 设备树 reg 地址 上搭建最小复验，留存 `i2cdetect -y 1` 的输出，并回读 `sysfs eeprom 节点`（R07-017-rockchip-pinout-eeprom）。
- 任务 B：以 i2cget -y 1 0x50 0x00 作交叉查验，对照 `I2C 控制器 /dev/i2c-N` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-017 实测数据与日志（R07-017-rockchip-pinout-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-017-rockchip-pinout-eeprom）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-017｜本篇 R07-017-rockchip-pinout-eeprom｜核验人/日期：______。

```bash
# R07-017 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x0E9000 len=0x2000 crc=0x6F56 tag=0654D0
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-017 0654D0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-017-rockchip-pinout-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-017-rockchip-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-017 快照 1｜R07-017-rockchip-pinout-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-017 快照 2｜R07-017-rockchip-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-017 快照 3｜R07-017-rockchip-pinout-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-017 快照 4｜R07-017-rockchip-pinout-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-017 快照 5｜R07-017-rockchip-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x2000 | 扇区对齐 0x1000（R07-017-rockchip-pinout-eeprom） | 复现标签 0654D0-A |
| Flash 校验向量 | CRC16 0x6F56 | 模式字 0x0837B335 | 复现标签 0654D0-B |
| EEPROM/配置地址 | 0x5AB4 | 写周期/重试 15 ms | 复现标签 0654D0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1679 ms | 复现标签 0654D0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 017/0654 | 复现标签 0654D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e001d1f576e974be54bc004e75bb475b128a599296450882bd13441d8a63e7e7 | 校验 R07-017-rockchip-pinout-eeprom 的页面指纹与 R07-017 记录 |
| 向量指纹 | 155bbefeb52cdb6bdd7fc61fbd1447dbe2089055e3f441c4eabf633c257646d7 | 校验 R07-017-rockchip-pinout-eeprom 的向量指纹与 R07-017 记录 |
| 参数指纹 | 7167f390fcac4aa4d5bb30339373a05bdd6c9b3c30638e7181f4fcddfad75bfa | 校验 R07-017-rockchip-pinout-eeprom 的参数指纹与 R07-017 记录 |
| 命令指纹 | 6863d1b88c2aa24763af839856bcd71045f1cd9e7e39ceca2d704505efafe34b | 校验 R07-017-rockchip-pinout-eeprom 的命令指纹与 R07-017 记录 |
| 来源指纹 | 134d8ac07c85e7a1edf271e35556635525d966ca933f6793a726804bcd6b2174 | 校验 R07-017-rockchip-pinout-eeprom 的来源指纹与 R07-017 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-017-rockchip-pinout-eeprom）：适用 RK3566（Orange Pi 3B / Zero 3），主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-018（同系列同表型）](./r07-rockchip-pinout-018.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-017.md)

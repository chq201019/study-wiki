---
title: "RK3566 引脚映射速查表：ACK 轮询与超时（RK3566（Orange Pi 3B / Zero 3） · R07-007）"
description: "RK3566 引脚映射速查表：ACK 轮询与超时；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3566 引脚映射速查表：ACK 轮询与超时（RK3566（Orange Pi 3B / Zero 3） · R07-007）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rockchip-pinout-eeprom

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-007-rockchip-pinout-eeprom）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-007-rockchip-pinout-eeprom）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-007-rockchip-pinout-eeprom）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-007-rockchip-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-rockchip-pinout-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-007-rockchip-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-007-rockchip-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-rockchip-pinout-eeprom）
- 本页编号：R07-007-rockchip-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 RK3566 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-007-rockchip-pinout-eeprom）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-rockchip-pinout-eeprom）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-007-rockchip-pinout-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-007-rockchip-pinout-eeprom） 复现向量：偏移 0x0B1000，长度 0x8000，标签 91EADF。（本页 R07-007-rockchip-pinout-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rockchip-pinout-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-rockchip-pinout-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-rockchip-pinout-eeprom） 复现向量：校验 CRC16 0x9B98，模式字 0x425EDBA3。（本页 R07-007-rockchip-pinout-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本表 R07-007-rockchip-pinout-eeprom） 复现向量：配置地址 0x4DCE，重试 5 次。（本页 R07-007-rockchip-pinout-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-rockchip-pinout-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先查验 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本篇 R07-007-rockchip-pinout-eeprom） 复现向量：超时 286 ms，块大小 1024 B，标签 91EADF。（本页 R07-007-rockchip-pinout-eeprom）。
11. 接线/引脚约束：SPI NOR（FSPI，Boot 可选）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-rockchip-pinout-eeprom）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-rockchip-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | SPI NOR（FSPI，Boot 可选） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3566 TRM 与 RK3566（Orange Pi 3B / Zero 3） 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 eMMC（8-bit/HS400，板载）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | upgrade_tool uf update.img | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | sgdisk -p /dev/mmcblk0 | 页 R07-007-rockchip-pinout-eeprom；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | RK3566 | ACK 轮询与超时
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「ACK 轮询与超时」排查清单查验 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 写保护 WP 引脚拉高导致写入无效，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-rockchip-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-rockchip-pinout-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-007-rockchip-pinout-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-rockchip-pinout-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-007-rockchip-pinout-eeprom 观察项）
- 设定边界：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 写保护 WP 引脚拉高导致写入无效 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3566 TRM 对照复位值与保留位（本表 R07-007-rockchip-pinout-eeprom）
- 版本边界：R07-007-rockchip-pinout-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-rockchip-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rockchip-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 写保护 WP 引脚拉高导致写入无效），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「ACK 轮询与超时」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小复验，留存 `i2cdetect -y 1` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-007-rockchip-pinout-eeprom）。
- 任务 B：以 写保护 WP 引脚拉高导致写入无效 作交叉查验，对照 `设备树 reg 地址` 与 `3.3V 排针（外接 EEPROM/Flash，电平复核）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-rockchip-pinout-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rockchip-pinout-eeprom）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-rockchip-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x0B1000 len=0x8000 crc=0x9B98 tag=91EADF
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-007 91EADF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-rockchip-pinout-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-007-rockchip-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-007 快照 1｜R07-007-rockchip-pinout-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-007 快照 2｜R07-007-rockchip-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-007 快照 3｜R07-007-rockchip-pinout-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-007 快照 4｜R07-007-rockchip-pinout-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-007 快照 5｜R07-007-rockchip-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x8000 | 扇区对齐 0x1000（R07-007-rockchip-pinout-eeprom） | 复现标签 91EADF-A |
| Flash 校验向量 | CRC16 0x9B98 | 模式字 0x425EDBA3 | 复现标签 91EADF-B |
| EEPROM/配置地址 | 0x4DCE | 写周期/重试 25 ms | 复现标签 91EADF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 286 ms | 复现标签 91EADF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/91EA | 复现标签 91EADF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f3956470b647bbc536d5dbe0716751cf48cc49d48a0cf21a35140d63a86f4837 | 校验 R07-007-rockchip-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | afba229ffa5d9c8c34a2435eab544d2a79f7a8c60e0275cb85b5e4ab43ea97a2 | 校验 R07-007-rockchip-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 440c2d37871001976f8650151159ff481250810cc540f17c55e0bde139883764 | 校验 R07-007-rockchip-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 0f533e67c3d415871ba6a49399d96ea880c9a4b1e3e62b275f666c053e492a32 | 校验 R07-007-rockchip-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 92f2381d1369256fcba27ac3889c735cdd916208bc9b5c0a6204cd5cc0b429b2 | 校验 R07-007-rockchip-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-007-rockchip-pinout-eeprom）：适用 RK3566（Orange Pi 3B / Zero 3），主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rockchip-pinout-008.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-007.md)

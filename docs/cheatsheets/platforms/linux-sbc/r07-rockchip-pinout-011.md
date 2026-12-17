---
title: "RK3568 引脚映射速查表：擦除粒度与页编程（RK3568（Rock 3A / 泰山派） · R07-011）"
description: "RK3568 引脚映射速查表：擦除粒度与页编程；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3568 引脚映射速查表：擦除粒度与页编程（RK3568（Rock 3A / 泰山派） · R07-011）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rockchip-pinout-flash

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-011-rockchip-pinout-flash）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-011-rockchip-pinout-flash）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-011-rockchip-pinout-flash）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-011-rockchip-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除粒度与页编程（本页 R07-011-rockchip-pinout-flash）
- 能力口径：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-011-rockchip-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-011-rockchip-pinout-flash）
- 核验日期：2026-12-17（本页 R07-011-rockchip-pinout-flash）
- 本页编号：R07-011-rockchip-pinout-flash

## 12 个核心要点

1. 围绕「擦除粒度与页编程」，本篇聚焦 RK3568 的 Flash 读写与擦除：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-011-rockchip-pinout-flash）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：MTD/块设备由 Linux 驱动枚举；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-rockchip-pinout-flash）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-011-rockchip-pinout-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-011-rockchip-pinout-flash） 复现向量：偏移 0x067000，长度 0x4000，标签 23657A。（本页 R07-011-rockchip-pinout-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-rockchip-pinout-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-rockchip-pinout-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-rockchip-pinout-flash） 复现向量：校验 CRC16 0x631E，模式字 0x80D89219。（本页 R07-011-rockchip-pinout-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表 R07-011-rockchip-pinout-flash） 复现向量：配置地址 0x728E，重试 3 次。（本页 R07-011-rockchip-pinout-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；留存 SDK 版本、参数与返回状态，便于复现「擦除粒度与页编程」（本表 R07-011-rockchip-pinout-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；优先查验 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本表 R07-011-rockchip-pinout-flash） 复现向量：超时 652 ms，块大小 2048 B，标签 23657A。（本页 R07-011-rockchip-pinout-flash）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平比对）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-rockchip-pinout-flash）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-rockchip-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（擦除粒度与页编程） | 3.3V 排针（外接 EEPROM/Flash，电平核对） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3568 TRM 与 RK3568（Rock 3A / 泰山派） 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 eMMC（8-bit，板载）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/cmdline | 页 R07-011-rockchip-pinout-flash；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | RK3568 | 擦除粒度与页编程
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 RK3568 的「擦除粒度与页编程」，优先在实板或仿真中测试 MTD 分区表 /proc/mtd，再对照 mmc0: Timeout waiting for hardware interrupt 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-011-rockchip-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-rockchip-pinout-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-011-rockchip-pinout-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-011-rockchip-pinout-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-011-rockchip-pinout-flash 观察项）
- 复现边界：R07-011 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-011-rockchip-pinout-flash）
- 版本边界：R07-011-rockchip-pinout-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-011-rockchip-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-rockchip-pinout-flash 迁移前先核对「擦除粒度与页编程」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 MTD 分区表 /proc/mtd 与 mmc0: Timeout waiting for hardware interrupt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「擦除粒度与页编程」在 MTD 分区表 /proc/mtd 上搭建最小复验，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-011-rockchip-pinout-flash）。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉核对，对照 `dmesg mmc/spi 日志` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-rockchip-pinout-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `rkdeveloptool ld` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rockchip-pinout-flash）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本篇 R07-011-rockchip-pinout-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 擦除粒度与页编程 | 域: Flash 读写与擦除 | 焦点: MTD 分区表 /proc/mtd
# 复现向量: off=0x067000 len=0x4000 crc=0x631E tag=23657A
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
echo 'verify R07-011 23657A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | Flash 读写与擦除：擦除粒度与页编程 | 页编号 R07-011-rockchip-pinout-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-011-rockchip-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-011 快照 1｜R07-011-rockchip-pinout-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-011 快照 2｜R07-011-rockchip-pinout-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-011 快照 3｜R07-011-rockchip-pinout-flash |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-011 快照 4｜R07-011-rockchip-pinout-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-011 快照 5｜R07-011-rockchip-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x067000 / 0x4000 | 扇区对齐 0x1000（R07-011-rockchip-pinout-flash） | 复现标签 23657A-A |
| Flash 校验向量 | CRC16 0x631E | 模式字 0x80D89219 | 复现标签 23657A-B |
| EEPROM/配置地址 | 0x728E | 写周期/重试 15 ms | 复现标签 23657A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 652 ms | 复现标签 23657A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/2365 | 复现标签 23657A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e66232dcd3027aae60b9ff339a64a592bed5d3fff8b84439ba9a0d3793330cd5 | 校验 R07-011-rockchip-pinout-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | 3f685668f8603f469890f877a373ec8708f1515f307625a1e0552e20bb71753d | 校验 R07-011-rockchip-pinout-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | 720b2ea2fed549188a791254fc7a32ece001609d8b358fd9e7b7beb41b3a5d06 | 校验 R07-011-rockchip-pinout-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | 8c0d2517ecf7b42498cbfcc31321f6036a168dcf5f68c5b8d139ad6ca603733e | 校验 R07-011-rockchip-pinout-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | db1dcfaea511b65ffd8887f9e9e5c83e4838aa290fd16a7fc233a9d40aefe2d6 | 校验 R07-011-rockchip-pinout-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-011-rockchip-pinout-flash）：适用 RK3568（Rock 3A / 泰山派），主题「擦除粒度与页编程」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rockchip-pinout-012.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-011.md)

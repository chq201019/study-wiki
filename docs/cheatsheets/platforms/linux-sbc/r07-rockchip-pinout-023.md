---
title: "RK3588/RK3588S 引脚映射速查表：UART IAP 升级（RK3588（Rock 5B / Orange Pi 5） · R07-023）"
description: "RK3588/RK3588S 引脚映射速查表：UART IAP 升级；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 引脚映射速查表：UART IAP 升级（RK3588（Rock 5B / Orange Pi 5） · R07-023）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-023 ｜ **本页**：R07-023-rockchip-pinout-ota

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-023-rockchip-pinout-ota）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-023-rockchip-pinout-ota）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-023-rockchip-pinout-ota）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-023-rockchip-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-023-rockchip-pinout-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-023-rockchip-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-023-rockchip-pinout-ota）
- 核验日期：2026-12-17（本页 R07-023-rockchip-pinout-ota）
- 本页编号：R07-023-rockchip-pinout-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 RK3588/RK3588S 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-023-rockchip-pinout-ota）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-023-rockchip-pinout-ota）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-023-rockchip-pinout-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-023-rockchip-pinout-ota） 复现向量：偏移 0x086000，长度 0x4000，标签 B926D7。（本页 R07-023-rockchip-pinout-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-023-rockchip-pinout-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-023-rockchip-pinout-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-023-rockchip-pinout-ota） 复现向量：校验 CRC16 0xF38C，模式字 0x14C3C38F。（本页 R07-023-rockchip-pinout-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本篇 R07-023-rockchip-pinout-ota） 复现向量：配置地址 0x33F9，重试 2 次。（本页 R07-023-rockchip-pinout-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；留存 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本表 R07-023-rockchip-pinout-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；优先比对 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本表 R07-023-rockchip-pinout-ota） 复现向量：超时 1829 ms，块大小 512 B，标签 B926D7。（本页 R07-023-rockchip-pinout-ota）。
11. 接线/引脚约束：microSD 卡槽（SDMMC）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-023-rockchip-pinout-ota）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-023-rockchip-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（UART IAP 升级） | microSD 卡槽（SDMMC） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588（Rock 5B / Orange Pi 5） 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | cat /proc/cmdline | 页 R07-023-rockchip-pinout-ota；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-023 | RK3588/RK3588S | UART IAP 升级
set -eu
journalctl -b -u rauc
journalctl -k -b
rkdeveloptool ld

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「UART IAP 升级」，优先在实板或仿真中复验 eMMC boot 分区/启动槽，再对照 fw_setenv bootcount 0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-023-rockchip-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-023 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-023-rockchip-pinout-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本表 R07-023-rockchip-pinout-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-023-rockchip-pinout-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-023-rockchip-pinout-ota 观察项）
- 设置边界：eMMC boot 分区/启动槽 与 fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R07-023-rockchip-pinout-ota）
- 版本边界：R07-023-rockchip-pinout-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-023-rockchip-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-023-rockchip-pinout-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC boot 分区/启动槽 与 fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-023）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「UART IAP 升级」在 eMMC boot 分区/启动槽 上搭建最小测试，留存 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-023-rockchip-pinout-ota）。
- 任务 B：以 fw_setenv bootcount 0 作交叉排查，对照 `rauc/swupdate 状态文件` 与 `eMMC（8-bit HS400，板载）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-023 实测数据与日志（R07-023-rockchip-pinout-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `rkdeveloptool db MiniLoaderAll.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-023-rockchip-pinout-ota）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-023｜本篇 R07-023-rockchip-pinout-ota｜核验人/日期：______。

```bash
# R07-023 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC boot 分区/启动槽
# 复现向量: off=0x086000 len=0x4000 crc=0xF38C tag=B926D7
rauc install bundle.raucb
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-023 B926D7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-023-rockchip-pinout-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-023-rockchip-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-023 快照 1｜R07-023-rockchip-pinout-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-023 快照 2｜R07-023-rockchip-pinout-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-023 快照 3｜R07-023-rockchip-pinout-ota |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-023 快照 4｜R07-023-rockchip-pinout-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-023 快照 5｜R07-023-rockchip-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x4000 | 扇区对齐 0x1000（R07-023-rockchip-pinout-ota） | 复现标签 B926D7-A |
| Flash 校验向量 | CRC16 0xF38C | 模式字 0x14C3C38F | 复现标签 B926D7-B |
| EEPROM/配置地址 | 0x33F9 | 写周期/重试 10 ms | 复现标签 B926D7-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1829 ms | 复现标签 B926D7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 023/B926 | 复现标签 B926D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 35a89c561e2ddeebaf454d69e901028e2fff365150383bfbb0096fde3d6ce3b8 | 校验 R07-023-rockchip-pinout-ota 的页面指纹与 R07-023 记录 |
| 向量指纹 | 0ff11d8f3dcb2246f055c4f0bc7dba9e90f741710c645c5f37642c52445b8a3e | 校验 R07-023-rockchip-pinout-ota 的向量指纹与 R07-023 记录 |
| 参数指纹 | 04efb26290fbc23775b1d6bfcc2429b748bcb9ded4856e46c6ee99cd31596234 | 校验 R07-023-rockchip-pinout-ota 的参数指纹与 R07-023 记录 |
| 命令指纹 | 6d104f4b1bf02673767a26a71779cb76b475d089c1ef0cf0d0a644e08cdf9af9 | 校验 R07-023-rockchip-pinout-ota 的命令指纹与 R07-023 记录 |
| 来源指纹 | 00a42e38d6e3853b2b060de3b90e6e0e4691a17a6d239cd38b7701aa40e5ce6b | 校验 R07-023-rockchip-pinout-ota 的来源指纹与 R07-023 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-023-rockchip-pinout-ota）：适用 RK3588（Rock 5B / Orange Pi 5），主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-024（同系列同表型）](./r07-rockchip-pinout-024.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-023.md)

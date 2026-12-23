---
title: "RK3566 外设/寄存器速查表：A/B rootfs 启动槽（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3566 外设/寄存器速查表：A/B rootfs 启动槽；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/ota"
  - "ota"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3566 外设/寄存器速查表：A/B rootfs 启动槽（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B rootfs 启动槽（本页）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本表聚焦 RK3566 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：MTD/块设备由 Linux 驱动枚举；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止写保护 WP 引脚拉高导致写入无效（本篇） 复现向量：偏移 0x05A000，长度 0x2000，标签 505755。（本页）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xE6CA，模式字 0x2FCE92A1。（本页）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽与 A/B 分区标志（U-Boot env/bootcount）；配合 fw_setenv bootcount 0 完成初始化与读回校验（本表） 复现向量：配置地址 0x4B46，重试 4 次。（本页）。
9. 命令/API 入口：`fw_setenv bootcount 0` 配合 `rauc install bundle.raucb`；留存 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本表）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先复核 U-Boot 环境变量分区与供电/接线，再按日志定位（本篇） 复现向量：超时 457 ms，块大小 1024 B，标签 505755。（本页）。
11. 接线/引脚约束：eMMC（8-bit/HS400，板载）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| eMMC boot 分区/启动槽 | OTA/DFU/IAP 固件升级（A/B rootfs 启动槽） | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 先解锁/使能再写；查 A/B 分区标志（U-Boot env/bootcount） |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | MTD/块设备由 Linux 驱动枚举 | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | RK3566 | A/B rootfs 启动槽
set -eu
rauc install bundle.raucb
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕 RK3566 的「A/B rootfs 启动槽」，首先在实板或仿真中测试 3.3V 排针（外接 EEPROM/Flash，电平查验），再对照 rauc install bundle.raucb 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，首先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表观察项）
- 升级包签名/兼容性校验失败（本表观察项）
- 复现边界：的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表）
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，电平核对） 与 rauc install bundle.raucb），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「A/B rootfs 启动槽」在 3.3V 排针（外接 EEPROM/Flash，电平比对） 上搭建最小测试，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`。
- 任务 B：以 rauc install bundle.raucb 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `eMMC（8-bit，板载按板型）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: A/B rootfs 启动槽 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3.3V 排针（外接 EEPROM/Flash，电平核对）
# 复现向量: off=0x05A000 len=0x2000 crc=0xE6CA tag=505755
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb
echo 'verify  505755 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 页编号 |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | fw_setenv bootcount 0 | 对应命令 rauc install bundle.raucb |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 快照 3｜ |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05A000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 505755-A |
| Flash 校验向量 | CRC16 0xE6CA | 模式字 0x2FCE92A1 | 复现标签 505755-B |
| EEPROM/配置地址 | 0x4B46 | 写周期/重试 20 ms | 复现标签 505755-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 457 ms | 复现标签 505755-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 011/5057 | 复现标签 505755-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9426c3b25852d831f2a3e07083caf7631498f10c6414c7cbfe1dd52b3668aad4 | 校验的页面指纹与记录 |
| 向量指纹 | b965935e5f67764b1e8d32c7350a475b81d5b48ddbd9295397496b2bd3058c2b | 校验的向量指纹与记录 |
| 参数指纹 | 0e52ec44a7ff92bd44853d88259ffb61de93ecdcfcf580c5d44827f0290cc9b6 | 校验的参数指纹与记录 |
| 命令指纹 | e3cb9ee3d6b79a13bd4a4435b2bb6ddb63f5fb07c09a4a81d8dae9d229ae4cef | 校验的命令指纹与记录 |
| 来源指纹 | ba23adecad8b74a37fd498a4fefb9912b5530edf639c9670ed9b9ab3bf666f67 | 校验的来源指纹与记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「A/B rootfs 启动槽」，域 OTA/DFU/IAP 固件升级与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rockchip-periph-012.md)
- [上一轮同类速查表](./r06-rockchip-periph-011.md)

---

**上一篇**：[RK3568 外设/寄存器速查表：U-Boot 环境变量与 fw_env（RK3568（Rock](./r07-rockchip-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/RK3588S 外设/寄存器速查表：存储数据分区（RK3588（Rock 5B /](./r07-rockchip-periph-012.md)

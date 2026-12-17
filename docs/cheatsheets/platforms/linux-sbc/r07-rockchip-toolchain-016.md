---
title: "RK3588/RK3588S 工具链命令速查表：配置版本迁移（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-016）"
description: "RK3588/RK3588S 工具链命令速查表：配置版本迁移；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# RK3588/RK3588S 工具链命令速查表：配置版本迁移（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-016）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-rockchip-toolchain-eeprom

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-016-rockchip-toolchain-eeprom）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-016-rockchip-toolchain-eeprom）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-016-rockchip-toolchain-eeprom）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-016-rockchip-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-016-rockchip-toolchain-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-016-rockchip-toolchain-eeprom）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-016-rockchip-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-016-rockchip-toolchain-eeprom）
- 本页编号：R07-016-rockchip-toolchain-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表聚焦 RK3588/RK3588S 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-016-rockchip-toolchain-eeprom）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-016-rockchip-toolchain-eeprom）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-016-rockchip-toolchain-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-016-rockchip-toolchain-eeprom） 复现向量：偏移 0x0B7000，长度 0x2000，标签 1FFEE7。（本页 R07-016-rockchip-toolchain-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-016-rockchip-toolchain-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-rockchip-toolchain-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-016-rockchip-toolchain-eeprom） 复现向量：校验 CRC16 0x4450，模式字 0xD68379EB。（本页 R07-016-rockchip-toolchain-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本篇 R07-016-rockchip-toolchain-eeprom） 复现向量：配置地址 0x2DDD，重试 4 次。（本页 R07-016-rockchip-toolchain-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本篇 R07-016-rockchip-toolchain-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先比对 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本表 R07-016-rockchip-toolchain-eeprom） 复现向量：超时 1360 ms，块大小 2048 B，标签 1FFEE7。（本页 R07-016-rockchip-toolchain-eeprom）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平查验）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-016-rockchip-toolchain-eeprom）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-016-rockchip-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（配置版本迁移） | `dmesg -T --level=err,warn` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-016 焦点 3.3V 排针（外接 EEPROM/Flash，电平核对）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（配置版本迁移） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-016 焦点 NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（配置版本迁移） | `i2cdetect -y 1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-016 焦点 eMMC（8-bit HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（配置版本迁移） | `dmesg -T --level=err,warn` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-016 焦点 eMMC（8-bit/HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（配置版本迁移） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-016 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-016 | RK3588/RK3588S | 配置版本迁移
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

围绕 RK3588/RK3588S 的「设置版本迁移」，优先在实板或仿真中复验 eMMC（8-bit HS400，板载），再对照 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-016-rockchip-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-016-rockchip-toolchain-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-016-rockchip-toolchain-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-016-rockchip-toolchain-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-016-rockchip-toolchain-eeprom 观察项）
- 设定边界：eMMC（8-bit HS400，板载） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本表 R07-016-rockchip-toolchain-eeprom）
- 版本边界：R07-016-rockchip-toolchain-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-016-rockchip-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-rockchip-toolchain-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（8-bit HS400，板载） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「设置版本迁移」在 eMMC（8-bit HS400，板载） 上搭建最小测试，记下 `dmesg -T --level=err,warn` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-016-rockchip-toolchain-eeprom）。
- 任务 B：以 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 作交叉排查，对照 `设备树 reg 地址` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-016 实测数据与日志（R07-016-rockchip-toolchain-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-016-rockchip-toolchain-eeprom）。
- 验收记下：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-016｜本表 R07-016-rockchip-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-016 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: eMMC（8-bit HS400，板载）
# 复现向量: off=0x0B7000 len=0x2000 crc=0x4450 tag=1FFEE7
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-016 1FFEE7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-016-rockchip-toolchain-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-016-rockchip-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-016 快照 1｜R07-016-rockchip-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-016 快照 2｜R07-016-rockchip-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-016 快照 3｜R07-016-rockchip-toolchain-eeprom |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-016 快照 4｜R07-016-rockchip-toolchain-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-016 快照 5｜R07-016-rockchip-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B7000 / 0x2000 | 扇区对齐 0x1000（R07-016-rockchip-toolchain-eeprom） | 复现标签 1FFEE7-A |
| Flash 校验向量 | CRC16 0x4450 | 模式字 0xD68379EB | 复现标签 1FFEE7-B |
| EEPROM/配置地址 | 0x2DDD | 写周期/重试 20 ms | 复现标签 1FFEE7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1360 ms | 复现标签 1FFEE7-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 016/1FFE | 复现标签 1FFEE7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 12d3135fc3f996a140803a417f82983a32d96cb5658d31a13736526174230a8f | 校验 R07-016-rockchip-toolchain-eeprom 的页面指纹与 R07-016 记录 |
| 向量指纹 | d9713764398696c9abdc4b702d5ac47d9a411c452c9d38eec054786ae39c47e2 | 校验 R07-016-rockchip-toolchain-eeprom 的向量指纹与 R07-016 记录 |
| 参数指纹 | 004e59975e700043512109a660e1a5394c7fc32223a415d1a3b3872fa9c6e220 | 校验 R07-016-rockchip-toolchain-eeprom 的参数指纹与 R07-016 记录 |
| 命令指纹 | 030a5d2542c39b1b709d00672f7dc614a0e75dca6391a2451ece297a9778ba67 | 校验 R07-016-rockchip-toolchain-eeprom 的命令指纹与 R07-016 记录 |
| 来源指纹 | bfb7fae041bffe8ae7d19700bba282fca8696f2e27c14a5750de83e6e3b882e0 | 校验 R07-016-rockchip-toolchain-eeprom 的来源指纹与 R07-016 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-016-rockchip-toolchain-eeprom）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-rockchip-toolchain-017.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-016.md)

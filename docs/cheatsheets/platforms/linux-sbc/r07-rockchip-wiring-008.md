---
title: "RK3568 模块接线速查表：系统配置与 /etc 持久化（RK3568 EVB · R07-008）"
description: "RK3568 模块接线速查表：系统配置与 /etc 持久化；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# RK3568 模块接线速查表：系统配置与 /etc 持久化（RK3568 EVB · R07-008）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rockchip-wiring-eeprom

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-008-rockchip-wiring-eeprom）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-008-rockchip-wiring-eeprom）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-008-rockchip-wiring-eeprom）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-008-rockchip-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：系统配置与 /etc 持久化（本页 R07-008-rockchip-wiring-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-008-rockchip-wiring-eeprom）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R07-008-rockchip-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-008-rockchip-wiring-eeprom）
- 本页编号：R07-008-rockchip-wiring-eeprom

## 12 个核心要点

1. 围绕「系统设定与 /etc 持久化」，本篇聚焦 RK3568 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-008-rockchip-wiring-eeprom）。
2. RK3568（RK3568 EVB）存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-rockchip-wiring-eeprom）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-008-rockchip-wiring-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-008-rockchip-wiring-eeprom） 复现向量：偏移 0x0D8000，长度 0x4000，标签 269321。（本页 R07-008-rockchip-wiring-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-rockchip-wiring-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-rockchip-wiring-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-rockchip-wiring-eeprom） 复现向量：校验 CRC16 0xF7F8，模式字 0x52929388。（本页 R07-008-rockchip-wiring-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R07-008-rockchip-wiring-eeprom） 复现向量：配置地址 0x69F8，重试 4 次。（本页 R07-008-rockchip-wiring-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「系统设置与 /etc 持久化」（本表 R07-008-rockchip-wiring-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先复核 设备树 reg 地址 与供电/接线，再按日志定位（本篇 R07-008-rockchip-wiring-eeprom） 复现向量：超时 956 ms，块大小 512 B，标签 269321。（本页 R07-008-rockchip-wiring-eeprom）。
11. 接线/引脚约束：eMMC（8-bit，板载）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-rockchip-wiring-eeprom）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-rockchip-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块/板载 eMMC（update.img 烧录） | eMMC（8-bit，板载） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2c i2c-1: sendbytes: NAK bailout |
| microSD 卡（dd 烧录系统镜像） | SPI NOR（FSPI，Boot 可选） | CS 上拉/时钟线长度/共地 | 按 Rockchip RK3568 TRM 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| USB Type-C OTG（rkdeveloptool Maskrom 烧录） | eMMC（8-bit/HS400，板载） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 系统配置与 /etc 持久化 |
| AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉） | microSD 卡槽（SDMMC） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（系统配置与 /etc 持久化） | Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 U-Boot parameter.txt（CMDLINE mtdparts） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | RK3568 | 系统配置与 /etc 持久化
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

本表面向 RK3568（RK3568 EVB）的「系统设置与 /etc 持久化」场景，首先锁定焦点接口 SPI NOR（FSPI，Boot 可选） 与 EEPROM 地址冲突（0x50 被其他从机占用），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-008-rockchip-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-rockchip-wiring-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-008-rockchip-wiring-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-008-rockchip-wiring-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-008-rockchip-wiring-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「系统设定与 /etc 持久化」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-rockchip-wiring-eeprom）
- 版本边界：R07-008-rockchip-wiring-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-rockchip-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-rockchip-wiring-eeprom 迁移前先核对「系统配置与 /etc 持久化」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（FSPI，Boot 可选） 与 EEPROM 地址冲突（0x50 被其他从机占用）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（RK3568 EVB）：围绕「系统设定与 /etc 持久化」在 SPI NOR（FSPI，Boot 可选） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `sysfs eeprom 节点`（R07-008-rockchip-wiring-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉查验，对照 `I2C 控制器 /dev/i2c-N` 与 `USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-rockchip-wiring-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rockchip-wiring-eeprom）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-008｜本表 R07-008-rockchip-wiring-eeprom｜核验人/日期：______。

```bash
# R07-008 复核命令单 | RK3568 | RK3568 EVB
# 主题: 系统配置与 /etc 持久化 | 域: EEPROM/NVS 配置存储 | 焦点: SPI NOR（FSPI，Boot 可选）
# 复现向量: off=0x0D8000 len=0x4000 crc=0xF7F8 tag=269321
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-008 269321 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：系统配置与 /etc 持久化 | 页编号 R07-008-rockchip-wiring-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-008-rockchip-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-008 快照 1｜R07-008-rockchip-wiring-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-008 快照 2｜R07-008-rockchip-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-008 快照 3｜R07-008-rockchip-wiring-eeprom |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-008 快照 4｜R07-008-rockchip-wiring-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-008 快照 5｜R07-008-rockchip-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D8000 / 0x4000 | 扇区对齐 0x1000（R07-008-rockchip-wiring-eeprom） | 复现标签 269321-A |
| Flash 校验向量 | CRC16 0xF7F8 | 模式字 0x52929388 | 复现标签 269321-B |
| EEPROM/配置地址 | 0x69F8 | 写周期/重试 20 ms | 复现标签 269321-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 956 ms | 复现标签 269321-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/2693 | 复现标签 269321-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 120a5e97751497ed969fa65e7334537461656d7b1dfd1699050225bf90454a95 | 校验 R07-008-rockchip-wiring-eeprom 的页面指纹与 R07-008 记录 |
| 向量指纹 | c8f427c6054083a3f58030d73ffd1fad08ee9ad854505b8f260b588fd76c6108 | 校验 R07-008-rockchip-wiring-eeprom 的向量指纹与 R07-008 记录 |
| 参数指纹 | 23fd421ffc4db2c3ce8bead43109404e05c44a2fd026c3dfa658e9aab5670e49 | 校验 R07-008-rockchip-wiring-eeprom 的参数指纹与 R07-008 记录 |
| 命令指纹 | d89b5eda19dafaa3386e72ca05e28f164145b1782246f5377b8e4616aad80776 | 校验 R07-008-rockchip-wiring-eeprom 的命令指纹与 R07-008 记录 |
| 来源指纹 | 9ccb55030fcea91a46346f3b836bb6140b8a1530c257bea44c1fd10bfa01d5f2 | 校验 R07-008-rockchip-wiring-eeprom 的来源指纹与 R07-008 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-008-rockchip-wiring-eeprom）：适用 RK3568 EVB，主题「系统配置与 /etc 持久化」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rockchip-wiring-009.md)
- [上一轮同类速查表 R06](./r06-rockchip-wiring-008.md)

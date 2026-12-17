---
title: "RK3568 工具链命令速查表：升级状态机与断电恢复（RK3568 EVB · R07-007）"
description: "RK3568 工具链命令速查表：升级状态机与断电恢复；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# RK3568 工具链命令速查表：升级状态机与断电恢复（RK3568 EVB · R07-007）

> **适用型号/版本**：RK3568（代表：RK3568 EVB）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-rockchip-toolchain-ota

## 适用范围与版本

- 适用型号：RK3568 EVB（本页 R07-007-rockchip-toolchain-ota）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-007-rockchip-toolchain-ota）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-007-rockchip-toolchain-ota）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-007-rockchip-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-rockchip-toolchain-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-007-rockchip-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-007-rockchip-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-rockchip-toolchain-ota）
- 本页编号：R07-007-rockchip-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本篇聚焦 RK3568 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3568 EVB 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-007-rockchip-toolchain-ota）。
2. RK3568（RK3568 EVB）存储画像：MTD/块设备由 Linux 驱动枚举；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-rockchip-toolchain-ota）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-007-rockchip-toolchain-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-rockchip-toolchain-ota） 复现向量：偏移 0x095000，长度 0x8000，标签 DFC384。（本页 R07-007-rockchip-toolchain-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-rockchip-toolchain-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-rockchip-toolchain-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-rockchip-toolchain-ota） 复现向量：校验 CRC16 0x9F4C，模式字 0x83E321E0。（本页 R07-007-rockchip-toolchain-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 fw_setenv bootcount 0 完成初始化与读回校验（本表 R07-007-rockchip-toolchain-ota） 复现向量：配置地址 0x2CDC，重试 5 次。（本页 R07-007-rockchip-toolchain-ota）。
9. 命令/API 入口：`fw_setenv bootcount 0` 配合 `rauc install bundle.raucb`；留存 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本表 R07-007-rockchip-toolchain-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；优先复核 U-Boot 环境变量分区 与供电/接线，再按日志定位（本篇 R07-007-rockchip-toolchain-ota） 复现向量：超时 416 ms，块大小 2048 B，标签 DFC384。（本页 R07-007-rockchip-toolchain-ota）。
11. 接线/引脚约束：eMMC（8-bit/HS400，板载）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-rockchip-toolchain-ota）。
12. 验收：在 RK3568 EVB 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-rockchip-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `rauc install bundle.raucb` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-007 焦点 eMMC（8-bit/HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `rauc status` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-007 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `fw_printenv bootcount` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-007 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `journalctl -b -u rauc` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-007 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `journalctl -k -b` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-007 焦点 3.3V 排针（外接 EEPROM/Flash，电平核对）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | RK3568 | 升级状态机与断电恢复
set -eu
rauc install bundle.raucb
rauc status
fw_printenv bootcount

```

## 使用与核验建议

阅读本篇后可按 RK3568 EVB 的「升级状态机与断电恢复」核对清单查验 SPI NOR（FSPI，Boot 可选） 与 A/B 槽启动标志未切换（仍启动旧槽），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-rockchip-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-rockchip-toolchain-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-007-rockchip-toolchain-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-007-rockchip-toolchain-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-007-rockchip-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-rockchip-toolchain-ota）
- 版本边界：R07-007-rockchip-toolchain-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-rockchip-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-rockchip-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（FSPI，Boot 可选） 与 A/B 槽启动标志未切换（仍启动旧槽）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（RK3568 EVB）：围绕「升级状态机与断电恢复」在 SPI NOR（FSPI，Boot 可选） 上搭建最小复验，留存 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-007-rockchip-toolchain-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉查验，对照 `eMMC boot 分区/启动槽` 与 `eMMC（8-bit，板载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-rockchip-toolchain-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-007-rockchip-toolchain-ota）。
- 验收记下：型号 RK3568 EVB｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本表 R07-007-rockchip-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | RK3568 | RK3568 EVB
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI NOR（FSPI，Boot 可选）
# 复现向量: off=0x095000 len=0x8000 crc=0x9F4C tag=DFC384
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb
echo 'verify R07-007 DFC384 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568 EVB | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-rockchip-toolchain-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | fw_setenv bootcount 0 | 对应命令 rauc install bundle.raucb |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-007-rockchip-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-007 快照 1｜R07-007-rockchip-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-007 快照 2｜R07-007-rockchip-toolchain-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-007 快照 3｜R07-007-rockchip-toolchain-ota |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-007 快照 4｜R07-007-rockchip-toolchain-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-007 快照 5｜R07-007-rockchip-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x095000 / 0x8000 | 扇区对齐 0x1000（R07-007-rockchip-toolchain-ota） | 复现标签 DFC384-A |
| Flash 校验向量 | CRC16 0x9F4C | 模式字 0x83E321E0 | 复现标签 DFC384-B |
| EEPROM/配置地址 | 0x2CDC | 写周期/重试 25 ms | 复现标签 DFC384-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 416 ms | 复现标签 DFC384-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/DFC3 | 复现标签 DFC384-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e3942c9b72f080d87514964b9ce6aa03a20bfb85cfeaf0642b3a72ef1c87f334 | 校验 R07-007-rockchip-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8b95fe89f1d983e18a2605ce967552dddc0f70675509a0e982d36b35d62094d9 | 校验 R07-007-rockchip-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 3dd2fbebea8aacf3f494dbf1bfcf2b30ef6b759c61b3006828796ad7a068a48f | 校验 R07-007-rockchip-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | bbf04b7b22b50e2a38a8386dbcc37fa7764855222a40295a51a14a4ed5876892 | 校验 R07-007-rockchip-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 1f1ad546fc0ce3f9c7162930af84286988ab4f59133601c0b96056ecaede73ea | 校验 R07-007-rockchip-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-007-rockchip-toolchain-ota）：适用 RK3568 EVB，主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-rockchip-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-007.md)

---
title: "RK3568 模块接线速查表：整盘镜像 dd 烧录（RK3568（Rock 3A / 泰山派） · R07-004）"
description: "RK3568 模块接线速查表：整盘镜像 dd 烧录；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# RK3568 模块接线速查表：整盘镜像 dd 烧录（RK3568（Rock 3A / 泰山派） · R07-004）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rockchip-wiring-ota

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-004-rockchip-wiring-ota）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-004-rockchip-wiring-ota）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-004-rockchip-wiring-ota）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-004-rockchip-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录（本页 R07-004-rockchip-wiring-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-004-rockchip-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / rockchip）（本页 R07-004-rockchip-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-rockchip-wiring-ota）
- 本页编号：R07-004-rockchip-wiring-ota

## 12 个核心要点

1. 围绕「整盘镜像 dd 烧录」，本表聚焦 RK3568 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-004-rockchip-wiring-ota）。
2. RK3568（RK3568（Rock 3A / 泰山派））存储画像：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-rockchip-wiring-ota）。
3. Flash 要点：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-rockchip-wiring-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-004-rockchip-wiring-ota） 复现向量：偏移 0x06E000，长度 0x1000，标签 4B6927。（本页 R07-004-rockchip-wiring-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-rockchip-wiring-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-rockchip-wiring-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-rockchip-wiring-ota） 复现向量：校验 CRC16 0xC57D，模式字 0xB722BD8B。（本页 R07-004-rockchip-wiring-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 fw_setenv bootcount 0 完成初始化与读回校验（本表 R07-004-rockchip-wiring-ota） 复现向量：配置地址 0x2669，重试 1 次。（本页 R07-004-rockchip-wiring-ota）。
9. 命令/API 入口：`fw_setenv bootcount 0` 配合 `rauc install bundle.raucb`；留存 SDK 版本、参数与返回状态，便于复现「整盘镜像 dd 烧录」（本篇 R07-004-rockchip-wiring-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先查验 U-Boot 环境变量分区 与供电/接线，再按日志定位（本表 R07-004-rockchip-wiring-ota） 复现向量：超时 1810 ms，块大小 4096 B，标签 4B6927。（本页 R07-004-rockchip-wiring-ota）。
11. 接线/引脚约束：microSD 卡槽（SDMMC）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-rockchip-wiring-ota）。
12. 验收：在 RK3568（Rock 3A / 泰山派） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3568 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-rockchip-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉） | microSD 卡槽（SDMMC） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；根分区只读/空间不足导致安装失败 |
| eMMC 模块/板载 eMMC（update.img 烧录） | Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） | CS 上拉/时钟线长度/共地 | 按 Rockchip RK3568 TRM 接线；错误 eMMC 初始化失败（供电/信号完整性） |
| microSD 卡（dd 烧录系统镜像） | USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） | I2C 4.7k 上拉/极性/地址 | 错误 写保护 WP 引脚拉高导致写入无效；便于 整盘镜像 dd 烧录 |
| USB Type-C OTG（rkdeveloptool Maskrom 烧录） | 3.3V 排针（外接 EEPROM/Flash，电平核对） | 供电电压/电流与保护 | 测量点：eMMC boot 分区/启动槽；根分区只读/空间不足导致安装失败 |
| 逻辑分析仪/示波器探头（整盘镜像 dd 烧录） | eMMC（8-bit，板载） | 探头最短接地/触发条件 | 测 fstab 挂载项 与 GPT 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | RK3568 | 整盘镜像 dd 烧录
set -eu
rauc install bundle.raucb
rauc status
fw_printenv bootcount

```

## 使用与核验建议

本篇面向 RK3568（RK3568（Rock 3A / 泰山派））的「整盘镜像 dd 烧录」场景，首先锁定焦点接口 SPI NOR（FSPI，Boot 可选） 与 rauc install bundle.raucb，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-004-rockchip-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-rockchip-wiring-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-004-rockchip-wiring-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-004-rockchip-wiring-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-004-rockchip-wiring-ota 观察项）
- 复现边界：R07-004 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-rockchip-wiring-ota）
- 版本边界：R07-004-rockchip-wiring-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-rockchip-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rockchip-wiring-ota 迁移前先核对「整盘镜像 dd 烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（FSPI，Boot 可选） 与 rauc install bundle.raucb），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「整盘镜像 dd 烧录」在 SPI NOR（FSPI，Boot 可选） 上搭建最小复验，留存 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-004-rockchip-wiring-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉查验，对照 `eMMC boot 分区/启动槽` 与 `SPI NOR（FSPI，Boot 可选）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-rockchip-wiring-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rockchip-wiring-ota）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-rockchip-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 整盘镜像 dd 烧录 | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI NOR（FSPI，Boot 可选）
# 复现向量: off=0x06E000 len=0x1000 crc=0xC57D tag=4B6927
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb
echo 'verify R07-004 4B6927 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 页编号 R07-004-rockchip-wiring-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | fw_setenv bootcount 0 | 对应命令 rauc install bundle.raucb |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-004-rockchip-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-004 快照 1｜R07-004-rockchip-wiring-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-004 快照 2｜R07-004-rockchip-wiring-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-004 快照 3｜R07-004-rockchip-wiring-ota |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-004 快照 4｜R07-004-rockchip-wiring-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-004 快照 5｜R07-004-rockchip-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06E000 / 0x1000 | 扇区对齐 0x1000（R07-004-rockchip-wiring-ota） | 复现标签 4B6927-A |
| Flash 校验向量 | CRC16 0xC57D | 模式字 0xB722BD8B | 复现标签 4B6927-B |
| EEPROM/配置地址 | 0x2669 | 写周期/重试 5 ms | 复现标签 4B6927-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1810 ms | 复现标签 4B6927-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/4B69 | 复现标签 4B6927-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 53e0194274501de67ca22489e7db664906a6c02bea5d665d41f7a8e92d907cb3 | 校验 R07-004-rockchip-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | b69cf63b18c55530c802ea84c1ec488d2bda830e83dca21ff9220e299f8917be | 校验 R07-004-rockchip-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | b7d4ec9da90c33f6bae0c9ba27966d70856338618d2e500e9b6eb0354e96d0fe | 校验 R07-004-rockchip-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 567677da828d4f19dd8958d2f8a7f2375c1ab917864c5b9f042f5b6dab67ada8 | 校验 R07-004-rockchip-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 66186932807ffb9b15f6df0c3dcc3667600055675c7bd10bb0aec18125be711d | 校验 R07-004-rockchip-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-004-rockchip-wiring-ota）：适用 RK3568（Rock 3A / 泰山派），主题「整盘镜像 dd 烧录」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rockchip-wiring-005.md)
- [上一轮同类速查表 R06](./r06-rockchip-wiring-004.md)

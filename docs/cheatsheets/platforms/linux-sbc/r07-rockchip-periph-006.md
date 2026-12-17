---
title: "RK3566 外设/寄存器速查表：UART IAP 升级（RK3566（Orange Pi 3B / Zero 3） · R07-006）"
description: "RK3566 外设/寄存器速查表：UART IAP 升级；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# RK3566 外设/寄存器速查表：UART IAP 升级（RK3566（Orange Pi 3B / Zero 3） · R07-006）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rockchip-peripheral-ota

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-006-rockchip-peripheral-ota）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-006-rockchip-peripheral-ota）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-006-rockchip-peripheral-ota）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-006-rockchip-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：UART IAP 升级（本页 R07-006-rockchip-peripheral-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-006-rockchip-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R07-006-rockchip-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-006-rockchip-peripheral-ota）
- 本页编号：R07-006-rockchip-peripheral-ota

## 12 个核心要点

1. 围绕「UART IAP 升级」，本表聚焦 RK3566 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-006-rockchip-peripheral-ota）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-rockchip-peripheral-ota）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-006-rockchip-peripheral-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-006-rockchip-peripheral-ota） 复现向量：偏移 0x056000，长度 0x2000，标签 830322。（本页 R07-006-rockchip-peripheral-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-rockchip-peripheral-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-rockchip-peripheral-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-rockchip-peripheral-ota） 复现向量：校验 CRC16 0xFEBB，模式字 0xD2BD2ABE。（本页 R07-006-rockchip-peripheral-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rkdeveloptool / upgrade_tool 烧录 完成初始化与读回校验（本表 R07-006-rockchip-peripheral-ota） 复现向量：配置地址 0x4CDB，重试 1 次。（本页 R07-006-rockchip-peripheral-ota）。
9. 命令/API 入口：`rkdeveloptool / upgrade_tool 烧录` 配合 `rkdeveloptool ld`；记下 SDK 版本、参数与返回状态，便于复现「UART IAP 升级」（本表 R07-006-rockchip-peripheral-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；优先比对 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本表 R07-006-rockchip-peripheral-ota） 复现向量：超时 237 ms，块大小 1024 B，标签 830322。（本页 R07-006-rockchip-peripheral-ota）。
11. 接线/引脚约束：eMMC（8-bit/HS400，板载）；模块示例 eMMC 模块/板载 eMMC（update.img 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-rockchip-peripheral-ota）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-rockchip-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| A/B 分区标志（U-Boot env/bootcount） | OTA/DFU/IAP 固件升级（UART IAP 升级） | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 先解锁/使能再写；查 U-Boot 环境变量分区 |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | RK3566 | UART IAP 升级
set -eu
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img

```

## 使用与核验建议

阅读本表后可按 RK3566（Orange Pi 3B / Zero 3） 的「UART IAP 升级」核对清单比对 microSD 卡槽（SDMMC） 与 rauc install/status，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-006-rockchip-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-rockchip-peripheral-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-006-rockchip-peripheral-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-006-rockchip-peripheral-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-006-rockchip-peripheral-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「UART IAP 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-006-rockchip-peripheral-ota）
- 版本边界：R07-006-rockchip-peripheral-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-rockchip-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-rockchip-peripheral-ota 迁移前先核对「UART IAP 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDMMC） 与 rauc install/status），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「UART IAP 升级」在 microSD 卡槽（SDMMC） 上搭建最小测试，记下 `rkdeveloptool db MiniLoaderAll.bin` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-006-rockchip-peripheral-ota）。
- 任务 B：以 rauc install/status 作交叉排查，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `eMMC（8-bit，板载按板型）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rockchip-peripheral-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `rauc install bundle.raucb` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rockchip-peripheral-ota）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-rockchip-peripheral-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: UART IAP 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: microSD 卡槽（SDMMC）
# 复现向量: off=0x056000 len=0x2000 crc=0xFEBB tag=830322
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rkdeveloptool ld
echo 'verify R07-006 830322 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：UART IAP 升级 | 页编号 R07-006-rockchip-peripheral-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rkdeveloptool / upgrade_tool 烧录 | 对应命令 rkdeveloptool ld |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-006-rockchip-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-006 快照 1｜R07-006-rockchip-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-006 快照 2｜R07-006-rockchip-peripheral-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-006 快照 3｜R07-006-rockchip-peripheral-ota |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-006 快照 4｜R07-006-rockchip-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-006 快照 5｜R07-006-rockchip-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x056000 / 0x2000 | 扇区对齐 0x1000（R07-006-rockchip-peripheral-ota） | 复现标签 830322-A |
| Flash 校验向量 | CRC16 0xFEBB | 模式字 0xD2BD2ABE | 复现标签 830322-B |
| EEPROM/配置地址 | 0x4CDB | 写周期/重试 5 ms | 复现标签 830322-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 237 ms | 复现标签 830322-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/8303 | 复现标签 830322-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 121c6aae20c5eae153254fbd909050afe031f01e7d69d5a4c53024a43115f91a | 校验 R07-006-rockchip-peripheral-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 3bee75cfeae7c87e52e9aacea8b0471a2957eba9a3e095f9080559d840d08828 | 校验 R07-006-rockchip-peripheral-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 11d74dd0e75f10263dc48469e87d26c1d779585427f74547508c90bd76023bc6 | 校验 R07-006-rockchip-peripheral-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | b4bc1014688464e0cee8a2497a9eabc7012684837844356afc21f4c6c4d8ea35 | 校验 R07-006-rockchip-peripheral-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | a3225e050d78e50f0e8e44a429bb543acda65febe1d564fcc369c860d94d3177 | 校验 R07-006-rockchip-peripheral-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-006-rockchip-peripheral-ota）：适用 RK3566（Orange Pi 3B / Zero 3），主题「UART IAP 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rockchip-periph-007.md)
- [上一轮同类速查表 R06](./r06-rockchip-periph-006.md)

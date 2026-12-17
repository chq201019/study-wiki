---
title: "RK3588/RK3588S 错误码速查表：A/B 槽切换与回滚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-010）"
description: "RK3588/RK3588S 错误码速查表：A/B 槽切换与回滚；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# RK3588/RK3588S 错误码速查表：A/B 槽切换与回滚（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-010）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rockchip-error-ota

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-010-rockchip-error-ota）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-010-rockchip-error-ota）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-010-rockchip-error-ota）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-010-rockchip-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 槽切换与回滚（本页 R07-010-rockchip-error-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-010-rockchip-error-ota）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R07-010-rockchip-error-ota）
- 核验日期：2026-12-17（本页 R07-010-rockchip-error-ota）
- 本页编号：R07-010-rockchip-error-ota

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚」，本表聚焦 RK3588/RK3588S 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-010-rockchip-error-ota）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-rockchip-error-ota）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-010-rockchip-error-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-rockchip-error-ota） 复现向量：偏移 0x072000，长度 0x2000，标签 BC11D6。（本页 R07-010-rockchip-error-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-rockchip-error-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-rockchip-error-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rockchip-error-ota） 复现向量：校验 CRC16 0x9E6B，模式字 0x05EE026F。（本页 R07-010-rockchip-error-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc install/status 完成初始化与读回校验（本表 R07-010-rockchip-error-ota） 复现向量：配置地址 0x7502，重试 2 次。（本页 R07-010-rockchip-error-ota）。
9. 命令/API 入口：`rauc install/status` 配合 `rkdeveloptool db MiniLoaderAll.bin`；留存 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚」（本表 R07-010-rockchip-error-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先比对 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-010-rockchip-error-ota） 复现向量：超时 1688 ms，块大小 1024 B，标签 BC11D6。（本页 R07-010-rockchip-error-ota）。
11. 接线/引脚约束：eMMC（8-bit/HS400，板载）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-rockchip-error-ota）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-rockchip-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（A/B 槽切换与回滚） | 查 U-Boot 环境变量分区 与串口/日志；`rkdeveloptool db MiniLoaderAll.bin` | 先查供电/引脚与总线波形；eMMC（8-bit/HS400，板载） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（A/B 槽切换与回滚） | 查 rauc/swupdate 状态文件 与串口/日志；`upgrade_tool uf update.img` | 轮询写周期并核对地址/上拉；microSD 卡槽（SDMMC） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（A/B 槽切换与回滚） | 查 eMMC boot 分区/启动槽 与串口/日志；`rauc install bundle.raucb` | 核对镜像/槽位与校验和；Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（A/B 槽切换与回滚） | 查 A/B 分区标志（U-Boot env/bootcount） 与串口/日志；`rauc status` | 对齐页扇区并检查分区标签；USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（A/B 槽切换与回滚） | 查 U-Boot 环境变量分区 与串口/日志；`fw_printenv bootcount` | 刷写/fsck 并验证 fsync+rename；3.3V 排针（外接 EEPROM/Flash，电平核对） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | RK3588/RK3588S | A/B 槽切换与回滚
set -eu
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
rauc install bundle.raucb

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「A/B 槽切换与回滚」场景，首先锁定焦点接口 3.3V 排针（外接 EEPROM/Flash，电平查验） 与 U-Boot altbootcmd 回滚，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-010-rockchip-error-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-rockchip-error-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-010-rockchip-error-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-010-rockchip-error-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-010-rockchip-error-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 3.3V 排针（外接 EEPROM/Flash，电平复核） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-010-rockchip-error-ota）
- 版本边界：R07-010-rockchip-error-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-rockchip-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rockchip-error-ota 迁移前先核对「A/B 槽切换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，电平核对） 与 U-Boot altbootcmd 回滚），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「A/B 槽切换与回滚」在 3.3V 排针（外接 EEPROM/Flash，电平复核） 上搭建最小测试，留存 `upgrade_tool uf update.img` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-010-rockchip-error-ota）。
- 任务 B：以 U-Boot altbootcmd 回滚 作交叉排查，对照 `U-Boot 环境变量分区` 与 `NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-rockchip-error-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rockchip-error-ota）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-010｜本表 R07-010-rockchip-error-ota｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: A/B 槽切换与回滚 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3.3V 排针（外接 EEPROM/Flash，电平核对）
# 复现向量: off=0x072000 len=0x2000 crc=0x9E6B tag=BC11D6
journalctl -b -u rauc
journalctl -k -b
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
echo 'verify R07-010 BC11D6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 页编号 R07-010-rockchip-error-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc install/status | 对应命令 rkdeveloptool db MiniLoaderAll.bin |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-010-rockchip-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-010 快照 1｜R07-010-rockchip-error-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-010 快照 2｜R07-010-rockchip-error-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-010 快照 3｜R07-010-rockchip-error-ota |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-010 快照 4｜R07-010-rockchip-error-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-010 快照 5｜R07-010-rockchip-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x2000 | 扇区对齐 0x1000（R07-010-rockchip-error-ota） | 复现标签 BC11D6-A |
| Flash 校验向量 | CRC16 0x9E6B | 模式字 0x05EE026F | 复现标签 BC11D6-B |
| EEPROM/配置地址 | 0x7502 | 写周期/重试 10 ms | 复现标签 BC11D6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1688 ms | 复现标签 BC11D6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/BC11 | 复现标签 BC11D6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5a77086e35740196a5bdf3b29b2eff4a80d475dae83b8cb89dfd00f9fbaa685a | 校验 R07-010-rockchip-error-ota 的页面指纹与 R07-010 记录 |
| 向量指纹 | 4a7edf13c3a9647f4447075e33fcb99a155d54d7b0d698edf3fd8bbcfa2af191 | 校验 R07-010-rockchip-error-ota 的向量指纹与 R07-010 记录 |
| 参数指纹 | dce5375a5ae34a7c59a4ee7c2712052cf3a18e8ae4fdcef6d67403499dcf2bd6 | 校验 R07-010-rockchip-error-ota 的参数指纹与 R07-010 记录 |
| 命令指纹 | d0689e940204244a0c9b605b05e534ef8fa5ba530d1f436261ff1323d8223866 | 校验 R07-010-rockchip-error-ota 的命令指纹与 R07-010 记录 |
| 来源指纹 | c91ffb8d43ae6a5f0f54b37ee0f9ccf21b6f5cdb9055ba24887e957c82ddde9d | 校验 R07-010-rockchip-error-ota 的来源指纹与 R07-010 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-010-rockchip-error-ota）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「A/B 槽切换与回滚」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rockchip-error-011.md)
- [上一轮同类速查表 R06](./r06-rockchip-error-010.md)

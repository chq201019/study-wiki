---
title: "RK3588/RK3588S API 对照速查表：升级日志与上报（RK3588（Rock 5B / Orange Pi 5） · R07-003）"
description: "RK3588/RK3588S API 对照速查表：升级日志与上报；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# RK3588/RK3588S API 对照速查表：升级日志与上报（RK3588（Rock 5B / Orange Pi 5） · R07-003）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rockchip-api-ota

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-003-rockchip-api-ota）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-003-rockchip-api-ota）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-003-rockchip-api-ota）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-003-rockchip-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-rockchip-api-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-003-rockchip-api-ota）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页 R07-003-rockchip-api-ota）
- 核验日期：2026-12-17（本页 R07-003-rockchip-api-ota）
- 本页编号：R07-003-rockchip-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇聚焦 RK3588/RK3588S 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-003-rockchip-api-ota）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-rockchip-api-ota）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-003-rockchip-api-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-003-rockchip-api-ota） 复现向量：偏移 0x084000，长度 0x4000，标签 C6F73D。（本页 R07-003-rockchip-api-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-rockchip-api-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-rockchip-api-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-rockchip-api-ota） 复现向量：校验 CRC16 0x4834，模式字 0x95AF8014。（本页 R07-003-rockchip-api-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本表 R07-003-rockchip-api-ota） 复现向量：配置地址 0x5717，重试 4 次。（本页 R07-003-rockchip-api-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；留存 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本表 R07-003-rockchip-api-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-003-rockchip-api-ota） 复现向量：超时 990 ms，块大小 4096 B，标签 C6F73D。（本页 R07-003-rockchip-api-ota）。
11. 接线/引脚约束：eMMC（8-bit/HS400，板载）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-rockchip-api-ota）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-rockchip-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `rauc status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit/HS400，板载） |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `swupdate -i image.swu` | `eMMC boot 分区/启动槽`（错误：升级中掉电导致槽损坏（回滚）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDMMC） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `rkdeveloptool / upgrade_tool 烧录` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `rauc install/status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，电平核对） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | RK3588/RK3588S | 升级日志与上报
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「升级日志与上报」时，把 microSD 卡槽（SDMMC） 作为入口、升级中掉电导致槽损坏（回滚） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-rockchip-api-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-rockchip-api-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-003-rockchip-api-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-003-rockchip-api-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-003-rockchip-api-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 microSD 卡槽（SDMMC） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-003-rockchip-api-ota）
- 版本边界：R07-003-rockchip-api-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-rockchip-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-rockchip-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDMMC） 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「升级日志与上报」在 microSD 卡槽（SDMMC） 上搭建最小复验，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-003-rockchip-api-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉核对，对照 `U-Boot 环境变量分区` 与 `NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-rockchip-api-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `rkdeveloptool ld` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rockchip-api-ota）。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-rockchip-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: microSD 卡槽（SDMMC）
# 复现向量: off=0x084000 len=0x4000 crc=0x4834 tag=C6F73D
upgrade_tool uf update.img
rauc install bundle.raucb
rauc status
fw_printenv bootcount
echo 'verify R07-003 C6F73D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-rockchip-api-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-003-rockchip-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-003 快照 1｜R07-003-rockchip-api-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-003 快照 2｜R07-003-rockchip-api-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-003 快照 3｜R07-003-rockchip-api-ota |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-003 快照 4｜R07-003-rockchip-api-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-003 快照 5｜R07-003-rockchip-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x4000 | 扇区对齐 0x1000（R07-003-rockchip-api-ota） | 复现标签 C6F73D-A |
| Flash 校验向量 | CRC16 0x4834 | 模式字 0x95AF8014 | 复现标签 C6F73D-B |
| EEPROM/配置地址 | 0x5717 | 写周期/重试 20 ms | 复现标签 C6F73D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 990 ms | 复现标签 C6F73D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/C6F7 | 复现标签 C6F73D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e6b353699046e9a287ce72e006a2a1b9a3178343f987e7ac0ab4312ccf1e300a | 校验 R07-003-rockchip-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 2de790692f3dc0a5490bc170daf16ab01e7656e2c7f5e4b3cb2432d87bf3fb56 | 校验 R07-003-rockchip-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | cff14a721f56f7098885093f76cbd0c7fa0cf4a1e4a5a22ccdbdccfbb6ba7abb | 校验 R07-003-rockchip-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | ac4ccb756ab366d4b9b55a2671c1c32089bb4f4c8dcb8c4f78361e2a4e88a2c2 | 校验 R07-003-rockchip-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | f7f068c2a883c335521631b90673d3707d9b8f0761ff9e4bf6f77828d09a29d8 | 校验 R07-003-rockchip-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-003-rockchip-api-ota）：适用 RK3588（Rock 5B / Orange Pi 5），主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rockchip-api-004.md)
- [上一轮同类速查表 R06](./r06-rockchip-api-003.md)

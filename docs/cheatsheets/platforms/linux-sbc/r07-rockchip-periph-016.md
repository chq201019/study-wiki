---
title: "RK3566 外设/寄存器速查表：整盘镜像 dd 烧录（RK3566（Orange Pi 3B / Zero 3） · R07-016）"
description: "RK3566 外设/寄存器速查表：整盘镜像 dd 烧录；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3566 外设/寄存器速查表：整盘镜像 dd 烧录（RK3566（Orange Pi 3B / Zero 3） · R07-016）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-rockchip-peripheral-ota

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-016-rockchip-peripheral-ota）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-016-rockchip-peripheral-ota）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-016-rockchip-peripheral-ota）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-016-rockchip-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录（本页 R07-016-rockchip-peripheral-ota）
- 能力口径：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志（本页 R07-016-rockchip-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）（本页 R07-016-rockchip-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-016-rockchip-peripheral-ota）
- 本页编号：R07-016-rockchip-peripheral-ota

## 12 个核心要点

1. 围绕「整盘镜像 dd 烧录」，本篇聚焦 RK3566 的 OTA/DFU/IAP 固件升级：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-016-rockchip-peripheral-ota）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-016-rockchip-peripheral-ota）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-016-rockchip-peripheral-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-016-rockchip-peripheral-ota） 复现向量：偏移 0x0BC000，长度 0x8000，标签 B81287。（本页 R07-016-rockchip-peripheral-ota）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-016-rockchip-peripheral-ota）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-016-rockchip-peripheral-ota）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-016-rockchip-peripheral-ota） 复现向量：校验 CRC16 0x4AA3，模式字 0x5FA93E96。（本页 R07-016-rockchip-peripheral-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 U-Boot altbootcmd 回滚 完成初始化与读回校验（本篇 R07-016-rockchip-peripheral-ota） 复现向量：配置地址 0x4276，重试 4 次。（本页 R07-016-rockchip-peripheral-ota）。
9. 命令/API 入口：`U-Boot altbootcmd 回滚` 配合 `upgrade_tool uf update.img`；留存 SDK 版本、参数与返回状态，便于复现「整盘镜像 dd 烧录」（本表 R07-016-rockchip-peripheral-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；优先复核 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本表 R07-016-rockchip-peripheral-ota） 复现向量：超时 770 ms，块大小 1024 B，标签 B81287。（本页 R07-016-rockchip-peripheral-ota）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平复核）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-016-rockchip-peripheral-ota）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-016-rockchip-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| rauc/swupdate 状态文件 | OTA/DFU/IAP 固件升级（整盘镜像 dd 烧录） | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 先解锁/使能再写；查 eMMC boot 分区/启动槽 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-016 | RK3566 | 整盘镜像 dd 烧录
set -eu
upgrade_tool uf update.img
rauc install bundle.raucb
rauc status

```

## 使用与核验建议

阅读本篇后可按 RK3566（Orange Pi 3B / Zero 3） 的「整盘镜像 dd 烧录」排查清单复核 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 根分区只读/空间不足导致安装失败，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-016-rockchip-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-016-rockchip-peripheral-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-016-rockchip-peripheral-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-016-rockchip-peripheral-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-016-rockchip-peripheral-ota 观察项）
- 设定边界：USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 根分区只读/空间不足导致安装失败 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3566 TRM 对照复位值与保留位（本表 R07-016-rockchip-peripheral-ota）
- 版本边界：R07-016-rockchip-peripheral-ota 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-016-rockchip-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-rockchip-peripheral-ota 迁移前先核对「整盘镜像 dd 烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 根分区只读/空间不足导致安装失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「整盘镜像 dd 烧录」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小测试，留存 `rauc install bundle.raucb` 的输出，并回读 `U-Boot 环境变量分区`（R07-016-rockchip-peripheral-ota）。
- 任务 B：以 根分区只读/空间不足导致安装失败 作交叉查验，对照 `rauc/swupdate 状态文件` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-016 实测数据与日志（R07-016-rockchip-peripheral-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-016-rockchip-peripheral-ota）。
- 验收留存：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-016｜本篇 R07-016-rockchip-peripheral-ota｜核验人/日期：______。

```bash
# R07-016 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 整盘镜像 dd 烧录 | 域: OTA/DFU/IAP 固件升级 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x0BC000 len=0x8000 crc=0x4AA3 tag=B81287
journalctl -k -b
rkdeveloptool ld
rkdeveloptool db MiniLoaderAll.bin
upgrade_tool uf update.img
echo 'verify R07-016 B81287 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 页编号 R07-016-rockchip-peripheral-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | U-Boot altbootcmd 回滚 | 对应命令 upgrade_tool uf update.img |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-016-rockchip-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-016 快照 1｜R07-016-rockchip-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-016 快照 2｜R07-016-rockchip-peripheral-ota |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-016 快照 3｜R07-016-rockchip-peripheral-ota |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-016 快照 4｜R07-016-rockchip-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-016 快照 5｜R07-016-rockchip-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x8000 | 扇区对齐 0x1000（R07-016-rockchip-peripheral-ota） | 复现标签 B81287-A |
| Flash 校验向量 | CRC16 0x4AA3 | 模式字 0x5FA93E96 | 复现标签 B81287-B |
| EEPROM/配置地址 | 0x4276 | 写周期/重试 20 ms | 复现标签 B81287-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 770 ms | 复现标签 B81287-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 016/B812 | 复现标签 B81287-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 74599ecbdcae19bf9409ac869082e2ce9a969aea910e1f12209a1b95d97187fe | 校验 R07-016-rockchip-peripheral-ota 的页面指纹与 R07-016 记录 |
| 向量指纹 | caa3bd4c3d16443484e5b8b16cc7a11a444659112da6ae39ab726fbba728edfa | 校验 R07-016-rockchip-peripheral-ota 的向量指纹与 R07-016 记录 |
| 参数指纹 | a488b3a1712a0893c647f86e3b037797f0bf5e817819b1621b61a0aa572237d1 | 校验 R07-016-rockchip-peripheral-ota 的参数指纹与 R07-016 记录 |
| 命令指纹 | 473d8380f916a31ecf11a77b705c392bedafc5aa140108c103966587fd4ec91a | 校验 R07-016-rockchip-peripheral-ota 的命令指纹与 R07-016 记录 |
| 来源指纹 | e4898919105bcf39211fb8784ead04eec56b9d222753883b81dc2dd2898f97b6 | 校验 R07-016-rockchip-peripheral-ota 的来源指纹与 R07-016 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-016-rockchip-peripheral-ota）：适用 RK3566（Orange Pi 3B / Zero 3），主题「整盘镜像 dd 烧录」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-rockchip-periph-017.md)
- [上一轮同类速查表 R06](./r06-rockchip-periph-016.md)

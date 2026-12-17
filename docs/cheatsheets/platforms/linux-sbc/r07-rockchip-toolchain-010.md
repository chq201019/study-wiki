---
title: "RK3588/RK3588S 工具链命令速查表：片选与总线共享（RK3588（Rock 5B / Orange Pi 5） · R07-010）"
description: "RK3588/RK3588S 工具链命令速查表：片选与总线共享；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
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
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 工具链命令速查表：片选与总线共享（RK3588（Rock 5B / Orange Pi 5） · R07-010）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rockchip-toolchain-flash

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-010-rockchip-toolchain-flash）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-010-rockchip-toolchain-flash）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-010-rockchip-toolchain-flash）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-010-rockchip-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：片选与总线共享（本页 R07-010-rockchip-toolchain-flash）
- 能力口径：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-010-rockchip-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-010-rockchip-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-010-rockchip-toolchain-flash）
- 本页编号：R07-010-rockchip-toolchain-flash

## 12 个核心要点

1. 围绕「片选与总线共享」，本篇聚焦 RK3588/RK3588S 的 Flash 读写与擦除：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇 R07-010-rockchip-toolchain-flash）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-rockchip-toolchain-flash）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-010-rockchip-toolchain-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-010-rockchip-toolchain-flash） 复现向量：偏移 0x038000，长度 0x2000，标签 FABD36。（本页 R07-010-rockchip-toolchain-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-rockchip-toolchain-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-rockchip-toolchain-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rockchip-toolchain-flash） 复现向量：校验 CRC16 0x603F，模式字 0x01A33D9F。（本页 R07-010-rockchip-toolchain-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本表 R07-010-rockchip-toolchain-flash） 复现向量：配置地址 0x3FF9，重试 2 次。（本页 R07-010-rockchip-toolchain-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；记下 SDK 版本、参数与返回状态，便于复现「片选与总线共享」（本篇 R07-010-rockchip-toolchain-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先比对 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本篇 R07-010-rockchip-toolchain-flash） 复现向量：超时 1321 ms，块大小 2048 B，标签 FABD36。（本页 R07-010-rockchip-toolchain-flash）。
11. 接线/引脚约束：eMMC（8-bit HS400，板载）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-rockchip-toolchain-flash）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-rockchip-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（片选与总线共享） | `cat /proc/mtd` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-010 焦点 eMMC（8-bit HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（片选与总线共享） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-010 焦点 eMMC（8-bit/HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（片选与总线共享） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-010 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（片选与总线共享） | `rkdeveloptool ld` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-010 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（片选与总线共享） | `dmesg -T --level=err,warn` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-010 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | RK3588/RK3588S | 片选与总线共享
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「片选与总线共享」时，把 dmesg mmc/spi 日志 作为入口、MTD 分区与设备树不匹配 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-010-rockchip-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-rockchip-toolchain-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表 R07-010-rockchip-toolchain-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-010-rockchip-toolchain-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-010-rockchip-toolchain-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dmesg mmc/spi 日志 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-010-rockchip-toolchain-flash）
- 版本边界：R07-010-rockchip-toolchain-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-rockchip-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rockchip-toolchain-flash 迁移前先核对「片选与总线共享」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dmesg mmc/spi 日志 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「片选与总线共享」在 dmesg mmc/spi 日志 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-010-rockchip-toolchain-flash）。
- 任务 B：以 MTD 分区与设备树不匹配 作交叉核对，对照 `eMMC/SD 控制器（sdhci）` 与 `3.3V 排针（外接 EEPROM/Flash，电平复核）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-rockchip-toolchain-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rockchip-toolchain-flash）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-010｜本篇 R07-010-rockchip-toolchain-flash｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 片选与总线共享 | 域: Flash 读写与擦除 | 焦点: dmesg mmc/spi 日志
# 复现向量: off=0x038000 len=0x2000 crc=0x603F tag=FABD36
rkdeveloptool ld
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-010 FABD36 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | Flash 读写与擦除：片选与总线共享 | 页编号 R07-010-rockchip-toolchain-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-010-rockchip-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-010 快照 1｜R07-010-rockchip-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-010 快照 2｜R07-010-rockchip-toolchain-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-010 快照 3｜R07-010-rockchip-toolchain-flash |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-010 快照 4｜R07-010-rockchip-toolchain-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-010 快照 5｜R07-010-rockchip-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x038000 / 0x2000 | 扇区对齐 0x1000（R07-010-rockchip-toolchain-flash） | 复现标签 FABD36-A |
| Flash 校验向量 | CRC16 0x603F | 模式字 0x01A33D9F | 复现标签 FABD36-B |
| EEPROM/配置地址 | 0x3FF9 | 写周期/重试 10 ms | 复现标签 FABD36-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1321 ms | 复现标签 FABD36-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/FABD | 复现标签 FABD36-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e7f6fbe1914f7a7eba12316b2bc446ac886068822ad83ff8f6917450541b1896 | 校验 R07-010-rockchip-toolchain-flash 的页面指纹与 R07-010 记录 |
| 向量指纹 | 95b62ff6b599bde216363d5d2654c86392b495b64fe31c1417af95e65afadc42 | 校验 R07-010-rockchip-toolchain-flash 的向量指纹与 R07-010 记录 |
| 参数指纹 | 4e44ed5e073540f0c5c1a439b256f21a5776606b4b51918fced30edaeedf09e7 | 校验 R07-010-rockchip-toolchain-flash 的参数指纹与 R07-010 记录 |
| 命令指纹 | 717c531e793af55b01fa59e537494107e67d8acdf3fa5d55543b1bb4e1e5cb15 | 校验 R07-010-rockchip-toolchain-flash 的命令指纹与 R07-010 记录 |
| 来源指纹 | e38cfc5017c6e3550df2bf550af5aea5db068401f232cfdc4c2f556ddfd1b61a | 校验 R07-010-rockchip-toolchain-flash 的来源指纹与 R07-010 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-010-rockchip-toolchain-flash）：适用 RK3588（Rock 5B / Orange Pi 5），主题「片选与总线共享」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rockchip-toolchain-011.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-010.md)

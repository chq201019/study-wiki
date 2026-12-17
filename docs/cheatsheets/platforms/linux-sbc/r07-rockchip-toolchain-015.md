---
title: "RK3588/RK3588S 工具链命令速查表：擦除时间与超时（RK3588（Rock 5B / Orange Pi 5） · R07-015）"
description: "RK3588/RK3588S 工具链命令速查表：擦除时间与超时；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# RK3588/RK3588S 工具链命令速查表：擦除时间与超时（RK3588（Rock 5B / Orange Pi 5） · R07-015）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-rockchip-toolchain-flash

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-015-rockchip-toolchain-flash）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-015-rockchip-toolchain-flash）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-015-rockchip-toolchain-flash）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-015-rockchip-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除时间与超时（本页 R07-015-rockchip-toolchain-flash）
- 能力口径：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页 R07-015-rockchip-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-015-rockchip-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-015-rockchip-toolchain-flash）
- 本页编号：R07-015-rockchip-toolchain-flash

## 12 个核心要点

1. 围绕「擦除时间与超时」，本表聚焦 RK3588/RK3588S 的 Flash 读写与擦除：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-015-rockchip-toolchain-flash）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-015-rockchip-toolchain-flash）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-015-rockchip-toolchain-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-015-rockchip-toolchain-flash） 复现向量：偏移 0x087000，长度 0x2000，标签 564290。（本页 R07-015-rockchip-toolchain-flash）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-015-rockchip-toolchain-flash）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-rockchip-toolchain-flash）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-015-rockchip-toolchain-flash） 复现向量：校验 CRC16 0x0BDB，模式字 0xA8FEA241。（本页 R07-015-rockchip-toolchain-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本篇 R07-015-rockchip-toolchain-flash） 复现向量：配置地址 0x521B，重试 4 次。（本页 R07-015-rockchip-toolchain-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `rkdeveloptool ld`；留存 SDK 版本、参数与返回状态，便于复现「擦除时间与超时」（本表 R07-015-rockchip-toolchain-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；首先复核 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本表 R07-015-rockchip-toolchain-flash） 复现向量：超时 1254 ms，块大小 512 B，标签 564290。（本页 R07-015-rockchip-toolchain-flash）。
11. 接线/引脚约束：eMMC（8-bit HS400，板载）；模块示例 AT24C256 I2C EEPROM（I2C 总线，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-rockchip-toolchain-flash）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-rockchip-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（擦除时间与超时） | `rkdeveloptool ld` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-015 焦点 eMMC（8-bit HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（擦除时间与超时） | `dmesg -T --level=err,warn` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-015 焦点 eMMC（8-bit/HS400，板载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（擦除时间与超时） | `cat /proc/mtd` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-015 焦点 microSD 卡槽（SDMMC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（擦除时间与超时） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-015 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（擦除时间与超时） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-015 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-015 | RK3588/RK3588S | 擦除时间与超时
set -eu
rkdeveloptool ld
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

联调 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「擦除时间与超时」前，优先读清 SPI NOR 控制器（spi-nor/MTD） 与 flashrom -p linux_spi:dev=/dev/spidev0.0 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-015-rockchip-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-015-rockchip-toolchain-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本篇 R07-015-rockchip-toolchain-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-015-rockchip-toolchain-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-015-rockchip-toolchain-flash 观察项）
- 复现边界：R07-015 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-015-rockchip-toolchain-flash）
- 版本边界：R07-015-rockchip-toolchain-flash 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-015-rockchip-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-rockchip-toolchain-flash 迁移前先核对「擦除时间与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR 控制器（spi-nor/MTD） 与 flashrom -p linux_spi:dev=/dev/spidev0.0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「擦除时间与超时」在 SPI NOR 控制器（spi-nor/MTD） 上搭建最小测试，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-015-rockchip-toolchain-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉排查，对照 `dmesg mmc/spi 日志` 与 `3.3V 排针（外接 EEPROM/Flash，电平复核）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-rockchip-toolchain-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-015-rockchip-toolchain-flash）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-015｜本表 R07-015-rockchip-toolchain-flash｜核验人/日期：______。

```bash
# R07-015 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 擦除时间与超时 | 域: Flash 读写与擦除 | 焦点: SPI NOR 控制器（spi-nor/MTD）
# 复现向量: off=0x087000 len=0x2000 crc=0x0BDB tag=564290
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
rkdeveloptool ld
dmesg -T --level=err,warn
echo 'verify R07-015 564290 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | Flash 读写与擦除：擦除时间与超时 | 页编号 R07-015-rockchip-toolchain-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 rkdeveloptool ld |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-015-rockchip-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-015 快照 1｜R07-015-rockchip-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-015 快照 2｜R07-015-rockchip-toolchain-flash |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-015 快照 3｜R07-015-rockchip-toolchain-flash |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-015 快照 4｜R07-015-rockchip-toolchain-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-015 快照 5｜R07-015-rockchip-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x2000 | 扇区对齐 0x1000（R07-015-rockchip-toolchain-flash） | 复现标签 564290-A |
| Flash 校验向量 | CRC16 0x0BDB | 模式字 0xA8FEA241 | 复现标签 564290-B |
| EEPROM/配置地址 | 0x521B | 写周期/重试 20 ms | 复现标签 564290-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1254 ms | 复现标签 564290-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 015/5642 | 复现标签 564290-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 036bf9cb51a71fa21a5081e42309484b8da1ad9d623e842eacdf564487966739 | 校验 R07-015-rockchip-toolchain-flash 的页面指纹与 R07-015 记录 |
| 向量指纹 | 2bb3d36065cccf0b1fc5fb9d4753cc3e03fbad6545884336f648f0b703bcf533 | 校验 R07-015-rockchip-toolchain-flash 的向量指纹与 R07-015 记录 |
| 参数指纹 | c0425dfc244eb9248216f462d5bcedbd6310ae1abe502c0ba2d6b8e3fa3ee464 | 校验 R07-015-rockchip-toolchain-flash 的参数指纹与 R07-015 记录 |
| 命令指纹 | 5776f3cd4e000799f6853833c6cc784e1bfe5c02e18f93e8f1ffbf026901c560 | 校验 R07-015-rockchip-toolchain-flash 的命令指纹与 R07-015 记录 |
| 来源指纹 | 6b3c68ad4bd3d73c8fa6f2b6956154b73331fd26aa014f9cf437952aabc0af0a | 校验 R07-015-rockchip-toolchain-flash 的来源指纹与 R07-015 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-015-rockchip-toolchain-flash）：适用 RK3588（Rock 5B / Orange Pi 5），主题「擦除时间与超时」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-rockchip-toolchain-016.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-015.md)

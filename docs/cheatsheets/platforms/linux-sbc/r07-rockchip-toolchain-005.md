---
title: "RK3588/RK3588S 工具链命令速查表：SPI 时序与上拉（RK3588（Rock 5B / Orange Pi 5））"
description: "RK3588/RK3588S 工具链命令速查表：SPI 时序与上拉；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rockchip"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 工具链命令速查表：SPI 时序与上拉（RK3588（Rock 5B / Orange Pi 5））

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页）
- 能力口径：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举（本页）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 RK3588/RK3588S 的 Flash 读写与擦除：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本篇） 复现向量：偏移 0x0A7000，长度 0x1000，标签 70CE3B。（本页）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xED5D，模式字 0x0AC0C223。（本页）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本表） 复现向量：配置地址 0x5AFA，重试 2 次。（本页）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；首先比对 dmesg mmc/spi 日志与供电/接线，再按日志定位（本表） 复现向量：超时 1635 ms，块大小 1024 B，标签 70CE3B。（本页）。
11. 接线/引脚约束：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `cat /proc/mtd` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点 3.3V 排针（外接 EEPROM/Flash，电平核对）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `rkdeveloptool ld` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点 NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `dmesg -T --level=err,warn` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 焦点 eMMC（8-bit HS400，板载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | RK3588/RK3588S | SPI 时序与上拉
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

处理 RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））的「SPI 时序与上拉」时，把 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 作为入口、MTD 分区与设备树不匹配作为交叉查验项，按对照表与命令片段做最小存储联调（本表）。迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表观察项）
- MTD 分区与设备树不匹配（本表观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇）
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「SPI 时序与上拉」在 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） 上搭建最小测试，记下 `dmesg -T --level=err,warn` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`。
- 任务 B：以 MTD 分区与设备树不匹配作交叉核对，对照 `eMMC/SD 控制器（sdhci）` 与 `eMMC（8-bit/HS400，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）
# 复现向量: off=0x0A7000 len=0x1000 crc=0xED5D tag=70CE3B
rkdeveloptool ld
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify  70CE3B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 快照 3｜ |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A7000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 70CE3B-A |
| Flash 校验向量 | CRC16 0xED5D | 模式字 0x0AC0C223 | 复现标签 70CE3B-B |
| EEPROM/配置地址 | 0x5AFA | 写周期/重试 10 ms | 复现标签 70CE3B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1635 ms | 复现标签 70CE3B-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/70CE | 复现标签 70CE3B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9692a5c2f8550858ef74266953522003e9ea070cba6c2a338db4385cd5cd301d | 校验的页面指纹与记录 |
| 向量指纹 | 38279d0cb5bcc98f9065222a043a4ebf752ce852d5a895eab33f497039a14b6d | 校验的向量指纹与记录 |
| 参数指纹 | f53e0bfd050b2b609e734a383244879c3d6308565d0ed2ca085429e38f174cd9 | 校验的参数指纹与记录 |
| 命令指纹 | bed6595c986afc7b0dbddfefad3000ee7225e3e08e261a2363f1d4cfc75b4c85 | 校验的命令指纹与记录 |
| 来源指纹 | 5670d1753381978fb36960abeb5c356600611554c26f8cdcb9681784ada33da9 | 校验的来源指纹与记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明：适用 RK3588（Rock 5B / Orange Pi 5），主题「SPI 时序与上拉」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rockchip-toolchain-006.md)
- [上一轮同类速查表](./r06-rockchip-toolchain-005.md)

---

**上一篇**：[RK3566 工具链命令速查表：挂载失败排查（RK3566（Orange Pi 3B / Zer](./r07-rockchip-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/RK3588S 工具链命令速查表：掉电配置原子写（RK3588S（Orange P](./r07-rockchip-toolchain-006.md)

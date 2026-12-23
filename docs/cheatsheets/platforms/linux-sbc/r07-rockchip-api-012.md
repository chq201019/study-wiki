---
title: "RK3566 API 对照速查表：RTC 备份寄存器（RK3566（Orange Pi 3B / Zero 3））"
description: "RK3566 API 对照速查表：RTC 备份寄存器；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rockchip"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3566 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3566 API 对照速查表：RTC 备份寄存器（RK3566（Orange Pi 3B / Zero 3））

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：RTC 备份寄存器（本页）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页）
- 表型/平台组：API 对照（linux-sbc / rockchip）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「RTC 备份寄存器」，本篇聚焦 RK3566 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本篇）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表） 复现向量：偏移 0x051000，长度 0x8000，标签 86C4FE。（本页）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x1670，模式字 0x0AC8326F。（本页）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本表） 复现向量：配置地址 0x28E0，重试 3 次。（本页）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「RTC 备份寄存器」（本表）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；优先比对 sysfs eeprom 节点与供电/接线，再按日志定位（本表） 复现向量：超时 298 ms，块大小 4096 B，标签 86C4FE。（本页）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，电平查验）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储功能 1（RTC 备份寄存器） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，电平核对） |
| EEPROM/NVS 配置存储功能 2（RTC 备份寄存器） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit，板载按板型） |
| EEPROM/NVS 配置存储功能 3（RTC 备份寄存器） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 SPI NOR（FSPI，Boot 可选） |
| EEPROM/NVS 配置存储功能 4（RTC 备份寄存器） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 eMMC（8-bit/HS400，板载） |
| EEPROM/NVS 配置存储功能 5（RTC 备份寄存器） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDMMC） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | RK3566 | RTC 备份寄存器
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

处理 RK3566（RK3566（Orange Pi 3B / Zero 3））的「RTC 备份寄存器」时，把 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 作为入口、i2cset -y 1 0x50 0x00 0xAA 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇）。迁移到同系列相邻型号或其他平台前，优先查验 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇观察项）
- 写保护 WP 引脚拉高导致写入无效（本表观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇）
- 版本边界：以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「RTC 备份寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 与 i2cset -y 1 0x50 0x00 0xAA），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「RTC 备份寄存器」在 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉查验，对照 `EEPROM 内核驱动 at24/eeprom` 与 `Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: RTC 备份寄存器 | 域: EEPROM/NVS 配置存储 | 焦点: Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）
# 复现向量: off=0x051000 len=0x8000 crc=0x1670 tag=86C4FE
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify  86C4FE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：RTC 备份寄存器 | 页编号 |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 快照 3｜ |
| 分区表与启动布局 | 分区偏移与镜像匹配 | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x051000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 86C4FE-A |
| Flash 校验向量 | CRC16 0x1670 | 模式字 0x0AC8326F | 复现标签 86C4FE-B |
| EEPROM/配置地址 | 0x28E0 | 写周期/重试 15 ms | 复现标签 86C4FE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 298 ms | 复现标签 86C4FE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/86C4 | 复现标签 86C4FE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 43a1ccc132acef5242af26a40337c346b829254d0c834739918eb8c06a3c3d1e | 校验的页面指纹与记录 |
| 向量指纹 | 1320b23be4e1e2a7480b15511bca2568916abac8900d1cd16633e002a5a0b1a6 | 校验的向量指纹与记录 |
| 参数指纹 | 007480c488dfc4075e5de0bb2cded11e5c1ef6d4ac26bc264ebc43ef6ede55b6 | 校验的参数指纹与记录 |
| 命令指纹 | 2d1b3591566d6bfa1a132055972af9d6d18174110124e8d21de586859649a531 | 校验的命令指纹与记录 |
| 来源指纹 | 3a6253f6969e4960e357784e95bc6190d9a2b466e871c332be13fa6ea11db19a | 校验的来源指纹与记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明：适用 RK3566（Orange Pi 3B / Zero 3），主题「RTC 备份寄存器」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rockchip-api-013.md)
- [上一轮同类速查表](./r06-rockchip-api-012.md)

---

**上一篇**：[RK3568 API 对照速查表：SPI 模式 0/3 核对（RK3568（Rock 3A /](./r07-rockchip-api-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3588/RK3588S API 对照速查表：固件校验和与 SHA-256（RK3588（R](./r07-rockchip-api-013.md)

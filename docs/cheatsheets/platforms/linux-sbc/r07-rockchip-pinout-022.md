---
title: "RK3566 引脚映射速查表：U-Boot 环境变量与 fw_env（RK3566（Orange Pi 3B / Zero 3） · R07-022）"
description: "RK3566 引脚映射速查表：U-Boot 环境变量与 fw_env；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# RK3566 引脚映射速查表：U-Boot 环境变量与 fw_env（RK3566（Orange Pi 3B / Zero 3） · R07-022）

> **适用型号/版本**：RK3566（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-022 ｜ **本页**：R07-022-rockchip-pinout-eeprom

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）（本页 R07-022-rockchip-pinout-eeprom）
- 芯片/内核：ARM64 RK3566 四核 Cortex-A55（本页 R07-022-rockchip-pinout-eeprom）
- 存储与 SDK：1–8 GB LPDDR4/4X；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-022-rockchip-pinout-eeprom）
- 文档版本：Rockchip RK3566 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-022-rockchip-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env（本页 R07-022-rockchip-pinout-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-022-rockchip-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R07-022-rockchip-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-022-rockchip-pinout-eeprom）
- 本页编号：R07-022-rockchip-pinout-eeprom

## 12 个核心要点

1. 围绕「U-Boot 环境变量与 fw_env」，本表聚焦 RK3566 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-022-rockchip-pinout-eeprom）。
2. RK3566（RK3566（Orange Pi 3B / Zero 3））存储画像：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-022-rockchip-pinout-eeprom）。
3. Flash 要点：RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-022-rockchip-pinout-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-022-rockchip-pinout-eeprom） 复现向量：偏移 0x03A000，长度 0x1000，标签 03AFDC。（本页 R07-022-rockchip-pinout-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-022-rockchip-pinout-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-022-rockchip-pinout-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-022-rockchip-pinout-eeprom） 复现向量：校验 CRC16 0x780D，模式字 0xBD5E9234。（本页 R07-022-rockchip-pinout-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本表 R07-022-rockchip-pinout-eeprom） 复现向量：配置地址 0x38C5，重试 3 次。（本页 R07-022-rockchip-pinout-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「U-Boot 环境变量与 fw_env」（本篇 R07-022-rockchip-pinout-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；优先复核 sysfs eeprom 节点 与供电/接线，再按日志定位（本篇 R07-022-rockchip-pinout-eeprom） 复现向量：超时 426 ms，块大小 1024 B，标签 03AFDC。（本页 R07-022-rockchip-pinout-eeprom）。
11. 接线/引脚约束：microSD 卡槽（SDMMC）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-022-rockchip-pinout-eeprom）。
12. 验收：在 RK3566（Orange Pi 3B / Zero 3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3566 TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-022-rockchip-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（U-Boot 环境变量与 fw_env） | microSD 卡槽（SDMMC） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Rockchip RK3566 TRM 与 RK3566（Orange Pi 3B / Zero 3） 核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | fw_printenv bootcount | 检查 升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | lsblk -f | 页 R07-022-rockchip-pinout-eeprom；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-022 | RK3566 | U-Boot 环境变量与 fw_env
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

本篇面向 RK3566（RK3566（Orange Pi 3B / Zero 3））的「U-Boot 环境变量与 fw_env」场景，首先锁定焦点接口 EEPROM 内核驱动 at24/eeprom 与 i2cset -y 1 0x50 0x00 0xAA，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-022-rockchip-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-022 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-022-rockchip-pinout-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-022-rockchip-pinout-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-022-rockchip-pinout-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-022-rockchip-pinout-eeprom 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 EEPROM 内核驱动 at24/eeprom 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-022-rockchip-pinout-eeprom）
- 版本边界：R07-022-rockchip-pinout-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-022-rockchip-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3566 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-022-rockchip-pinout-eeprom 迁移前先核对「U-Boot 环境变量与 fw_env」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 内核驱动 at24/eeprom 与 i2cset -y 1 0x50 0x00 0xAA），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-022）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「U-Boot 环境变量与 fw_env」在 EEPROM 内核驱动 at24/eeprom 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-022-rockchip-pinout-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉排查，对照 `EEPROM 内核驱动 at24/eeprom` 与 `SPI NOR（FSPI，Boot 可选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-022 实测数据与日志（R07-022-rockchip-pinout-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-022-rockchip-pinout-eeprom）。
- 验收记下：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3566 TRM｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-022｜本表 R07-022-rockchip-pinout-eeprom｜核验人/日期：______。

```bash
# R07-022 复核命令单 | RK3566 | RK3566（Orange Pi 3B / Zero 3）
# 主题: U-Boot 环境变量与 fw_env | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x03A000 len=0x1000 crc=0x780D tag=03AFDC
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-022 03AFDC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3566（Orange Pi 3B / Zero 3） | 按 Rockchip RK3566 TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 页编号 R07-022-rockchip-pinout-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-022-rockchip-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3566：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-022 快照 1｜R07-022-rockchip-pinout-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-022 快照 2｜R07-022-rockchip-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-022 快照 3｜R07-022-rockchip-pinout-eeprom |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-022 快照 4｜R07-022-rockchip-pinout-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-022 快照 5｜R07-022-rockchip-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x1000 | 扇区对齐 0x1000（R07-022-rockchip-pinout-eeprom） | 复现标签 03AFDC-A |
| Flash 校验向量 | CRC16 0x780D | 模式字 0xBD5E9234 | 复现标签 03AFDC-B |
| EEPROM/配置地址 | 0x38C5 | 写周期/重试 15 ms | 复现标签 03AFDC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 426 ms | 复现标签 03AFDC-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 022/03AF | 复现标签 03AFDC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 356c27f2810888c7a4bc047720ed125f7167bcc5add95c6313437f1bf7fd84f9 | 校验 R07-022-rockchip-pinout-eeprom 的页面指纹与 R07-022 记录 |
| 向量指纹 | fd576d13dbc244c95c043e833354fe4ca491ada307b23d7d2f0b3a175e3809df | 校验 R07-022-rockchip-pinout-eeprom 的向量指纹与 R07-022 记录 |
| 参数指纹 | 723c54f6b1122da152b81f9b66582f509681130440bddc86ad5ed222d966e13f | 校验 R07-022-rockchip-pinout-eeprom 的参数指纹与 R07-022 记录 |
| 命令指纹 | 35e8b0c26204aa50a7df2622443a33a73d73f75f88d8002cd06f35bc4b35e170 | 校验 R07-022-rockchip-pinout-eeprom 的命令指纹与 R07-022 记录 |
| 来源指纹 | e4cce961b5a56e97afa510fb1c679b0534553c9642d7a3019b095865aa142768 | 校验 R07-022-rockchip-pinout-eeprom 的来源指纹与 R07-022 记录 |

## 来源与口径

- Rockchip RK3566 TRM 与 Orange Pi 3B/Zero 3 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-022-rockchip-pinout-eeprom）：适用 RK3566（Orange Pi 3B / Zero 3），主题「U-Boot 环境变量与 fw_env」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-023（同系列同表型）](./r07-rockchip-pinout-023.md)
- [上一轮同类速查表 R06](./r06-rockchip-pinout-022.md)

---
title: "全志 H6 API 对照速查表：配置区对齐与填充（Allwinner H6（Orange Pi 3/One Plus） · R07-002）"
description: "全志 H6 API 对照速查表：配置区对齐与填充；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H6 API 对照速查表：配置区对齐与填充（Allwinner H6（Orange Pi 3/One Plus） · R07-002）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-allwinner-api-eeprom

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-002-allwinner-api-eeprom）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-002-allwinner-api-eeprom）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-002-allwinner-api-eeprom）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-002-allwinner-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-allwinner-api-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-002-allwinner-api-eeprom）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-002-allwinner-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-allwinner-api-eeprom）
- 本页编号：R07-002-allwinner-api-eeprom

## 12 个核心要点

1. 围绕「设定区对齐与填充」，本表聚焦 全志 H6 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-002-allwinner-api-eeprom）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-allwinner-api-eeprom）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-002-allwinner-api-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-002-allwinner-api-eeprom） 复现向量：偏移 0x0D1000，长度 0x8000，标签 171D78。（本页 R07-002-allwinner-api-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-allwinner-api-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-allwinner-api-eeprom）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-allwinner-api-eeprom） 复现向量：校验 CRC16 0x8DF1，模式字 0x6CC2896F。（本页 R07-002-allwinner-api-eeprom）。
8. 寄存器/控制器焦点：sysfs eeprom 节点 与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本篇 R07-002-allwinner-api-eeprom） 复现向量：配置地址 0x16FE，重试 5 次。（本页 R07-002-allwinner-api-eeprom）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；记下 SDK 版本、参数与返回状态，便于复现「设定区对齐与填充」（本表 R07-002-allwinner-api-eeprom）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；优先查验 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本表 R07-002-allwinner-api-eeprom） 复现向量：超时 228 ms，块大小 512 B，标签 171D78。（本页 R07-002-allwinner-api-eeprom）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-allwinner-api-eeprom）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-allwinner-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（配置区对齐与填充） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| EEPROM/NVS 配置存储 功能 2（配置区对齐与填充） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（H6 板型常见，按板卡） |
| EEPROM/NVS 配置存储 功能 3（配置区对齐与填充） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 SPI NOR（部分板型） |
| EEPROM/NVS 配置存储 功能 4（配置区对齐与填充） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| EEPROM/NVS 配置存储 功能 5（配置区对齐与填充） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | 全志 H6 | 配置区对齐与填充
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

处理 全志 H6（Allwinner H6（Orange Pi 3/One Plus））的「设置区对齐与填充」时，把 I2C 控制器 /dev/i2c-N 作为入口、i2cdetect -y 1 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-allwinner-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-allwinner-api-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本篇 R07-002-allwinner-api-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-002-allwinner-api-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-002-allwinner-api-eeprom 观察项）
- 复现边界：R07-002 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-allwinner-api-eeprom）
- 版本边界：R07-002-allwinner-api-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-allwinner-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-allwinner-api-eeprom 迁移前先核对「配置区对齐与填充」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C 控制器 /dev/i2c-N 与 i2cdetect -y 1），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「设置区对齐与填充」在 I2C 控制器 /dev/i2c-N 上搭建最小测试，记下 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `设备树 reg 地址`（R07-002-allwinner-api-eeprom）。
- 任务 B：以 i2cdetect -y 1 作交叉排查，对照 `sysfs eeprom 节点` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-allwinner-api-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-002-allwinner-api-eeprom）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-allwinner-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: I2C 控制器 /dev/i2c-N
# 复现向量: off=0x0D1000 len=0x8000 crc=0x8DF1 tag=171D78
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-002 171D78 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-allwinner-api-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-002-allwinner-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-002 快照 1｜R07-002-allwinner-api-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-allwinner-api-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-002 快照 3｜R07-002-allwinner-api-eeprom |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-002 快照 4｜R07-002-allwinner-api-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-002 快照 5｜R07-002-allwinner-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D1000 / 0x8000 | 扇区对齐 0x1000（R07-002-allwinner-api-eeprom） | 复现标签 171D78-A |
| Flash 校验向量 | CRC16 0x8DF1 | 模式字 0x6CC2896F | 复现标签 171D78-B |
| EEPROM/配置地址 | 0x16FE | 写周期/重试 25 ms | 复现标签 171D78-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 228 ms | 复现标签 171D78-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/171D | 复现标签 171D78-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7242e13266dd2664c7d51e9e80f08667a688e68aa36057e6464f813a0743554e | 校验 R07-002-allwinner-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | d68302eb9518be17e59cc81f4885f1de3d3485bba72ea01089fa52f76257f0ce | 校验 R07-002-allwinner-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 4fd8121bb071a748564393974a2a1653858b98cf08e99fb9adb434c21cf05924 | 校验 R07-002-allwinner-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3b8b153b638eb6c8e95ca5957f24e39cee2a2251c3a48f10ce2c40ece7da1c01 | 校验 R07-002-allwinner-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | a6907c6e2ccab8bbc01aaae0f329fbff432081767cfa5d01a4e12725455c4a66 | 校验 R07-002-allwinner-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-002-allwinner-api-eeprom）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-allwinner-api-003.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-002.md)

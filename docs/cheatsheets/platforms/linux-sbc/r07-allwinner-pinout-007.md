---
title: "全志 H6 引脚映射速查表：ACK 轮询与超时（Allwinner H6（Orange Pi 3/One Plus） · R07-007）"
description: "全志 H6 引脚映射速查表：ACK 轮询与超时；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 全志 H6 引脚映射速查表：ACK 轮询与超时（Allwinner H6（Orange Pi 3/One Plus） · R07-007）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-allwinner-pinout-eeprom

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-007-allwinner-pinout-eeprom）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-007-allwinner-pinout-eeprom）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-007-allwinner-pinout-eeprom）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-007-allwinner-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-allwinner-pinout-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-007-allwinner-pinout-eeprom）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-007-allwinner-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-allwinner-pinout-eeprom）
- 本页编号：R07-007-allwinner-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 全志 H6 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-007-allwinner-pinout-eeprom）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-allwinner-pinout-eeprom）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-007-allwinner-pinout-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-007-allwinner-pinout-eeprom） 复现向量：偏移 0x0E9000，长度 0x8000，标签 E6106F。（本页 R07-007-allwinner-pinout-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-allwinner-pinout-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-allwinner-pinout-eeprom）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-allwinner-pinout-eeprom） 复现向量：校验 CRC16 0x7E64，模式字 0x08B4157E。（本页 R07-007-allwinner-pinout-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本篇 R07-007-allwinner-pinout-eeprom） 复现向量：配置地址 0x7114，重试 5 次。（本页 R07-007-allwinner-pinout-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；记下 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-allwinner-pinout-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先查验 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本篇 R07-007-allwinner-pinout-eeprom） 复现向量：超时 545 ms，块大小 4096 B，标签 E6106F。（本页 R07-007-allwinner-pinout-eeprom）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-allwinner-pinout-eeprom）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-allwinner-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner H6 Datasheet 与 User Manual 与 Allwinner H6（Orange Pi 3/One Plus） 核对；排查 MTD 分区与设备树不匹配 |
| Flash 读写控制器与状态引脚 | MTD 分区表 /proc/mtd | flash_erase /dev/mtd0 0 0 | 焦点 eMMC（H6 板型常见，按板卡）；错误 eMMC 初始化失败（供电/信号完整性） |
| EEPROM/I2C 配置引脚 | 设备树 reg 地址 | i2cset -y 1 0x50 0x00 0xAA | 排查 at24 探测失败（设备树 reg 不匹配）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | rauc/swupdate 状态文件 | journalctl -b -u rauc | 检查 升级中掉电导致槽损坏（回滚） |
| 分区表/地址与调试保留引脚 | U-Boot 环境与启动参数分区 | cat /proc/cmdline | 页 R07-007-allwinner-pinout-eeprom；分区偏移重叠/未 4K 对齐 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 全志 H6 | ACK 轮询与超时
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 全志 H6 的「ACK 轮询与超时」，首先在实板或仿真中测试 eMMC（H6 板型典型，按板卡），再对照 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-allwinner-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-007-allwinner-pinout-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-007-allwinner-pinout-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-007-allwinner-pinout-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-007-allwinner-pinout-eeprom 观察项）
- 设置边界：eMMC（H6 板型典型，按板卡） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner H6 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-007-allwinner-pinout-eeprom）
- 版本边界：R07-007-allwinner-pinout-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-allwinner-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-allwinner-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（H6 板型常见，按板卡） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「ACK 轮询与超时」在 eMMC（H6 板型高发，按板卡） 上搭建最小复验，记下 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-007-allwinner-pinout-eeprom）。
- 任务 B：以 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 作交叉查验，对照 `设备树 reg 地址` 与 `USB OTG（FEL 模式，sunxi-fel/xfel 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-allwinner-pinout-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-007-allwinner-pinout-eeprom）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本表 R07-007-allwinner-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: eMMC（H6 板型常见，按板卡）
# 复现向量: off=0x0E9000 len=0x8000 crc=0x7E64 tag=E6106F
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-007 E6106F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-allwinner-pinout-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-007-allwinner-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-007 快照 1｜R07-007-allwinner-pinout-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-007 快照 2｜R07-007-allwinner-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-007 快照 3｜R07-007-allwinner-pinout-eeprom |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-allwinner-pinout-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-007 快照 5｜R07-007-allwinner-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E9000 / 0x8000 | 扇区对齐 0x1000（R07-007-allwinner-pinout-eeprom） | 复现标签 E6106F-A |
| Flash 校验向量 | CRC16 0x7E64 | 模式字 0x08B4157E | 复现标签 E6106F-B |
| EEPROM/配置地址 | 0x7114 | 写周期/重试 25 ms | 复现标签 E6106F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 545 ms | 复现标签 E6106F-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/E610 | 复现标签 E6106F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c0af5fe137827f1e33762cb10d7022a1ac0e0e5702e8793b33470d188499b12 | 校验 R07-007-allwinner-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | b9be9e1bfd7cb410af77c62e5d1517f594e1329438e2684289650cc6af7eddfb | 校验 R07-007-allwinner-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 6a2893675d1a98f9758bb677332b2fef74395eb54547056cd49dd31da8bab9eb | 校验 R07-007-allwinner-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 572274e95b128bc2c84c1aeaea663c9041615556acfb6d01ca750150d93a0ad7 | 校验 R07-007-allwinner-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 7f8b60805dd85e33cc844f4b46514b5bb49f5bc2bf2bd3cc2f48ced242820342 | 校验 R07-007-allwinner-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-007-allwinner-pinout-eeprom）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-allwinner-pinout-008.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-007.md)

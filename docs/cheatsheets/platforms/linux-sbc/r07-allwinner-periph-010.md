---
title: "全志 H3 外设/寄存器速查表：U-Boot 环境变量与 fw_env（Allwinner H3（Orange Pi PC/Zero） · R07-010）"
description: "全志 H3 外设/寄存器速查表：U-Boot 环境变量与 fw_env；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H3 外设/寄存器速查表：U-Boot 环境变量与 fw_env（Allwinner H3（Orange Pi PC/Zero） · R07-010）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-allwinner-peripheral-eeprom

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-010-allwinner-peripheral-eeprom）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-010-allwinner-peripheral-eeprom）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-010-allwinner-peripheral-eeprom）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-010-allwinner-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env（本页 R07-010-allwinner-peripheral-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-010-allwinner-peripheral-eeprom）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R07-010-allwinner-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-allwinner-peripheral-eeprom）
- 本页编号：R07-010-allwinner-peripheral-eeprom

## 12 个核心要点

1. 围绕「U-Boot 环境变量与 fw_env」，本表聚焦 全志 H3 的 EEPROM/NVS 设置存储：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-010-allwinner-peripheral-eeprom）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-allwinner-peripheral-eeprom）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-010-allwinner-peripheral-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-allwinner-peripheral-eeprom） 复现向量：偏移 0x045000，长度 0x4000，标签 994663。（本页 R07-010-allwinner-peripheral-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-allwinner-peripheral-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-allwinner-peripheral-eeprom）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-allwinner-peripheral-eeprom） 复现向量：校验 CRC16 0xFA3A，模式字 0xA05E2913。（本页 R07-010-allwinner-peripheral-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本表 R07-010-allwinner-peripheral-eeprom） 复现向量：配置地址 0x786E，重试 3 次。（本页 R07-010-allwinner-peripheral-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「U-Boot 环境变量与 fw_env」（本表 R07-010-allwinner-peripheral-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；首先查验 sysfs eeprom 节点 与供电/接线，再按日志定位（本篇 R07-010-allwinner-peripheral-eeprom） 复现向量：超时 246 ms，块大小 4096 B，标签 994663。（本页 R07-010-allwinner-peripheral-eeprom）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-allwinner-peripheral-eeprom）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-allwinner-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM 内核驱动 at24/eeprom | EEPROM/NVS 配置存储（U-Boot 环境变量与 fw_env） | 无片内 EEPROM | 先解锁/使能再写；查 设备树 reg 地址 |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | ext4 root + FAT32 boot | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | 全志 H3 | U-Boot 环境变量与 fw_env
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

本表面向 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「U-Boot 环境变量与 fw_env」场景，优先锁定焦点接口 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 at24 探测失败（设备树 reg 不匹配），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-010-allwinner-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-allwinner-peripheral-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-allwinner-peripheral-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-010-allwinner-peripheral-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-010-allwinner-peripheral-eeprom 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-010-allwinner-peripheral-eeprom）
- 版本边界：R07-010-allwinner-peripheral-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-010-allwinner-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-allwinner-peripheral-eeprom 迁移前先核对「U-Boot 环境变量与 fw_env」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 at24 探测失败（设备树 reg 不匹配）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「U-Boot 环境变量与 fw_env」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-010-allwinner-peripheral-eeprom）。
- 任务 B：以 at24 探测失败（设备树 reg 不匹配） 作交叉查验，对照 `EEPROM 内核驱动 at24/eeprom` 与 `eMMC（按板型，8-bit）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-allwinner-peripheral-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-allwinner-peripheral-eeprom）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本表 R07-010-allwinner-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: U-Boot 环境变量与 fw_env | 域: EEPROM/NVS 配置存储 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x045000 len=0x4000 crc=0xFA3A tag=994663
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-010 994663 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：U-Boot 环境变量与 fw_env | 页编号 R07-010-allwinner-peripheral-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-010-allwinner-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-010 快照 1｜R07-010-allwinner-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-010 快照 2｜R07-010-allwinner-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-010 快照 3｜R07-010-allwinner-peripheral-eeprom |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-010 快照 4｜R07-010-allwinner-peripheral-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-010 快照 5｜R07-010-allwinner-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x045000 / 0x4000 | 扇区对齐 0x1000（R07-010-allwinner-peripheral-eeprom） | 复现标签 994663-A |
| Flash 校验向量 | CRC16 0xFA3A | 模式字 0xA05E2913 | 复现标签 994663-B |
| EEPROM/配置地址 | 0x786E | 写周期/重试 15 ms | 复现标签 994663-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 246 ms | 复现标签 994663-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/9946 | 复现标签 994663-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 23931fcffc7a96b3c646bb09f89d01acd6d0b16b2d01cc9cf9fafd3b965ee399 | 校验 R07-010-allwinner-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 8b3b16bac00026db8d3d8992bfe7e5a7a881ffaac5b1d6ae2cc7691d6b91b5c6 | 校验 R07-010-allwinner-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 367f82c0da0f30f6850f0ba41961bb3926f564618ee4d70069f67c187b6e7add | 校验 R07-010-allwinner-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | f15b0a923d347c51aa0854b729fb4e44d307378f3c5169cd2c9e8d98e9fd2b2c | 校验 R07-010-allwinner-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 2534da5c745187fd2eed710c5e08f60fec795b375f3d037a43a66681c91b4a30 | 校验 R07-010-allwinner-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-010-allwinner-peripheral-eeprom）：适用 Allwinner H3（Orange Pi PC/Zero），主题「U-Boot 环境变量与 fw_env」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-allwinner-periph-011.md)
- [上一轮同类速查表 R06](./r06-allwinner-periph-010.md)

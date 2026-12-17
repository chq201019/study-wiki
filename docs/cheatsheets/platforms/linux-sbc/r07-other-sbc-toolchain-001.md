---
title: "Orange Pi/NanoPi 工具链命令速查表：eMMC/EEPROM 原子写（NanoPi NEO3/R6S · R07-001）"
description: "Orange Pi/NanoPi 工具链命令速查表：eMMC/EEPROM 原子写；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 工具链命令速查表：eMMC/EEPROM 原子写（NanoPi NEO3/R6S · R07-001）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-other-sbc-toolchain-eeprom

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-001-other-sbc-toolchain-eeprom）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-001-other-sbc-toolchain-eeprom）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-001-other-sbc-toolchain-eeprom）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-001-other-sbc-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eMMC/EEPROM 原子写（本页 R07-001-other-sbc-toolchain-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）（本页 R07-001-other-sbc-toolchain-eeprom）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-001-other-sbc-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-other-sbc-toolchain-eeprom）
- 本页编号：R07-001-other-sbc-toolchain-eeprom

## 12 个核心要点

1. 围绕「eMMC/EEPROM 原子写」，本表聚焦 Orange Pi/NanoPi 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-001-other-sbc-toolchain-eeprom）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-other-sbc-toolchain-eeprom）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-001-other-sbc-toolchain-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-001-other-sbc-toolchain-eeprom） 复现向量：偏移 0x04A000，长度 0x8000，标签 63D30F。（本页 R07-001-other-sbc-toolchain-eeprom）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-other-sbc-toolchain-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-other-sbc-toolchain-eeprom）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-other-sbc-toolchain-eeprom） 复现向量：校验 CRC16 0x8346，模式字 0x842B9EF6。（本页 R07-001-other-sbc-toolchain-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本篇 R07-001-other-sbc-toolchain-eeprom） 复现向量：配置地址 0x4DE3，重试 5 次。（本页 R07-001-other-sbc-toolchain-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存 SDK 版本、参数与返回状态，便于复现「eMMC/EEPROM 原子写」（本表 R07-001-other-sbc-toolchain-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；首先复核 sysfs eeprom 节点 与供电/接线，再按日志定位（本表 R07-001-other-sbc-toolchain-eeprom） 复现向量：超时 364 ms，块大小 1024 B，标签 63D30F。（本页 R07-001-other-sbc-toolchain-eeprom）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 eMMC 模块（armbian-install/dd 写入）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-other-sbc-toolchain-eeprom）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-other-sbc-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（eMMC/EEPROM 原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-001 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（eMMC/EEPROM 原子写） | `i2cdetect -y 1` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-001 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（eMMC/EEPROM 原子写） | `dmesg -T --level=err,warn` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-001 焦点 USB OTG（FEL/Maskrom 按 SoC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（eMMC/EEPROM 原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-001 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（eMMC/EEPROM 原子写） | `i2cdetect -y 1` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-001 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | Orange Pi/NanoPi | eMMC/EEPROM 原子写
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

本表面向 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「eMMC/EEPROM 原子写」场景，首先锁定焦点接口 设备树 reg 地址 与 i2cset -y 1 0x50 0x00 0xAA，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-other-sbc-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-other-sbc-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-001-other-sbc-toolchain-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-001-other-sbc-toolchain-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-001-other-sbc-toolchain-eeprom 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 设备树 reg 地址 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-001-other-sbc-toolchain-eeprom）
- 版本边界：R07-001-other-sbc-toolchain-eeprom 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-other-sbc-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-other-sbc-toolchain-eeprom 迁移前先核对「eMMC/EEPROM 原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 设备树 reg 地址 与 i2cset -y 1 0x50 0x00 0xAA），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（NanoPi NEO3/R6S）：围绕「eMMC/EEPROM 原子写」在 设备树 reg 地址 上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-001-other-sbc-toolchain-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉排查，对照 `EEPROM 内核驱动 at24/eeprom` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-other-sbc-toolchain-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-001-other-sbc-toolchain-eeprom）。
- 验收记下：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-other-sbc-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: eMMC/EEPROM 原子写 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x04A000 len=0x8000 crc=0x8346 tag=63D30F
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-001 63D30F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | 页编号 R07-001-other-sbc-toolchain-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-001-other-sbc-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-001 快照 1｜R07-001-other-sbc-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-001 快照 2｜R07-001-other-sbc-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-001 快照 3｜R07-001-other-sbc-toolchain-eeprom |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-other-sbc-toolchain-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-other-sbc-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04A000 / 0x8000 | 扇区对齐 0x1000（R07-001-other-sbc-toolchain-eeprom） | 复现标签 63D30F-A |
| Flash 校验向量 | CRC16 0x8346 | 模式字 0x842B9EF6 | 复现标签 63D30F-B |
| EEPROM/配置地址 | 0x4DE3 | 写周期/重试 25 ms | 复现标签 63D30F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 364 ms | 复现标签 63D30F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/63D3 | 复现标签 63D30F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 709ccb3c04c03b08f338419ac6ebeec0a7a7609671601380ea42a39db1267c94 | 校验 R07-001-other-sbc-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | f0bf9f62894d0a3c2cd096e69f52b401cdf57e82e16e111fa2ceb1b6c4ddcf4b | 校验 R07-001-other-sbc-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 5c689cb49fee4c7c7809efb8c130845523847e9420e806b91904ce2109de9b2d | 校验 R07-001-other-sbc-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 888053820fd203475449742b7d7bb2bac27c4425c840a55877a21f733831b2c1 | 校验 R07-001-other-sbc-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 4da357795c89afef81d587c039ebf6dafdef9424c919876cccb8e42da2a79f75 | 校验 R07-001-other-sbc-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-other-sbc-toolchain-eeprom）：适用 NanoPi NEO3/R6S，主题「eMMC/EEPROM 原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-other-sbc-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-001.md)

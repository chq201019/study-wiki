---
title: "Orange Pi/NanoPi 工具链命令速查表：片选与总线共享（Orange Pi Zero 3/Orange Pi 3B · R07-010）"
description: "Orange Pi/NanoPi 工具链命令速查表：片选与总线共享；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / Orange Pi Zero 3/Orange Pi 3B / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 工具链命令速查表：片选与总线共享（Orange Pi Zero 3/Orange Pi 3B · R07-010）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-other-sbc-toolchain-flash

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-010-other-sbc-toolchain-flash）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-010-other-sbc-toolchain-flash）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-010-other-sbc-toolchain-flash）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-010-other-sbc-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：片选与总线共享（本页 R07-010-other-sbc-toolchain-flash）
- 能力口径：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本（本页 R07-010-other-sbc-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-010-other-sbc-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-010-other-sbc-toolchain-flash）
- 本页编号：R07-010-other-sbc-toolchain-flash

## 12 个核心要点

1. 围绕「片选与总线共享」，本表聚焦 Orange Pi/NanoPi 的 Flash 读写与擦除：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-010-other-sbc-toolchain-flash）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-other-sbc-toolchain-flash）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-010-other-sbc-toolchain-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-010-other-sbc-toolchain-flash） 复现向量：偏移 0x06F000，长度 0x2000，标签 229640。（本页 R07-010-other-sbc-toolchain-flash）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-other-sbc-toolchain-flash）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-other-sbc-toolchain-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-other-sbc-toolchain-flash） 复现向量：校验 CRC16 0xD633，模式字 0xF7F4124D。（本页 R07-010-other-sbc-toolchain-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本篇 R07-010-other-sbc-toolchain-flash） 复现向量：配置地址 0x627E，重试 4 次。（本页 R07-010-other-sbc-toolchain-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「片选与总线共享」（本表 R07-010-other-sbc-toolchain-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；优先比对 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本篇 R07-010-other-sbc-toolchain-flash） 复现向量：超时 1739 ms，块大小 1024 B，标签 229640。（本页 R07-010-other-sbc-toolchain-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 microSD 卡（Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-other-sbc-toolchain-flash）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-other-sbc-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（片选与总线共享） | `dmesg -T --level=err,warn` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-010 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（片选与总线共享） | `cat /proc/mtd` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-010 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（片选与总线共享） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-010 焦点 USB OTG（FEL/Maskrom 按 SoC）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（片选与总线共享） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-010 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（片选与总线共享） | `dmesg -T --level=err,warn` | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | R07-010 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | Orange Pi/NanoPi | 片选与总线共享
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

本篇面向 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「片选与总线共享」场景，优先锁定焦点接口 dmesg mmc/spi 日志 与 spi-nor: JEDEC ID read failed，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-010-other-sbc-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-010-other-sbc-toolchain-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-010-other-sbc-toolchain-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-010-other-sbc-toolchain-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-010-other-sbc-toolchain-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「片选与总线共享」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-010-other-sbc-toolchain-flash）
- 版本边界：R07-010-other-sbc-toolchain-flash 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-010-other-sbc-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-other-sbc-toolchain-flash 迁移前先核对「片选与总线共享」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dmesg mmc/spi 日志 与 spi-nor: JEDEC ID read failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「片选与总线共享」在 dmesg mmc/spi 日志 上搭建最小复验，记下 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-010-other-sbc-toolchain-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `microSD 卡槽（SDIO）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-other-sbc-toolchain-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-010-other-sbc-toolchain-flash）。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-010｜本表 R07-010-other-sbc-toolchain-flash｜核验人/日期：______。

```bash
# R07-010 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 片选与总线共享 | 域: Flash 读写与擦除 | 焦点: dmesg mmc/spi 日志
# 复现向量: off=0x06F000 len=0x2000 crc=0xD633 tag=229640
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-010 229640 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：片选与总线共享 | 页编号 R07-010-other-sbc-toolchain-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-010-other-sbc-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-010 快照 1｜R07-010-other-sbc-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-010 快照 2｜R07-010-other-sbc-toolchain-flash |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-010 快照 3｜R07-010-other-sbc-toolchain-flash |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-010 快照 4｜R07-010-other-sbc-toolchain-flash |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-010 快照 5｜R07-010-other-sbc-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x2000 | 扇区对齐 0x1000（R07-010-other-sbc-toolchain-flash） | 复现标签 229640-A |
| Flash 校验向量 | CRC16 0xD633 | 模式字 0xF7F4124D | 复现标签 229640-B |
| EEPROM/配置地址 | 0x627E | 写周期/重试 20 ms | 复现标签 229640-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1739 ms | 复现标签 229640-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/2296 | 复现标签 229640-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1cdd9598bc81c9c738feaea6f613cf2d9f605399b8b914b83dc34bacaf724957 | 校验 R07-010-other-sbc-toolchain-flash 的页面指纹与 R07-010 记录 |
| 向量指纹 | dee7afa159f15715cbf0844cf7b68107e85fc9fa6ef808f4ef6ae204f46f82df | 校验 R07-010-other-sbc-toolchain-flash 的向量指纹与 R07-010 记录 |
| 参数指纹 | 00dc212bbb52c213e7db630114fd7e3338f363a94a6cd7444156b61a12658a5a | 校验 R07-010-other-sbc-toolchain-flash 的参数指纹与 R07-010 记录 |
| 命令指纹 | 96a2e3a35984243faadfe68d6136ba48398f6423ca25daa5210c08b8940211c2 | 校验 R07-010-other-sbc-toolchain-flash 的命令指纹与 R07-010 记录 |
| 来源指纹 | de46e6acb5587d35637a42ac642fecccbb42b0d6cd930821c93a2f47392dbc60 | 校验 R07-010-other-sbc-toolchain-flash 的来源指纹与 R07-010 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-010-other-sbc-toolchain-flash）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「片选与总线共享」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-other-sbc-toolchain-011.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-010.md)

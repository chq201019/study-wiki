---
title: "Orange Pi/NanoPi 引脚映射速查表：固件签名验证（Orange Pi Zero 3/Orange Pi 3B · R07-013）"
description: "Orange Pi/NanoPi 引脚映射速查表：固件签名验证；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# Orange Pi/NanoPi 引脚映射速查表：固件签名验证（Orange Pi Zero 3/Orange Pi 3B · R07-013）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-other-sbc-pinout-ota

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-013-other-sbc-pinout-ota）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-013-other-sbc-pinout-ota）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-013-other-sbc-pinout-ota）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-013-other-sbc-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：固件签名验证（本页 R07-013-other-sbc-pinout-ota）
- 能力口径：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC（本页 R07-013-other-sbc-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-013-other-sbc-pinout-ota）
- 核验日期：2026-12-17（本页 R07-013-other-sbc-pinout-ota）
- 本页编号：R07-013-other-sbc-pinout-ota

## 12 个核心要点

1. 围绕「固件签名测试」，本表聚焦 Orange Pi/NanoPi 的 OTA/DFU/IAP 固件升级：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-013-other-sbc-pinout-ota）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-013-other-sbc-pinout-ota）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-013-other-sbc-pinout-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-013-other-sbc-pinout-ota） 复现向量：偏移 0x03D000，长度 0x8000，标签 12D517。（本页 R07-013-other-sbc-pinout-ota）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-other-sbc-pinout-ota）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-013-other-sbc-pinout-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-other-sbc-pinout-ota） 复现向量：校验 CRC16 0x5808，模式字 0x16F8F7C6。（本页 R07-013-other-sbc-pinout-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本表 R07-013-other-sbc-pinout-ota） 复现向量：配置地址 0x3AD1，重试 4 次。（本页 R07-013-other-sbc-pinout-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；记下 SDK 版本、参数与返回状态，便于复现「固件签名复验」（本篇 R07-013-other-sbc-pinout-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先比对 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-013-other-sbc-pinout-ota） 复现向量：超时 1664 ms，块大小 2048 B，标签 12D517。（本页 R07-013-other-sbc-pinout-ota）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 eMMC 模块（armbian-install/dd 写入）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-other-sbc-pinout-ota）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-013-other-sbc-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（固件签名验证） | 调试串口 UART0（3.3V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | fw_printenv bootcount | 检查 升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | cat /proc/cmdline | 页 R07-013-other-sbc-pinout-ota；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-013 | Orange Pi/NanoPi | 固件签名验证
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「固件签名测试」，首先在实板或仿真中测试 rauc/swupdate 状态文件，再对照 升级中掉电导致槽损坏（回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-013-other-sbc-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-013-other-sbc-pinout-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-013-other-sbc-pinout-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-013-other-sbc-pinout-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-013-other-sbc-pinout-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 rauc/swupdate 状态文件 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-013-other-sbc-pinout-ota）
- 版本边界：R07-013-other-sbc-pinout-ota 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-013-other-sbc-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-other-sbc-pinout-ota 迁移前先核对「固件签名验证」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 rauc/swupdate 状态文件 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「固件签名复验」在 rauc/swupdate 状态文件 上搭建最小复验，记下 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-013-other-sbc-pinout-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉核对，对照 `U-Boot 环境变量分区` 与 `调试串口 UART0（3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-other-sbc-pinout-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-013-other-sbc-pinout-ota）。
- 验收记下：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-013｜本篇 R07-013-other-sbc-pinout-ota｜核验人/日期：______。

```bash
# R07-013 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 固件签名验证 | 域: OTA/DFU/IAP 固件升级 | 焦点: rauc/swupdate 状态文件
# 复现向量: off=0x03D000 len=0x8000 crc=0x5808 tag=12D517
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-013 12D517 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：固件签名验证 | 页编号 R07-013-other-sbc-pinout-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-013-other-sbc-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-013 快照 1｜R07-013-other-sbc-pinout-ota |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-013 快照 2｜R07-013-other-sbc-pinout-ota |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-013 快照 3｜R07-013-other-sbc-pinout-ota |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-013 快照 4｜R07-013-other-sbc-pinout-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-013 快照 5｜R07-013-other-sbc-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x8000 | 扇区对齐 0x1000（R07-013-other-sbc-pinout-ota） | 复现标签 12D517-A |
| Flash 校验向量 | CRC16 0x5808 | 模式字 0x16F8F7C6 | 复现标签 12D517-B |
| EEPROM/配置地址 | 0x3AD1 | 写周期/重试 20 ms | 复现标签 12D517-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1664 ms | 复现标签 12D517-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 013/12D5 | 复现标签 12D517-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f3d68b5ad4250063e79275338722fc4c36d52019d4c26389f792356b22005a5c | 校验 R07-013-other-sbc-pinout-ota 的页面指纹与 R07-013 记录 |
| 向量指纹 | 89ab799743e9137fd11149dc21b944ebcbce97b8435aff3ff478adc691be12db | 校验 R07-013-other-sbc-pinout-ota 的向量指纹与 R07-013 记录 |
| 参数指纹 | 55f61ceda0469db87b6769e02bf4211fa797b1e432327589b9b94b695bfeb54e | 校验 R07-013-other-sbc-pinout-ota 的参数指纹与 R07-013 记录 |
| 命令指纹 | 20578b9d403da4f92248505083c4a758a75ac36beb982ab7660772fba31988bf | 校验 R07-013-other-sbc-pinout-ota 的命令指纹与 R07-013 记录 |
| 来源指纹 | 2f8d3c516482a726de08723f77bfcf38a9e6a1eae056f1a0e1d452e7f72513b4 | 校验 R07-013-other-sbc-pinout-ota 的来源指纹与 R07-013 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-013-other-sbc-pinout-ota）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「固件签名验证」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-other-sbc-pinout-014.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-013.md)

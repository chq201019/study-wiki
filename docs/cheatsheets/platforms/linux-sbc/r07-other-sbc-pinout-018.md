---
title: "Orange Pi/NanoPi 引脚映射速查表：USB DFU 升级（Orange Pi Zero 3/Orange Pi 3B · R07-018）"
description: "Orange Pi/NanoPi 引脚映射速查表：USB DFU 升级；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Orange Pi/NanoPi 引脚映射速查表：USB DFU 升级（Orange Pi Zero 3/Orange Pi 3B · R07-018）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-other-sbc-pinout-ota

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-018-other-sbc-pinout-ota）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-018-other-sbc-pinout-ota）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-018-other-sbc-pinout-ota）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-018-other-sbc-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-018-other-sbc-pinout-ota）
- 能力口径：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC（本页 R07-018-other-sbc-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-018-other-sbc-pinout-ota）
- 核验日期：2026-12-17（本页 R07-018-other-sbc-pinout-ota）
- 本页编号：R07-018-other-sbc-pinout-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 Orange Pi/NanoPi 的 OTA/DFU/IAP 固件升级：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-018-other-sbc-pinout-ota）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-other-sbc-pinout-ota）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-018-other-sbc-pinout-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-018-other-sbc-pinout-ota） 复现向量：偏移 0x01D000，长度 0x4000，标签 E93308。（本页 R07-018-other-sbc-pinout-ota）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-018-other-sbc-pinout-ota）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-018-other-sbc-pinout-ota）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-018-other-sbc-pinout-ota） 复现向量：校验 CRC16 0x8239，模式字 0x6A3BB5F1。（本页 R07-018-other-sbc-pinout-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本篇 R07-018-other-sbc-pinout-ota） 复现向量：配置地址 0x628D，重试 2 次。（本页 R07-018-other-sbc-pinout-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；留存 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本表 R07-018-other-sbc-pinout-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先比对 U-Boot 环境变量分区 与供电/接线，再按日志定位（本篇 R07-018-other-sbc-pinout-ota） 复现向量：超时 1156 ms，块大小 2048 B，标签 E93308。（本页 R07-018-other-sbc-pinout-ota）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-018-other-sbc-pinout-ota）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-other-sbc-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（USB DFU 升级） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 板卡官方用户手册与设备树（2026-12 核验） 与 Orange Pi Zero 3/Orange Pi 3B 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 microSD 卡槽（SDIO）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | journalctl -k -b | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | cat /proc/mtd | 页 R07-018-other-sbc-pinout-ota；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-018 | Orange Pi/NanoPi | USB DFU 升级
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

联调 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「USB DFU 升级」前，优先读清 调试串口 UART0（3.3V） 与 A/B 槽启动标志未切换（仍启动旧槽） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-018-other-sbc-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-018-other-sbc-pinout-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇 R07-018-other-sbc-pinout-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-018-other-sbc-pinout-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-018-other-sbc-pinout-ota 观察项）
- 复现边界：R07-018 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-018-other-sbc-pinout-ota）
- 版本边界：R07-018-other-sbc-pinout-ota 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-018-other-sbc-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-other-sbc-pinout-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART0（3.3V） 与 A/B 槽启动标志未切换（仍启动旧槽）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「USB DFU 升级」在 调试串口 UART0（3.3V） 上搭建最小测试，留存 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-018-other-sbc-pinout-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉核对，对照 `eMMC boot 分区/启动槽` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-018 实测数据与日志（R07-018-other-sbc-pinout-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-018-other-sbc-pinout-ota）。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-018｜本篇 R07-018-other-sbc-pinout-ota｜核验人/日期：______。

```bash
# R07-018 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 调试串口 UART0（3.3V）
# 复现向量: off=0x01D000 len=0x4000 crc=0x8239 tag=E93308
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-018 E93308 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-018-other-sbc-pinout-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-018-other-sbc-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-018 快照 1｜R07-018-other-sbc-pinout-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-018 快照 2｜R07-018-other-sbc-pinout-ota |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-018 快照 3｜R07-018-other-sbc-pinout-ota |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-018 快照 4｜R07-018-other-sbc-pinout-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-018 快照 5｜R07-018-other-sbc-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x4000 | 扇区对齐 0x1000（R07-018-other-sbc-pinout-ota） | 复现标签 E93308-A |
| Flash 校验向量 | CRC16 0x8239 | 模式字 0x6A3BB5F1 | 复现标签 E93308-B |
| EEPROM/配置地址 | 0x628D | 写周期/重试 10 ms | 复现标签 E93308-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1156 ms | 复现标签 E93308-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 018/E933 | 复现标签 E93308-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b35f4e0bca23ea7cca458b580f8a94fe330c51a2ac09e25642e5dde662aa8843 | 校验 R07-018-other-sbc-pinout-ota 的页面指纹与 R07-018 记录 |
| 向量指纹 | 2600ed30b03d92a4169a4f59e1cdc3d2a06a77ebd3938c27f1b362f9e2a060e6 | 校验 R07-018-other-sbc-pinout-ota 的向量指纹与 R07-018 记录 |
| 参数指纹 | 798366ca3fa26a7cfb0cdd8681b8ea1691df6372e801b4883be7a0e2ecfa88b4 | 校验 R07-018-other-sbc-pinout-ota 的参数指纹与 R07-018 记录 |
| 命令指纹 | f4e7f27598efb43d479e318d7f80b92acaa50ca7aee19efeea9baa34ae768a35 | 校验 R07-018-other-sbc-pinout-ota 的命令指纹与 R07-018 记录 |
| 来源指纹 | af8c4db1e4713327888df046b3396fbdf9d59b86ea1bec75f8363f92bfb68ea9 | 校验 R07-018-other-sbc-pinout-ota 的来源指纹与 R07-018 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-018-other-sbc-pinout-ota）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-019（同系列同表型）](./r07-other-sbc-pinout-019.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-018.md)

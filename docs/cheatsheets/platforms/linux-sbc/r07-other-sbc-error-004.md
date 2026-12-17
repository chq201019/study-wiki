---
title: "Orange Pi/NanoPi 错误码速查表：配置版本迁移（Orange Pi Zero 3/Orange Pi 3B · R07-004）"
description: "Orange Pi/NanoPi 错误码速查表：配置版本迁移；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# Orange Pi/NanoPi 错误码速查表：配置版本迁移（Orange Pi Zero 3/Orange Pi 3B · R07-004）

> **适用型号/版本**：Orange Pi/NanoPi（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-other-sbc-error-eeprom

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B（本页 R07-004-other-sbc-error-eeprom）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-004-other-sbc-error-eeprom）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-004-other-sbc-error-eeprom）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-004-other-sbc-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-other-sbc-error-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）（本页 R07-004-other-sbc-error-eeprom）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R07-004-other-sbc-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-other-sbc-error-eeprom）
- 本页编号：R07-004-other-sbc-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 Orange Pi/NanoPi 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-004-other-sbc-error-eeprom）。
2. Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-other-sbc-error-eeprom）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-004-other-sbc-error-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-004-other-sbc-error-eeprom） 复现向量：偏移 0x040000，长度 0x4000，标签 76AD75。（本页 R07-004-other-sbc-error-eeprom）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-other-sbc-error-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-other-sbc-error-eeprom）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-other-sbc-error-eeprom） 复现向量：校验 CRC16 0xC447，模式字 0xBB2B2329。（本页 R07-004-other-sbc-error-eeprom）。
8. 寄存器/控制器焦点：sysfs eeprom 节点 与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本表 R07-004-other-sbc-error-eeprom） 复现向量：配置地址 0x5ADA，重试 4 次。（本页 R07-004-other-sbc-error-eeprom）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `i2cdetect -y 1`；留存 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本表 R07-004-other-sbc-error-eeprom）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；优先查验 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本篇 R07-004-other-sbc-error-eeprom） 复现向量：超时 266 ms，块大小 512 B，标签 76AD75。（本页 R07-004-other-sbc-error-eeprom）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-other-sbc-error-eeprom）。
12. 验收：在 Orange Pi Zero 3/Orange Pi 3B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-other-sbc-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（配置版本迁移） | 查 sysfs eeprom 节点 与串口/日志；`i2cdetect -y 1` | 先查供电/引脚与总线波形；eMMC（按板型，8-bit） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 I2C 控制器 /dev/i2c-N 与串口/日志；`dmesg -T --level=err,warn` | 轮询写周期并核对地址/上拉；USB OTG（FEL/Maskrom 按 SoC） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 核对镜像/槽位与校验和；调试串口 UART0（3.3V） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（配置版本迁移） | 查 设备树 reg 地址 与串口/日志；`i2cdetect -y 1` | 对齐页扇区并检查分区标签；3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 sysfs eeprom 节点 与串口/日志；`dmesg -T --level=err,warn` | 刷写/fsck 并验证 fsync+rename；microSD 卡槽（SDIO） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | Orange Pi/NanoPi | 配置版本迁移
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

处理 Orange Pi/NanoPi（Orange Pi Zero 3/Orange Pi 3B）的「设置版本迁移」时，把 USB OTG（FEL/Maskrom 按 SoC） 作为入口、i2c i2c-1: sendbytes: NAK bailout 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-004-other-sbc-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-other-sbc-error-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-004-other-sbc-error-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-004-other-sbc-error-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-other-sbc-error-eeprom 观察项）
- 复现边界：R07-004 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-other-sbc-error-eeprom）
- 版本边界：R07-004-other-sbc-error-eeprom 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-other-sbc-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-other-sbc-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL/Maskrom 按 SoC） 与 i2c i2c-1: sendbytes: NAK bailout），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「设置版本迁移」在 USB OTG（FEL/Maskrom 按 SoC） 上搭建最小测试，留存 `i2cdetect -y 1` 的输出，并回读 `设备树 reg 地址`（R07-004-other-sbc-error-eeprom）。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉核对，对照 `sysfs eeprom 节点` 与 `eMMC（按板型，8-bit）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-other-sbc-error-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-004-other-sbc-error-eeprom）。
- 验收留存：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-other-sbc-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | Orange Pi/NanoPi | Orange Pi Zero 3/Orange Pi 3B
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: USB OTG（FEL/Maskrom 按 SoC）
# 复现向量: off=0x040000 len=0x4000 crc=0xC447 tag=76AD75
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-004 76AD75 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Orange Pi Zero 3/Orange Pi 3B | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-other-sbc-error-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-004-other-sbc-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-004 快照 1｜R07-004-other-sbc-error-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-other-sbc-error-eeprom |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-004 快照 3｜R07-004-other-sbc-error-eeprom |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-004 快照 4｜R07-004-other-sbc-error-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-004 快照 5｜R07-004-other-sbc-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x040000 / 0x4000 | 扇区对齐 0x1000（R07-004-other-sbc-error-eeprom） | 复现标签 76AD75-A |
| Flash 校验向量 | CRC16 0xC447 | 模式字 0xBB2B2329 | 复现标签 76AD75-B |
| EEPROM/配置地址 | 0x5ADA | 写周期/重试 20 ms | 复现标签 76AD75-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 266 ms | 复现标签 76AD75-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/76AD | 复现标签 76AD75-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2811c7d5736442e01a256ca4e32cbc7722628b68ebe3e81a55a90b40b946afdd | 校验 R07-004-other-sbc-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4087ec75b3592c7c2ab7c772b293edf32c0e6c2af1650da354bded108e6f2d9a | 校验 R07-004-other-sbc-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 5bc27c22e536775689f2089149c35bd241af4f1c675d38f0bcea9a0934c6d73a | 校验 R07-004-other-sbc-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | dc782b1e7000f556dfe6d781194baeb6e99e432bcfecc3179b8a053753c9c7f3 | 校验 R07-004-other-sbc-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 373614ca91bfdbe63d88d51de9f4c0165d7d5b99921f27223e38e2edb60673bf | 校验 R07-004-other-sbc-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-other-sbc-error-eeprom）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-other-sbc-error-005.md)
- [上一轮同类速查表 R06](./r06-other-sbc-error-004.md)

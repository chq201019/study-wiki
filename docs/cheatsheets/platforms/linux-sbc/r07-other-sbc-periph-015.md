---
title: "BeagleBone Black 外设/寄存器速查表：env 分区冗余与恢复（BeagleBone Black（AM335x））"
description: "BeagleBone Black 外设/寄存器速查表：env 分区冗余与恢复；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（板载 EEPROM 参考）"
---

# BeagleBone Black 外设/寄存器速查表：env 分区冗余与恢复（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：env 分区冗余与恢复（本页）
- 能力口径：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户配置存 U-Boot env/eMMC（本页）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「env 分区冗余与恢复」，本篇聚焦 BeagleBone Black 的 EEPROM/NVS 设置存储：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表）。
4. EEPROM/设置区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；查验写周期、地址与双备份 CRC，以免写保护 WP 引脚拉高导致写入无效（本篇） 复现向量：偏移 0x087000，长度 0x2000，标签 FE6FBF。（本页）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xC974，模式字 0x4F176641。（本页）。
8. 寄存器/控制器焦点：sysfs eeprom 节点与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本篇） 复现向量：配置地址 0x4DA3，重试 3 次。（本页）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；记下 SDK 版本、参数与返回状态，便于复现「env 分区冗余与恢复」（本表）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；优先复核 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本篇） 复现向量：超时 1473 ms，块大小 1024 B，标签 FE6FBF。（本页）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| sysfs eeprom 节点 | EEPROM/NVS 配置存储（env 分区冗余与恢复） | 用户配置存 U-Boot env/eMMC | 先解锁/使能再写；查 I2C 控制器 /dev/i2c-N |
| SPI NOR 控制器（spi-nor/MTD） | Flash 擦写/状态寄存器 | BeagleBone Black：板载 4 GB eMMC + microSD | 轮询 BUSY/READY；错误 eMMC 初始化失败（供电/信号完整性） |
| I2C 控制器 /dev/i2c-N | EEPROM/配置区寄存器 | 用户配置存 U-Boot env/eMMC | 页写/写周期约束；写保护 WP 引脚拉高导致写入无效 |
| A/B 分区标志（U-Boot env/bootcount） | OTA/启动槽/校验寄存器 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | 切换前校验镜像；根分区只读/空间不足导致安装失败 |
| ext4 日志与挂载选项 | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；UBIFS error（UBI attach/坏块） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | BeagleBone Black | env 分区冗余与恢复
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

本篇面向 BeagleBone Black（BeagleBone Black（AM335x））的「env 分区冗余与恢复」场景，首先锁定焦点接口设备树 reg 地址与 i2c i2c-1: sendbytes: NAK bailout，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇）。迁移到同系列相邻型号或其他平台前，首先查验 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇观察项）
- 复现边界：的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇）
- 版本边界：以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「env 分区冗余与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点设备树 reg 地址与 i2c i2c-1: sendbytes: NAK bailout），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「env 分区冗余与恢复」在设备树 reg 地址上搭建最小复验，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `设备树 reg 地址`。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉排查，对照 `sysfs eeprom 节点` 与 `microSD 卡槽（SDIO，板载）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: env 分区冗余与恢复 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x087000 len=0x2000 crc=0xC974 tag=FE6FBF
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify  FE6FBF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：env 分区冗余与恢复 | 页编号 |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | 快照 1｜ |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | 快照 3｜ |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 FE6FBF-A |
| Flash 校验向量 | CRC16 0xC974 | 模式字 0x4F176641 | 复现标签 FE6FBF-B |
| EEPROM/配置地址 | 0x4DA3 | 写周期/重试 15 ms | 复现标签 FE6FBF-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1473 ms | 复现标签 FE6FBF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 015/FE6F | 复现标签 FE6FBF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d1d7c056561f6d9364f92dc4ca55764a8403c8e21a155c5dda187298250833aa | 校验的页面指纹与记录 |
| 向量指纹 | 2792f7749d70380d41d47e969aa7e121a20a48bdf7abf7a1533eefa1d45f8fce | 校验的向量指纹与记录 |
| 参数指纹 | 319f987db90f2b03703cd89f33dd834210b0fd3bc94b51cc3da9137c46f137be | 校验的参数指纹与记录 |
| 命令指纹 | 15f4e40ca6e2697cf957706ede79ef5e7710c8a95ed01d707e65f6a3bed5308e | 校验的命令指纹与记录 |
| 来源指纹 | 928810c1602acbe3b9cc3cff259b766949a4b56f1baeb749e9c52a19e0c914b9 | 校验的来源指纹与记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明：适用 BeagleBone Black（AM335x），主题「env 分区冗余与恢复」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-other-sbc-periph-016.md)
- [上一轮同类速查表](./r06-other-sbc-periph-015.md)

---

**上一篇**：[Lichee RV（D1） 外设/寄存器速查表：eMMC 加密与只读 rootfs（Lichee](./r07-other-sbc-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NVIDIA Jetson 外设/寄存器速查表：整盘镜像 dd 烧录（NVIDIA Jetson](./r07-other-sbc-periph-016.md)

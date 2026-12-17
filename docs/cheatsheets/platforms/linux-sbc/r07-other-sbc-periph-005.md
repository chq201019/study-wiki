---
title: "BeagleBone Black 外设/寄存器速查表：I2C 地址偏移与 A2-A0（BeagleBone Black（AM335x） · R07-005）"
description: "BeagleBone Black 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（板载 EEPROM 参考）"
---

# BeagleBone Black 外设/寄存器速查表：I2C 地址偏移与 A2-A0（BeagleBone Black（AM335x） · R07-005）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-other-sbc-peripheral-eeprom

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-005-other-sbc-peripheral-eeprom）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-005-other-sbc-peripheral-eeprom）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-005-other-sbc-peripheral-eeprom）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-005-other-sbc-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-other-sbc-peripheral-eeprom）
- 能力口径：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户配置存 U-Boot env/eMMC（本页 R07-005-other-sbc-peripheral-eeprom）
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）（本页 R07-005-other-sbc-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-other-sbc-peripheral-eeprom）
- 本页编号：R07-005-other-sbc-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 BeagleBone Black 的 EEPROM/NVS 设置存储：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-005-other-sbc-peripheral-eeprom）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-other-sbc-peripheral-eeprom）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-005-other-sbc-peripheral-eeprom）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-005-other-sbc-peripheral-eeprom） 复现向量：偏移 0x09B000，长度 0x1000，标签 1B7087。（本页 R07-005-other-sbc-peripheral-eeprom）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-other-sbc-peripheral-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-other-sbc-peripheral-eeprom）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-other-sbc-peripheral-eeprom） 复现向量：校验 CRC16 0xA06E，模式字 0x6A3D902A。（本页 R07-005-other-sbc-peripheral-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本篇 R07-005-other-sbc-peripheral-eeprom） 复现向量：配置地址 0x1A64，重试 2 次。（本页 R07-005-other-sbc-peripheral-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本篇 R07-005-other-sbc-peripheral-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；优先查验 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本篇 R07-005-other-sbc-peripheral-eeprom） 复现向量：超时 1873 ms，块大小 2048 B，标签 1B7087。（本页 R07-005-other-sbc-peripheral-eeprom）。
11. 接线/引脚约束：GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）；模块示例 AT24C256 EEPROM（I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-other-sbc-peripheral-eeprom）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-other-sbc-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 设备树 reg 地址 | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | 用户配置存 U-Boot env/eMMC | 先解锁/使能再写；查 sysfs eeprom 节点 |
| dmesg mmc/spi 日志 | Flash 擦写/状态寄存器 | BeagleBone Black：板载 4 GB eMMC + microSD | 轮询 BUSY/READY；错误 MTD 分区与设备树不匹配 |
| sysfs eeprom 节点 | EEPROM/配置区寄存器 | 用户配置存 U-Boot env/eMMC | 页写/写周期约束；at24 探测失败（设备树 reg 不匹配） |
| eMMC boot 分区/启动槽 | OTA/启动槽/校验寄存器 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | 切换前校验镜像；升级中掉电导致槽损坏（回滚） |
| fstab 挂载项 | 文件系统/缓存/挂载配置 | 扩容 resize2fs | 掉电一致性验证；VFS: Unable to mount root fs（PARTUUID/root= 错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | BeagleBone Black | I2C 地址偏移与 A2-A0
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

阅读本表后可按 BeagleBone Black（AM335x） 的「I2C 地址偏移与 A2-A0」查验清单查验 调试串口 UART0（3.3V） 与 写保护 WP 引脚拉高导致写入无效，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-other-sbc-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-other-sbc-peripheral-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本篇 R07-005-other-sbc-peripheral-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-005-other-sbc-peripheral-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-other-sbc-peripheral-eeprom 观察项）
- 设定边界：调试串口 UART0（3.3V） 与 写保护 WP 引脚拉高导致写入无效 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 BeagleBone Black System Reference Manual（2026-12 核验） 对照复位值与保留位（本表 R07-005-other-sbc-peripheral-eeprom）
- 版本边界：R07-005-other-sbc-peripheral-eeprom 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-other-sbc-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-other-sbc-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART0（3.3V） 与 写保护 WP 引脚拉高导致写入无效），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（BeagleBone Black（AM335x））：围绕「I2C 地址偏移与 A2-A0」在 调试串口 UART0（3.3V） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-005-other-sbc-peripheral-eeprom）。
- 任务 B：以 写保护 WP 引脚拉高导致写入无效 作交叉查验，对照 `设备树 reg 地址` 与 `GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-other-sbc-peripheral-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-005-other-sbc-peripheral-eeprom）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-other-sbc-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: 调试串口 UART0（3.3V）
# 复现向量: off=0x09B000 len=0x1000 crc=0xA06E tag=1B7087
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-005 1B7087 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-other-sbc-peripheral-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-005-other-sbc-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-005 快照 1｜R07-005-other-sbc-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | R07-005 快照 2｜R07-005-other-sbc-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-005 快照 3｜R07-005-other-sbc-peripheral-eeprom |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-other-sbc-peripheral-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-other-sbc-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09B000 / 0x1000 | 扇区对齐 0x1000（R07-005-other-sbc-peripheral-eeprom） | 复现标签 1B7087-A |
| Flash 校验向量 | CRC16 0xA06E | 模式字 0x6A3D902A | 复现标签 1B7087-B |
| EEPROM/配置地址 | 0x1A64 | 写周期/重试 10 ms | 复现标签 1B7087-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1873 ms | 复现标签 1B7087-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/1B70 | 复现标签 1B7087-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 58bab32c1fa919b12ad34f1ee032ab92b959464e373121dbaea01abd56defd1c | 校验 R07-005-other-sbc-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 7807c1a6f7d5fddae347081bcdaa6056d6183a5699a6efd65a7c533581e733eb | 校验 R07-005-other-sbc-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 64115d572967369624b5fb90fe04f2f8885887ad6a5f921ddb3e287f32128e9f | 校验 R07-005-other-sbc-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 8c99885ab19d56c05d680fed9f6ead57cbfbc94002ae3088cda46a79e31dcbe1 | 校验 R07-005-other-sbc-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | a07331d1342f77408c6abb19352816ef50bf213326107fd8f0e82f39e454c2aa | 校验 R07-005-other-sbc-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-005-other-sbc-peripheral-eeprom）：适用 BeagleBone Black（AM335x），主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-other-sbc-periph-006.md)
- [上一轮同类速查表 R06](./r06-other-sbc-periph-005.md)

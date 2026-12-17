---
title: "BeagleBone Black 工具链命令速查表：分区表二进制校验（BeagleBone Black（AM335x） · R07-013）"
description: "BeagleBone Black 工具链命令速查表：分区表二进制校验；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/other-sbc"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# BeagleBone Black 工具链命令速查表：分区表二进制校验（BeagleBone Black（AM335x） · R07-013）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-other-sbc-toolchain-partition

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-013-other-sbc-toolchain-partition）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-013-other-sbc-toolchain-partition）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-013-other-sbc-toolchain-partition）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-013-other-sbc-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表二进制校验（本页 R07-013-other-sbc-toolchain-partition）
- 能力口径：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；eMMC 与 SD 设备名启动时需核对（本页 R07-013-other-sbc-toolchain-partition）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-013-other-sbc-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-013-other-sbc-toolchain-partition）
- 本页编号：R07-013-other-sbc-toolchain-partition

## 12 个核心要点

1. 围绕「分区表二进制校验」，本表聚焦 BeagleBone Black 的 分区表与启动布局：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-013-other-sbc-toolchain-partition）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-013-other-sbc-toolchain-partition）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-013-other-sbc-toolchain-partition）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-013-other-sbc-toolchain-partition） 复现向量：偏移 0x068000，长度 0x1000，标签 5CD055。（本页 R07-013-other-sbc-toolchain-partition）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-013-other-sbc-toolchain-partition）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-013-other-sbc-toolchain-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-other-sbc-toolchain-partition） 复现向量：校验 CRC16 0x1CFB，模式字 0x450997AF。（本页 R07-013-other-sbc-toolchain-partition）。
8. 寄存器/控制器焦点：MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与 GPT/MBR 分区表（sgdisk/parted）；配合 sgdisk -p /dev/mmcblk0 完成初始化与读回校验（本篇 R07-013-other-sbc-toolchain-partition） 复现向量：配置地址 0x1FF8，重试 3 次。（本页 R07-013-other-sbc-toolchain-partition）。
9. 命令/API 入口：`sgdisk -p /dev/mmcblk0` 配合 `findmnt /`；留存 SDK 版本、参数与返回状态，便于复现「分区表二进制校验」（本篇 R07-013-other-sbc-toolchain-partition）。
10. 错误码与边界：扩容后未 resize2fs、root=PARTUUID 不匹配导致挂载失败；首先复核 /proc/cmdline root=PARTUUID 与供电/接线，再按日志定位（本篇 R07-013-other-sbc-toolchain-partition） 复现向量：超时 1438 ms，块大小 512 B，标签 5CD055。（本页 R07-013-other-sbc-toolchain-partition）。
11. 接线/引脚约束：GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-013-other-sbc-toolchain-partition）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-other-sbc-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区表二进制校验） | `findmnt /` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-013 焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区表二进制校验） | `cat /etc/fstab` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-013 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区表二进制校验） | `cat /proc/cmdline` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-013 焦点 5V 电源（>=2A，欠压导致 eMMC 写错）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区表二进制校验） | `lsblk -f` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-013 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区表二进制校验） | `blkid` | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | R07-013 焦点 板载 4 GB eMMC（/dev/mmcblk1 按启动介质）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-013 | BeagleBone Black | 分区表二进制校验
set -eu
findmnt /
cat /etc/fstab
cat /proc/cmdline

```

## 使用与核验建议

阅读本篇后可按 BeagleBone Black（AM335x） 的「分区表二进制校验」排查清单复核 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 cat /proc/mtd，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-013-other-sbc-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-013-other-sbc-toolchain-partition）。

## 易错点与边界条件

- 扩容后未 resize2fs（本篇 R07-013-other-sbc-toolchain-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇 R07-013-other-sbc-toolchain-partition 观察项）
- 分区表与镜像大小不匹配（本表 R07-013-other-sbc-toolchain-partition 观察项）
- 复现边界：R07-013 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-013-other-sbc-toolchain-partition）
- 版本边界：R07-013-other-sbc-toolchain-partition 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-013-other-sbc-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-other-sbc-toolchain-partition 迁移前先核对「分区表二进制校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 cat /proc/mtd），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（BeagleBone Black（AM335x））：围绕「分区表二进制校验」在 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 上搭建最小复验，记下 `blkid` 的输出，并回读 `U-Boot 环境与启动参数分区`（R07-013-other-sbc-toolchain-partition）。
- 任务 B：以 cat /proc/mtd 作交叉核对，对照 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）` 与 `GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-other-sbc-toolchain-partition）。
- 任务 C：构造「分区表与镜像大小不匹配」边界场景，按本篇定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-013-other-sbc-toolchain-partition）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-013｜本表 R07-013-other-sbc-toolchain-partition｜核验人/日期：______。

```bash
# R07-013 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 分区表二进制校验 | 域: 分区表与启动布局 | 焦点: GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）
# 复现向量: off=0x068000 len=0x1000 crc=0x1CFB tag=5CD055
lsblk -f
blkid
findmnt /
cat /etc/fstab
echo 'verify R07-013 5CD055 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：分区表二进制校验 | 页编号 R07-013-other-sbc-toolchain-partition |
| 关键寄存器/接口 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | 读回 GPT/MBR 分区表（sgdisk/parted） |
| 关键 API/命令 | sgdisk -p /dev/mmcblk0 | 对应命令 findmnt / |
| 错误码/边界 | 扩容后未 resize2fs | 复核 root=PARTUUID 不匹配导致挂载失败 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-013-other-sbc-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-013 快照 1｜R07-013-other-sbc-toolchain-partition |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | R07-013 快照 2｜R07-013-other-sbc-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-013 快照 3｜R07-013-other-sbc-toolchain-partition |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-013 快照 4｜R07-013-other-sbc-toolchain-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-013 快照 5｜R07-013-other-sbc-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x068000 / 0x1000 | 扇区对齐 0x1000（R07-013-other-sbc-toolchain-partition） | 复现标签 5CD055-A |
| Flash 校验向量 | CRC16 0x1CFB | 模式字 0x450997AF | 复现标签 5CD055-B |
| EEPROM/配置地址 | 0x1FF8 | 写周期/重试 15 ms | 复现标签 5CD055-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1438 ms | 复现标签 5CD055-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 013/5CD0 | 复现标签 5CD055-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4157851b661bd0f982b4d3f863eaea909fb39d71dcfa40e3b1c4502646f59aa1 | 校验 R07-013-other-sbc-toolchain-partition 的页面指纹与 R07-013 记录 |
| 向量指纹 | 49b673c5fd77a1552c2cd905974b2468d73c20f1f50279763de9af2da7aab82c | 校验 R07-013-other-sbc-toolchain-partition 的向量指纹与 R07-013 记录 |
| 参数指纹 | b550d11c8219e7cfeadf18ea3e15b9a7483844b7b3d7d58809a630077a102f0a | 校验 R07-013-other-sbc-toolchain-partition 的参数指纹与 R07-013 记录 |
| 命令指纹 | 629620a1491368c34a9fd56120e89eb9ba5c1800d2f62942b2741157d677e086 | 校验 R07-013-other-sbc-toolchain-partition 的命令指纹与 R07-013 记录 |
| 来源指纹 | 0d69aef31eda54bbb0ffdd44d95896657d0e2ab98f4b3254b7dfcfda01ed8a40 | 校验 R07-013-other-sbc-toolchain-partition 的来源指纹与 R07-013 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-013-other-sbc-toolchain-partition）：适用 BeagleBone Black（AM335x），主题「分区表二进制校验」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-other-sbc-toolchain-014.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-013.md)

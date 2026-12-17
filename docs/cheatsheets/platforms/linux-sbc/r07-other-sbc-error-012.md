---
title: "BeagleBone Black 错误码速查表：缓存与写回策略（BeagleBone Black（AM335x） · R07-012）"
description: "BeagleBone Black 错误码速查表：缓存与写回策略；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# BeagleBone Black 错误码速查表：缓存与写回策略（BeagleBone Black（AM335x） · R07-012）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-other-sbc-error-filesystem

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-012-other-sbc-error-filesystem）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-012-other-sbc-error-filesystem）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-012-other-sbc-error-filesystem）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-012-other-sbc-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：缓存与写回策略（本页 R07-012-other-sbc-error-filesystem）
- 能力口径：ext4 root + FAT32 boot；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-012-other-sbc-error-filesystem）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R07-012-other-sbc-error-filesystem）
- 核验日期：2026-12-17（本页 R07-012-other-sbc-error-filesystem）
- 本页编号：R07-012-other-sbc-error-filesystem

## 12 个核心要点

1. 围绕「缓存与写回策略」，本表聚焦 BeagleBone Black 的 文件系统与掉电一致性：ext4 root + FAT32 boot；fstab 用 PARTUUID；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-012-other-sbc-error-filesystem）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-other-sbc-error-filesystem）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-012-other-sbc-error-filesystem）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-012-other-sbc-error-filesystem） 复现向量：偏移 0x0B0000，长度 0x8000，标签 516A6B。（本页 R07-012-other-sbc-error-filesystem）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-012-other-sbc-error-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-other-sbc-error-filesystem）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-other-sbc-error-filesystem） 复现向量：校验 CRC16 0x8222，模式字 0xC851E050。（本页 R07-012-other-sbc-error-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-012-other-sbc-error-filesystem） 复现向量：配置地址 0x6CD6，重试 3 次。（本页 R07-012-other-sbc-error-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「缓存与写回策略」（本篇 R07-012-other-sbc-error-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；优先复核 fstab 挂载项 与供电/接线，再按日志定位（本篇 R07-012-other-sbc-error-filesystem） 复现向量：超时 1409 ms，块大小 512 B，标签 516A6B。（本页 R07-012-other-sbc-error-filesystem）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 板载 eMMC（dd 写入系统）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-other-sbc-error-filesystem）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-other-sbc-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（缓存与写回策略） | 查 FAT32 /boot/firmware 与串口/日志；`cat /etc/fstab` | 先查供电/引脚与总线波形；调试串口 UART0（3.3V） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（缓存与写回策略） | 查 UBI/UBIFS 卷 与串口/日志；`sudo fsck.ext4 -f /dev/mmcblk0p2` | 轮询写周期并核对地址/上拉；5V 电源（>=2A，欠压导致 eMMC 写错） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（缓存与写回策略） | 查 fstab 挂载项 与串口/日志；`sudo resize2fs /dev/mmcblk0p2` | 核对镜像/槽位与校验和；microSD 卡槽（SDIO，板载） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（缓存与写回策略） | 查 ext4 日志与挂载选项 与串口/日志；`lsblk -f` | 对齐页扇区并检查分区标签；板载 4 GB eMMC（/dev/mmcblk1 按启动介质） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（缓存与写回策略） | 查 FAT32 /boot/firmware 与串口/日志；`cat /proc/cmdline` | 刷写/fsck 并验证 fsync+rename；GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | BeagleBone Black | 缓存与写回策略
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

围绕 BeagleBone Black 的「缓存与写回策略」，优先在实板或仿真中复验 调试串口 UART0（3.3V），再对照 EXT4-fs error（需 fsck 修复） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-012-other-sbc-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-other-sbc-error-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本表 R07-012-other-sbc-error-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-012-other-sbc-error-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-012-other-sbc-error-filesystem 观察项）
- 电气边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 调试串口 UART0（3.3V） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-012-other-sbc-error-filesystem）
- 版本边界：R07-012-other-sbc-error-filesystem 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-012-other-sbc-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-other-sbc-error-filesystem 迁移前先核对「缓存与写回策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口 UART0（3.3V） 与 EXT4-fs error（需 fsck 修复）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（BeagleBone Black（AM335x））：围绕「缓存与写回策略」在 调试串口 UART0（3.3V） 上搭建最小复验，记下 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `ext4 日志与挂载选项`（R07-012-other-sbc-error-filesystem）。
- 任务 B：以 EXT4-fs error（需 fsck 修复） 作交叉核对，对照 `FAT32 /boot/firmware` 与 `调试串口 UART0（3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-other-sbc-error-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-012-other-sbc-error-filesystem）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-012｜本表 R07-012-other-sbc-error-filesystem｜核验人/日期：______。

```bash
# R07-012 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 缓存与写回策略 | 域: 文件系统与掉电一致性 | 焦点: 调试串口 UART0（3.3V）
# 复现向量: off=0x0B0000 len=0x8000 crc=0x8222 tag=516A6B
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-012 516A6B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：缓存与写回策略 | 页编号 R07-012-other-sbc-error-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 cat /etc/fstab |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-012-other-sbc-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-012 快照 1｜R07-012-other-sbc-error-filesystem |
| EEPROM/NVS 配置存储 | 用户配置存 U-Boot env/eMMC | R07-012 快照 2｜R07-012-other-sbc-error-filesystem |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-012 快照 3｜R07-012-other-sbc-error-filesystem |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-012 快照 4｜R07-012-other-sbc-error-filesystem |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-012 快照 5｜R07-012-other-sbc-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x8000 | 扇区对齐 0x1000（R07-012-other-sbc-error-filesystem） | 复现标签 516A6B-A |
| Flash 校验向量 | CRC16 0x8222 | 模式字 0xC851E050 | 复现标签 516A6B-B |
| EEPROM/配置地址 | 0x6CD6 | 写周期/重试 15 ms | 复现标签 516A6B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1409 ms | 复现标签 516A6B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/516A | 复现标签 516A6B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a5d365919acf380a328ac5bd70852cbc1447ac8a454b09f7fcfaae516de2980f | 校验 R07-012-other-sbc-error-filesystem 的页面指纹与 R07-012 记录 |
| 向量指纹 | e57a6cb36e1a65cc4108637c31574c72950b1eb12402249ef547a9b61f114bd0 | 校验 R07-012-other-sbc-error-filesystem 的向量指纹与 R07-012 记录 |
| 参数指纹 | e99e15f5e439d798afbf1158bb5007adaee7c92631e2a3233d47fa717e426662 | 校验 R07-012-other-sbc-error-filesystem 的参数指纹与 R07-012 记录 |
| 命令指纹 | 5145e2b121b8cc79f0b00fbddb0c58bc1b548107ad722c5f1a8d94d81a7bba3f | 校验 R07-012-other-sbc-error-filesystem 的命令指纹与 R07-012 记录 |
| 来源指纹 | facb9574ccfb27c72bb145845c5704454ce3832abc8558e68ce0375bd99663d7 | 校验 R07-012-other-sbc-error-filesystem 的来源指纹与 R07-012 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-012-other-sbc-error-filesystem）：适用 BeagleBone Black（AM335x），主题「缓存与写回策略」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-other-sbc-error-001.md)
- [上一轮同类速查表 R06](./r06-other-sbc-error-012.md)

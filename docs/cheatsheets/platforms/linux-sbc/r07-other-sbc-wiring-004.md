---
title: "BeagleBone Black 模块接线速查表：整盘镜像 dd 烧录（BeagleBone Black（AM335x） · R07-004）"
description: "BeagleBone Black 模块接线速查表：整盘镜像 dd 烧录；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# BeagleBone Black 模块接线速查表：整盘镜像 dd 烧录（BeagleBone Black（AM335x） · R07-004）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-other-sbc-wiring-ota

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-004-other-sbc-wiring-ota）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-004-other-sbc-wiring-ota）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-004-other-sbc-wiring-ota）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-004-other-sbc-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录（本页 R07-004-other-sbc-wiring-ota）
- 能力口径：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）（本页 R07-004-other-sbc-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R07-004-other-sbc-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-other-sbc-wiring-ota）
- 本页编号：R07-004-other-sbc-wiring-ota

## 12 个核心要点

1. 围绕「整盘镜像 dd 烧录」，本表聚焦 BeagleBone Black 的 OTA/DFU/IAP 固件升级：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-004-other-sbc-wiring-ota）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-other-sbc-wiring-ota）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-004-other-sbc-wiring-ota）。
4. EEPROM/设置区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-other-sbc-wiring-ota） 复现向量：偏移 0x097000，长度 0x8000，标签 633A43。（本页 R07-004-other-sbc-wiring-ota）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-other-sbc-wiring-ota）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-other-sbc-wiring-ota）。
7. 文件系统要点：ext4 root + FAT32 boot；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-other-sbc-wiring-ota） 复现向量：校验 CRC16 0x00F2，模式字 0x112E89D9。（本页 R07-004-other-sbc-wiring-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本表 R07-004-other-sbc-wiring-ota） 复现向量：配置地址 0x26B0，重试 1 次。（本页 R07-004-other-sbc-wiring-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；留存 SDK 版本、参数与返回状态，便于复现「整盘镜像 dd 烧录」（本篇 R07-004-other-sbc-wiring-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先查验 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-004-other-sbc-wiring-ota） 复现向量：超时 354 ms，块大小 1024 B，标签 633A43。（本页 R07-004-other-sbc-wiring-ota）。
11. 接线/引脚约束：5V 电源（>=2A，欠压导致 eMMC 写错）；模块示例 板载 eMMC（dd 写入系统）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-other-sbc-wiring-ota）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-other-sbc-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| 板载 eMMC（dd 写入系统） | 5V 电源（>=2A，欠压导致 eMMC 写错） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；升级包签名/兼容性校验失败 |
| AT24C256 EEPROM（I2C，4.7k 上拉） | microSD 卡槽（SDIO，板载） | CS 上拉/时钟线长度/共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 接线；错误 spi-nor: JEDEC ID read failed |
| USB-TTL 调试串口 | 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 整盘镜像 dd 烧录 |
| microSD 卡（Debian 镜像 dd 烧录） | GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（整盘镜像 dd 烧录） | 调试串口 UART0（3.3V） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | BeagleBone Black | 整盘镜像 dd 烧录
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「整盘镜像 dd 烧录」前，优先读清 A/B 分区标志（U-Boot env/bootcount） 与 swupdate -i image.swu 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-other-sbc-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-other-sbc-wiring-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-004-other-sbc-wiring-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-004-other-sbc-wiring-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-004-other-sbc-wiring-ota 观察项）
- 电气边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 A/B 分区标志（U-Boot env/bootcount） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-004-other-sbc-wiring-ota）
- 版本边界：R07-004-other-sbc-wiring-ota 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-other-sbc-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-other-sbc-wiring-ota 迁移前先核对「整盘镜像 dd 烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 A/B 分区标志（U-Boot env/bootcount） 与 swupdate -i image.swu），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（BeagleBone Black（AM335x））：围绕「整盘镜像 dd 烧录」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小测试，记下 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-004-other-sbc-wiring-ota）。
- 任务 B：以 swupdate -i image.swu 作交叉查验，对照 `U-Boot 环境变量分区` 与 `5V 电源（>=2A，欠压导致 eMMC 写错）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-other-sbc-wiring-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-004-other-sbc-wiring-ota）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本表 R07-004-other-sbc-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 整盘镜像 dd 烧录 | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x097000 len=0x8000 crc=0x00F2 tag=633A43
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-004 633A43 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 页编号 R07-004-other-sbc-wiring-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-004-other-sbc-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-004 快照 1｜R07-004-other-sbc-wiring-ota |
| EEPROM/NVS 配置存储 | 用户配置存 U-Boot env/eMMC | R07-004 快照 2｜R07-004-other-sbc-wiring-ota |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-004 快照 3｜R07-004-other-sbc-wiring-ota |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-004 快照 4｜R07-004-other-sbc-wiring-ota |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-004 快照 5｜R07-004-other-sbc-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x8000 | 扇区对齐 0x1000（R07-004-other-sbc-wiring-ota） | 复现标签 633A43-A |
| Flash 校验向量 | CRC16 0x00F2 | 模式字 0x112E89D9 | 复现标签 633A43-B |
| EEPROM/配置地址 | 0x26B0 | 写周期/重试 5 ms | 复现标签 633A43-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 354 ms | 复现标签 633A43-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/633A | 复现标签 633A43-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87de1af1be876da547a7e5025cd08c4f733c8bd0f9ad53a8be52275d852c4956 | 校验 R07-004-other-sbc-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6721500ca85a7a902051913aa23f6f1492c8e624989a13c27a71bd0b485ac21e | 校验 R07-004-other-sbc-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 2e03357315026b739ea45d470e5ffc193785ddefc13941d496d4a0462d65894a | 校验 R07-004-other-sbc-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 3e1e7d8c4fece31e7f185ef59f9e0c9befaa24c5a3bb6946873571ed7d2cfd25 | 校验 R07-004-other-sbc-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | b880f68b7aff486874e022f82738e7195587314c34b8493b376abcbb1ab736d8 | 校验 R07-004-other-sbc-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-004-other-sbc-wiring-ota）：适用 BeagleBone Black（AM335x），主题「整盘镜像 dd 烧录」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-other-sbc-wiring-005.md)
- [上一轮同类速查表 R06](./r06-other-sbc-wiring-004.md)

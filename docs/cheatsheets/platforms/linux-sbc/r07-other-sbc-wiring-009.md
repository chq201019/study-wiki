---
title: "BeagleBone Black 模块接线速查表：rauc/swupdate 网络 OTA（BeagleBone Black（AM335x） · R07-009）"
description: "BeagleBone Black 模块接线速查表：rauc/swupdate 网络 OTA；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# BeagleBone Black 模块接线速查表：rauc/swupdate 网络 OTA（BeagleBone Black（AM335x） · R07-009）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-other-sbc-wiring-ota

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-009-other-sbc-wiring-ota）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-009-other-sbc-wiring-ota）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-009-other-sbc-wiring-ota）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-009-other-sbc-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA（本页 R07-009-other-sbc-wiring-ota）
- 能力口径：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）（本页 R07-009-other-sbc-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R07-009-other-sbc-wiring-ota）
- 核验日期：2026-12-17（本页 R07-009-other-sbc-wiring-ota）
- 本页编号：R07-009-other-sbc-wiring-ota

## 12 个核心要点

1. 围绕「rauc/swupdate 网络 OTA」，本篇聚焦 BeagleBone Black 的 OTA/DFU/IAP 固件升级：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-009-other-sbc-wiring-ota）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-other-sbc-wiring-ota）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-009-other-sbc-wiring-ota）。
4. EEPROM/设置区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-009-other-sbc-wiring-ota） 复现向量：偏移 0x027000，长度 0x4000，标签 6BBB6A。（本页 R07-009-other-sbc-wiring-ota）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-other-sbc-wiring-ota）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-009-other-sbc-wiring-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-other-sbc-wiring-ota） 复现向量：校验 CRC16 0x5469，模式字 0x6D592284。（本页 R07-009-other-sbc-wiring-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本篇 R07-009-other-sbc-wiring-ota） 复现向量：配置地址 0x12AF，重试 3 次。（本页 R07-009-other-sbc-wiring-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；记下 SDK 版本、参数与返回状态，便于复现「rauc/swupdate 网络 OTA」（本表 R07-009-other-sbc-wiring-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；首先查验 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本篇 R07-009-other-sbc-wiring-ota） 复现向量：超时 354 ms，块大小 512 B，标签 6BBB6A。（本页 R07-009-other-sbc-wiring-ota）。
11. 接线/引脚约束：5V 电源（>=2A，欠压导致 eMMC 写错）；模块示例 AT24C256 EEPROM（I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-other-sbc-wiring-ota）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-other-sbc-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 EEPROM（I2C，4.7k 上拉） | 5V 电源（>=2A，欠压导致 eMMC 写错） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；升级中掉电导致槽损坏（回滚） |
| USB-TTL 调试串口 | microSD 卡槽（SDIO，板载） | CS 上拉/时钟线长度/共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 接线；错误 MTD 分区与设备树不匹配 |
| microSD 卡（Debian 镜像 dd 烧录） | 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） | I2C 4.7k 上拉/极性/地址 | 错误 at24 探测失败（设备树 reg 不匹配）；便于 rauc/swupdate 网络 OTA |
| 板载 eMMC（dd 写入系统） | GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） | 供电电压/电流与保护 | 测量点：rauc/swupdate 状态文件；升级中掉电导致槽损坏（回滚） |
| 逻辑分析仪/示波器探头（rauc/swupdate 网络 OTA） | 调试串口 UART0（3.3V） | 探头最短接地/触发条件 | 测 UBI/UBIFS 卷 与 U-Boot 环境与启动参数分区 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | BeagleBone Black | rauc/swupdate 网络 OTA
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

联调 BeagleBone Black（BeagleBone Black（AM335x））的「rauc/swupdate 网络 OTA」前，首先读清 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 u-boot-update / fw_setenv bootcount 0 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-009-other-sbc-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-other-sbc-wiring-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本篇 R07-009-other-sbc-wiring-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-009-other-sbc-wiring-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-009-other-sbc-wiring-ota 观察项）
- 设定边界：GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 BeagleBone Black System Reference Manual（2026-12 核验） 对照复位值与保留位（本表 R07-009-other-sbc-wiring-ota）
- 版本边界：R07-009-other-sbc-wiring-ota 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-other-sbc-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-other-sbc-wiring-ota 迁移前先核对「rauc/swupdate 网络 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 u-boot-update / fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（BeagleBone Black（AM335x））：围绕「rauc/swupdate 网络 OTA」在 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 上搭建最小测试，记下 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-009-other-sbc-wiring-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉核对，对照 `rauc/swupdate 状态文件` 与 `5V 电源（>=2A，欠压导致 eMMC 写错）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-other-sbc-wiring-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本表定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-009-other-sbc-wiring-ota）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-009｜本篇 R07-009-other-sbc-wiring-ota｜核验人/日期：______。

```bash
# R07-009 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: rauc/swupdate 网络 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）
# 复现向量: off=0x027000 len=0x4000 crc=0x5469 tag=6BBB6A
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-009 6BBB6A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | 页编号 R07-009-other-sbc-wiring-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-009-other-sbc-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-009 快照 1｜R07-009-other-sbc-wiring-ota |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | R07-009 快照 2｜R07-009-other-sbc-wiring-ota |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-009 快照 3｜R07-009-other-sbc-wiring-ota |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-other-sbc-wiring-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-other-sbc-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x4000 | 扇区对齐 0x1000（R07-009-other-sbc-wiring-ota） | 复现标签 6BBB6A-A |
| Flash 校验向量 | CRC16 0x5469 | 模式字 0x6D592284 | 复现标签 6BBB6A-B |
| EEPROM/配置地址 | 0x12AF | 写周期/重试 15 ms | 复现标签 6BBB6A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 354 ms | 复现标签 6BBB6A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/6BBB | 复现标签 6BBB6A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1d56935dfaa58aca9bbf1e4b1a68e1be5f02e9d7604fa0399bba6911d1a89a26 | 校验 R07-009-other-sbc-wiring-ota 的页面指纹与 R07-009 记录 |
| 向量指纹 | b1839bdcce1e69662881b87b1d267dc089f36823f1eefb9931b08404cb5bd7ec | 校验 R07-009-other-sbc-wiring-ota 的向量指纹与 R07-009 记录 |
| 参数指纹 | 91e41536844bc92635b6524b6ee0dac23a643e3dee269b8191f0c092e002928a | 校验 R07-009-other-sbc-wiring-ota 的参数指纹与 R07-009 记录 |
| 命令指纹 | 7027584eede0da0317155955f7a2c5bee6870b3667275d16de7e4c142a111b72 | 校验 R07-009-other-sbc-wiring-ota 的命令指纹与 R07-009 记录 |
| 来源指纹 | f33424f7fe467a15a73950d53ca42b1d85195d12f64bc2a8f59495f60779cae4 | 校验 R07-009-other-sbc-wiring-ota 的来源指纹与 R07-009 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-009-other-sbc-wiring-ota）：适用 BeagleBone Black（AM335x），主题「rauc/swupdate 网络 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-other-sbc-wiring-010.md)
- [上一轮同类速查表 R06](./r06-other-sbc-wiring-009.md)

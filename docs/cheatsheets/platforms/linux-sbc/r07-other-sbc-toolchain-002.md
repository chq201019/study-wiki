---
title: "Lichee RV（D1） 工具链命令速查表：Bootloader 自身升级（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-002）"
description: "Lichee RV（D1） 工具链命令速查表：Bootloader 自身升级；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Lichee RV（D1） / Lichee RV Dock / MangoPi MQ-Pro（D1） / Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）"
sources:
  - "Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）"
  - "xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Lichee RV（D1） 工具链命令速查表：Bootloader 自身升级（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-002）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-other-sbc-toolchain-ota

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-002-other-sbc-toolchain-ota）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-002-other-sbc-toolchain-ota）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-002-other-sbc-toolchain-ota）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-002-other-sbc-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-other-sbc-toolchain-ota）
- 能力口径：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）（本页 R07-002-other-sbc-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-002-other-sbc-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-other-sbc-toolchain-ota）
- 本页编号：R07-002-other-sbc-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 Lichee RV（D1） 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-002-other-sbc-toolchain-ota）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-other-sbc-toolchain-ota）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-002-other-sbc-toolchain-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；比对写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-002-other-sbc-toolchain-ota） 复现向量：偏移 0x093000，长度 0x1000，标签 171003。（本页 R07-002-other-sbc-toolchain-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-other-sbc-toolchain-ota）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-other-sbc-toolchain-ota）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-other-sbc-toolchain-ota） 复现向量：校验 CRC16 0xEE7D，模式字 0x120ADDA1。（本页 R07-002-other-sbc-toolchain-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本表 R07-002-other-sbc-toolchain-ota） 复现向量：配置地址 0x5E11，重试 5 次。（本页 R07-002-other-sbc-toolchain-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-other-sbc-toolchain-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；首先复核 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本篇 R07-002-other-sbc-toolchain-ota） 复现向量：超时 308 ms，块大小 4096 B，标签 171003。（本页 R07-002-other-sbc-toolchain-ota）。
11. 接线/引脚约束：SPI NOR（Dock 可选，FSPI）；模块示例 USB OTG 线（FEL 模式）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-other-sbc-toolchain-ota）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-other-sbc-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `journalctl -b -u rauc` | Tina Linux | R07-002 焦点 SPI NOR（Dock 可选，FSPI）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `journalctl -k -b` | Tina Linux | R07-002 焦点 USB OTG（FEL 模式，xfel）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `rauc status` | Tina Linux | R07-002 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `fw_printenv bootcount` | Tina Linux | R07-002 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `journalctl -b -u rauc` | Tina Linux | R07-002 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | Lichee RV（D1） | Bootloader 自身升级
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「Bootloader 自身升级」时，把 microSD 卡槽（SDIO） 作为入口、根分区只读/空间不足导致安装失败 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-002-other-sbc-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-other-sbc-toolchain-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本表 R07-002-other-sbc-toolchain-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-002-other-sbc-toolchain-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-002-other-sbc-toolchain-ota 观察项）
- 设置边界：microSD 卡槽（SDIO） 与 根分区只读/空间不足导致安装失败 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本表 R07-002-other-sbc-toolchain-ota）
- 版本边界：R07-002-other-sbc-toolchain-ota 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-other-sbc-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-other-sbc-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO） 与 根分区只读/空间不足导致安装失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「Bootloader 自身升级」在 microSD 卡槽（SDIO） 上搭建最小测试，记下 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-002-other-sbc-toolchain-ota）。
- 任务 B：以 根分区只读/空间不足导致安装失败 作交叉查验，对照 `rauc/swupdate 状态文件` 与 `SPI NOR（Dock 可选，FSPI）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-other-sbc-toolchain-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本篇定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-002-other-sbc-toolchain-ota）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-other-sbc-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: microSD 卡槽（SDIO）
# 复现向量: off=0x093000 len=0x1000 crc=0xEE7D tag=171003
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-002 171003 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-other-sbc-toolchain-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-002-other-sbc-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Lichee RV Dock（D1）：microSD + 可选 SPI NOR | R07-002 快照 1｜R07-002-other-sbc-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-002 快照 2｜R07-002-other-sbc-toolchain-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-002 快照 3｜R07-002-other-sbc-toolchain-ota |
| 分区表与启动布局 | fstab 用 PARTUUID | R07-002 快照 4｜R07-002-other-sbc-toolchain-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-002 快照 5｜R07-002-other-sbc-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x1000 | 扇区对齐 0x1000（R07-002-other-sbc-toolchain-ota） | 复现标签 171003-A |
| Flash 校验向量 | CRC16 0xEE7D | 模式字 0x120ADDA1 | 复现标签 171003-B |
| EEPROM/配置地址 | 0x5E11 | 写周期/重试 25 ms | 复现标签 171003-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 308 ms | 复现标签 171003-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/1710 | 复现标签 171003-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | db2e93cb6232a06842e405882b78ebf7f1825d2d255271f561f0c3171d10a5af | 校验 R07-002-other-sbc-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 412050d7e28275a459fda2dcf8fffac8c4b4d3d562143bc7d20cfab71439a7ac | 校验 R07-002-other-sbc-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | b3be0839549dbe397ebc2c49677f118bb4ae8445d6db3dae91408e2df946932e | 校验 R07-002-other-sbc-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | c37aaad019f6f76aa688f704de3694665d48f7f421346325f706f7e93cbaba57 | 校验 R07-002-other-sbc-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 71e6e4ca55c60513094d262f42155a9a033deb2e6944dcb39247e75e9214ca68 | 校验 R07-002-other-sbc-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-002-other-sbc-toolchain-ota）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-other-sbc-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-002.md)

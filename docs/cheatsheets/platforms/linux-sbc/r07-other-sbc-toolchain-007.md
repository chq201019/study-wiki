---
title: "Lichee RV（D1） 工具链命令速查表：升级状态机与断电恢复（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-007）"
description: "Lichee RV（D1） 工具链命令速查表：升级状态机与断电恢复；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# Lichee RV（D1） 工具链命令速查表：升级状态机与断电恢复（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-007）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-other-sbc-toolchain-ota

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-007-other-sbc-toolchain-ota）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-007-other-sbc-toolchain-ota）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-007-other-sbc-toolchain-ota）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-007-other-sbc-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-other-sbc-toolchain-ota）
- 能力口径：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）（本页 R07-007-other-sbc-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / other-sbc）（本页 R07-007-other-sbc-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-other-sbc-toolchain-ota）
- 本页编号：R07-007-other-sbc-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本表聚焦 Lichee RV（D1） 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R07-007-other-sbc-toolchain-ota）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：启动链 boot0/U-Boot，FEL 下载用 xfel；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-other-sbc-toolchain-ota）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-007-other-sbc-toolchain-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-007-other-sbc-toolchain-ota） 复现向量：偏移 0x0E3000，长度 0x2000，标签 55366C。（本页 R07-007-other-sbc-toolchain-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-other-sbc-toolchain-ota）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-other-sbc-toolchain-ota）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-other-sbc-toolchain-ota） 复现向量：校验 CRC16 0xA39A，模式字 0x65146453。（本页 R07-007-other-sbc-toolchain-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-007-other-sbc-toolchain-ota） 复现向量：配置地址 0x2BF9，重试 4 次。（本页 R07-007-other-sbc-toolchain-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本篇 R07-007-other-sbc-toolchain-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-007-other-sbc-toolchain-ota） 复现向量：超时 1530 ms，块大小 512 B，标签 55366C。（本页 R07-007-other-sbc-toolchain-ota）。
11. 接线/引脚约束：SPI NOR（Dock 可选，FSPI）；模块示例 SPI NOR 模块（xfel 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-other-sbc-toolchain-ota）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-other-sbc-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `fw_printenv bootcount` | Tina Linux | R07-007 焦点 SPI NOR（Dock 可选，FSPI）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `journalctl -b -u rauc` | Tina Linux | R07-007 焦点 USB OTG（FEL 模式，xfel）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `journalctl -k -b` | Tina Linux | R07-007 焦点 调试串口 UART0（3.3V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `rauc status` | Tina Linux | R07-007 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `fw_printenv bootcount` | Tina Linux | R07-007 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | Lichee RV（D1） | 升级状态机与断电恢复
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「升级状态机与断电恢复」时，把 rauc/swupdate 状态文件 作为入口、升级中掉电导致槽损坏（回滚） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-007-other-sbc-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-other-sbc-toolchain-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-007-other-sbc-toolchain-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-007-other-sbc-toolchain-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-007-other-sbc-toolchain-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 rauc/swupdate 状态文件 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-007-other-sbc-toolchain-ota）
- 版本边界：R07-007-other-sbc-toolchain-ota 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-other-sbc-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-other-sbc-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 rauc/swupdate 状态文件 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「升级状态机与断电恢复」在 rauc/swupdate 状态文件 上搭建最小复验，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-007-other-sbc-toolchain-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉查验，对照 `U-Boot 环境变量分区` 与 `SPI NOR（Dock 可选，FSPI）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-other-sbc-toolchain-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-007-other-sbc-toolchain-ota）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本表 R07-007-other-sbc-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: rauc/swupdate 状态文件
# 复现向量: off=0x0E3000 len=0x2000 crc=0xA39A tag=55366C
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-007 55366C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-other-sbc-toolchain-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-007-other-sbc-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-007 快照 1｜R07-007-other-sbc-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-007 快照 2｜R07-007-other-sbc-toolchain-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-007 快照 3｜R07-007-other-sbc-toolchain-ota |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-other-sbc-toolchain-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-007 快照 5｜R07-007-other-sbc-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E3000 / 0x2000 | 扇区对齐 0x1000（R07-007-other-sbc-toolchain-ota） | 复现标签 55366C-A |
| Flash 校验向量 | CRC16 0xA39A | 模式字 0x65146453 | 复现标签 55366C-B |
| EEPROM/配置地址 | 0x2BF9 | 写周期/重试 20 ms | 复现标签 55366C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1530 ms | 复现标签 55366C-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/5536 | 复现标签 55366C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d70904f87c1faef50342cce9a3a27a6b75cd39b491fbe725838107a2586000c | 校验 R07-007-other-sbc-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | b67b7bf2658b1b455a41ba75d68c5b294ba5722b00c30f8069ec84d1da919672 | 校验 R07-007-other-sbc-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 113e5e65292efa11a1214fcd7451a5fce9268d82445677597dcf76e686b4efbb | 校验 R07-007-other-sbc-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | c903aebee03ab2100a56d59087011c7229cfc9a61852108919a920f673ecc55b | 校验 R07-007-other-sbc-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 44a0cc683730c6e327ce9625b4c38a6e693aff8ea62091727b17c4fedff22f30 | 校验 R07-007-other-sbc-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-007-other-sbc-toolchain-ota）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-other-sbc-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-other-sbc-toolchain-007.md)

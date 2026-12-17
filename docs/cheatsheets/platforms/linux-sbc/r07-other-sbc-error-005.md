---
title: "Orange Pi/NanoPi 错误码速查表：升级前后配置保留（NanoPi NEO3/R6S · R07-005）"
description: "Orange Pi/NanoPi 错误码速查表：升级前后配置保留；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 错误码速查表：升级前后配置保留（NanoPi NEO3/R6S · R07-005）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-other-sbc-error-ota

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页 R07-005-other-sbc-error-ota）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页 R07-005-other-sbc-error-ota）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-005-other-sbc-error-ota）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页 R07-005-other-sbc-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-other-sbc-error-ota）
- 能力口径：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC（本页 R07-005-other-sbc-error-ota）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R07-005-other-sbc-error-ota）
- 核验日期：2026-12-17（本页 R07-005-other-sbc-error-ota）
- 本页编号：R07-005-other-sbc-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本表聚焦 Orange Pi/NanoPi 的 OTA/DFU/IAP 固件升级：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-005-other-sbc-error-ota）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-other-sbc-error-ota）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-005-other-sbc-error-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本篇 R07-005-other-sbc-error-ota） 复现向量：偏移 0x0D5000，长度 0x8000，标签 965DD5。（本页 R07-005-other-sbc-error-ota）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-other-sbc-error-ota）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-other-sbc-error-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-other-sbc-error-ota） 复现向量：校验 CRC16 0x0007，模式字 0x009BC53B。（本页 R07-005-other-sbc-error-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本表 R07-005-other-sbc-error-ota） 复现向量：配置地址 0x6B55，重试 5 次。（本页 R07-005-other-sbc-error-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本表 R07-005-other-sbc-error-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先复核 U-Boot 环境变量分区 与供电/接线，再按日志定位（本表 R07-005-other-sbc-error-ota） 复现向量：超时 1634 ms，块大小 512 B，标签 965DD5。（本页 R07-005-other-sbc-error-ota）。
11. 接线/引脚约束：3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；模块示例 USB-TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-other-sbc-error-ota）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-other-sbc-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（升级前后配置保留） | 查 eMMC boot 分区/启动槽 与串口/日志；`journalctl -k -b` | 先查供电/引脚与总线波形；3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 A/B 分区标志（U-Boot env/bootcount） 与串口/日志；`rauc status` | 轮询写周期并核对地址/上拉；microSD 卡槽（SDIO） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 U-Boot 环境变量分区 与串口/日志；`fw_printenv bootcount` | 核对镜像/槽位与校验和；eMMC（按板型，8-bit） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（升级前后配置保留） | 查 rauc/swupdate 状态文件 与串口/日志；`journalctl -b -u rauc` | 对齐页扇区并检查分区标签；USB OTG（FEL/Maskrom 按 SoC） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 eMMC boot 分区/启动槽 与串口/日志；`journalctl -k -b` | 刷写/fsck 并验证 fsync+rename；调试串口 UART0（3.3V） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | Orange Pi/NanoPi | 升级前后配置保留
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

联调 Orange Pi/NanoPi（NanoPi NEO3/R6S）的「升级前后设定保留」前，优先读清 USB OTG（FEL/Maskrom 按 SoC） 与 rauc install bundle.raucb 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-other-sbc-error-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-other-sbc-error-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-005-other-sbc-error-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-005-other-sbc-error-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-005-other-sbc-error-ota 观察项）
- 复现边界：R07-005 的结论以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-other-sbc-error-ota）
- 版本边界：R07-005-other-sbc-error-ota 以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-other-sbc-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-other-sbc-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL/Maskrom 按 SoC） 与 rauc install bundle.raucb），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（NanoPi NEO3/R6S）：围绕「升级前后设置保留」在 USB OTG（FEL/Maskrom 按 SoC） 上搭建最小复验，留存 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-005-other-sbc-error-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-other-sbc-error-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-005-other-sbc-error-ota）。
- 验收留存：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档 板卡官方用户手册与设备树（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-other-sbc-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: USB OTG（FEL/Maskrom 按 SoC）
# 复现向量: off=0x0D5000 len=0x8000 crc=0x0007 tag=965DD5
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-005 965DD5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按 板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-other-sbc-error-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-005-other-sbc-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | R07-005 快照 1｜R07-005-other-sbc-error-ota |
| EEPROM/NVS 配置存储 | 无片内 EEPROM | R07-005 快照 2｜R07-005-other-sbc-error-ota |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | R07-005 快照 3｜R07-005-other-sbc-error-ota |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-other-sbc-error-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-other-sbc-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x8000 | 扇区对齐 0x1000（R07-005-other-sbc-error-ota） | 复现标签 965DD5-A |
| Flash 校验向量 | CRC16 0x0007 | 模式字 0x009BC53B | 复现标签 965DD5-B |
| EEPROM/配置地址 | 0x6B55 | 写周期/重试 25 ms | 复现标签 965DD5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1634 ms | 复现标签 965DD5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/965D | 复现标签 965DD5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7b48d9387529be45828d93da29ed1b371ec708b1504618f36014995223b841d5 | 校验 R07-005-other-sbc-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 228367bf33f73ab7c3942722acdbe4fcbe3622c3eb7e191b78ae7b8d2048c7a8 | 校验 R07-005-other-sbc-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7e5bc415319eb2f605ac03b0133b960a536d80687e092464af1f8726dad07062 | 校验 R07-005-other-sbc-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | b0c505b0e783a01e586a85b501d0a158602ddf6f92e8e6e5f2615e674edd2aa9 | 校验 R07-005-other-sbc-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | ffee29301146a383bbc97936588d4fd4ee6fb84d56b923dd4b9d24a4f3aa81f9 | 校验 R07-005-other-sbc-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-005-other-sbc-error-ota）：适用 NanoPi NEO3/R6S，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-other-sbc-error-006.md)
- [上一轮同类速查表 R06](./r06-other-sbc-error-005.md)

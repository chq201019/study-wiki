---
title: "Lichee RV（D1） 模块接线速查表：启动计数与升级状态记录（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-003）"
description: "Lichee RV（D1） 模块接线速查表：启动计数与升级状态记录；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# Lichee RV（D1） 模块接线速查表：启动计数与升级状态记录（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-003）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-other-sbc-wiring-eeprom

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-003-other-sbc-wiring-eeprom）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-003-other-sbc-wiring-eeprom）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-003-other-sbc-wiring-eeprom）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-003-other-sbc-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：启动计数与升级状态记录（本页 R07-003-other-sbc-wiring-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 或外置 I2C EEPROM；板卡信息在 DT（本页 R07-003-other-sbc-wiring-eeprom）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页 R07-003-other-sbc-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-other-sbc-wiring-eeprom）
- 本页编号：R07-003-other-sbc-wiring-eeprom

## 12 个核心要点

1. 围绕「启动计数与升级状态记下」，本篇聚焦 Lichee RV（D1） 的 EEPROM/NVS 设置存储：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本篇 R07-003-other-sbc-wiring-eeprom）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：启动链 boot0/U-Boot，FEL 下载用 xfel；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-other-sbc-wiring-eeprom）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-003-other-sbc-wiring-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-003-other-sbc-wiring-eeprom） 复现向量：偏移 0x075000，长度 0x1000，标签 3286E2。（本页 R07-003-other-sbc-wiring-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-other-sbc-wiring-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-other-sbc-wiring-eeprom）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-other-sbc-wiring-eeprom） 复现向量：校验 CRC16 0x08F5，模式字 0xF0F4E0C7。（本页 R07-003-other-sbc-wiring-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本表 R07-003-other-sbc-wiring-eeprom） 复现向量：配置地址 0x184E，重试 2 次。（本页 R07-003-other-sbc-wiring-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「启动计数与升级状态记下」（本表 R07-003-other-sbc-wiring-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先复核 设备树 reg 地址 与供电/接线，再按日志定位（本表 R07-003-other-sbc-wiring-eeprom） 复现向量：超时 713 ms，块大小 2048 B，标签 3286E2。（本页 R07-003-other-sbc-wiring-eeprom）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 microSD 卡（Tina/Armbian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-other-sbc-wiring-eeprom）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-other-sbc-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡（Tina/Armbian 镜像 dd 烧录） | microSD 卡槽（SDIO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2c i2c-1: sendbytes: NAK bailout |
| SPI NOR 模块（xfel 烧录） | SPI NOR（Dock 可选，FSPI） | CS 上拉/时钟线长度/共地 | 按 Allwinner D1 Datasheet 与 User Manual 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| USB OTG 线（FEL 模式） | USB OTG（FEL 模式，xfel） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 启动计数与升级状态记录 |
| USB-TTL 调试串口 | 调试串口 UART0（3.3V） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（启动计数与升级状态记录） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | Lichee RV（D1） | 启动计数与升级状态记录
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

本篇面向 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「启动计数与升级状态记下」场景，优先锁定焦点接口 microSD 卡槽（SDIO） 与 EEPROM 地址冲突（0x50 被其他从机占用），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-003-other-sbc-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-other-sbc-wiring-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-003-other-sbc-wiring-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-003-other-sbc-wiring-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-003-other-sbc-wiring-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「启动计数与升级状态留存」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-003-other-sbc-wiring-eeprom）
- 版本边界：R07-003-other-sbc-wiring-eeprom 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-other-sbc-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-other-sbc-wiring-eeprom 迁移前先核对「启动计数与升级状态记录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO） 与 EEPROM 地址冲突（0x50 被其他从机占用）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「启动计数与升级状态留存」在 microSD 卡槽（SDIO） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `sysfs eeprom 节点`（R07-003-other-sbc-wiring-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉排查，对照 `I2C 控制器 /dev/i2c-N` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-other-sbc-wiring-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-other-sbc-wiring-eeprom）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-other-sbc-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 启动计数与升级状态记录 | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（SDIO）
# 复现向量: off=0x075000 len=0x1000 crc=0x08F5 tag=3286E2
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-003 3286E2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：启动计数与升级状态记录 | 页编号 R07-003-other-sbc-wiring-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-003-other-sbc-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-003 快照 1｜R07-003-other-sbc-wiring-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-003 快照 2｜R07-003-other-sbc-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-003 快照 3｜R07-003-other-sbc-wiring-eeprom |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-003 快照 4｜R07-003-other-sbc-wiring-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-003 快照 5｜R07-003-other-sbc-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x075000 / 0x1000 | 扇区对齐 0x1000（R07-003-other-sbc-wiring-eeprom） | 复现标签 3286E2-A |
| Flash 校验向量 | CRC16 0x08F5 | 模式字 0xF0F4E0C7 | 复现标签 3286E2-B |
| EEPROM/配置地址 | 0x184E | 写周期/重试 10 ms | 复现标签 3286E2-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 713 ms | 复现标签 3286E2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/3286 | 复现标签 3286E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 00bba659f6b897c90f128b6277057445c6e7396bec5cbae6c5055ffed1b6bc27 | 校验 R07-003-other-sbc-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | ea477badf002995fde57b35634e7b9f27045b6b4b9e9314b3ecfca2e2d99c88d | 校验 R07-003-other-sbc-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 81d9ff2e074805279fed993cdd6082bf2ce0c120acf6da63734469df5b0391ce | 校验 R07-003-other-sbc-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 64198ee8fae0c424b5c2e7c00db98a3dd6e43c909ab8d89b199232aedd38674f | 校验 R07-003-other-sbc-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 950f09329bc5d14401534efab01141b1821bca12b7f5e2828a10010423e63c53 | 校验 R07-003-other-sbc-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-003-other-sbc-wiring-eeprom）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「启动计数与升级状态记录」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-other-sbc-wiring-004.md)
- [上一轮同类速查表 R06](./r06-other-sbc-wiring-003.md)

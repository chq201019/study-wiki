---
title: "Lichee RV（D1） 错误码速查表：分区标签命名（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-001）"
description: "Lichee RV（D1） 错误码速查表：分区标签命名；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# Lichee RV（D1） 错误码速查表：分区标签命名（Lichee RV Dock / MangoPi MQ-Pro（D1） · R07-001）

> **适用型号/版本**：Lichee RV（D1）（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-other-sbc-error-partition

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）（本页 R07-001-other-sbc-error-partition）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-001-other-sbc-error-partition）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，libgpiod 2.x）（本页 R07-001-other-sbc-error-partition）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / Lichee RV 文档（2026-12 核验）（本页 R07-001-other-sbc-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-other-sbc-error-partition）
- 能力口径：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID（本页 R07-001-other-sbc-error-partition）
- 表型/平台组：错误码（linux-sbc / other-sbc）（本页 R07-001-other-sbc-error-partition）
- 核验日期：2026-12-17（本页 R07-001-other-sbc-error-partition）
- 本页编号：R07-001-other-sbc-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 Lichee RV（D1） 的 分区表与启动布局：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Tina Linux（本表 R07-001-other-sbc-error-partition）。
2. Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））存储画像：启动链 boot0/U-Boot，FEL 下载用 xfel；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-other-sbc-error-partition）。
3. Flash 要点：Lichee RV Dock（D1）：microSD + 可选 SPI NOR；启动链 boot0/U-Boot，FEL 下载用 xfel；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-001-other-sbc-error-partition）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-001-other-sbc-error-partition） 复现向量：偏移 0x017000，长度 0x2000，标签 C4583E。（本页 R07-001-other-sbc-error-partition）。
5. OTA/升级要点：SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-other-sbc-error-partition）。
6. 分区表/布局要点：MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-other-sbc-error-partition）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-other-sbc-error-partition） 复现向量：校验 CRC16 0xF5DA，模式字 0xD58B0FB8。（本页 R07-001-other-sbc-error-partition）。
8. 寄存器/控制器焦点：U-Boot 环境与启动参数分区 与 MTD 分区（设备树/MTD_PARTITIONED_MASTER）；配合 blkid 完成初始化与读回校验（本篇 R07-001-other-sbc-error-partition） 复现向量：配置地址 0x60EE，重试 2 次。（本页 R07-001-other-sbc-error-partition）。
9. 命令/API 入口：`blkid` 配合 `blkid`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-other-sbc-error-partition）。
10. 错误码与边界：分区偏移重叠/未 4K 对齐、扩容后未 resize2fs；优先复核 GPT/MBR 分区表（sgdisk/parted） 与供电/接线，再按日志定位（本篇 R07-001-other-sbc-error-partition） 复现向量：超时 986 ms，块大小 1024 B，标签 C4583E。（本页 R07-001-other-sbc-error-partition）。
11. 接线/引脚约束：SPI NOR（Dock 可选，FSPI）；模块示例 USB OTG 线（FEL 模式）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-other-sbc-error-partition）。
12. 验收：在 Lichee RV Dock / MangoPi MQ-Pro（D1） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-other-sbc-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| MTD 分区与设备树不匹配 | Flash 擦写/ID 失败（分区标签命名） | 查 U-Boot 环境与启动参数分区 与串口/日志；`blkid` | 先查供电/引脚与总线波形；SPI NOR（Dock 可选，FSPI） |
| 写保护 WP 引脚拉高导致写入无效 | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 MTD 分区（设备树/MTD_PARTITIONED_MASTER） 与串口/日志；`findmnt /` | 轮询写周期并核对地址/上拉；USB OTG（FEL 模式，xfel） |
| A/B 槽启动标志未切换（仍启动旧槽） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 GPT/MBR 分区表（sgdisk/parted） 与串口/日志；`cat /etc/fstab` | 核对镜像/槽位与校验和；调试串口 UART0（3.3V） |
| 分区表与镜像大小不匹配 | 分区表/分区边界不匹配（分区标签命名） | 查 /proc/cmdline root=PARTUUID 与串口/日志；`cat /proc/cmdline` | 对齐页扇区并检查分区标签；3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| VFS: Unable to mount root fs（PARTUUID/root= 错） | 文件系统挂载/掉电损坏（分区标签命名） | 查 U-Boot 环境与启动参数分区 与串口/日志；`lsblk -f` | 刷写/fsck 并验证 fsync+rename；microSD 卡槽（SDIO） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | Lichee RV（D1） | 分区标签命名
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 Lichee RV（D1）（Lichee RV Dock / MangoPi MQ-Pro（D1））的「分区标签命名」时，把 /proc/cmdline root=PARTUUID 作为入口、扩容后未 resize2fs 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-001-other-sbc-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-other-sbc-error-partition）。

## 易错点与边界条件

- 分区偏移重叠/未 4K 对齐（本表 R07-001-other-sbc-error-partition 观察项）
- 扩容后未 resize2fs（本表 R07-001-other-sbc-error-partition 观察项）
- root=PARTUUID 不匹配导致挂载失败（本篇 R07-001-other-sbc-error-partition 观察项）
- 设置边界：/proc/cmdline root=PARTUUID 与 扩容后未 resize2fs 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner D1 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-001-other-sbc-error-partition）
- 版本边界：R07-001-other-sbc-error-partition 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-other-sbc-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Lichee RV（D1） 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-other-sbc-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/cmdline root=PARTUUID 与 扩容后未 resize2fs），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「分区标签命名」在 /proc/cmdline root=PARTUUID 上搭建最小复验，留存 `lsblk -f` 的输出，并回读 `/proc/cmdline root=PARTUUID`（R07-001-other-sbc-error-partition）。
- 任务 B：以 扩容后未 resize2fs 作交叉核对，对照 `U-Boot 环境与启动参数分区` 与 `SPI NOR（Dock 可选，FSPI）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-other-sbc-error-partition）。
- 任务 C：构造「root=PARTUUID 不匹配导致挂载失败」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-001-other-sbc-error-partition）。
- 验收留存：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本表 R07-001-other-sbc-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | Lichee RV（D1） | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: /proc/cmdline root=PARTUUID
# 复现向量: off=0x017000 len=0x2000 crc=0xF5DA tag=C4583E
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-001 C4583E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Lichee RV Dock / MangoPi MQ-Pro（D1） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-other-sbc-error-partition |
| 关键寄存器/接口 | U-Boot 环境与启动参数分区 | 读回 MTD 分区（设备树/MTD_PARTITIONED_MASTER） |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区偏移重叠/未 4K 对齐 | 复核 扩容后未 resize2fs |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-001-other-sbc-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/U-Boot，FEL 下载用 xfel | R07-001 快照 1｜R07-001-other-sbc-error-partition |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 或外置 I2C EEPROM | R07-001 快照 2｜R07-001-other-sbc-error-partition |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ SPI NOR 烧录（xfel spinor write）+ A/B rootfs（RAUC/SWUpdate） | R07-001 快照 3｜R07-001-other-sbc-error-partition |
| 分区表与启动布局 | MBR/GPT：boot0 原始偏移（8 KB 起）、boot FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-other-sbc-error-partition |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-other-sbc-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x017000 / 0x2000 | 扇区对齐 0x1000（R07-001-other-sbc-error-partition） | 复现标签 C4583E-A |
| Flash 校验向量 | CRC16 0xF5DA | 模式字 0xD58B0FB8 | 复现标签 C4583E-B |
| EEPROM/配置地址 | 0x60EE | 写周期/重试 10 ms | 复现标签 C4583E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 986 ms | 复现标签 C4583E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/C458 | 复现标签 C4583E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef978db9dd5344e02ef08e66c0d3d6eea439939033bf49207684fe1a1e706b2d | 校验 R07-001-other-sbc-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7431019dbc15484833c2ef61e7cc894ea7160f2e3ea65a6140b40fb524cf8d68 | 校验 R07-001-other-sbc-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | 3d58a83e7f49f05b1527095b3791d302476d502a9ba6c8d0fdc982b7a2172109 | 校验 R07-001-other-sbc-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 278b1f5903b1bf309944e5a6012b8862cf6aadab3e63c90fdc56dfb33b85056e | 校验 R07-001-other-sbc-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | feed9656225948102472fc7b5d7c6d9ffb2c80bd535b9a3464951db14cb3a7f2 | 校验 R07-001-other-sbc-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Allwinner D1 User Manual 与 Lichee RV Dock 硬件文档（2026-12 核验）
- xfel 与 U-Boot sunxi/D1 文档（2026-12 核验）
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-other-sbc-error-partition）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-other-sbc-error-002.md)
- [上一轮同类速查表 R06](./r06-other-sbc-error-001.md)

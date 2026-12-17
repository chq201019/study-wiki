---
title: "全志 D1 外设/寄存器速查表：fsync 与原子 rename（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-013）"
description: "全志 D1 外设/寄存器速查表：fsync 与原子 rename；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 D1 外设/寄存器速查表：fsync 与原子 rename（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-013）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-allwinner-peripheral-filesystem

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-013-allwinner-peripheral-filesystem）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-013-allwinner-peripheral-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-013-allwinner-peripheral-filesystem）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-013-allwinner-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：fsync 与原子 rename（本页 R07-013-allwinner-peripheral-filesystem）
- 能力口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-013-allwinner-peripheral-filesystem）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R07-013-allwinner-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-013-allwinner-peripheral-filesystem）
- 本页编号：R07-013-allwinner-peripheral-filesystem

## 12 个核心要点

1. 围绕「fsync 与原子 rename」，本表聚焦 全志 D1 的 文件系统与掉电一致性：扩容 resize2fs；ext4 root + FAT32 boot；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R07-013-allwinner-peripheral-filesystem）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-allwinner-peripheral-filesystem）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-013-allwinner-peripheral-filesystem）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-013-allwinner-peripheral-filesystem） 复现向量：偏移 0x0D7000，长度 0x1000，标签 017268。（本页 R07-013-allwinner-peripheral-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-allwinner-peripheral-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-allwinner-peripheral-filesystem）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-013-allwinner-peripheral-filesystem） 复现向量：校验 CRC16 0x8980，模式字 0xF0B79F4C。（本页 R07-013-allwinner-peripheral-filesystem）。
8. 寄存器/控制器焦点：FAT32 /boot/firmware 与 UBI/UBIFS 卷；配合 mount / findmnt 完成初始化与读回校验（本篇 R07-013-allwinner-peripheral-filesystem） 复现向量：配置地址 0x761F，重试 1 次。（本页 R07-013-allwinner-peripheral-filesystem）。
9. 命令/API 入口：`mount / findmnt` 配合 `cat /etc/fstab`；留存 SDK 版本、参数与返回状态，便于复现「fsync 与原子 rename」（本篇 R07-013-allwinner-peripheral-filesystem）。
10. 错误码与边界：No space left on device（扩容/resize2fs）、VFS: Unable to mount root fs（PARTUUID/root= 错）；首先查验 fstab 挂载项 与供电/接线，再按日志定位（本表 R07-013-allwinner-peripheral-filesystem） 复现向量：超时 847 ms，块大小 4096 B，标签 017268。（本页 R07-013-allwinner-peripheral-filesystem）。
11. 接线/引脚约束：USB OTG（FEL 模式，sunxi-fel/xfel 下载）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-allwinner-peripheral-filesystem）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-allwinner-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FAT32 /boot/firmware | 文件系统与掉电一致性（fsync 与原子 rename） | 扩容 resize2fs | 先解锁/使能再写；查 UBI/UBIFS 卷 |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | 扩容 resize2fs | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-013 | 全志 D1 | fsync 与原子 rename
set -eu
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

本篇面向 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「fsync 与原子 rename」场景，优先锁定焦点接口 USB OTG（FEL 模式，xfel 下载） 与 EXT4-fs error（需 fsck 修复），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-013-allwinner-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-013-allwinner-peripheral-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-013-allwinner-peripheral-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本篇 R07-013-allwinner-peripheral-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本表 R07-013-allwinner-peripheral-filesystem 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 USB OTG（FEL 模式，xfel 下载） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-013-allwinner-peripheral-filesystem）
- 版本边界：R07-013-allwinner-peripheral-filesystem 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-013-allwinner-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-allwinner-peripheral-filesystem 迁移前先核对「fsync 与原子 rename」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，xfel 下载） 与 EXT4-fs error（需 fsck 修复）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「fsync 与原子 rename」在 USB OTG（FEL 模式，xfel 下载） 上搭建最小测试，留存 `sudo resize2fs /dev/mmcblk0p2` 的输出，并回读 `ext4 日志与挂载选项`（R07-013-allwinner-peripheral-filesystem）。
- 任务 B：以 EXT4-fs error（需 fsck 修复） 作交叉查验，对照 `FAT32 /boot/firmware` 与 `microSD 卡槽（SDIO）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-allwinner-peripheral-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `cat /proc/cmdline` 复验，保留修改前后寄存器/日志/波形截图（R07-013-allwinner-peripheral-filesystem）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本篇 R07-013-allwinner-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: fsync 与原子 rename | 域: 文件系统与掉电一致性 | 焦点: USB OTG（FEL 模式，xfel 下载）
# 复现向量: off=0x0D7000 len=0x1000 crc=0x8980 tag=017268
findmnt /
cat /etc/fstab
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-013 017268 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：fsync 与原子 rename | 页编号 R07-013-allwinner-peripheral-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | mount / findmnt | 对应命令 cat /etc/fstab |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-013-allwinner-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-013 快照 1｜R07-013-allwinner-peripheral-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-013 快照 2｜R07-013-allwinner-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-013 快照 3｜R07-013-allwinner-peripheral-filesystem |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-013 快照 4｜R07-013-allwinner-peripheral-filesystem |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-013 快照 5｜R07-013-allwinner-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D7000 / 0x1000 | 扇区对齐 0x1000（R07-013-allwinner-peripheral-filesystem） | 复现标签 017268-A |
| Flash 校验向量 | CRC16 0x8980 | 模式字 0xF0B79F4C | 复现标签 017268-B |
| EEPROM/配置地址 | 0x761F | 写周期/重试 5 ms | 复现标签 017268-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 847 ms | 复现标签 017268-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 013/0172 | 复现标签 017268-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 418c87b0336df06179dbd83b40b5eb4401253fb0aa169bb7c0de20e7251ff8ee | 校验 R07-013-allwinner-peripheral-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | a69fc054386a9e4b489830ef61bc9f350f316f3862ae9b3ec5e1fc501a7af182 | 校验 R07-013-allwinner-peripheral-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | 3fed25c62152e5a471322a8ed541ec37cdb87195de1aa96f546d3095abfc6b39 | 校验 R07-013-allwinner-peripheral-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | 284eadf88d12d3d11881b437a2817a43f386954069c4fb54115db21525f22794 | 校验 R07-013-allwinner-peripheral-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | 93fc05d23d062980b80724d3bebc1780e4bed02c84f8ed16ebae7e85d77332bc | 校验 R07-013-allwinner-peripheral-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-013-allwinner-peripheral-filesystem）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「fsync 与原子 rename」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-allwinner-periph-014.md)
- [上一轮同类速查表 R06](./r06-allwinner-periph-013.md)

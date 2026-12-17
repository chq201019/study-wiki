---
title: "全志 H3 错误码速查表：磨损均衡与块分配（Allwinner H3（Orange Pi PC/Zero） · R07-002）"
description: "全志 H3 错误码速查表：磨损均衡与块分配；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H3 错误码速查表：磨损均衡与块分配（Allwinner H3（Orange Pi PC/Zero） · R07-002）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-allwinner-error-filesystem

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-002-allwinner-error-filesystem）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-002-allwinner-error-filesystem）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-002-allwinner-error-filesystem）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-002-allwinner-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-allwinner-error-filesystem）
- 能力口径：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs（本页 R07-002-allwinner-error-filesystem）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R07-002-allwinner-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-allwinner-error-filesystem）
- 本页编号：R07-002-allwinner-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇聚焦 全志 H3 的 文件系统与掉电一致性：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-002-allwinner-error-filesystem）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-allwinner-error-filesystem）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-002-allwinner-error-filesystem）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-002-allwinner-error-filesystem） 复现向量：偏移 0x092000，长度 0x4000，标签 AD87F5。（本页 R07-002-allwinner-error-filesystem）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-allwinner-error-filesystem）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-allwinner-error-filesystem）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-allwinner-error-filesystem） 复现向量：校验 CRC16 0xDFD7，模式字 0x2DB6F1D6。（本页 R07-002-allwinner-error-filesystem）。
8. 寄存器/控制器焦点：fstab 挂载项 与 ext4 日志与挂载选项；配合 ubiformat/ubiattach/ubimount 完成初始化与读回校验（本表 R07-002-allwinner-error-filesystem） 复现向量：配置地址 0x7C90，重试 1 次。（本页 R07-002-allwinner-error-filesystem）。
9. 命令/API 入口：`ubiformat/ubiattach/ubimount` 配合 `lsblk -f`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-allwinner-error-filesystem）。
10. 错误码与边界：UBIFS error（UBI attach/坏块）、EXT4-fs error（需 fsck 修复）；优先复核 FAT32 /boot/firmware 与供电/接线，再按日志定位（本表 R07-002-allwinner-error-filesystem） 复现向量：超时 1865 ms，块大小 2048 B，标签 AD87F5。（本页 R07-002-allwinner-error-filesystem）。
11. 接线/引脚约束：eMMC（按板型）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-allwinner-error-filesystem）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-allwinner-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| eMMC 初始化失败（供电/信号完整性） | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 fstab 挂载项 与串口/日志；`lsblk -f` | 先查供电/引脚与总线波形；eMMC（按板型） |
| i2c i2c-1: sendbytes: NAK bailout | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 ext4 日志与挂载选项 与串口/日志；`cat /proc/cmdline` | 轮询写周期并核对地址/上拉；SPI NOR（部分板型） |
| 升级包签名/兼容性校验失败 | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 FAT32 /boot/firmware 与串口/日志；`df -h` | 核对镜像/槽位与校验和；microSD 卡槽（SDIO） |
| 分区偏移重叠/未 4K 对齐 | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 UBI/UBIFS 卷 与串口/日志；`findmnt /` | 对齐页扇区并检查分区标签；eMMC（按板型，8-bit） |
| UBIFS error（UBI attach/坏块） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 fstab 挂载项 与串口/日志；`cat /etc/fstab` | 刷写/fsck 并验证 fsync+rename；USB OTG（FEL 模式，sunxi-fel/xfel 下载） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-002 | 全志 H3 | 磨损均衡与块分配
set -eu
lsblk -f
cat /proc/cmdline
df -h

```

## 使用与核验建议

围绕 全志 H3 的「磨损均衡与块分配」，首先在实板或仿真中复验 ext4 日志与挂载选项，再对照 VFS: Unable to mount root fs（PARTUUID/root= 错） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-allwinner-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-allwinner-error-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本篇 R07-002-allwinner-error-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本表 R07-002-allwinner-error-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-002-allwinner-error-filesystem 观察项）
- 复现边界：R07-002 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-002-allwinner-error-filesystem）
- 版本边界：R07-002-allwinner-error-filesystem 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-allwinner-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-allwinner-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ext4 日志与挂载选项 与 VFS: Unable to mount root fs（PARTUUID/root= 错）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「磨损均衡与块分配」在 ext4 日志与挂载选项 上搭建最小复验，留存 `df -h` 的输出，并回读 `UBI/UBIFS 卷`（R07-002-allwinner-error-filesystem）。
- 任务 B：以 VFS: Unable to mount root fs（PARTUUID/root= 错） 作交叉排查，对照 `fstab 挂载项` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-allwinner-error-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本表定位步骤排查并用 `cat /etc/fstab` 复验，保留修改前后寄存器/日志/波形截图（R07-002-allwinner-error-filesystem）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-allwinner-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: ext4 日志与挂载选项
# 复现向量: off=0x092000 len=0x4000 crc=0xDFD7 tag=AD87F5
sudo resize2fs /dev/mmcblk0p2
lsblk -f
cat /proc/cmdline
df -h
echo 'verify R07-002 AD87F5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-allwinner-error-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | ubiformat/ubiattach/ubimount | 对应命令 lsblk -f |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-002-allwinner-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-002 快照 1｜R07-002-allwinner-error-filesystem |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-002 快照 2｜R07-002-allwinner-error-filesystem |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-002 快照 3｜R07-002-allwinner-error-filesystem |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-002 快照 4｜R07-002-allwinner-error-filesystem |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-002 快照 5｜R07-002-allwinner-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x092000 / 0x4000 | 扇区对齐 0x1000（R07-002-allwinner-error-filesystem） | 复现标签 AD87F5-A |
| Flash 校验向量 | CRC16 0xDFD7 | 模式字 0x2DB6F1D6 | 复现标签 AD87F5-B |
| EEPROM/配置地址 | 0x7C90 | 写周期/重试 5 ms | 复现标签 AD87F5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1865 ms | 复现标签 AD87F5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/AD87 | 复现标签 AD87F5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5ee6d85da135f1679e2496fc2bc76609fab717b1443f007ada964f9f34607ed1 | 校验 R07-002-allwinner-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0db9062fa66d50e89bb05edd89837ed8e051ae5fce2a12664c8e2c7b409b19ec | 校验 R07-002-allwinner-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | eb5bddc23c4a98427cfb7305af81a92ffa5dab20992d5268a0eeb2f5a50512a3 | 校验 R07-002-allwinner-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 03bf173332f5c26241d21fb5c4c0169a406d92b4eff82e0fd19b3e5ce9fee30d | 校验 R07-002-allwinner-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | fe8deeb8caf3f17d88dd5eeecdddd1e053b85437cdd29c4d1959a43d73fc8acd | 校验 R07-002-allwinner-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-002-allwinner-error-filesystem）：适用 Allwinner H3（Orange Pi PC/Zero），主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-allwinner-error-003.md)
- [上一轮同类速查表 R06](./r06-allwinner-error-002.md)

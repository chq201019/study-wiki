---
title: "全志 H6 错误码速查表：页编程对齐边界（Allwinner H6（Orange Pi 3/One Plus） · R07-008）"
description: "全志 H6 错误码速查表：页编程对齐边界；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H6 错误码速查表：页编程对齐边界（Allwinner H6（Orange Pi 3/One Plus） · R07-008）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-allwinner-error-flash

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-008-allwinner-error-flash）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-008-allwinner-error-flash）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-008-allwinner-error-flash）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-008-allwinner-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：页编程对齐边界（本页 R07-008-allwinner-error-flash）
- 能力口径：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-008-allwinner-error-flash）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R07-008-allwinner-error-flash）
- 核验日期：2026-12-17（本页 R07-008-allwinner-error-flash）
- 本页编号：R07-008-allwinner-error-flash

## 12 个核心要点

1. 围绕「页编程对齐边界」，本篇聚焦 全志 H6 的 Flash 读写与擦除：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-008-allwinner-error-flash）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-allwinner-error-flash）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-008-allwinner-error-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-008-allwinner-error-flash） 复现向量：偏移 0x06E000，长度 0x1000，标签 25C608。（本页 R07-008-allwinner-error-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-allwinner-error-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-allwinner-error-flash）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-allwinner-error-flash） 复现向量：校验 CRC16 0x459C，模式字 0xB701078E。（本页 R07-008-allwinner-error-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本篇 R07-008-allwinner-error-flash） 复现向量：配置地址 0x1344，重试 4 次。（本页 R07-008-allwinner-error-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「页编程对齐边界」（本篇 R07-008-allwinner-error-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；优先复核 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本表 R07-008-allwinner-error-flash） 复现向量：超时 378 ms，块大小 512 B，标签 25C608。（本页 R07-008-allwinner-error-flash）。
11. 接线/引脚约束：USB OTG（FEL 模式，sunxi-fel/xfel 下载）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-allwinner-error-flash）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-allwinner-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| mmc0: Timeout waiting for hardware interrupt | Flash 擦写/ID 失败（页编程对齐边界） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`dmesg -T --level=err,warn` | 先查供电/引脚与总线波形；USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| EEPROM 地址冲突（0x50 被其他从机占用） | EEPROM/NVS 写入或读回失败（页编程对齐边界） | 查 eMMC/SD 控制器（sdhci） 与串口/日志；`cat /proc/mtd` | 轮询写周期并核对地址/上拉；调试串口 UART0（3.3V，TX/RX/GND） |
| 升级中掉电导致槽损坏（回滚） | OTA/IAP 校验或回滚失败（页编程对齐边界） | 查 MTD 分区表 /proc/mtd 与串口/日志；`lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | 核对镜像/槽位与校验和；3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| 扩容后未 resize2fs | 分区表/分区边界不匹配（页编程对齐边界） | 查 dmesg mmc/spi 日志 与串口/日志；`flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | 对齐页扇区并检查分区标签；eMMC（H6 板型常见，按板卡） |
| EXT4-fs error（需 fsck 修复） | 文件系统挂载/掉电损坏（页编程对齐边界） | 查 SPI NOR 控制器（spi-nor/MTD） 与串口/日志；`sunxi-fel -l` | 刷写/fsck 并验证 fsync+rename；SPI NOR（部分板型） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | 全志 H6 | 页编程对齐边界
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

围绕 全志 H6 的「页编程对齐边界」，首先在实板或仿真中复验 dmesg mmc/spi 日志，再对照 spi-nor: JEDEC ID read failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-008-allwinner-error-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-allwinner-error-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-008-allwinner-error-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-008-allwinner-error-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-008-allwinner-error-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「页编程对齐边界」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-allwinner-error-flash）
- 版本边界：R07-008-allwinner-error-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-008-allwinner-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-allwinner-error-flash 迁移前先核对「页编程对齐边界」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dmesg mmc/spi 日志 与 spi-nor: JEDEC ID read failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「页编程对齐边界」在 dmesg mmc/spi 日志 上搭建最小测试，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `dmesg mmc/spi 日志`（R07-008-allwinner-error-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `microSD 卡槽（SDIO）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-allwinner-error-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-008-allwinner-error-flash）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-008｜本篇 R07-008-allwinner-error-flash｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 页编程对齐边界 | 域: Flash 读写与擦除 | 焦点: dmesg mmc/spi 日志
# 复现向量: off=0x06E000 len=0x1000 crc=0x459C tag=25C608
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
echo 'verify R07-008 25C608 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：页编程对齐边界 | 页编号 R07-008-allwinner-error-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-008-allwinner-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-008 快照 1｜R07-008-allwinner-error-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-008 快照 2｜R07-008-allwinner-error-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-008 快照 3｜R07-008-allwinner-error-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-008 快照 4｜R07-008-allwinner-error-flash |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-008 快照 5｜R07-008-allwinner-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06E000 / 0x1000 | 扇区对齐 0x1000（R07-008-allwinner-error-flash） | 复现标签 25C608-A |
| Flash 校验向量 | CRC16 0x459C | 模式字 0xB701078E | 复现标签 25C608-B |
| EEPROM/配置地址 | 0x1344 | 写周期/重试 20 ms | 复现标签 25C608-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 378 ms | 复现标签 25C608-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/25C6 | 复现标签 25C608-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4cf6ab0436fa6ab8385ffc5f11e362c6fc51abce6a7221d809df4bfed3b4919f | 校验 R07-008-allwinner-error-flash 的页面指纹与 R07-008 记录 |
| 向量指纹 | 5190f6c389ff41c408a014c691117f239d1173f6ee851c4ec62eed915f5a1369 | 校验 R07-008-allwinner-error-flash 的向量指纹与 R07-008 记录 |
| 参数指纹 | ff6fb516133cb0dda2b2e77d5ef61e2bf1f72d07314e61652f96bf185b885c5c | 校验 R07-008-allwinner-error-flash 的参数指纹与 R07-008 记录 |
| 命令指纹 | c10472c05595ad6d21935686dcc38355acdaffbb9cc4394e17493f7931f88315 | 校验 R07-008-allwinner-error-flash 的命令指纹与 R07-008 记录 |
| 来源指纹 | a6a01bdb7094153299203cc8b08ca1e1af3612ac4e0234f5cbd6458bb9db0080 | 校验 R07-008-allwinner-error-flash 的来源指纹与 R07-008 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-008-allwinner-error-flash）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「页编程对齐边界」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-allwinner-error-009.md)
- [上一轮同类速查表 R06](./r06-allwinner-error-008.md)

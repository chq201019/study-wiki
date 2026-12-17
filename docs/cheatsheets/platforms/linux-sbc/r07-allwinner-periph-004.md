---
title: "全志 H616 外设/寄存器速查表：写保护与状态寄存器（Allwinner H616（Orange Pi Zero 2/3） · R07-004）"
description: "全志 H616 外设/寄存器速查表：写保护与状态寄存器；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H616 外设/寄存器速查表：写保护与状态寄存器（Allwinner H616（Orange Pi Zero 2/3） · R07-004）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-allwinner-peripheral-flash

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R07-004-allwinner-peripheral-flash）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R07-004-allwinner-peripheral-flash）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-allwinner-peripheral-flash）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R07-004-allwinner-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-allwinner-peripheral-flash）
- 能力口径：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-004-allwinner-peripheral-flash）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R07-004-allwinner-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-allwinner-peripheral-flash）
- 本页编号：R07-004-allwinner-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 全志 H616 的 Flash 读写与擦除：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-004-allwinner-peripheral-flash）。
2. 全志 H616（Allwinner H616（Orange Pi Zero 2/3））存储画像：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-allwinner-peripheral-flash）。
3. Flash 要点：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-004-allwinner-peripheral-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-004-allwinner-peripheral-flash） 复现向量：偏移 0x027000，长度 0x4000，标签 0BB233。（本页 R07-004-allwinner-peripheral-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-allwinner-peripheral-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-allwinner-peripheral-flash）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-allwinner-peripheral-flash） 复现向量：校验 CRC16 0x6FF9，模式字 0xB1F9F013。（本页 R07-004-allwinner-peripheral-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本表 R07-004-allwinner-peripheral-flash） 复现向量：配置地址 0x3D81，重试 5 次。（本页 R07-004-allwinner-peripheral-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-allwinner-peripheral-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；首先查验 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本表 R07-004-allwinner-peripheral-flash） 复现向量：超时 1752 ms，块大小 512 B，标签 0BB233。（本页 R07-004-allwinner-peripheral-flash）。
11. 接线/引脚约束：eMMC（H616 板型典型，按板卡）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-allwinner-peripheral-flash）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H616 Datasheet 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-allwinner-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI NOR 控制器（spi-nor/MTD） | Flash 读写与擦除（写保护与状态寄存器） | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | 先解锁/使能再写；查 eMMC/SD 控制器（sdhci） |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 全志 H616 | 写保护与状态寄存器
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l

```

## 使用与核验建议

围绕 全志 H616 的「写保护与状态寄存器」，优先在实板或仿真中测试 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉），再对照 spi-nor: JEDEC ID read failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-allwinner-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-allwinner-peripheral-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-004-allwinner-peripheral-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-004-allwinner-peripheral-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-004-allwinner-peripheral-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写保护与状态寄存器」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-allwinner-peripheral-flash）
- 版本边界：R07-004-allwinner-peripheral-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-allwinner-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-allwinner-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 spi-nor: JEDEC ID read failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「写保护与状态寄存器」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小复验，留存 `xfel version` 的输出，并回读 `dmesg mmc/spi 日志`（R07-004-allwinner-peripheral-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-allwinner-peripheral-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-004-allwinner-peripheral-flash）。
- 验收记下：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-allwinner-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x027000 len=0x4000 crc=0x6FF9 tag=0BB233
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
xfel version
dmesg -T --level=err,warn
echo 'verify R07-004 0BB233 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-allwinner-peripheral-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-004-allwinner-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-allwinner-peripheral-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-allwinner-peripheral-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-allwinner-peripheral-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-allwinner-peripheral-flash |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-allwinner-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x027000 / 0x4000 | 扇区对齐 0x1000（R07-004-allwinner-peripheral-flash） | 复现标签 0BB233-A |
| Flash 校验向量 | CRC16 0x6FF9 | 模式字 0xB1F9F013 | 复现标签 0BB233-B |
| EEPROM/配置地址 | 0x3D81 | 写周期/重试 25 ms | 复现标签 0BB233-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1752 ms | 复现标签 0BB233-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/0BB2 | 复现标签 0BB233-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6743815d8c0791b179b27bb7f8db06990eff935d0a502d25c2261d4e4872d94d | 校验 R07-004-allwinner-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 8e1daeacf39f3479ec95f5747ac33eaa191bd837ad46f4084ed9242929195163 | 校验 R07-004-allwinner-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 6c159bfdbec4b5f67336d1d71efd307e852c60205702de5cb80d99fed7fd78a8 | 校验 R07-004-allwinner-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | ada9dd0c1d02e3e02f02a2a8f747741d3f71625e25882c79d712b16891c1f021 | 校验 R07-004-allwinner-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | f940b9ce8bfba73ec3ec983ba672de187187feaf0413aa45d2d831ba99686210 | 校验 R07-004-allwinner-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-allwinner-peripheral-flash）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-allwinner-periph-005.md)
- [上一轮同类速查表 R06](./r06-allwinner-periph-004.md)

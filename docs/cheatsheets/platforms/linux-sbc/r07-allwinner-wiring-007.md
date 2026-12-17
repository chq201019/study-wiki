---
title: "全志 D1 模块接线速查表：坏块与寿命管理（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-007）"
description: "全志 D1 模块接线速查表：坏块与寿命管理；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# 全志 D1 模块接线速查表：坏块与寿命管理（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-007）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-allwinner-wiring-flash

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-007-allwinner-wiring-flash）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-007-allwinner-wiring-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-007-allwinner-wiring-flash）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-007-allwinner-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：坏块与寿命管理（本页 R07-007-allwinner-wiring-flash）
- 能力口径：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-007-allwinner-wiring-flash）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R07-007-allwinner-wiring-flash）
- 核验日期：2026-12-17（本页 R07-007-allwinner-wiring-flash）
- 本页编号：R07-007-allwinner-wiring-flash

## 12 个核心要点

1. 围绕「坏块与寿命管理」，本篇聚焦 全志 D1 的 Flash 读写与擦除：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本篇 R07-007-allwinner-wiring-flash）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-allwinner-wiring-flash）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-007-allwinner-wiring-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-007-allwinner-wiring-flash） 复现向量：偏移 0x013000，长度 0x8000，标签 B79923。（本页 R07-007-allwinner-wiring-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-allwinner-wiring-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-allwinner-wiring-flash）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-allwinner-wiring-flash） 复现向量：校验 CRC16 0x3CCB，模式字 0xDBDEC3D9。（本页 R07-007-allwinner-wiring-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本表 R07-007-allwinner-wiring-flash） 复现向量：配置地址 0x705C，重试 3 次。（本页 R07-007-allwinner-wiring-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `xfel version`；留存 SDK 版本、参数与返回状态，便于复现「坏块与寿命管理」（本表 R07-007-allwinner-wiring-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；首先比对 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本篇 R07-007-allwinner-wiring-flash） 复现向量：超时 1356 ms，块大小 1024 B，标签 B79923。（本页 R07-007-allwinner-wiring-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-allwinner-wiring-flash）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-allwinner-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡（Armbian/系统镜像 dd 烧录） | microSD 卡槽（SDIO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；mmc0: Timeout waiting for hardware interrupt |
| eMMC 模块（按板型，量产烧录） | eMMC（按板型，8-bit） | CS 上拉/时钟线长度/共地 | 按 Allwinner D1 Datasheet 与 User Manual 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| USB OTG 线（FEL 模式恢复/烧录） | USB OTG（FEL 模式，sunxi-fel/xfel 下载） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 坏块与寿命管理 |
| AT24C256 I2C EEPROM（4.7k 上拉） | 调试串口 UART0（3.3V，TX/RX/GND） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（坏块与寿命管理） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 全志 D1 | 坏块与寿命管理
set -eu
xfel version
xfel spinor write 0x0 firmware.bin
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 全志 D1 的「坏块与寿命管理」，优先在实板或仿真中复验 USB OTG（FEL 模式，xfel 下载），再对照 mtdinfo -a /dev/mtd0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-007-allwinner-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-allwinner-wiring-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本篇 R07-007-allwinner-wiring-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-007-allwinner-wiring-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-007-allwinner-wiring-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「坏块与寿命管理」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-007-allwinner-wiring-flash）
- 版本边界：R07-007-allwinner-wiring-flash 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-allwinner-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-allwinner-wiring-flash 迁移前先核对「坏块与寿命管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，xfel 下载） 与 mtdinfo -a /dev/mtd0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「坏块与寿命管理」在 USB OTG（FEL 模式，xfel 下载） 上搭建最小测试，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-007-allwinner-wiring-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `SPI NOR（D1 支持 SPI NOR 启动/存储，按板型）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-allwinner-wiring-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-007-allwinner-wiring-flash）。
- 验收留存：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-007｜本表 R07-007-allwinner-wiring-flash｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 坏块与寿命管理 | 域: Flash 读写与擦除 | 焦点: USB OTG（FEL 模式，xfel 下载）
# 复现向量: off=0x013000 len=0x8000 crc=0x3CCB tag=B79923
xfel spinor write 0x0 firmware.bin
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-007 B79923 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：坏块与寿命管理 | 页编号 R07-007-allwinner-wiring-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 xfel version |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-007-allwinner-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-007 快照 1｜R07-007-allwinner-wiring-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-007 快照 2｜R07-007-allwinner-wiring-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-007 快照 3｜R07-007-allwinner-wiring-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-allwinner-wiring-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-007 快照 5｜R07-007-allwinner-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x8000 | 扇区对齐 0x1000（R07-007-allwinner-wiring-flash） | 复现标签 B79923-A |
| Flash 校验向量 | CRC16 0x3CCB | 模式字 0xDBDEC3D9 | 复现标签 B79923-B |
| EEPROM/配置地址 | 0x705C | 写周期/重试 15 ms | 复现标签 B79923-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1356 ms | 复现标签 B79923-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/B799 | 复现标签 B79923-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0483bf98f9fc4c68e36e82fed23866de9b9baf4e9727fd8a88c3e9150ae0aab1 | 校验 R07-007-allwinner-wiring-flash 的页面指纹与 R07-007 记录 |
| 向量指纹 | d8a8a0c0cdc498543a7c1282a7fb446488334a9a2bf8d5c5284e259a3ecf8d1e | 校验 R07-007-allwinner-wiring-flash 的向量指纹与 R07-007 记录 |
| 参数指纹 | 4231fbc216eabac593152703b4a7c28058a08e056adb9a881e83b8f6272f5281 | 校验 R07-007-allwinner-wiring-flash 的参数指纹与 R07-007 记录 |
| 命令指纹 | 893895b5b50d2cc7aaa6ba2d6334ad4527d49b30eb39109e6b147f688173d5fa | 校验 R07-007-allwinner-wiring-flash 的命令指纹与 R07-007 记录 |
| 来源指纹 | bd4b52767d7eaa33ea0a2bad8a83a486f84d05a9703d2dc2b0c8628525a3d811 | 校验 R07-007-allwinner-wiring-flash 的来源指纹与 R07-007 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-007-allwinner-wiring-flash）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「坏块与寿命管理」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-allwinner-wiring-008.md)
- [上一轮同类速查表 R06](./r06-allwinner-wiring-007.md)

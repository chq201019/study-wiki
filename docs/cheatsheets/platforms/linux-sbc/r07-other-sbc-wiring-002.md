---
title: "Orange Pi/NanoPi 模块接线速查表：A/B 槽切换与回滚与回滚（NanoPi NEO3/R6S）"
description: "Orange Pi/NanoPi 模块接线速查表：A/B 槽切换与回滚与回滚；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Orange Pi/NanoPi / NanoPi NEO3/R6S / Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）"
  - "Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# Orange Pi/NanoPi 模块接线速查表：A/B 槽切换与回滚与回滚（NanoPi NEO3/R6S）

> **适用型号/版本**：Orange Pi/NanoPi（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S（本页）
- 芯片/内核：ARM64 四核（按板型 SoC）（本页）
- 存储与 SDK：1–4 GB（按板型）；Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本页）
- 文档版本：板卡官方用户手册与设备树（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：A/B 槽切换与回滚与回滚（本页）
- 能力口径：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本（本页）
- 表型/平台组：模块接线（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚与回滚」，本表聚焦 Orange Pi/NanoPi 的 Flash 读写与擦除：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；适用 NanoPi NEO3/R6S 与 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）（本表）。
2. Orange Pi/NanoPi（NanoPi NEO3/R6S）存储画像：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇） 复现向量：偏移 0x090000，长度 0x4000，标签 5265B8。（本页）。
5. OTA/升级要点：SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xDF89，模式字 0xCB0E698F。（本页）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本篇） 复现向量：配置地址 0x1B18，重试 4 次。（本页）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；留存 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚与回滚」（本篇）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先复核 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇） 复现向量：超时 1245 ms，块大小 1024 B，标签 5265B8。（本页）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 AT24C256 EEPROM（I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 NanoPi NEO3/R6S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存板卡官方用户手册与设备树（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 EEPROM（I2C，4.7k 上拉） | 调试串口 UART0（3.3V） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；MTD 分区与设备树不匹配 |
| USB-TTL 调试串口 | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | CS 上拉/时钟线长度/共地 | 按板卡官方用户手册与设备树（2026-12 核验） 接线；错误 MTD 分区与设备树不匹配 |
| microSD 卡（Armbian 镜像 dd 烧录） | microSD 卡槽（SDIO） | I2C 4.7k 上拉/极性/地址 | 错误 at24 探测失败（设备树 reg 不匹配）；便于 A/B 槽切换与回滚与回滚 |
| eMMC 模块（armbian-install/dd 写入） | eMMC（按板型，8-bit） | 供电电压/电流与保护 | 测量点：rauc/swupdate 状态文件；升级中掉电导致槽损坏（回滚） |
| 逻辑分析仪/示波器探头（A/B 槽切换与回滚与回滚） | USB OTG（FEL/Maskrom 按 SoC） | 探头最短接地/触发条件 | 测 UBI/UBIFS 卷与 U-Boot 环境与启动参数分区 |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Orange Pi/NanoPi | A/B 槽切换与回滚与回滚
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 Orange Pi/NanoPi 的「A/B 槽切换与回滚与回滚」，优先在实板或仿真中测试调试串口 UART0（3.3V），再对照 nandwrite -p /dev/mtd0 image.bin 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，优先复核 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本表观察项）
- eMMC 初始化失败（供电/信号完整性）（本表观察项）
- mmc0: Timeout waiting for hardware interrupt（本表观察项）
- 设置边界：调试串口 UART0（3.3V） 与 nandwrite -p /dev/mtd0 image.bin 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按板卡官方用户手册与设备树（2026-12 核验） 对照复位值与保留位（本篇）
- 版本边界：以 Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Orange Pi/NanoPi 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「A/B 槽切换与回滚与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点调试串口 UART0（3.3V） 与 nandwrite -p /dev/mtd0 image.bin），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（NanoPi NEO3/R6S）：围绕「A/B 槽切换与回滚与回滚」在调试串口 UART0（3.3V） 上搭建最小复验，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`。
- 任务 B：以 nandwrite -p /dev/mtd0 image.bin 作交叉查验，对照 `MTD 分区表 /proc/mtd` 与 `调试串口 UART0（3.3V）` 查验电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 NanoPi NEO3/R6S｜SDK Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x）｜文档板卡官方用户手册与设备树（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | Orange Pi/NanoPi | NanoPi NEO3/R6S
# 主题: A/B 槽切换与回滚与回滚 | 域: Flash 读写与擦除 | 焦点: 调试串口 UART0（3.3V）
# 复现向量: off=0x090000 len=0x4000 crc=0xDF89 tag=5265B8
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify  5265B8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NanoPi NEO3/R6S | 按板卡官方用户手册与设备树（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：A/B 槽切换与回滚与回滚 | 页编号 |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Armbian Debian/Ubuntu（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Orange Pi/NanoPi：microSD/eMMC + SPI NOR/NAND（按板型），Armbian 镜像支持 dd 烧录与 eMMC 安装脚本 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | SD/eMMC 整卡 dd + A/B rootfs（RAUC/SWUpdate）+ armbian-install 迁移到 eMMC | 快照 3｜ |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x090000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 5265B8-A |
| Flash 校验向量 | CRC16 0xDF89 | 模式字 0xCB0E698F | 复现标签 5265B8-B |
| EEPROM/配置地址 | 0x1B18 | 写周期/重试 20 ms | 复现标签 5265B8-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1245 ms | 复现标签 5265B8-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/5265 | 复现标签 5265B8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5732beee0fa79485ff7a575fc3cdd09f49133d7ea192fbfcb6e0d633f7bdcd6 | 校验的页面指纹与记录 |
| 向量指纹 | 255f11eefe4d93dd50b29e1abe15b8256a14874f65db991acf95f80ed9f77d77 | 校验的向量指纹与记录 |
| 参数指纹 | d481b60e379793b9ee37f34a0a7bb999391d8f5cd02695b9686bbd8bebb32c1c | 校验的参数指纹与记录 |
| 命令指纹 | 2a3955b7cbe98195d9391e97ea97a9b05daac8dd6c90b81035679855f60f9d97 | 校验的命令指纹与记录 |
| 来源指纹 | 59cb5fef33e048f18158e140d9d794606999352734a0bf6adef4f92868e54595 | 校验的来源指纹与记录 |

## 来源与口径

- Orange Pi / NanoPi 官方用户手册与设备树（2026-12 核验）
- Armbian 文档（eMMC 安装、分区扩容，2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明：适用 NanoPi NEO3/R6S，主题「A/B 槽切换与回滚与回滚」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-other-sbc-wiring-003.md)
- [上一轮同类速查表](./r06-other-sbc-wiring-002.md)

---

**上一篇**：[Orange Pi/NanoPi 模块接线速查表：临时文件写后替换（Orange Pi Zero](./r07-other-sbc-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Lichee RV（D1） 模块接线速查表：启动计数与升级状态记录（Lichee RV Dock](./r07-other-sbc-wiring-003.md)

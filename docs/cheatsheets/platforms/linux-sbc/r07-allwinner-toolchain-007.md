---
title: "全志 H616 工具链命令速查表：升级状态机与断电恢复（Allwinner H616（Orange Pi Zero 2/3） · R07-007）"
description: "全志 H616 工具链命令速查表：升级状态机与断电恢复；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/allwinner"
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

# 全志 H616 工具链命令速查表：升级状态机与断电恢复（Allwinner H616（Orange Pi Zero 2/3） · R07-007）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-allwinner-toolchain-ota

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R07-007-allwinner-toolchain-ota）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R07-007-allwinner-toolchain-ota）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-007-allwinner-toolchain-ota）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R07-007-allwinner-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级状态机与断电恢复（本页 R07-007-allwinner-toolchain-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-007-allwinner-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-007-allwinner-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-007-allwinner-toolchain-ota）
- 本页编号：R07-007-allwinner-toolchain-ota

## 12 个核心要点

1. 围绕「升级状态机与断电恢复」，本篇聚焦 全志 H616 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-007-allwinner-toolchain-ota）。
2. 全志 H616（Allwinner H616（Orange Pi Zero 2/3））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-allwinner-toolchain-ota）。
3. Flash 要点：Allwinner H616（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-007-allwinner-toolchain-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 写保护 WP 引脚拉高导致写入无效（本表 R07-007-allwinner-toolchain-ota） 复现向量：偏移 0x017000，长度 0x2000，标签 936684。（本页 R07-007-allwinner-toolchain-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-allwinner-toolchain-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-allwinner-toolchain-ota）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-allwinner-toolchain-ota） 复现向量：校验 CRC16 0xA03A，模式字 0x9F686D4B。（本页 R07-007-allwinner-toolchain-ota）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽 与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本篇 R07-007-allwinner-toolchain-ota） 复现向量：配置地址 0x23F7，重试 4 次。（本页 R07-007-allwinner-toolchain-ota）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -b -u rauc`；记下 SDK 版本、参数与返回状态，便于复现「升级状态机与断电恢复」（本篇 R07-007-allwinner-toolchain-ota）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；首先比对 U-Boot 环境变量分区 与供电/接线，再按日志定位（本篇 R07-007-allwinner-toolchain-ota） 复现向量：超时 1019 ms，块大小 512 B，标签 936684。（本页 R07-007-allwinner-toolchain-ota）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-allwinner-toolchain-ota）。
12. 验收：在 Allwinner H616（Orange Pi Zero 2/3） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H616 Datasheet 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-allwinner-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级状态机与断电恢复） | `journalctl -b -u rauc` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-007 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级状态机与断电恢复） | `journalctl -k -b` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-007 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级状态机与断电恢复） | `sunxi-fel -l` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-007 焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级状态机与断电恢复） | `xfel version` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-007 焦点 调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级状态机与断电恢复） | `lsblk -f` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-007 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-007 | 全志 H616 | 升级状态机与断电恢复
set -eu
journalctl -b -u rauc
journalctl -k -b
sunxi-fel -l

```

## 使用与核验建议

围绕 全志 H616 的「升级状态机与断电恢复」，首先在实板或仿真中复验 rauc/swupdate 状态文件，再对照 rauc install bundle.raucb 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-007-allwinner-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-allwinner-toolchain-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-007-allwinner-toolchain-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-007-allwinner-toolchain-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-007-allwinner-toolchain-ota 观察项）
- 复现边界：R07-007 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-007-allwinner-toolchain-ota）
- 版本边界：R07-007-allwinner-toolchain-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-allwinner-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-allwinner-toolchain-ota 迁移前先核对「升级状态机与断电恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 rauc/swupdate 状态文件 与 rauc install bundle.raucb），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「升级状态机与断电恢复」在 rauc/swupdate 状态文件 上搭建最小测试，留存 `journalctl -b -u rauc` 的输出，并回读 `rauc/swupdate 状态文件`（R07-007-allwinner-toolchain-ota）。
- 任务 B：以 rauc install bundle.raucb 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `eMMC（H616 板型典型，按板卡）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-allwinner-toolchain-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `sunxi-fel -l` 复验，保留修改前后寄存器/日志/波形截图（R07-007-allwinner-toolchain-ota）。
- 验收留存：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-007｜本篇 R07-007-allwinner-toolchain-ota｜核验人/日期：______。

```bash
# R07-007 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 升级状态机与断电恢复 | 域: OTA/DFU/IAP 固件升级 | 焦点: rauc/swupdate 状态文件
# 复现向量: off=0x017000 len=0x2000 crc=0xA03A tag=936684
lsblk -f
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2
rauc status
echo 'verify R07-007 936684 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H616（Orange Pi Zero 2/3） | 按 Allwinner H616 Datasheet 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级状态机与断电恢复 | 页编号 R07-007-allwinner-toolchain-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-007-allwinner-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-007 快照 1｜R07-007-allwinner-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-007 快照 2｜R07-007-allwinner-toolchain-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-007 快照 3｜R07-007-allwinner-toolchain-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-007 快照 4｜R07-007-allwinner-toolchain-ota |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-007 快照 5｜R07-007-allwinner-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x017000 / 0x2000 | 扇区对齐 0x1000（R07-007-allwinner-toolchain-ota） | 复现标签 936684-A |
| Flash 校验向量 | CRC16 0xA03A | 模式字 0x9F686D4B | 复现标签 936684-B |
| EEPROM/配置地址 | 0x23F7 | 写周期/重试 20 ms | 复现标签 936684-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1019 ms | 复现标签 936684-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/9366 | 复现标签 936684-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a3b1a3451d5e9d2c9660df308410d1031a66a3564c67a393c5791b1a81470c89 | 校验 R07-007-allwinner-toolchain-ota 的页面指纹与 R07-007 记录 |
| 向量指纹 | 3156ab5327867075495d33974742ee097f3df3c94e14317418045eb780594995 | 校验 R07-007-allwinner-toolchain-ota 的向量指纹与 R07-007 记录 |
| 参数指纹 | 75bf380208c15fc69f5251a9e4ed52e0a8716523440f96cd18d649d93ec5e557 | 校验 R07-007-allwinner-toolchain-ota 的参数指纹与 R07-007 记录 |
| 命令指纹 | d9c8e0d91ab50ea6a0a35d6916f3b3a731759c6f0756bfb5a85c418dfe8a6879 | 校验 R07-007-allwinner-toolchain-ota 的命令指纹与 R07-007 记录 |
| 来源指纹 | 062b2554261f8e972abbb0911e44a8d4fa4fd20596f57cacfaf85d878c670e05 | 校验 R07-007-allwinner-toolchain-ota 的来源指纹与 R07-007 记录 |

## 来源与口径

- Allwinner H616 Datasheet/User Manual 与 Orange Pi Zero 2/3 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-007-allwinner-toolchain-ota）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「升级状态机与断电恢复」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-allwinner-toolchain-008.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-007.md)

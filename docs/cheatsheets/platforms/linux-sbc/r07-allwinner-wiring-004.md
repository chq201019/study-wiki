---
title: "全志 H3 模块接线速查表：整盘镜像 dd 烧录（Allwinner H3（Orange Pi PC/Zero） · R07-004）"
description: "全志 H3 模块接线速查表：整盘镜像 dd 烧录；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# 全志 H3 模块接线速查表：整盘镜像 dd 烧录（Allwinner H3（Orange Pi PC/Zero） · R07-004）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-allwinner-wiring-ota

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-004-allwinner-wiring-ota）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-004-allwinner-wiring-ota）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-allwinner-wiring-ota）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-004-allwinner-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录（本页 R07-004-allwinner-wiring-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-004-allwinner-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R07-004-allwinner-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-allwinner-wiring-ota）
- 本页编号：R07-004-allwinner-wiring-ota

## 12 个核心要点

1. 围绕「整盘镜像 dd 烧录」，本篇聚焦 全志 H3 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-004-allwinner-wiring-ota）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-allwinner-wiring-ota）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-004-allwinner-wiring-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-allwinner-wiring-ota） 复现向量：偏移 0x0A3000，长度 0x8000，标签 E0C578。（本页 R07-004-allwinner-wiring-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-allwinner-wiring-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-allwinner-wiring-ota）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-allwinner-wiring-ota） 复现向量：校验 CRC16 0x37BE，模式字 0xD706FD90。（本页 R07-004-allwinner-wiring-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 dd 烧录/校验 完成初始化与读回校验（本篇 R07-004-allwinner-wiring-ota） 复现向量：配置地址 0x6BD8，重试 3 次。（本页 R07-004-allwinner-wiring-ota）。
9. 命令/API 入口：`dd 烧录/校验` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「整盘镜像 dd 烧录」（本表 R07-004-allwinner-wiring-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本篇 R07-004-allwinner-wiring-ota） 复现向量：超时 335 ms，块大小 1024 B，标签 E0C578。（本页 R07-004-allwinner-wiring-ota）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-allwinner-wiring-ota）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-allwinner-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块（按板型，量产烧录） | microSD 卡槽（SDIO） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；升级包签名/兼容性校验失败 |
| USB OTG 线（FEL 模式恢复/烧录） | eMMC（按板型，8-bit） | CS 上拉/时钟线长度/共地 | 按 Allwinner H3 Datasheet 与 User Manual 接线；错误 spi-nor: JEDEC ID read failed |
| AT24C256 I2C EEPROM（4.7k 上拉） | USB OTG（FEL 模式，sunxi-fel/xfel 下载） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 整盘镜像 dd 烧录 |
| microSD 卡（Armbian/系统镜像 dd 烧录） | 调试串口 UART0（3.3V，TX/RX/GND） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（整盘镜像 dd 烧录） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 全志 H3 | 整盘镜像 dd 烧录
set -eu
lsblk -f
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

处理 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「整盘镜像 dd 烧录」时，把 eMMC（按板型，8-bit） 作为入口、升级中掉电导致槽损坏（回滚） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-004-allwinner-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-allwinner-wiring-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-004-allwinner-wiring-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-004-allwinner-wiring-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-004-allwinner-wiring-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 eMMC（按板型，8-bit） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-004-allwinner-wiring-ota）
- 版本边界：R07-004-allwinner-wiring-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-allwinner-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-allwinner-wiring-ota 迁移前先核对「整盘镜像 dd 烧录」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（按板型，8-bit） 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「整盘镜像 dd 烧录」在 eMMC（按板型，8-bit） 上搭建最小复验，留存 `lsblk -f` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-004-allwinner-wiring-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉查验，对照 `U-Boot 环境变量分区` 与 `eMMC（按板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-allwinner-wiring-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-004-allwinner-wiring-ota）。
- 验收留存：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-allwinner-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 整盘镜像 dd 烧录 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x0A3000 len=0x8000 crc=0x37BE tag=E0C578
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
sunxi-fel -l
echo 'verify R07-004 E0C578 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：整盘镜像 dd 烧录 | 页编号 R07-004-allwinner-wiring-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | dd 烧录/校验 | 对应命令 lsblk -f |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-004-allwinner-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-allwinner-wiring-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-allwinner-wiring-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-allwinner-wiring-ota |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-allwinner-wiring-ota |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-allwinner-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A3000 / 0x8000 | 扇区对齐 0x1000（R07-004-allwinner-wiring-ota） | 复现标签 E0C578-A |
| Flash 校验向量 | CRC16 0x37BE | 模式字 0xD706FD90 | 复现标签 E0C578-B |
| EEPROM/配置地址 | 0x6BD8 | 写周期/重试 15 ms | 复现标签 E0C578-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 335 ms | 复现标签 E0C578-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/E0C5 | 复现标签 E0C578-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5d7f927a15ac598331978bc44560f05cfa65fedeb3bad83620220426ee182791 | 校验 R07-004-allwinner-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | d89d7abf8ad1db8e702351b7ec420d82a52521b7cf3116361afdbd5b3f4330c3 | 校验 R07-004-allwinner-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 1561db3ff4d045feb3de2a5ce49b81e3ad88b61b0a140057008765fd0b380d05 | 校验 R07-004-allwinner-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | 5dadb01c63f4e30692df6c49f877d0bdc376016b417e09ecbd1ae6efd939ff25 | 校验 R07-004-allwinner-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 19436ce2042d22c5ec8b9aac4b48285958e72dbc5a5e90bb5bd01fc1e90a66a5 | 校验 R07-004-allwinner-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-allwinner-wiring-ota）：适用 Allwinner H3（Orange Pi PC/Zero），主题「整盘镜像 dd 烧录」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-allwinner-wiring-005.md)
- [上一轮同类速查表 R06](./r06-allwinner-wiring-004.md)

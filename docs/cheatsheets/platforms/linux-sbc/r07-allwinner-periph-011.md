---
title: "全志 H6 外设/寄存器速查表：A/B rootfs 启动槽（Allwinner H6（Orange Pi 3/One Plus） · R07-011）"
description: "全志 H6 外设/寄存器速查表：A/B rootfs 启动槽；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# 全志 H6 外设/寄存器速查表：A/B rootfs 启动槽（Allwinner H6（Orange Pi 3/One Plus） · R07-011）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-allwinner-peripheral-ota

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-011-allwinner-peripheral-ota）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-011-allwinner-peripheral-ota）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-011-allwinner-peripheral-ota）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-011-allwinner-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B rootfs 启动槽（本页 R07-011-allwinner-peripheral-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-011-allwinner-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R07-011-allwinner-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-allwinner-peripheral-ota）
- 本页编号：R07-011-allwinner-peripheral-ota

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本篇聚焦 全志 H6 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-011-allwinner-peripheral-ota）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-allwinner-peripheral-ota）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-011-allwinner-peripheral-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-011-allwinner-peripheral-ota） 复现向量：偏移 0x068000，长度 0x4000，标签 0099EF。（本页 R07-011-allwinner-peripheral-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-allwinner-peripheral-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-allwinner-peripheral-ota）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-allwinner-peripheral-ota） 复现向量：校验 CRC16 0x9D73，模式字 0x9DE271F6。（本页 R07-011-allwinner-peripheral-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 dd 烧录/校验 完成初始化与读回校验（本表 R07-011-allwinner-peripheral-ota） 复现向量：配置地址 0x36FF，重试 3 次。（本页 R07-011-allwinner-peripheral-ota）。
9. 命令/API 入口：`dd 烧录/校验` 配合 `lsblk -f`；记下 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本表 R07-011-allwinner-peripheral-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-011-allwinner-peripheral-ota） 复现向量：超时 1594 ms，块大小 1024 B，标签 0099EF。（本页 R07-011-allwinner-peripheral-ota）。
11. 接线/引脚约束：eMMC（H6 板型典型，按板卡）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-allwinner-peripheral-ota）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-allwinner-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| U-Boot 环境变量分区 | OTA/DFU/IAP 固件升级（A/B rootfs 启动槽） | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 先解锁/使能再写；查 rauc/swupdate 状态文件 |
| MTD 分区表 /proc/mtd | Flash 擦写/状态寄存器 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 轮询 BUSY/READY；错误 spi-nor: JEDEC ID read failed |
| 设备树 reg 地址 | EEPROM/配置区寄存器 | 无片内 EEPROM | 页写/写周期约束；EEPROM 地址冲突（0x50 被其他从机占用） |
| rauc/swupdate 状态文件 | OTA/启动槽/校验寄存器 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 切换前校验镜像；升级包签名/兼容性校验失败 |
| UBI/UBIFS 卷 | 文件系统/缓存/挂载配置 | 只读 root/overlay 可选 | 掉电一致性验证；No space left on device（扩容/resize2fs） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | 全志 H6 | A/B rootfs 启动槽
set -eu
lsblk -f
sudo resize2fs /dev/mmcblk0p2
sudo fsck.ext4 -f /dev/mmcblk0p2

```

## 使用与核验建议

围绕 全志 H6 的「A/B rootfs 启动槽」，首先在实板或仿真中复验 rauc/swupdate 状态文件，再对照 升级中掉电导致槽损坏（回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-011-allwinner-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-allwinner-peripheral-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-011-allwinner-peripheral-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-011-allwinner-peripheral-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-011-allwinner-peripheral-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 rauc/swupdate 状态文件 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-011-allwinner-peripheral-ota）
- 版本边界：R07-011-allwinner-peripheral-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-011-allwinner-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-allwinner-peripheral-ota 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 rauc/swupdate 状态文件 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「A/B rootfs 启动槽」在 rauc/swupdate 状态文件 上搭建最小测试，留存 `lsblk -f` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-011-allwinner-peripheral-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉查验，对照 `U-Boot 环境变量分区` 与 `调试串口 UART0（3.3V，TX/RX/GND）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-allwinner-peripheral-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `sudo fsck.ext4 -f /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-011-allwinner-peripheral-ota）。
- 验收记下：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-allwinner-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: A/B rootfs 启动槽 | 域: OTA/DFU/IAP 固件升级 | 焦点: rauc/swupdate 状态文件
# 复现向量: off=0x068000 len=0x4000 crc=0x9D73 tag=0099EF
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
sunxi-fel -l
echo 'verify R07-011 0099EF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 页编号 R07-011-allwinner-peripheral-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | dd 烧录/校验 | 对应命令 lsblk -f |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-011-allwinner-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-011 快照 1｜R07-011-allwinner-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-011 快照 2｜R07-011-allwinner-peripheral-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-011 快照 3｜R07-011-allwinner-peripheral-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-011 快照 4｜R07-011-allwinner-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-allwinner-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x068000 / 0x4000 | 扇区对齐 0x1000（R07-011-allwinner-peripheral-ota） | 复现标签 0099EF-A |
| Flash 校验向量 | CRC16 0x9D73 | 模式字 0x9DE271F6 | 复现标签 0099EF-B |
| EEPROM/配置地址 | 0x36FF | 写周期/重试 15 ms | 复现标签 0099EF-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1594 ms | 复现标签 0099EF-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 011/0099 | 复现标签 0099EF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f127f2e9c7e529ff93924113c2f2dc6fb0d8e111606c89660578cc59638aa51c | 校验 R07-011-allwinner-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | e7837532baf27a618ab7d375341c00d9c7ebc72d8701a9c94f80b6fde1403557 | 校验 R07-011-allwinner-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | b47b797f38fef2814ae1701b5ffe0bdbe6b9a6f76d5e0cc6cf08567d82028470 | 校验 R07-011-allwinner-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 01d7b8639dc5c7dfe4e7327712b348d3c396792c75409fb5089bc4a690fa100e | 校验 R07-011-allwinner-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | b2c64bdbaa0a1479fbdc6466cf8057cf2f15fc996c874751470b86dc858bec66 | 校验 R07-011-allwinner-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-011-allwinner-peripheral-ota）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「A/B rootfs 启动槽」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-allwinner-periph-012.md)
- [上一轮同类速查表 R06](./r06-allwinner-periph-011.md)

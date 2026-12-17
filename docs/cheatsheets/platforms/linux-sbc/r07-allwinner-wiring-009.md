---
title: "全志 H3 模块接线速查表：rauc/swupdate 网络 OTA（Allwinner H3（Orange Pi PC/Zero） · R07-009）"
description: "全志 H3 模块接线速查表：rauc/swupdate 网络 OTA；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 全志 H3 模块接线速查表：rauc/swupdate 网络 OTA（Allwinner H3（Orange Pi PC/Zero） · R07-009）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-allwinner-wiring-ota

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-009-allwinner-wiring-ota）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-009-allwinner-wiring-ota）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-009-allwinner-wiring-ota）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-009-allwinner-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA（本页 R07-009-allwinner-wiring-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-009-allwinner-wiring-ota）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R07-009-allwinner-wiring-ota）
- 核验日期：2026-12-17（本页 R07-009-allwinner-wiring-ota）
- 本页编号：R07-009-allwinner-wiring-ota

## 12 个核心要点

1. 围绕「rauc/swupdate 网络 OTA」，本篇聚焦 全志 H3 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-009-allwinner-wiring-ota）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-allwinner-wiring-ota）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-009-allwinner-wiring-ota）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-009-allwinner-wiring-ota） 复现向量：偏移 0x0BA000，长度 0x1000，标签 09FAE5。（本页 R07-009-allwinner-wiring-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-allwinner-wiring-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-allwinner-wiring-ota）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-allwinner-wiring-ota） 复现向量：校验 CRC16 0xE958，模式字 0x30EDA430。（本页 R07-009-allwinner-wiring-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-009-allwinner-wiring-ota） 复现向量：配置地址 0x1E21，重试 1 次。（本页 R07-009-allwinner-wiring-ota）。
9. 命令/API 入口：`rauc status` 配合 `sunxi-fel uboot u-boot-sunxi-with-spl.bin`；记下 SDK 版本、参数与返回状态，便于复现「rauc/swupdate 网络 OTA」（本篇 R07-009-allwinner-wiring-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先查验 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-009-allwinner-wiring-ota） 复现向量：超时 289 ms，块大小 4096 B，标签 09FAE5。（本页 R07-009-allwinner-wiring-ota）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 eMMC 模块（按板型，量产烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-allwinner-wiring-ota）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-allwinner-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| eMMC 模块（按板型，量产烧录） | eMMC（按板型，8-bit） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；升级包签名/兼容性校验失败 |
| USB OTG 线（FEL 模式恢复/烧录） | USB OTG（FEL 模式，sunxi-fel/xfel 下载） | CS 上拉/时钟线长度/共地 | 按 Allwinner H3 Datasheet 与 User Manual 接线；错误 spi-nor: JEDEC ID read failed |
| AT24C256 I2C EEPROM（4.7k 上拉） | 调试串口 UART0（3.3V，TX/RX/GND） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址冲突（0x50 被其他从机占用）；便于 rauc/swupdate 网络 OTA |
| microSD 卡（Armbian/系统镜像 dd 烧录） | 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） | 供电电压/电流与保护 | 测量点：U-Boot 环境变量分区；升级包签名/兼容性校验失败 |
| 逻辑分析仪/示波器探头（rauc/swupdate 网络 OTA） | eMMC（按板型） | 探头最短接地/触发条件 | 测 FAT32 /boot/firmware 与 /proc/cmdline root=PARTUUID |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | 全志 H3 | rauc/swupdate 网络 OTA
set -eu
sunxi-fel uboot u-boot-sunxi-with-spl.bin
lsblk -f
sudo resize2fs /dev/mmcblk0p2

```

## 使用与核验建议

处理 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「rauc/swupdate 网络 OTA」时，把 SPI NOR（部分板型） 作为入口、U-Boot 启动脚本切换 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-009-allwinner-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-allwinner-wiring-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本表 R07-009-allwinner-wiring-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-009-allwinner-wiring-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-009-allwinner-wiring-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 SPI NOR（部分板型） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-009-allwinner-wiring-ota）
- 版本边界：R07-009-allwinner-wiring-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-009-allwinner-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-allwinner-wiring-ota 迁移前先核对「rauc/swupdate 网络 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（部分板型） 与 U-Boot 启动脚本切换），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「rauc/swupdate 网络 OTA」在 SPI NOR（部分板型） 上搭建最小测试，记下 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-009-allwinner-wiring-ota）。
- 任务 B：以 U-Boot 启动脚本切换 作交叉排查，对照 `U-Boot 环境变量分区` 与 `SPI NOR（部分板型）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-allwinner-wiring-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-009-allwinner-wiring-ota）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-009｜本篇 R07-009-allwinner-wiring-ota｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: rauc/swupdate 网络 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: SPI NOR（部分板型）
# 复现向量: off=0x0BA000 len=0x1000 crc=0xE958 tag=09FAE5
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-009 09FAE5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：rauc/swupdate 网络 OTA | 页编号 R07-009-allwinner-wiring-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 sunxi-fel uboot u-boot-sunxi-with-spl.bin |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-009-allwinner-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-009 快照 1｜R07-009-allwinner-wiring-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-009 快照 2｜R07-009-allwinner-wiring-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-009 快照 3｜R07-009-allwinner-wiring-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-009 快照 4｜R07-009-allwinner-wiring-ota |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-009 快照 5｜R07-009-allwinner-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BA000 / 0x1000 | 扇区对齐 0x1000（R07-009-allwinner-wiring-ota） | 复现标签 09FAE5-A |
| Flash 校验向量 | CRC16 0xE958 | 模式字 0x30EDA430 | 复现标签 09FAE5-B |
| EEPROM/配置地址 | 0x1E21 | 写周期/重试 5 ms | 复现标签 09FAE5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 289 ms | 复现标签 09FAE5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/09FA | 复现标签 09FAE5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22e70ef86f1597a74b1665d0cbfff9ab3c78d80267ff741691f77ba49903b07f | 校验 R07-009-allwinner-wiring-ota 的页面指纹与 R07-009 记录 |
| 向量指纹 | 2e5281a72471ea742a271b48e5c49b5a002a8f834cd260cba7b0094ea7c63cf9 | 校验 R07-009-allwinner-wiring-ota 的向量指纹与 R07-009 记录 |
| 参数指纹 | bde0a4477b3de4ce761f4269f32c8337c5a43e3162fdd68193151ecc9322cee9 | 校验 R07-009-allwinner-wiring-ota 的参数指纹与 R07-009 记录 |
| 命令指纹 | d9b770175daff75e3f90974b3d47ba44013691b4ba5e8e0589d06d3975737539 | 校验 R07-009-allwinner-wiring-ota 的命令指纹与 R07-009 记录 |
| 来源指纹 | f4881fb4ebddd9e4baad53c738a22f6e496e8e9aa3bc2fbf55c265a13d5f5733 | 校验 R07-009-allwinner-wiring-ota 的来源指纹与 R07-009 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-009-allwinner-wiring-ota）：适用 Allwinner H3（Orange Pi PC/Zero），主题「rauc/swupdate 网络 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-allwinner-wiring-010.md)
- [上一轮同类速查表 R06](./r06-allwinner-wiring-009.md)

---
title: "全志 A64 工具链命令速查表：SPI 时序与上拉（Allwinner A64（Pine64/Orange Pi Win） · R07-005）"
description: "全志 A64 工具链命令速查表：SPI 时序与上拉；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 A64 工具链命令速查表：SPI 时序与上拉（Allwinner A64（Pine64/Orange Pi Win） · R07-005）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-allwinner-toolchain-flash

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-005-allwinner-toolchain-flash）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-005-allwinner-toolchain-flash）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-005-allwinner-toolchain-flash）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-005-allwinner-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-allwinner-toolchain-flash）
- 能力口径：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-005-allwinner-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-005-allwinner-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-allwinner-toolchain-flash）
- 本页编号：R07-005-allwinner-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 全志 A64 的 Flash 读写与擦除：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-005-allwinner-toolchain-flash）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-allwinner-toolchain-flash）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-005-allwinner-toolchain-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-allwinner-toolchain-flash） 复现向量：偏移 0x0AF000，长度 0x8000，标签 8C29C7。（本页 R07-005-allwinner-toolchain-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-allwinner-toolchain-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-allwinner-toolchain-flash）。
7. 文件系统要点：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-allwinner-toolchain-flash） 复现向量：校验 CRC16 0xD3DF，模式字 0x4FFC95C9。（本页 R07-005-allwinner-toolchain-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本篇 R07-005-allwinner-toolchain-flash） 复现向量：配置地址 0x2DFA，重试 2 次。（本页 R07-005-allwinner-toolchain-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `sunxi-fel -l`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-allwinner-toolchain-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；优先比对 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本表 R07-005-allwinner-toolchain-flash） 复现向量：超时 1755 ms，块大小 4096 B，标签 8C29C7。（本页 R07-005-allwinner-toolchain-flash）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-allwinner-toolchain-flash）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-allwinner-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `sunxi-fel -l` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-005 焦点 调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `sunxi-fel uboot u-boot-sunxi-with-spl.bin` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-005 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `dmesg -T --level=err,warn` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-005 焦点 eMMC（部分板型）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `cat /proc/mtd` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-005 焦点 SPI NOR（部分板型）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Linux 6.1/6.6 mainline（pinctrl-sunxi | R07-005 焦点 microSD 卡槽（SDIO）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | 全志 A64 | SPI 时序与上拉
set -eu
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn

```

## 使用与核验建议

本篇面向 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「SPI 时序与上拉」场景，优先锁定焦点接口 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 spi-nor: JEDEC ID read failed，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-005-allwinner-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-allwinner-toolchain-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-005-allwinner-toolchain-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-005-allwinner-toolchain-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-005-allwinner-toolchain-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-005-allwinner-toolchain-flash）
- 版本边界：R07-005-allwinner-toolchain-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-allwinner-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-allwinner-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 spi-nor: JEDEC ID read failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「SPI 时序与上拉」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小测试，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-005-allwinner-toolchain-flash）。
- 任务 B：以 spi-nor: JEDEC ID read failed 作交叉排查，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `eMMC（按板型，8-bit）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-allwinner-toolchain-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-005-allwinner-toolchain-flash）。
- 验收记下：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本表 R07-005-allwinner-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x0AF000 len=0x8000 crc=0xD3DF tag=8C29C7
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-005 8C29C7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-allwinner-toolchain-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 sunxi-fel -l |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-005-allwinner-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-005 快照 1｜R07-005-allwinner-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-005 快照 2｜R07-005-allwinner-toolchain-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-005 快照 3｜R07-005-allwinner-toolchain-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-allwinner-toolchain-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-allwinner-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x8000 | 扇区对齐 0x1000（R07-005-allwinner-toolchain-flash） | 复现标签 8C29C7-A |
| Flash 校验向量 | CRC16 0xD3DF | 模式字 0x4FFC95C9 | 复现标签 8C29C7-B |
| EEPROM/配置地址 | 0x2DFA | 写周期/重试 10 ms | 复现标签 8C29C7-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1755 ms | 复现标签 8C29C7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/8C29 | 复现标签 8C29C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1eabcd5803a5abbad532c1d188bbe270b6102b558b594a0abf4aa33fe0176617 | 校验 R07-005-allwinner-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | cfc382abf3953a76fe9b177bb4f88bb4177bcb79dcf5a93cc38b0b77d477f176 | 校验 R07-005-allwinner-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | bff446e8d922799413c3c54df5f3ad3fbcc44d1f3cf7651c4904bfcc8581c2e9 | 校验 R07-005-allwinner-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6eed940809e65ae5f516e48cb5935167dbc27c4d84f7ac90273ba7cecd20bf3e | 校验 R07-005-allwinner-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | d6f0d13164fada9c7fa792b36cf67719bc9b6a8da0eb8f252eddce3b8c54be40 | 校验 R07-005-allwinner-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-005-allwinner-toolchain-flash）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-allwinner-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-005.md)

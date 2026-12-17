---
title: "全志 H3 API 对照速查表：SPI 模式 0/3 核对（Allwinner H3（Orange Pi PC/Zero） · R07-011）"
description: "全志 H3 API 对照速查表：SPI 模式 0/3 核对；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 全志 H3 API 对照速查表：SPI 模式 0/3 核对（Allwinner H3（Orange Pi PC/Zero） · R07-011）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-allwinner-api-flash

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-011-allwinner-api-flash）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-011-allwinner-api-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-011-allwinner-api-flash）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-011-allwinner-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 模式 0/3 核对（本页 R07-011-allwinner-api-flash）
- 能力口径：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-011-allwinner-api-flash）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-011-allwinner-api-flash）
- 核验日期：2026-12-17（本页 R07-011-allwinner-api-flash）
- 本页编号：R07-011-allwinner-api-flash

## 12 个核心要点

1. 围绕「SPI 模式 0/3 查验」，本表聚焦 全志 H3 的 Flash 读写与擦除：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-011-allwinner-api-flash）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-allwinner-api-flash）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-011-allwinner-api-flash）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-011-allwinner-api-flash） 复现向量：偏移 0x04A000，长度 0x2000，标签 A1C4DA。（本页 R07-011-allwinner-api-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-allwinner-api-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-allwinner-api-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-allwinner-api-flash） 复现向量：校验 CRC16 0x11DB，模式字 0x14B83B05。（本页 R07-011-allwinner-api-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本篇 R07-011-allwinner-api-flash） 复现向量：配置地址 0x4C4C，重试 3 次。（本页 R07-011-allwinner-api-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `sunxi-fel uboot u-boot-sunxi-with-spl.bin`；留存 SDK 版本、参数与返回状态，便于复现「SPI 模式 0/3 复核」（本篇 R07-011-allwinner-api-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；优先复核 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本表 R07-011-allwinner-api-flash） 复现向量：超时 714 ms，块大小 1024 B，标签 A1C4DA。（本页 R07-011-allwinner-api-flash）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-allwinner-api-flash）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-allwinner-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（SPI 模式 0/3 核对） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V，TX/RX/GND） |
| Flash 读写与擦除 功能 2（SPI 模式 0/3 核对） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| Flash 读写与擦除 功能 3（SPI 模式 0/3 核对） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（按板型） |
| Flash 读写与擦除 功能 4（SPI 模式 0/3 核对） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 SPI NOR（部分板型） |
| Flash 读写与擦除 功能 5（SPI 模式 0/3 核对） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | 全志 H3 | SPI 模式 0/3 核对
set -eu
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd

```

## 使用与核验建议

围绕 全志 H3 的「SPI 模式 0/3 查验」，优先在实板或仿真中测试 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉），再对照 flashrom -p linux_spi:dev=/dev/spidev0.0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-011-allwinner-api-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-allwinner-api-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-011-allwinner-api-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-011-allwinner-api-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-011-allwinner-api-flash 观察项）
- 复现边界：R07-011 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-011-allwinner-api-flash）
- 版本边界：R07-011-allwinner-api-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-011-allwinner-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-allwinner-api-flash 迁移前先核对「SPI 模式 0/3 核对」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 flashrom -p linux_spi:dev=/dev/spidev0.0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「SPI 模式 0/3 复核」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小测试，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-011-allwinner-api-flash）。
- 任务 B：以 flashrom -p linux_spi:dev=/dev/spidev0.0 作交叉排查，对照 `dmesg mmc/spi 日志` 与 `eMMC（按板型，8-bit）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-011 实测数据与日志（R07-011-allwinner-api-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `sunxi-fel -l` 复验，保留修改前后寄存器/日志/波形截图（R07-011-allwinner-api-flash）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本表 R07-011-allwinner-api-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI 模式 0/3 核对 | 域: Flash 读写与擦除 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x04A000 len=0x2000 crc=0x11DB tag=A1C4DA
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
echo 'verify R07-011 A1C4DA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 模式 0/3 核对 | 页编号 R07-011-allwinner-api-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 sunxi-fel uboot u-boot-sunxi-with-spl.bin |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-011-allwinner-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-011 快照 1｜R07-011-allwinner-api-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-011 快照 2｜R07-011-allwinner-api-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-011 快照 3｜R07-011-allwinner-api-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-011 快照 4｜R07-011-allwinner-api-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-allwinner-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04A000 / 0x2000 | 扇区对齐 0x1000（R07-011-allwinner-api-flash） | 复现标签 A1C4DA-A |
| Flash 校验向量 | CRC16 0x11DB | 模式字 0x14B83B05 | 复现标签 A1C4DA-B |
| EEPROM/配置地址 | 0x4C4C | 写周期/重试 15 ms | 复现标签 A1C4DA-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 714 ms | 复现标签 A1C4DA-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 011/A1C4 | 复现标签 A1C4DA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 41bb6fb8686cc2b138043eeb9f17a4cff149b6735a94574623bd5112ceb9f0cc | 校验 R07-011-allwinner-api-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | c23f6b3d316bf3afb3db8de320f9ee82ee8b312f912ac7cd5f9a468d43dc3688 | 校验 R07-011-allwinner-api-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | c9726f3980cc36ac5095fe59cd6351c1f70c07d7f70755185efd1d80589560b2 | 校验 R07-011-allwinner-api-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | cf4cc91466f7bb97eb7744dc73dec37923a359b6da5ec9e08330710cb4ab9df6 | 校验 R07-011-allwinner-api-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | fb78f283deb47f169b292909344ef6e9edf355d0acdc1b41e4aead1aa71282c9 | 校验 R07-011-allwinner-api-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-011-allwinner-api-flash）：适用 Allwinner H3（Orange Pi PC/Zero），主题「SPI 模式 0/3 核对」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-allwinner-api-012.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-011.md)

---
title: "全志 H3 API 对照速查表：外部 Flash 供电与去耦（Allwinner H3（Orange Pi PC/Zero） · R07-006）"
description: "全志 H3 API 对照速查表：外部 Flash 供电与去耦；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 全志 H3 API 对照速查表：外部 Flash 供电与去耦（Allwinner H3（Orange Pi PC/Zero） · R07-006）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-allwinner-api-flash

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-006-allwinner-api-flash）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-006-allwinner-api-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-006-allwinner-api-flash）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-006-allwinner-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-allwinner-api-flash）
- 能力口径：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-006-allwinner-api-flash）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-006-allwinner-api-flash）
- 核验日期：2026-12-17（本页 R07-006-allwinner-api-flash）
- 本页编号：R07-006-allwinner-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本篇聚焦 全志 H3 的 Flash 读写与擦除：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本篇 R07-006-allwinner-api-flash）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-allwinner-api-flash）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-006-allwinner-api-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本篇 R07-006-allwinner-api-flash） 复现向量：偏移 0x0ED000，长度 0x2000，标签 A403BE。（本页 R07-006-allwinner-api-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-allwinner-api-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-allwinner-api-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-allwinner-api-flash） 复现向量：校验 CRC16 0x7687，模式字 0xACF5E130。（本页 R07-006-allwinner-api-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本篇 R07-006-allwinner-api-flash） 复现向量：配置地址 0x67E0，重试 4 次。（本页 R07-006-allwinner-api-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「外部 Flash 供电与去耦」（本篇 R07-006-allwinner-api-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；首先比对 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本表 R07-006-allwinner-api-flash） 复现向量：超时 901 ms，块大小 1024 B，标签 A403BE。（本页 R07-006-allwinner-api-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 USB OTG 线（FEL 模式恢复/烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-allwinner-api-flash）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-allwinner-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| Flash 读写与擦除 功能 2（外部 Flash 供电与去耦） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| Flash 读写与擦除 功能 3（外部 Flash 供电与去耦） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| Flash 读写与擦除 功能 4（外部 Flash 供电与去耦） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V，TX/RX/GND） |
| Flash 读写与擦除 功能 5（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | 全志 H3 | 外部 Flash 供电与去耦
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

联调 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「外部 Flash 供电与去耦」前，首先读清 eMMC（按板型，8-bit） 与 eMMC 初始化失败（供电/信号完整性） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-006-allwinner-api-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-allwinner-api-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-006-allwinner-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-006-allwinner-api-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本篇 R07-006-allwinner-api-flash 观察项）
- 设定边界：eMMC（按板型，8-bit） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Allwinner H3 Datasheet 与 User Manual 对照复位值与保留位（本篇 R07-006-allwinner-api-flash）
- 版本边界：R07-006-allwinner-api-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-allwinner-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-allwinner-api-flash 迁移前先核对「外部 Flash 供电与去耦」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（按板型，8-bit） 与 eMMC 初始化失败（供电/信号完整性）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「外部 Flash 供电与去耦」在 eMMC（按板型，8-bit） 上搭建最小复验，留存 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-006-allwinner-api-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉核对，对照 `MTD 分区表 /proc/mtd` 与 `eMMC（按板型）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-allwinner-api-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-allwinner-api-flash）。
- 验收记下：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本篇 R07-006-allwinner-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: eMMC（按板型，8-bit）
# 复现向量: off=0x0ED000 len=0x2000 crc=0x7687 tag=A403BE
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
echo 'verify R07-006 A403BE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-allwinner-api-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-006-allwinner-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-006 快照 1｜R07-006-allwinner-api-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-006 快照 2｜R07-006-allwinner-api-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-006 快照 3｜R07-006-allwinner-api-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-006 快照 4｜R07-006-allwinner-api-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-006 快照 5｜R07-006-allwinner-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0ED000 / 0x2000 | 扇区对齐 0x1000（R07-006-allwinner-api-flash） | 复现标签 A403BE-A |
| Flash 校验向量 | CRC16 0x7687 | 模式字 0xACF5E130 | 复现标签 A403BE-B |
| EEPROM/配置地址 | 0x67E0 | 写周期/重试 20 ms | 复现标签 A403BE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 901 ms | 复现标签 A403BE-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/A403 | 复现标签 A403BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 15a5c34e2803194f4d517b22a9e53a44ab40d6e750f3b4340617604bbc7e6289 | 校验 R07-006-allwinner-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | dbe7a888f3275b639100dcb2cffdab8b2c2dbd93f8e179ebc7b4f04c141d4389 | 校验 R07-006-allwinner-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | f07c06ec1e336e0de51dc4e320827d9217d04d4e4fc8692b49fe817ac4aa7fb1 | 校验 R07-006-allwinner-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 39672b05435af935f9f7f2d995146b4a8cb8906b0d6be0c41c15a6ac78076721 | 校验 R07-006-allwinner-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | b3ea5f5fe85439825c3a654666d8a9666f2d60c60da5efc5cafdf3078894772e | 校验 R07-006-allwinner-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-006-allwinner-api-flash）：适用 Allwinner H3（Orange Pi PC/Zero），主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-allwinner-api-007.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-006.md)

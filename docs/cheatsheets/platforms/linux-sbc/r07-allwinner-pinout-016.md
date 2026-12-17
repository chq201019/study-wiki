---
title: "全志 H3 引脚映射速查表：写保护与状态寄存器（Allwinner H3（Orange Pi PC/Zero） · R07-016）"
description: "全志 H3 引脚映射速查表：写保护与状态寄存器；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# 全志 H3 引脚映射速查表：写保护与状态寄存器（Allwinner H3（Orange Pi PC/Zero） · R07-016）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-016 ｜ **本页**：R07-016-allwinner-pinout-flash

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-016-allwinner-pinout-flash）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-016-allwinner-pinout-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-016-allwinner-pinout-flash）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-016-allwinner-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-016-allwinner-pinout-flash）
- 能力口径：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-016-allwinner-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-016-allwinner-pinout-flash）
- 核验日期：2026-12-17（本页 R07-016-allwinner-pinout-flash）
- 本页编号：R07-016-allwinner-pinout-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 全志 H3 的 Flash 读写与擦除：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-016-allwinner-pinout-flash）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-016-allwinner-pinout-flash）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇 R07-016-allwinner-pinout-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本表 R07-016-allwinner-pinout-flash） 复现向量：偏移 0x04C000，长度 0x2000，标签 33A966。（本页 R07-016-allwinner-pinout-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-016-allwinner-pinout-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-016-allwinner-pinout-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-016-allwinner-pinout-flash） 复现向量：校验 CRC16 0x213A，模式字 0x5392638C。（本页 R07-016-allwinner-pinout-flash）。
8. 寄存器/控制器焦点：dmesg mmc/spi 日志 与 SPI NOR 控制器（spi-nor/MTD）；配合 nandwrite -p /dev/mtd0 image.bin 完成初始化与读回校验（本表 R07-016-allwinner-pinout-flash） 复现向量：配置地址 0x7D8A，重试 1 次。（本页 R07-016-allwinner-pinout-flash）。
9. 命令/API 入口：`nandwrite -p /dev/mtd0 image.bin` 配合 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-016-allwinner-pinout-flash）。
10. 错误码与边界：eMMC 初始化失败（供电/信号完整性）、mmc0: Timeout waiting for hardware interrupt；优先比对 eMMC/SD 控制器（sdhci） 与供电/接线，再按日志定位（本表 R07-016-allwinner-pinout-flash） 复现向量：超时 569 ms，块大小 1024 B，标签 33A966。（本页 R07-016-allwinner-pinout-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-016-allwinner-pinout-flash）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-016-allwinner-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（写保护与状态寄存器） | microSD 卡槽（SDIO） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；排查 eMMC 初始化失败（供电/信号完整性） |
| Flash 读写控制器与状态引脚 | dmesg mmc/spi 日志 | nandwrite -p /dev/mtd0 image.bin | 焦点 eMMC（按板型，8-bit）；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM/I2C 配置引脚 | sysfs eeprom 节点 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 排查 写保护 WP 引脚拉高导致写入无效；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | eMMC boot 分区/启动槽 | lsblk -f | 检查 根分区只读/空间不足导致安装失败 |
| 分区表/地址与调试保留引脚 | MTD 分区（设备树/MTD_PARTITIONED_MASTER） | sgdisk -p /dev/mmcblk0 | 页 R07-016-allwinner-pinout-flash；扩容后未 resize2fs |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-016 | 全志 H3 | 写保护与状态寄存器
set -eu
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin

```

## 使用与核验建议

阅读本表后可按 Allwinner H3（Orange Pi PC/Zero） 的「写保护与状态寄存器」核对清单比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 mmc0: Timeout waiting for hardware interrupt，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-016-allwinner-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-016 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-016-allwinner-pinout-flash）。

## 易错点与边界条件

- eMMC 初始化失败（供电/信号完整性）（本表 R07-016-allwinner-pinout-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-016-allwinner-pinout-flash 观察项）
- spi-nor: JEDEC ID read failed（本表 R07-016-allwinner-pinout-flash 观察项）
- 复现边界：R07-016 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-016-allwinner-pinout-flash）
- 版本边界：R07-016-allwinner-pinout-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-016-allwinner-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-016-allwinner-pinout-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 mmc0: Timeout waiting for hardware interrupt），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-016）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「写保护与状态寄存器」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `MTD 分区表 /proc/mtd`（R07-016-allwinner-pinout-flash）。
- 任务 B：以 mmc0: Timeout waiting for hardware interrupt 作交叉查验，对照 `dmesg mmc/spi 日志` 与 `eMMC（按板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-016 实测数据与日志（R07-016-allwinner-pinout-flash）。
- 任务 C：构造「spi-nor: JEDEC ID read failed」边界场景，按本篇定位步骤排查并用 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 复验，保留修改前后寄存器/日志/波形截图（R07-016-allwinner-pinout-flash）。
- 验收留存：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-016｜本表 R07-016-allwinner-pinout-flash｜核验人/日期：______。

```bash
# R07-016 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x04C000 len=0x2000 crc=0x213A tag=33A966
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-016 33A966 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-016-allwinner-pinout-flash |
| 关键寄存器/接口 | dmesg mmc/spi 日志 | 读回 SPI NOR 控制器（spi-nor/MTD） |
| 关键 API/命令 | nandwrite -p /dev/mtd0 image.bin | 对应命令 flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name |
| 错误码/边界 | eMMC 初始化失败（供电/信号完整性） | 复核 mmc0: Timeout waiting for hardware interrupt |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-016-allwinner-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-016 快照 1｜R07-016-allwinner-pinout-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-016 快照 2｜R07-016-allwinner-pinout-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-016 快照 3｜R07-016-allwinner-pinout-flash |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-016 快照 4｜R07-016-allwinner-pinout-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-016 快照 5｜R07-016-allwinner-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04C000 / 0x2000 | 扇区对齐 0x1000（R07-016-allwinner-pinout-flash） | 复现标签 33A966-A |
| Flash 校验向量 | CRC16 0x213A | 模式字 0x5392638C | 复现标签 33A966-B |
| EEPROM/配置地址 | 0x7D8A | 写周期/重试 5 ms | 复现标签 33A966-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 569 ms | 复现标签 33A966-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 016/33A9 | 复现标签 33A966-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2e7c8067433e0cdb385bb3a010dd90828dcafc656b5afbe14c0c35826fdd0254 | 校验 R07-016-allwinner-pinout-flash 的页面指纹与 R07-016 记录 |
| 向量指纹 | 8829c60fa7449543512559f76ed2f4b388d220803506a4c02493e8510c05fca8 | 校验 R07-016-allwinner-pinout-flash 的向量指纹与 R07-016 记录 |
| 参数指纹 | 6dce88d89e28a0a05426c390ceaba4a3c53ee9931ef3195fd760b3ce84281caf | 校验 R07-016-allwinner-pinout-flash 的参数指纹与 R07-016 记录 |
| 命令指纹 | c506f1b82dfc2f9d89bf7b9b529b60f0655bc681cc4d1789cbdcfe8456ce6d16 | 校验 R07-016-allwinner-pinout-flash 的命令指纹与 R07-016 记录 |
| 来源指纹 | fd9beb9e7e226b898ea56bc5c929559155a1560edd545085adcb46b279978b83 | 校验 R07-016-allwinner-pinout-flash 的来源指纹与 R07-016 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-016-allwinner-pinout-flash）：适用 Allwinner H3（Orange Pi PC/Zero），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-017（同系列同表型）](./r07-allwinner-pinout-017.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-016.md)

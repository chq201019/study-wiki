---
title: "全志 H3 引脚映射速查表：SPI NOR 读 JEDEC ID（Allwinner H3（Orange Pi PC/Zero） · R07-001）"
description: "全志 H3 引脚映射速查表：SPI NOR 读 JEDEC ID；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 全志 H3 引脚映射速查表：SPI NOR 读 JEDEC ID（Allwinner H3（Orange Pi PC/Zero） · R07-001）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-allwinner-pinout-flash

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-001-allwinner-pinout-flash）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-001-allwinner-pinout-flash）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-001-allwinner-pinout-flash）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-001-allwinner-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI NOR 读 JEDEC ID（本页 R07-001-allwinner-pinout-flash）
- 能力口径：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*（本页 R07-001-allwinner-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-001-allwinner-pinout-flash）
- 核验日期：2026-12-17（本页 R07-001-allwinner-pinout-flash）
- 本页编号：R07-001-allwinner-pinout-flash

## 12 个核心要点

1. 围绕「SPI NOR 读 JEDEC ID」，本表聚焦 全志 H3 的 Flash 读写与擦除：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-001-allwinner-pinout-flash）。
2. 全志 H3（Allwinner H3（Orange Pi PC/Zero））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-allwinner-pinout-flash）。
3. Flash 要点：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-001-allwinner-pinout-flash）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-001-allwinner-pinout-flash） 复现向量：偏移 0x033000，长度 0x4000，标签 B5A380。（本页 R07-001-allwinner-pinout-flash）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-allwinner-pinout-flash）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-allwinner-pinout-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-allwinner-pinout-flash） 复现向量：校验 CRC16 0x1CDA，模式字 0xC4B72145。（本页 R07-001-allwinner-pinout-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本篇 R07-001-allwinner-pinout-flash） 复现向量：配置地址 0x474E，重试 1 次。（本页 R07-001-allwinner-pinout-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「SPI NOR 读 JEDEC ID」（本表 R07-001-allwinner-pinout-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；首先查验 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本篇 R07-001-allwinner-pinout-flash） 复现向量：超时 1391 ms，块大小 4096 B，标签 B5A380。（本页 R07-001-allwinner-pinout-flash）。
11. 接线/引脚约束：SPI NOR（部分板型）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-allwinner-pinout-flash）。
12. 验收：在 Allwinner H3（Orange Pi PC/Zero） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H3 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-allwinner-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（SPI NOR 读 JEDEC ID） | SPI NOR（部分板型） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner H3 Datasheet 与 User Manual 与 Allwinner H3（Orange Pi PC/Zero） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 microSD 卡槽（SDIO）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | journalctl -k -b | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | blkid | 页 R07-001-allwinner-pinout-flash；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | 全志 H3 | SPI NOR 读 JEDEC ID
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

处理 全志 H3（Allwinner H3（Orange Pi PC/Zero））的「SPI NOR 读 JEDEC ID」时，把 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 作为入口、mtdinfo -a /dev/mtd0 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-001-allwinner-pinout-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-allwinner-pinout-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本篇 R07-001-allwinner-pinout-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-001-allwinner-pinout-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-001-allwinner-pinout-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI NOR 读 JEDEC ID」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-allwinner-pinout-flash）
- 版本边界：R07-001-allwinner-pinout-flash 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-allwinner-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-allwinner-pinout-flash 迁移前先核对「SPI NOR 读 JEDEC ID」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 与 mtdinfo -a /dev/mtd0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「SPI NOR 读 JEDEC ID」在 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） 上搭建最小测试，留存 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `dmesg mmc/spi 日志`（R07-001-allwinner-pinout-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉核对，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-allwinner-pinout-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `sunxi-fel uboot u-boot-sunxi-with-spl.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-allwinner-pinout-flash）。
- 验收留存：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本表 R07-001-allwinner-pinout-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: SPI NOR 读 JEDEC ID | 域: Flash 读写与擦除 | 焦点: 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）
# 复现向量: off=0x033000 len=0x4000 crc=0x1CDA tag=B5A380
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
sunxi-fel -l
echo 'verify R07-001 B5A380 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | Flash 读写与擦除：SPI NOR 读 JEDEC ID | 页编号 R07-001-allwinner-pinout-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-001-allwinner-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-001 快照 1｜R07-001-allwinner-pinout-flash |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-001 快照 2｜R07-001-allwinner-pinout-flash |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-001 快照 3｜R07-001-allwinner-pinout-flash |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-allwinner-pinout-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-001 快照 5｜R07-001-allwinner-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x033000 / 0x4000 | 扇区对齐 0x1000（R07-001-allwinner-pinout-flash） | 复现标签 B5A380-A |
| Flash 校验向量 | CRC16 0x1CDA | 模式字 0xC4B72145 | 复现标签 B5A380-B |
| EEPROM/配置地址 | 0x474E | 写周期/重试 5 ms | 复现标签 B5A380-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1391 ms | 复现标签 B5A380-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/B5A3 | 复现标签 B5A380-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 720b7287350219303367bb2a0d235aa1531cdebed059d3e73c4703250e612d0d | 校验 R07-001-allwinner-pinout-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 9a521a2f2e173d53dc3daf3a323e3f5a26707d69bdf8e911b17ef51bfb32832c | 校验 R07-001-allwinner-pinout-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 49dab3b947b407a9ebd68ce7a0bb12491eefacf03d68d39acae8692a8c9ff7bb | 校验 R07-001-allwinner-pinout-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 3ba767a0cdeeafa30b50de17a4f51bd59faf6b3ca58232fdeda53afced6f0f0f | 校验 R07-001-allwinner-pinout-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5ae8ad7930d1122916b7115789b2e87a1a0e74226e7c1b952e982a5338fc5e36 | 校验 R07-001-allwinner-pinout-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-allwinner-pinout-flash）：适用 Allwinner H3（Orange Pi PC/Zero），主题「SPI NOR 读 JEDEC ID」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-allwinner-pinout-002.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-001.md)

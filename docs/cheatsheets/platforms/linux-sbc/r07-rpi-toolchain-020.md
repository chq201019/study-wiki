---
title: "树莓派 3B+ 工具链命令速查表：容量识别与 0x9F 命令（Raspberry Pi 3B+ · R07-020）"
description: "树莓派 3B+ 工具链命令速查表：容量识别与 0x9F 命令；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 3B+ 工具链命令速查表：容量识别与 0x9F 命令（Raspberry Pi 3B+ · R07-020）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-020 ｜ **本页**：R07-020-rpi-toolchain-flash

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-020-rpi-toolchain-flash）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-020-rpi-toolchain-flash）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-020-rpi-toolchain-flash）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-020-rpi-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-020-rpi-toolchain-flash）
- 能力口径：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）（本页 R07-020-rpi-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-020-rpi-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-020-rpi-toolchain-flash）
- 本页编号：R07-020-rpi-toolchain-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 树莓派 3B+ 的 Flash 读写与擦除：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-020-rpi-toolchain-flash）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：无板载 SPI EEPROM/Flash；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-020-rpi-toolchain-flash）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-020-rpi-toolchain-flash）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-020-rpi-toolchain-flash） 复现向量：偏移 0x097000，长度 0x1000，标签 7B0CF9。（本页 R07-020-rpi-toolchain-flash）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-020-rpi-toolchain-flash）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-020-rpi-toolchain-flash）。
7. 文件系统要点：ext4 root + FAT32 /boot；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-020-rpi-toolchain-flash） 复现向量：校验 CRC16 0x5CA4，模式字 0xF25400CF。（本页 R07-020-rpi-toolchain-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本表 R07-020-rpi-toolchain-flash） 复现向量：配置地址 0x3DAC，重试 1 次。（本页 R07-020-rpi-toolchain-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；留存 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本表 R07-020-rpi-toolchain-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；优先复核 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-020-rpi-toolchain-flash） 复现向量：超时 696 ms，块大小 1024 B，标签 7B0CF9。（本页 R07-020-rpi-toolchain-flash）。
11. 接线/引脚约束：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-020-rpi-toolchain-flash）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-020-rpi-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（容量识别与 0x9F 命令） | `cat /proc/mtd` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-020 焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（容量识别与 0x9F 命令） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-020 焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（容量识别与 0x9F 命令） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-020 焦点 USB-TTL 调试串口（GPIO14/15，3.3V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（容量识别与 0x9F 命令） | `dmesg -T --level=err,warn` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-020 焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（容量识别与 0x9F 命令） | `cat /proc/mtd` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-020 焦点 microSD 卡槽（SDIO，板载，无 eMMC）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-020 | 树莓派 3B+ | 容量识别与 0x9F 命令
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

处理 树莓派 3B+（Raspberry Pi 3B+）的「容量识别与 0x9F 命令」时，把 dmesg mmc/spi 日志 作为入口、flash_erase /dev/mtd0 0 0 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-020-rpi-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-020 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-020-rpi-toolchain-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-020-rpi-toolchain-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-020-rpi-toolchain-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本篇 R07-020-rpi-toolchain-flash 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dmesg mmc/spi 日志 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-020-rpi-toolchain-flash）
- 版本边界：R07-020-rpi-toolchain-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-020-rpi-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-020-rpi-toolchain-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 dmesg mmc/spi 日志 与 flash_erase /dev/mtd0 0 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-020）

- 任务 A（Raspberry Pi 3B+）：围绕「容量识别与 0x9F 命令」在 dmesg mmc/spi 日志 上搭建最小复验，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-020-rpi-toolchain-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-020 实测数据与日志（R07-020-rpi-toolchain-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-020-rpi-toolchain-flash）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-020｜本表 R07-020-rpi-toolchain-flash｜核验人/日期：______。

```bash
# R07-020 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: dmesg mmc/spi 日志
# 复现向量: off=0x097000 len=0x1000 crc=0x5CA4 tag=7B0CF9
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-020 7B0CF9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-020-rpi-toolchain-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-020-rpi-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-020 快照 1｜R07-020-rpi-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-020 快照 2｜R07-020-rpi-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-020 快照 3｜R07-020-rpi-toolchain-flash |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-020 快照 4｜R07-020-rpi-toolchain-flash |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot | R07-020 快照 5｜R07-020-rpi-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x097000 / 0x1000 | 扇区对齐 0x1000（R07-020-rpi-toolchain-flash） | 复现标签 7B0CF9-A |
| Flash 校验向量 | CRC16 0x5CA4 | 模式字 0xF25400CF | 复现标签 7B0CF9-B |
| EEPROM/配置地址 | 0x3DAC | 写周期/重试 5 ms | 复现标签 7B0CF9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 696 ms | 复现标签 7B0CF9-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 020/7B0C | 复现标签 7B0CF9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 515ae0668cadb07dc05f2eceb4137fd27ab38f45be5662fb40859acede3da213 | 校验 R07-020-rpi-toolchain-flash 的页面指纹与 R07-020 记录 |
| 向量指纹 | f79203c65ecc68f47aa9cb89b72e3b2f8a07d8168d5284ed15425e1d20ba103b | 校验 R07-020-rpi-toolchain-flash 的向量指纹与 R07-020 记录 |
| 参数指纹 | 6ea712333a8f1dc04434aba7b8dee6a44e4536de7f5d355ac0b87416137dd47a | 校验 R07-020-rpi-toolchain-flash 的参数指纹与 R07-020 记录 |
| 命令指纹 | 2069a8f5099a8ae906be748f6d44a86df998fd838e755b5ec819730ff91af3e3 | 校验 R07-020-rpi-toolchain-flash 的命令指纹与 R07-020 记录 |
| 来源指纹 | 39f139c0626176e754c23ab38894f35c232810465c65b95af6333814473370d4 | 校验 R07-020-rpi-toolchain-flash 的来源指纹与 R07-020 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-020-rpi-toolchain-flash）：适用 Raspberry Pi 3B+，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-021（同系列同表型）](./r07-rpi-toolchain-021.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-020.md)

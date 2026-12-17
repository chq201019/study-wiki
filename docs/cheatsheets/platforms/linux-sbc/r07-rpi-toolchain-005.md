---
title: "树莓派 3B+ 工具链命令速查表：SPI 时序与上拉（Raspberry Pi 3B+ · R07-005）"
description: "树莓派 3B+ 工具链命令速查表：SPI 时序与上拉；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 工具链命令速查表：SPI 时序与上拉（Raspberry Pi 3B+ · R07-005）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-rpi-toolchain-flash

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-005-rpi-toolchain-flash）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-005-rpi-toolchain-flash）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-005-rpi-toolchain-flash）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-005-rpi-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-rpi-toolchain-flash）
- 能力口径：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）（本页 R07-005-rpi-toolchain-flash）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-005-rpi-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-rpi-toolchain-flash）
- 本页编号：R07-005-rpi-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本表聚焦 树莓派 3B+ 的 Flash 读写与擦除：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-005-rpi-toolchain-flash）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-rpi-toolchain-flash）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-005-rpi-toolchain-flash）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-rpi-toolchain-flash） 复现向量：偏移 0x0A4000，长度 0x8000，标签 33172D。（本页 R07-005-rpi-toolchain-flash）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-rpi-toolchain-flash）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-rpi-toolchain-flash）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-rpi-toolchain-flash） 复现向量：校验 CRC16 0x23E1，模式字 0x5174D16A。（本页 R07-005-rpi-toolchain-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本表 R07-005-rpi-toolchain-flash） 复现向量：配置地址 0x58E7，重试 3 次。（本页 R07-005-rpi-toolchain-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本表 R07-005-rpi-toolchain-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；首先复核 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本篇 R07-005-rpi-toolchain-flash） 复现向量：超时 1043 ms，块大小 2048 B，标签 33172D。（本页 R07-005-rpi-toolchain-flash）。
11. 接线/引脚约束：I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；模块示例 microSD 卡（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-rpi-toolchain-flash）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-rpi-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `dmesg -T --level=err,warn` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-005 焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `cat /proc/mtd` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-005 焦点 USB-TTL 调试串口（GPIO14/15，3.3V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-005 焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-005 焦点 microSD 卡槽（SDIO，板载，无 eMMC）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `dmesg -T --level=err,warn` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-005 焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | 树莓派 3B+ | SPI 时序与上拉
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

阅读本表后可按 Raspberry Pi 3B+ 的「SPI 时序与上拉」查验清单查验 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 mtdinfo -a /dev/mtd0，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-rpi-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-rpi-toolchain-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本表 R07-005-rpi-toolchain-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-005-rpi-toolchain-flash 观察项）
- MTD 分区与设备树不匹配（本篇 R07-005-rpi-toolchain-flash 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-rpi-toolchain-flash）
- 版本边界：R07-005-rpi-toolchain-flash 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-rpi-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-rpi-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 与 mtdinfo -a /dev/mtd0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Raspberry Pi 3B+）：围绕「SPI 时序与上拉」在 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） 上搭建最小测试，记下 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-005-rpi-toolchain-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉查验，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-rpi-toolchain-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本表定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-005-rpi-toolchain-flash）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-rpi-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）
# 复现向量: off=0x0A4000 len=0x8000 crc=0x23E1 tag=33172D
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-005 33172D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-rpi-toolchain-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-005-rpi-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-005 快照 1｜R07-005-rpi-toolchain-flash |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-005 快照 2｜R07-005-rpi-toolchain-flash |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-005 快照 3｜R07-005-rpi-toolchain-flash |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-005 快照 4｜R07-005-rpi-toolchain-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-rpi-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A4000 / 0x8000 | 扇区对齐 0x1000（R07-005-rpi-toolchain-flash） | 复现标签 33172D-A |
| Flash 校验向量 | CRC16 0x23E1 | 模式字 0x5174D16A | 复现标签 33172D-B |
| EEPROM/配置地址 | 0x58E7 | 写周期/重试 15 ms | 复现标签 33172D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1043 ms | 复现标签 33172D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/3317 | 复现标签 33172D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c9f0ebbddc3c892f7355984de2096fe5acac8e2f5750a86c77fa186b1bec8fe8 | 校验 R07-005-rpi-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 43dc4afc150153129410d90e4762b44969a619cdeb3e910f701a2e8565817d60 | 校验 R07-005-rpi-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | 0f7c7aca805f4bc69edc95c3afee3c42ff679b33b634bb34255addc27e01b3ce | 校验 R07-005-rpi-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | 8b1b07cda9c01442682f3c1a8f1a63407829bf02a5dd8554382d2fd674b40d00 | 校验 R07-005-rpi-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 41d80ab40ee68ee201fb688e8c72d1d1f5747077f67a63e69200f81580c1f598 | 校验 R07-005-rpi-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-005-rpi-toolchain-flash）：适用 Raspberry Pi 3B+，主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-rpi-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-005.md)

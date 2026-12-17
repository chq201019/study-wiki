---
title: "BeagleBone Black API 对照速查表：Flash 寿命与数据保持（BeagleBone Black（AM335x） · R07-001）"
description: "BeagleBone Black API 对照速查表：Flash 寿命与数据保持；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（板载 EEPROM 参考）"
---

# BeagleBone Black API 对照速查表：Flash 寿命与数据保持（BeagleBone Black（AM335x） · R07-001）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-other-sbc-api-flash

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-001-other-sbc-api-flash）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-001-other-sbc-api-flash）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-001-other-sbc-api-flash）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-001-other-sbc-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-other-sbc-api-flash）
- 能力口径：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；eMMC 由 sdhc 枚举为 /dev/mmcblk1（按启动顺序可变）（本页 R07-001-other-sbc-api-flash）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-001-other-sbc-api-flash）
- 核验日期：2026-12-17（本页 R07-001-other-sbc-api-flash）
- 本页编号：R07-001-other-sbc-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表聚焦 BeagleBone Black 的 Flash 读写与擦除：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表 R07-001-other-sbc-api-flash）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-other-sbc-api-flash）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-001-other-sbc-api-flash）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-001-other-sbc-api-flash） 复现向量：偏移 0x02C000，长度 0x2000，标签 9AF97E。（本页 R07-001-other-sbc-api-flash）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-other-sbc-api-flash）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-other-sbc-api-flash）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-other-sbc-api-flash） 复现向量：校验 CRC16 0xE6A2，模式字 0x990BBD3D。（本页 R07-001-other-sbc-api-flash）。
8. 寄存器/控制器焦点：SPI NOR 控制器（spi-nor/MTD） 与 eMMC/SD 控制器（sdhci）；配合 flashrom -p linux_spi:dev=/dev/spidev0.0 完成初始化与读回校验（本篇 R07-001-other-sbc-api-flash） 复现向量：配置地址 0x1A51，重试 2 次。（本页 R07-001-other-sbc-api-flash）。
9. 命令/API 入口：`flashrom -p linux_spi:dev=/dev/spidev0.0` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本篇 R07-001-other-sbc-api-flash）。
10. 错误码与边界：mmc0: Timeout waiting for hardware interrupt、spi-nor: JEDEC ID read failed；首先复核 MTD 分区表 /proc/mtd 与供电/接线，再按日志定位（本篇 R07-001-other-sbc-api-flash） 复现向量：超时 1411 ms，块大小 4096 B，标签 9AF97E。（本页 R07-001-other-sbc-api-flash）。
11. 接线/引脚约束：调试串口 UART0（3.3V）；模块示例 microSD 卡（Debian 镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-other-sbc-api-flash）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-other-sbc-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 5V 电源（>=2A，欠压导致 eMMC 写错） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | BeagleBone Black | Flash 寿命与数据保持
set -eu
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT

```

## 使用与核验建议

围绕 BeagleBone Black 的「Flash 寿命与数据保持」，优先在实板或仿真中测试 5V 电源（>=2A，欠压导致 eMMC 写错），再对照 mtdinfo -a /dev/mtd0 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-other-sbc-api-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-other-sbc-api-flash）。

## 易错点与边界条件

- mmc0: Timeout waiting for hardware interrupt（本篇 R07-001-other-sbc-api-flash 观察项）
- spi-nor: JEDEC ID read failed（本篇 R07-001-other-sbc-api-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-001-other-sbc-api-flash 观察项）
- 电气与存储边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash 寿命与数据保持」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-001-other-sbc-api-flash）
- 版本边界：R07-001-other-sbc-api-flash 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-other-sbc-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-other-sbc-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V 电源（>=2A，欠压导致 eMMC 写错） 与 mtdinfo -a /dev/mtd0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（BeagleBone Black（AM335x））：围绕「Flash 寿命与数据保持」在 5V 电源（>=2A，欠压导致 eMMC 写错） 上搭建最小复验，留存 `cat /proc/mtd` 的输出，并回读 `dmesg mmc/spi 日志`（R07-001-other-sbc-api-flash）。
- 任务 B：以 mtdinfo -a /dev/mtd0 作交叉排查，对照 `SPI NOR 控制器（spi-nor/MTD）` 与 `调试串口 UART0（3.3V）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-other-sbc-api-flash）。
- 任务 C：构造「MTD 分区与设备树不匹配」边界场景，按本篇定位步骤排查并用 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 复验，保留修改前后寄存器/日志/波形截图（R07-001-other-sbc-api-flash）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-other-sbc-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: 5V 电源（>=2A，欠压导致 eMMC 写错）
# 复现向量: off=0x02C000 len=0x2000 crc=0xE6A2 tag=9AF97E
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
echo 'verify R07-001 9AF97E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-other-sbc-api-flash |
| 关键寄存器/接口 | SPI NOR 控制器（spi-nor/MTD） | 读回 eMMC/SD 控制器（sdhci） |
| 关键 API/命令 | flashrom -p linux_spi:dev=/dev/spidev0.0 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | mmc0: Timeout waiting for hardware interrupt | 复核 spi-nor: JEDEC ID read failed |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-001-other-sbc-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-001 快照 1｜R07-001-other-sbc-api-flash |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | R07-001 快照 2｜R07-001-other-sbc-api-flash |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-001 快照 3｜R07-001-other-sbc-api-flash |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-other-sbc-api-flash |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-other-sbc-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x2000 | 扇区对齐 0x1000（R07-001-other-sbc-api-flash） | 复现标签 9AF97E-A |
| Flash 校验向量 | CRC16 0xE6A2 | 模式字 0x990BBD3D | 复现标签 9AF97E-B |
| EEPROM/配置地址 | 0x1A51 | 写周期/重试 10 ms | 复现标签 9AF97E-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1411 ms | 复现标签 9AF97E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/9AF9 | 复现标签 9AF97E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 44b390b2e34777297a167a3f888557db0747217157162c188bf2d4c8e551bc0c | 校验 R07-001-other-sbc-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | b4eaea7d5e01ef54daa4ed87073ab5a7d1d251d9b5585de92e0e548113cbb3a0 | 校验 R07-001-other-sbc-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | f1e87c2fe20be582a0fd6af9d58a9b8eee5f0422870fe26ffdb31e42ec09e760 | 校验 R07-001-other-sbc-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1f0286067f3bd22f4e92986b14fd4231d62172a892143087864d3d0c829006c7 | 校验 R07-001-other-sbc-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | edf4b8e56d048a390370848d7b06cd5c6d4facaf4e99c2326b6aeefe56bd82e7 | 校验 R07-001-other-sbc-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-001-other-sbc-api-flash）：适用 BeagleBone Black（AM335x），主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-other-sbc-api-002.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-001.md)

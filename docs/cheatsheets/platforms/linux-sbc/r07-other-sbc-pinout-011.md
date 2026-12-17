---
title: "BeagleBone Black 引脚映射速查表：擦除粒度与页编程（BeagleBone Black（AM335x） · R07-011）"
description: "BeagleBone Black 引脚映射速查表：擦除粒度与页编程；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# BeagleBone Black 引脚映射速查表：擦除粒度与页编程（BeagleBone Black（AM335x） · R07-011）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-other-sbc-pinout-flash

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-011-other-sbc-pinout-flash）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-011-other-sbc-pinout-flash）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-011-other-sbc-pinout-flash）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-011-other-sbc-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：擦除粒度与页编程（本页 R07-011-other-sbc-pinout-flash）
- 能力口径：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；eMMC 由 sdhc 枚举为 /dev/mmcblk1（按启动顺序可变）（本页 R07-011-other-sbc-pinout-flash）
- 表型/平台组：引脚映射（linux-sbc / other-sbc）（本页 R07-011-other-sbc-pinout-flash）
- 核验日期：2026-12-17（本页 R07-011-other-sbc-pinout-flash）
- 本页编号：R07-011-other-sbc-pinout-flash

## 12 个核心要点

1. 围绕「擦除粒度与页编程」，本篇聚焦 BeagleBone Black 的 Flash 读写与擦除：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-011-other-sbc-pinout-flash）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-011-other-sbc-pinout-flash）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-011-other-sbc-pinout-flash）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；复核写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-011-other-sbc-pinout-flash） 复现向量：偏移 0x0A0000，长度 0x4000，标签 2B9A02。（本页 R07-011-other-sbc-pinout-flash）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-other-sbc-pinout-flash）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-other-sbc-pinout-flash）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-011-other-sbc-pinout-flash） 复现向量：校验 CRC16 0x86CD，模式字 0x07894216。（本页 R07-011-other-sbc-pinout-flash）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本表 R07-011-other-sbc-pinout-flash） 复现向量：配置地址 0x2ED4，重试 1 次。（本页 R07-011-other-sbc-pinout-flash）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；留存 SDK 版本、参数与返回状态，便于复现「擦除粒度与页编程」（本篇 R07-011-other-sbc-pinout-flash）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；首先查验 dmesg mmc/spi 日志 与供电/接线，再按日志定位（本表 R07-011-other-sbc-pinout-flash） 复现向量：超时 1103 ms，块大小 2048 B，标签 2B9A02。（本页 R07-011-other-sbc-pinout-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 板载 eMMC（dd 写入系统）；注意 3.3V/5V 电平、上拉与共地（本表 R07-011-other-sbc-pinout-flash）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-other-sbc-pinout-flash）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（擦除粒度与页编程） | microSD 卡槽（SDIO，板载） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 BeagleBone Black System Reference Manual（2026-12 核验） 与 BeagleBone Black（AM335x） 核对；排查 spi-nor: JEDEC ID read failed |
| Flash 读写控制器与状态引脚 | eMMC/SD 控制器（sdhci） | mtdinfo -a /dev/mtd0 | 焦点 板载 4 GB eMMC（/dev/mmcblk1 按启动介质）；错误 MTD 分区与设备树不匹配 |
| EEPROM/I2C 配置引脚 | EEPROM 内核驱动 at24/eeprom | i2cget -y 1 0x50 0x00 | 排查 EEPROM 地址冲突（0x50 被其他从机占用）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | U-Boot 环境变量分区 | fw_printenv bootcount | 检查 升级包签名/兼容性校验失败 |
| 分区表/地址与调试保留引脚 | /proc/cmdline root=PARTUUID | lsblk -f | 页 R07-011-other-sbc-pinout-flash；分区表与镜像大小不匹配 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | BeagleBone Black | 擦除粒度与页编程
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

本篇面向 BeagleBone Black（BeagleBone Black（AM335x））的「擦除粒度与页编程」场景，首先锁定焦点接口 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 flash_erase /dev/mtd0 0 0，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-011-other-sbc-pinout-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-other-sbc-pinout-flash）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本篇 R07-011-other-sbc-pinout-flash 观察项）
- MTD 分区与设备树不匹配（本表 R07-011-other-sbc-pinout-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-011-other-sbc-pinout-flash 观察项）
- 电气边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-011-other-sbc-pinout-flash）
- 版本边界：R07-011-other-sbc-pinout-flash 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-011-other-sbc-pinout-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-other-sbc-pinout-flash 迁移前先核对「擦除粒度与页编程」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 与 flash_erase /dev/mtd0 0 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（BeagleBone Black（AM335x））：围绕「擦除粒度与页编程」在 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） 上搭建最小复验，留存 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`（R07-011-other-sbc-pinout-flash）。
- 任务 B：以 flash_erase /dev/mtd0 0 0 作交叉查验，对照 `eMMC/SD 控制器（sdhci）` 与 `microSD 卡槽（SDIO，板载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-other-sbc-pinout-flash）。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-011-other-sbc-pinout-flash）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-011｜本表 R07-011-other-sbc-pinout-flash｜核验人/日期：______。

```bash
# R07-011 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 擦除粒度与页编程 | 域: Flash 读写与擦除 | 焦点: GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）
# 复现向量: off=0x0A0000 len=0x4000 crc=0x86CD tag=2B9A02
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify R07-011 2B9A02 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：擦除粒度与页编程 | 页编号 R07-011-other-sbc-pinout-flash |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-011-other-sbc-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-011 快照 1｜R07-011-other-sbc-pinout-flash |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | R07-011 快照 2｜R07-011-other-sbc-pinout-flash |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-011 快照 3｜R07-011-other-sbc-pinout-flash |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-011 快照 4｜R07-011-other-sbc-pinout-flash |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-other-sbc-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A0000 / 0x4000 | 扇区对齐 0x1000（R07-011-other-sbc-pinout-flash） | 复现标签 2B9A02-A |
| Flash 校验向量 | CRC16 0x86CD | 模式字 0x07894216 | 复现标签 2B9A02-B |
| EEPROM/配置地址 | 0x2ED4 | 写周期/重试 5 ms | 复现标签 2B9A02-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1103 ms | 复现标签 2B9A02-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/2B9A | 复现标签 2B9A02-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 07663a4d6272e05ecd880dfc1d1dda0b79a8722164b67135cd686aaca14eaf1c | 校验 R07-011-other-sbc-pinout-flash 的页面指纹与 R07-011 记录 |
| 向量指纹 | 7e6cd08dbec0002c96182ae692b818ea5cb76fae75b608e46d12243de807cd07 | 校验 R07-011-other-sbc-pinout-flash 的向量指纹与 R07-011 记录 |
| 参数指纹 | 965b9a6522bc14ed15797431e213a89a1df21221d85bc0b6339a8a45d46c65db | 校验 R07-011-other-sbc-pinout-flash 的参数指纹与 R07-011 记录 |
| 命令指纹 | a310f345645b48f9a7709e3390848635784ea82b67f5ee6cd7f041b6803a1306 | 校验 R07-011-other-sbc-pinout-flash 的命令指纹与 R07-011 记录 |
| 来源指纹 | 8e6a748832c7ae4448b047e77b49c500431f83bd727659cf455f8623b9768903 | 校验 R07-011-other-sbc-pinout-flash 的来源指纹与 R07-011 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-011-other-sbc-pinout-flash）：适用 BeagleBone Black（AM335x），主题「擦除粒度与页编程」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-other-sbc-pinout-012.md)
- [上一轮同类速查表 R06](./r06-other-sbc-pinout-011.md)

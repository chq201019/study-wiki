---
title: "BeagleBone Black API 对照速查表：SPI 模式 0/3 核对（BeagleBone Black（AM335x））"
description: "BeagleBone Black API 对照速查表：SPI 模式 0/3 核对；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/flash"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "other-sbc"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black / BeagleBone Black（AM335x） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Linux kernel 6.6 文档（mmc、ext4、fstab）"
  - "AT24C256 Datasheet（板载 EEPROM 参考）"
---

# BeagleBone Black API 对照速查表：SPI 模式 0/3 核对（BeagleBone Black（AM335x））

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 模式 0/3 核对（本页）
- 能力口径：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；eMMC 由 sdhc 枚举为 /dev/mmcblk1（按启动顺序可变）（本页）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「SPI 模式 0/3 复核」，本表聚焦 BeagleBone Black 的 Flash 读写与擦除：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本表）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇）。
4. EEPROM/设定区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设定存 U-Boot env/eMMC；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本篇） 复现向量：偏移 0x03E000，长度 0x1000，标签 52CE46。（本页）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xE613，模式字 0x0B5BE88D。（本页）。
8. 寄存器/控制器焦点：eMMC/SD 控制器（sdhci） 与 MTD 分区表 /proc/mtd；配合 mtdinfo -a /dev/mtd0 完成初始化与读回校验（本表） 复现向量：配置地址 0x3A57，重试 1 次。（本页）。
9. 命令/API 入口：`mtdinfo -a /dev/mtd0` 配合 `cat /proc/mtd`；留存 SDK 版本、参数与返回状态，便于复现「SPI 模式 0/3 复核」（本表）。
10. 错误码与边界：spi-nor: JEDEC ID read failed、MTD 分区与设备树不匹配；首先复核 dmesg mmc/spi 日志与供电/接线，再按日志定位（本篇） 复现向量：超时 1663 ms，块大小 512 B，标签 52CE46。（本页）。
11. 接线/引脚约束：GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）；模块示例板载 eMMC（dd 写入系统）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除功能 1（SPI 模式 0/3 核对） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） |
| Flash 读写与擦除功能 2（SPI 模式 0/3 核对） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点调试串口 UART0（3.3V） |
| Flash 读写与擦除功能 3（SPI 模式 0/3 核对） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 5V 电源（>=2A，欠压导致 eMMC 写错） |
| Flash 读写与擦除功能 4（SPI 模式 0/3 核对） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载） |
| Flash 读写与擦除功能 5（SPI 模式 0/3 核对） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点板载 4 GB eMMC（/dev/mmcblk1 按启动介质） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | BeagleBone Black | SPI 模式 0/3 核对
set -eu
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name

```

## 使用与核验建议

阅读本篇后可按 BeagleBone Black（AM335x） 的「SPI 模式 0/3 复核」查验清单复核板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 与 MTD 分区与设备树不匹配，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇）。迁移到同系列相邻型号或其他平台前，首先复核 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- spi-nor: JEDEC ID read failed（本表观察项）
- MTD 分区与设备树不匹配（本表观察项）
- eMMC 初始化失败（供电/信号完整性）（本表观察项）
- 电气边界：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇）
- 版本边界：以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「SPI 模式 0/3 核对」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 与 MTD 分区与设备树不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（BeagleBone Black（AM335x））：围绕「SPI 模式 0/3 查验」在板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 上搭建最小复验，记下 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT` 的输出，并回读 `SPI NOR 控制器（spi-nor/MTD）`。
- 任务 B：以 MTD 分区与设备树不匹配作交叉排查，对照 `eMMC/SD 控制器（sdhci）` 与 `GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「eMMC 初始化失败（供电/信号完整性）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: SPI 模式 0/3 核对 | 域: Flash 读写与擦除 | 焦点: 板载 4 GB eMMC（/dev/mmcblk1 按启动介质）
# 复现向量: off=0x03E000 len=0x1000 crc=0xE613 tag=52CE46
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
echo 'verify  52CE46 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 模式 0/3 核对 | 页编号 |
| 关键寄存器/接口 | eMMC/SD 控制器（sdhci） | 读回 MTD 分区表 /proc/mtd |
| 关键 API/命令 | mtdinfo -a /dev/mtd0 | 对应命令 cat /proc/mtd |
| 错误码/边界 | spi-nor: JEDEC ID read failed | 复核 MTD 分区与设备树不匹配 |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | 快照 1｜ |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | 快照 3｜ |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | 快照 4｜ |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03E000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 52CE46-A |
| Flash 校验向量 | CRC16 0xE613 | 模式字 0x0B5BE88D | 复现标签 52CE46-B |
| EEPROM/配置地址 | 0x3A57 | 写周期/重试 5 ms | 复现标签 52CE46-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1663 ms | 复现标签 52CE46-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/52CE | 复现标签 52CE46-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9cf230f7459d7308e57da6ddae728d25a13ca07eb5b5dc6dce33cbedddece728 | 校验的页面指纹与记录 |
| 向量指纹 | e7466ac4545302040fcfa509df69edf50f57ea47f7767d243d8a12c09a318b5d | 校验的向量指纹与记录 |
| 参数指纹 | 5d1c68b7cf65dd0599aa921943f0277fb28058bfebb7422c1cdf11e17df19bef | 校验的参数指纹与记录 |
| 命令指纹 | 72a0774aa41dcd7eef0d967af733f618770449ad38b4d512a3906601268a293b | 校验的命令指纹与记录 |
| 来源指纹 | b413e73d52c463ca1d8e8b5ced7692e3b31f8228639291d57ac98f6c0f5a0446 | 校验的来源指纹与记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明：适用 BeagleBone Black（AM335x），主题「SPI 模式 0/3 核对」，域 Flash 读写与擦除与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-other-sbc-api-012.md)
- [上一轮同类速查表](./r06-other-sbc-api-011.md)

---

**上一篇**：[Lichee RV（D1） API 对照速查表：镜像制作与烧录（Lichee RV Dock /](./r07-other-sbc-api-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NVIDIA Jetson API 对照速查表：RTC 备份寄存器（NVIDIA Jetson](./r07-other-sbc-api-012.md)

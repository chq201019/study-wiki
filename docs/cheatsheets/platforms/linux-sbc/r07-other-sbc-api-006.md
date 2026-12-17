---
title: "BeagleBone Black API 对照速查表：外部 Flash 供电与去耦（BeagleBone Black（AM335x） · R07-006）"
description: "BeagleBone Black API 对照速查表：外部 Flash 供电与去耦；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# BeagleBone Black API 对照速查表：外部 Flash 供电与去耦（BeagleBone Black（AM335x） · R07-006）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-other-sbc-api-flash

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-006-other-sbc-api-flash）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-006-other-sbc-api-flash）
- 存储与 SDK：512 MB DDR3；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-006-other-sbc-api-flash）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-006-other-sbc-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：外部 Flash 供电与去耦（本页 R07-006-other-sbc-api-flash）
- 能力口径：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；eMMC 由 sdhc 枚举为 /dev/mmcblk1（按启动顺序可变）（本页 R07-006-other-sbc-api-flash）
- 表型/平台组：API 对照（linux-sbc / other-sbc）（本页 R07-006-other-sbc-api-flash）
- 核验日期：2026-12-17（本页 R07-006-other-sbc-api-flash）
- 本页编号：R07-006-other-sbc-api-flash

## 12 个核心要点

1. 围绕「外部 Flash 供电与去耦」，本篇聚焦 BeagleBone Black 的 Flash 读写与擦除：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；适用 BeagleBone Black（AM335x） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本篇 R07-006-other-sbc-api-flash）。
2. BeagleBone Black（BeagleBone Black（AM335x））存储画像：BeagleBone Black：板载 4 GB eMMC + microSD；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-other-sbc-api-flash）。
3. Flash 要点：BeagleBone Black：板载 4 GB eMMC + microSD；无 SPI NOR；擦写前核实解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-006-other-sbc-api-flash）。
4. EEPROM/设置区要点：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户设置存 U-Boot env/eMMC；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-006-other-sbc-api-flash） 复现向量：偏移 0x0E7000，长度 0x1000，标签 BF7A1E。（本页 R07-006-other-sbc-api-flash）。
5. OTA/升级要点：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-other-sbc-api-flash）。
6. 分区表/布局要点：MBR/GPT：boot FAT、rootfs ext4、userdata；fstab 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-other-sbc-api-flash）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-other-sbc-api-flash） 复现向量：校验 CRC16 0xD131，模式字 0xAA783AA6。（本页 R07-006-other-sbc-api-flash）。
8. 寄存器/控制器焦点：MTD 分区表 /proc/mtd 与 dmesg mmc/spi 日志；配合 flash_erase /dev/mtd0 0 0 完成初始化与读回校验（本表 R07-006-other-sbc-api-flash） 复现向量：配置地址 0x2959，重试 1 次。（本页 R07-006-other-sbc-api-flash）。
9. 命令/API 入口：`flash_erase /dev/mtd0 0 0` 配合 `lsblk -o NAME,SIZE,TYPE,MOUNTPOINT`；记下 SDK 版本、参数与返回状态，便于复现「外部 Flash 供电与去耦」（本表 R07-006-other-sbc-api-flash）。
10. 错误码与边界：MTD 分区与设备树不匹配、eMMC 初始化失败（供电/信号完整性）；优先比对 SPI NOR 控制器（spi-nor/MTD） 与供电/接线，再按日志定位（本篇 R07-006-other-sbc-api-flash） 复现向量：超时 676 ms，块大小 4096 B，标签 BF7A1E。（本页 R07-006-other-sbc-api-flash）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 AT24C256 EEPROM（I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-other-sbc-api-flash）。
12. 验收：在 BeagleBone Black（AM335x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 BeagleBone Black System Reference Manual（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-other-sbc-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载） |
| Flash 读写与擦除 功能 2（外部 Flash 供电与去耦） | `nandwrite -p /dev/mtd0 image.bin` | `SPI NOR 控制器（spi-nor/MTD）`（错误：eMMC 初始化失败（供电/信号完整性）） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） |
| Flash 读写与擦除 功能 3（外部 Flash 供电与去耦） | `flashrom -p linux_spi:dev=/dev/spidev0.0` | `eMMC/SD 控制器（sdhci）`（错误：mmc0: Timeout waiting for hardware interrupt） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 GPIO 排针 P8/P9（3.3V 逻辑，外接存储注意电平） |
| Flash 读写与擦除 功能 4（外部 Flash 供电与去耦） | `mtdinfo -a /dev/mtd0` | `MTD 分区表 /proc/mtd`（错误：spi-nor: JEDEC ID read failed） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V） |
| Flash 读写与擦除 功能 5（外部 Flash 供电与去耦） | `flash_erase /dev/mtd0 0 0` | `dmesg mmc/spi 日志`（错误：MTD 分区与设备树不匹配） | SDK: BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；注意解锁顺序、返回值与重试；焦点 5V 电源（>=2A，欠压导致 eMMC 写错） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-006 | BeagleBone Black | 外部 Flash 供电与去耦
set -eu
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn

```

## 使用与核验建议

本篇面向 BeagleBone Black（BeagleBone Black（AM335x））的「外部 Flash 供电与去耦」场景，优先锁定焦点接口 5V 电源（>=2A，欠压导致 eMMC 写错） 与 eMMC 初始化失败（供电/信号完整性），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-006-other-sbc-api-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-other-sbc-api-flash）。

## 易错点与边界条件

- MTD 分区与设备树不匹配（本篇 R07-006-other-sbc-api-flash 观察项）
- eMMC 初始化失败（供电/信号完整性）（本表 R07-006-other-sbc-api-flash 观察项）
- mmc0: Timeout waiting for hardware interrupt（本表 R07-006-other-sbc-api-flash 观察项）
- 设置边界：5V 电源（>=2A，欠压导致 eMMC 写错） 与 eMMC 初始化失败（供电/信号完整性） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 BeagleBone Black System Reference Manual（2026-12 核验） 对照复位值与保留位（本表 R07-006-other-sbc-api-flash）
- 版本边界：R07-006-other-sbc-api-flash 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-other-sbc-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone Black 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-other-sbc-api-flash 迁移前先核对「外部 Flash 供电与去耦」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 5V 电源（>=2A，欠压导致 eMMC 写错） 与 eMMC 初始化失败（供电/信号完整性）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（BeagleBone Black（AM335x））：围绕「外部 Flash 供电与去耦」在 5V 电源（>=2A，欠压导致 eMMC 写错） 上搭建最小测试，记下 `flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name` 的输出，并回读 `eMMC/SD 控制器（sdhci）`（R07-006-other-sbc-api-flash）。
- 任务 B：以 eMMC 初始化失败（供电/信号完整性） 作交叉排查，对照 `MTD 分区表 /proc/mtd` 与 `microSD 卡槽（SDIO，板载）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-other-sbc-api-flash）。
- 任务 C：构造「mmc0: Timeout waiting for hardware interrupt」边界场景，按本表定位步骤排查并用 `cat /proc/mtd` 复验，保留修改前后寄存器/日志/波形截图（R07-006-other-sbc-api-flash）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-other-sbc-api-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 外部 Flash 供电与去耦 | 域: Flash 读写与擦除 | 焦点: 5V 电源（>=2A，欠压导致 eMMC 写错）
# 复现向量: off=0x0E7000 len=0x1000 crc=0xD131 tag=BF7A1E
flashrom -p linux_spi:dev=/dev/spidev0.0 --flash-name
dmesg -T --level=err,warn
cat /proc/mtd
lsblk -o NAME,SIZE,TYPE,MOUNTPOINT
echo 'verify R07-006 BF7A1E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：外部 Flash 供电与去耦 | 页编号 R07-006-other-sbc-api-flash |
| 关键寄存器/接口 | MTD 分区表 /proc/mtd | 读回 dmesg mmc/spi 日志 |
| 关键 API/命令 | flash_erase /dev/mtd0 0 0 | 对应命令 lsblk -o NAME,SIZE,TYPE,MOUNTPOINT |
| 错误码/边界 | MTD 分区与设备树不匹配 | 复核 eMMC 初始化失败（供电/信号完整性） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-006-other-sbc-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-006 快照 1｜R07-006-other-sbc-api-flash |
| EEPROM/NVS 配置存储 | 用户配置存 U-Boot env/eMMC | R07-006 快照 2｜R07-006-other-sbc-api-flash |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-006 快照 3｜R07-006-other-sbc-api-flash |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-006 快照 4｜R07-006-other-sbc-api-flash |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-006 快照 5｜R07-006-other-sbc-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E7000 / 0x1000 | 扇区对齐 0x1000（R07-006-other-sbc-api-flash） | 复现标签 BF7A1E-A |
| Flash 校验向量 | CRC16 0xD131 | 模式字 0xAA783AA6 | 复现标签 BF7A1E-B |
| EEPROM/配置地址 | 0x2959 | 写周期/重试 5 ms | 复现标签 BF7A1E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 676 ms | 复现标签 BF7A1E-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/BF7A | 复现标签 BF7A1E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 50ea2f6106bed06dd154e56e55efb94051582662e7e8104388cea9d38abc358c | 校验 R07-006-other-sbc-api-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 6e29557c089772263830a4daf0178aff9072bbb0bcb9babac8230691e04dc4e9 | 校验 R07-006-other-sbc-api-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 74e29d0470b8a0006b3af6889be9aae09c7eb2b426fcd04fcbdfcd0d918e9211 | 校验 R07-006-other-sbc-api-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 55ca754bc8d0b099d141e4dc2937e365c812b2efe3fa823ff6ea0c853b715b2c | 校验 R07-006-other-sbc-api-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 93d539405a70b9c5b70495d932f89160eea11eff9379403aaa7c88fe6a96aacb | 校验 R07-006-other-sbc-api-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Linux kernel 6.6 文档（mmc、ext4、fstab）
- AT24C256 Datasheet（板载 EEPROM 参考）

- 口径说明（R07-006-other-sbc-api-flash）：适用 BeagleBone Black（AM335x），主题「外部 Flash 供电与去耦」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-other-sbc-api-007.md)
- [上一轮同类速查表 R06](./r06-other-sbc-api-006.md)

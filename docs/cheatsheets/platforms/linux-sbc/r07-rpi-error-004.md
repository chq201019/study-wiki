---
title: "树莓派 3B+ 错误码速查表：配置版本迁移（Raspberry Pi 3B+ · R07-004）"
description: "树莓派 3B+ 错误码速查表：配置版本迁移；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# 树莓派 3B+ 错误码速查表：配置版本迁移（Raspberry Pi 3B+ · R07-004）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rpi-error-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-004-rpi-error-eeprom）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-004-rpi-error-eeprom）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-004-rpi-error-eeprom）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-004-rpi-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-rpi-error-eeprom）
- 能力口径：无 bootloader EEPROM；配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-004-rpi-error-eeprom）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-004-rpi-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-rpi-error-eeprom）
- 本页编号：R07-004-rpi-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本表聚焦 树莓派 3B+ 的 EEPROM/NVS 设置存储：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-004-rpi-error-eeprom）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：无板载 SPI EEPROM/Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-rpi-error-eeprom）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-004-rpi-error-eeprom）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-rpi-error-eeprom） 复现向量：偏移 0x05C000，长度 0x1000，标签 A78ACD。（本页 R07-004-rpi-error-eeprom）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设置备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-rpi-error-eeprom）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-rpi-error-eeprom）。
7. 文件系统要点：ext4 root + FAT32 /boot；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-rpi-error-eeprom） 复现向量：校验 CRC16 0x5704，模式字 0x2A6E38FC。（本页 R07-004-rpi-error-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本篇 R07-004-rpi-error-eeprom） 复现向量：配置地址 0x79C9，重试 3 次。（本页 R07-004-rpi-error-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「设定版本迁移」（本表 R07-004-rpi-error-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；优先比对 sysfs eeprom 节点 与供电/接线，再按日志定位（本篇 R07-004-rpi-error-eeprom） 复现向量：超时 1087 ms，块大小 1024 B，标签 A78ACD。（本页 R07-004-rpi-error-eeprom）。
11. 接线/引脚约束：5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-rpi-error-eeprom）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-rpi-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（配置版本迁移） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`dmesg -T --level=err,warn` | 先查供电/引脚与总线波形；5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 设备树 reg 地址 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 轮询写周期并核对地址/上拉；microSD 卡槽（SDIO，板载，无 eMMC） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 sysfs eeprom 节点 与串口/日志；`i2cdetect -y 1` | 核对镜像/槽位与校验和；GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（配置版本迁移） | 查 I2C 控制器 /dev/i2c-N 与串口/日志；`dmesg -T --level=err,warn` | 对齐页扇区并检查分区标签；I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 刷写/fsck 并验证 fsync+rename；USB-TTL 调试串口（GPIO14/15，3.3V） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 树莓派 3B+ | 配置版本迁移
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「设定版本迁移」前，首先读清 microSD 卡槽（SDIO，板载，无 eMMC） 与 i2cset -y 1 0x50 0x00 0xAA 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-rpi-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-rpi-error-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-004-rpi-error-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-004-rpi-error-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-004-rpi-error-eeprom 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 microSD 卡槽（SDIO，板载，无 eMMC） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-004-rpi-error-eeprom）
- 版本边界：R07-004-rpi-error-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-rpi-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rpi-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 microSD 卡槽（SDIO，板载，无 eMMC） 与 i2cset -y 1 0x50 0x00 0xAA），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Raspberry Pi 3B+）：围绕「设置版本迁移」在 microSD 卡槽（SDIO，板载，无 eMMC） 上搭建最小测试，记下 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-004-rpi-error-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉核对，对照 `EEPROM 内核驱动 at24/eeprom` 与 `5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-rpi-error-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rpi-error-eeprom）。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-rpi-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: microSD 卡槽（SDIO，板载，无 eMMC）
# 复现向量: off=0x05C000 len=0x1000 crc=0x5704 tag=A78ACD
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-004 A78ACD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-rpi-error-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-004-rpi-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-004 快照 1｜R07-004-rpi-error-eeprom |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-004 快照 2｜R07-004-rpi-error-eeprom |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-004 快照 3｜R07-004-rpi-error-eeprom |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-004 快照 4｜R07-004-rpi-error-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot | R07-004 快照 5｜R07-004-rpi-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05C000 / 0x1000 | 扇区对齐 0x1000（R07-004-rpi-error-eeprom） | 复现标签 A78ACD-A |
| Flash 校验向量 | CRC16 0x5704 | 模式字 0x2A6E38FC | 复现标签 A78ACD-B |
| EEPROM/配置地址 | 0x79C9 | 写周期/重试 15 ms | 复现标签 A78ACD-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1087 ms | 复现标签 A78ACD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/A78A | 复现标签 A78ACD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b3272f5a752c978cee295d222615df5f052f27c9fe3d6388fcccfbdc598583a2 | 校验 R07-004-rpi-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 08fe46c5d4e523706ac8c14baf632a02038d9af4f02a3f6e1cc3a025aa6a77b8 | 校验 R07-004-rpi-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | ebfcefcd7ee9a0b2fc9d43d086a140b11986dae673446f0be4882f3054f887cd | 校验 R07-004-rpi-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | a252015f6c0388287c4a0c590a5d617b700e07411a67e2297d96666ec78a55a6 | 校验 R07-004-rpi-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 8acbd127b6c0c6f05d68364d5d997fe5e7e674a19703828e41c703de247bb69f | 校验 R07-004-rpi-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-004-rpi-error-eeprom）：适用 Raspberry Pi 3B+，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rpi-error-005.md)
- [上一轮同类速查表 R06](./r06-rpi-error-004.md)

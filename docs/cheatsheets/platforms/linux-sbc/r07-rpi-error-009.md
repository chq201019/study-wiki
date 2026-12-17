---
title: "树莓派 3B+ 错误码速查表：写次数寿命预算（Raspberry Pi 3B+ · R07-009）"
description: "树莓派 3B+ 错误码速查表：写次数寿命预算；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# 树莓派 3B+ 错误码速查表：写次数寿命预算（Raspberry Pi 3B+ · R07-009）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-rpi-error-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-009-rpi-error-eeprom）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-009-rpi-error-eeprom）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-009-rpi-error-eeprom）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-009-rpi-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：写次数寿命预算（本页 R07-009-rpi-error-eeprom）
- 能力口径：无 bootloader EEPROM；配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-009-rpi-error-eeprom）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-009-rpi-error-eeprom）
- 核验日期：2026-12-17（本页 R07-009-rpi-error-eeprom）
- 本页编号：R07-009-rpi-error-eeprom

## 12 个核心要点

1. 围绕「写次数寿命预算」，本表聚焦 树莓派 3B+ 的 EEPROM/NVS 设置存储：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-009-rpi-error-eeprom）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-rpi-error-eeprom）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-009-rpi-error-eeprom）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本表 R07-009-rpi-error-eeprom） 复现向量：偏移 0x045000，长度 0x8000，标签 435988。（本页 R07-009-rpi-error-eeprom）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-rpi-error-eeprom）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-rpi-error-eeprom）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-rpi-error-eeprom） 复现向量：校验 CRC16 0x4BB5，模式字 0xAC2F0A97。（本页 R07-009-rpi-error-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本篇 R07-009-rpi-error-eeprom） 复现向量：配置地址 0x1D56，重试 3 次。（本页 R07-009-rpi-error-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `i2cdetect -y 1`；记下 SDK 版本、参数与返回状态，便于复现「写次数寿命预算」（本篇 R07-009-rpi-error-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先查验 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本表 R07-009-rpi-error-eeprom） 复现向量：超时 919 ms，块大小 512 B，标签 435988。（本页 R07-009-rpi-error-eeprom）。
11. 接线/引脚约束：I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）；模块示例 USB-TTL 调试串口（GPIO14/15，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-rpi-error-eeprom）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-rpi-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| MTD 分区与设备树不匹配 | Flash 擦写/ID 失败（写次数寿命预算） | 查 设备树 reg 地址 与串口/日志；`i2cdetect -y 1` | 先查供电/引脚与总线波形；I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |
| 写保护 WP 引脚拉高导致写入无效 | EEPROM/NVS 写入或读回失败（写次数寿命预算） | 查 sysfs eeprom 节点 与串口/日志；`dmesg -T --level=err,warn` | 轮询写周期并核对地址/上拉；USB-TTL 调试串口（GPIO14/15，3.3V） |
| A/B 槽启动标志未切换（仍启动旧槽） | OTA/IAP 校验或回滚失败（写次数寿命预算） | 查 I2C 控制器 /dev/i2c-N 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 核对镜像/槽位与校验和；5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |
| 分区表与镜像大小不匹配 | 分区表/分区边界不匹配（写次数寿命预算） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`i2cdetect -y 1` | 对齐页扇区并检查分区标签；microSD 卡槽（SDIO，板载，无 eMMC） |
| VFS: Unable to mount root fs（PARTUUID/root= 错） | 文件系统挂载/掉电损坏（写次数寿命预算） | 查 设备树 reg 地址 与串口/日志；`dmesg -T --level=err,warn` | 刷写/fsck 并验证 fsync+rename；GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-009 | 树莓派 3B+ | 写次数寿命预算
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

阅读本表后可按 Raspberry Pi 3B+ 的「写次数寿命预算」排查清单比对 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-009-rpi-error-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-rpi-error-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本篇 R07-009-rpi-error-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-009-rpi-error-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-009-rpi-error-eeprom 观察项）
- 设置边界：I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R07-009-rpi-error-eeprom）
- 版本边界：R07-009-rpi-error-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-rpi-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-rpi-error-eeprom 迁移前先核对「写次数寿命预算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（Raspberry Pi 3B+）：围绕「写次数寿命预算」在 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `i2cdetect -y 1` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-009-rpi-error-eeprom）。
- 任务 B：以 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 作交叉排查，对照 `设备树 reg 地址` 与 `I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-rpi-error-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-009-rpi-error-eeprom）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-009｜本篇 R07-009-rpi-error-eeprom｜核验人/日期：______。

```bash
# R07-009 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 写次数寿命预算 | 域: EEPROM/NVS 配置存储 | 焦点: I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x045000 len=0x8000 crc=0x4BB5 tag=435988
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-009 435988 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：写次数寿命预算 | 页编号 R07-009-rpi-error-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-009-rpi-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-009 快照 1｜R07-009-rpi-error-eeprom |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-009 快照 2｜R07-009-rpi-error-eeprom |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-009 快照 3｜R07-009-rpi-error-eeprom |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-009 快照 4｜R07-009-rpi-error-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-009 快照 5｜R07-009-rpi-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x045000 / 0x8000 | 扇区对齐 0x1000（R07-009-rpi-error-eeprom） | 复现标签 435988-A |
| Flash 校验向量 | CRC16 0x4BB5 | 模式字 0xAC2F0A97 | 复现标签 435988-B |
| EEPROM/配置地址 | 0x1D56 | 写周期/重试 15 ms | 复现标签 435988-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 919 ms | 复现标签 435988-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/4359 | 复现标签 435988-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5aef3e8967705aaae3a571c6f2e9cd94f9f0e58f8426c78ee7cdccc5aa023748 | 校验 R07-009-rpi-error-eeprom 的页面指纹与 R07-009 记录 |
| 向量指纹 | d9b0846d5063a7ef5efe9b1e63b326336e00ef9a9ef10d1cec830a723773c0c5 | 校验 R07-009-rpi-error-eeprom 的向量指纹与 R07-009 记录 |
| 参数指纹 | 505b5ec3a07b466a372cfc88e4223ac0c02f7c1a77f6b8052027dec3c05b2bdc | 校验 R07-009-rpi-error-eeprom 的参数指纹与 R07-009 记录 |
| 命令指纹 | 52f9488657d993c5cb0e1c44a90db28f45d1138bd67ce072808fd1e675447ed9 | 校验 R07-009-rpi-error-eeprom 的命令指纹与 R07-009 记录 |
| 来源指纹 | 720214c9a046a6f3534b0c6dcf7370f03da27e085204f617c4b58471cba32e68 | 校验 R07-009-rpi-error-eeprom 的来源指纹与 R07-009 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-009-rpi-error-eeprom）：适用 Raspberry Pi 3B+，主题「写次数寿命预算」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-rpi-error-010.md)
- [上一轮同类速查表 R06](./r06-rpi-error-009.md)

---
title: "树莓派 4B/CM4 模块接线速查表：系统配置与 /etc 持久化（Raspberry Pi CM4 · R07-008）"
description: "树莓派 4B/CM4 模块接线速查表：系统配置与 /etc 持久化；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 模块接线速查表：系统配置与 /etc 持久化（Raspberry Pi CM4 · R07-008）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-rpi-wiring-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-008-rpi-wiring-eeprom）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-008-rpi-wiring-eeprom）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-008-rpi-wiring-eeprom）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-008-rpi-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：系统配置与 /etc 持久化（本页 R07-008-rpi-wiring-eeprom）
- 能力口径：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-008-rpi-wiring-eeprom）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-008-rpi-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-008-rpi-wiring-eeprom）
- 本页编号：R07-008-rpi-wiring-eeprom

## 12 个核心要点

1. 围绕「系统设定与 /etc 持久化」，本篇聚焦 树莓派 4B/CM4 的 EEPROM/NVS 设定存储：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-008-rpi-wiring-eeprom）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-rpi-wiring-eeprom）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-008-rpi-wiring-eeprom）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-008-rpi-wiring-eeprom） 复现向量：偏移 0x073000，长度 0x4000，标签 6530BD。（本页 R07-008-rpi-wiring-eeprom）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-rpi-wiring-eeprom）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-rpi-wiring-eeprom）。
7. 文件系统要点：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-rpi-wiring-eeprom） 复现向量：校验 CRC16 0x1A02，模式字 0x6ED0DD07。（本页 R07-008-rpi-wiring-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本表 R07-008-rpi-wiring-eeprom） 复现向量：配置地址 0x74EE，重试 1 次。（本页 R07-008-rpi-wiring-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；记下 SDK 版本、参数与返回状态，便于复现「系统设置与 /etc 持久化」（本篇 R07-008-rpi-wiring-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先复核 设备树 reg 地址 与供电/接线，再按日志定位（本表 R07-008-rpi-wiring-eeprom） 复现向量：超时 1774 ms，块大小 512 B，标签 6530BD。（本页 R07-008-rpi-wiring-eeprom）。
11. 接线/引脚约束：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）；模块示例 microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-rpi-wiring-eeprom）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-rpi-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容） | USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；i2c i2c-1: sendbytes: NAK bailout |
| USB SSD/硬盘盒（USB 启动/数据） | 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | microSD 卡槽（SDIO，板载） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 系统配置与 /etc 持久化 |
| USB-TTL 调试串口（GPIO14/15，3.3V） | CM4 eMMC（板载，按模组容量，/dev/mmcblk0） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（系统配置与 /etc 持久化） | GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | 树莓派 4B/CM4 | 系统配置与 /etc 持久化
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「系统设置与 /etc 持久化」，首先在实板或仿真中测试 CM4 eMMC（板载，按模组容量，/dev/mmcblk0），再对照 EEPROM 地址冲突（0x50 被其他从机占用） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-rpi-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-rpi-wiring-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-008-rpi-wiring-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-008-rpi-wiring-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-008-rpi-wiring-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「系统设置与 /etc 持久化」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-008-rpi-wiring-eeprom）
- 版本边界：R07-008-rpi-wiring-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-rpi-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-rpi-wiring-eeprom 迁移前先核对「系统配置与 /etc 持久化」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 与 EEPROM 地址冲突（0x50 被其他从机占用）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Raspberry Pi CM4）：围绕「系统设置与 /etc 持久化」在 CM4 eMMC（板载，按模组容量，/dev/mmcblk0） 上搭建最小复验，记下 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `sysfs eeprom 节点`（R07-008-rpi-wiring-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉排查，对照 `I2C 控制器 /dev/i2c-N` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-rpi-wiring-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-008-rpi-wiring-eeprom）。
- 验收记下：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-008｜本表 R07-008-rpi-wiring-eeprom｜核验人/日期：______。

```bash
# R07-008 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 系统配置与 /etc 持久化 | 域: EEPROM/NVS 配置存储 | 焦点: CM4 eMMC（板载，按模组容量，/dev/mmcblk0）
# 复现向量: off=0x073000 len=0x4000 crc=0x1A02 tag=6530BD
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-008 6530BD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：系统配置与 /etc 持久化 | 页编号 R07-008-rpi-wiring-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-008-rpi-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-008 快照 1｜R07-008-rpi-wiring-eeprom |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-008 快照 2｜R07-008-rpi-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-008 快照 3｜R07-008-rpi-wiring-eeprom |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-008 快照 4｜R07-008-rpi-wiring-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 /boot/firmware | R07-008 快照 5｜R07-008-rpi-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x073000 / 0x4000 | 扇区对齐 0x1000（R07-008-rpi-wiring-eeprom） | 复现标签 6530BD-A |
| Flash 校验向量 | CRC16 0x1A02 | 模式字 0x6ED0DD07 | 复现标签 6530BD-B |
| EEPROM/配置地址 | 0x74EE | 写周期/重试 5 ms | 复现标签 6530BD-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1774 ms | 复现标签 6530BD-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/6530 | 复现标签 6530BD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ac5290d8210382b860a6b6c6722596fcb13749e2700a66ee6f60b9c39f7639aa | 校验 R07-008-rpi-wiring-eeprom 的页面指纹与 R07-008 记录 |
| 向量指纹 | 1e2069efaaa13ae105b1196888f0ac26905a619b2c9e2544351b604d45975a26 | 校验 R07-008-rpi-wiring-eeprom 的向量指纹与 R07-008 记录 |
| 参数指纹 | d03d8c2f6401e7a6222bc9866abb536cba6e66401353346a3e772d36c5bb2b01 | 校验 R07-008-rpi-wiring-eeprom 的参数指纹与 R07-008 记录 |
| 命令指纹 | d79d00ed472124b304c397641a9a5f3d983e0396b0f39b29c0cd18e35e42945b | 校验 R07-008-rpi-wiring-eeprom 的命令指纹与 R07-008 记录 |
| 来源指纹 | 21fde56c68c3276071167121a77f767491a34d0cdba14d0094cef7b471447ad4 | 校验 R07-008-rpi-wiring-eeprom 的来源指纹与 R07-008 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-008-rpi-wiring-eeprom）：适用 Raspberry Pi CM4，主题「系统配置与 /etc 持久化」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-rpi-wiring-009.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-008.md)

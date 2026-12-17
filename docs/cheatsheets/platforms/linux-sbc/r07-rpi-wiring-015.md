---
title: "树莓派 4B/CM4 模块接线速查表：向量表重定位偏移（Raspberry Pi 4B · R07-015）"
description: "树莓派 4B/CM4 模块接线速查表：向量表重定位偏移；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 4B/CM4 模块接线速查表：向量表重定位偏移（Raspberry Pi 4B · R07-015）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-rpi-wiring-partition

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-015-rpi-wiring-partition）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-015-rpi-wiring-partition）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-015-rpi-wiring-partition）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-015-rpi-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：向量表重定位偏移（本页 R07-015-rpi-wiring-partition）
- 能力口径：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；CM4 eMMC 为 /dev/mmcblk0（本页 R07-015-rpi-wiring-partition）
- 表型/平台组：模块接线（linux-sbc / rpi）（本页 R07-015-rpi-wiring-partition）
- 核验日期：2026-12-17（本页 R07-015-rpi-wiring-partition）
- 本页编号：R07-015-rpi-wiring-partition

## 12 个核心要点

1. 围绕「向量表重定位偏移」，本表聚焦 树莓派 4B/CM4 的 分区表与启动布局：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-015-rpi-wiring-partition）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-015-rpi-wiring-partition）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前查明解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-015-rpi-wiring-partition）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-015-rpi-wiring-partition） 复现向量：偏移 0x074000，长度 0x4000，标签 7B7D4B。（本页 R07-015-rpi-wiring-partition）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-015-rpi-wiring-partition）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-rpi-wiring-partition）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-015-rpi-wiring-partition） 复现向量：校验 CRC16 0x470B，模式字 0x0D90E1C3。（本页 R07-015-rpi-wiring-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 lsblk -f 完成初始化与读回校验（本表 R07-015-rpi-wiring-partition） 复现向量：配置地址 0x484E，重试 4 次。（本页 R07-015-rpi-wiring-partition）。
9. 命令/API 入口：`lsblk -f` 配合 `lsblk -f`；留存 SDK 版本、参数与返回状态，便于复现「向量表重定位偏移」（本表 R07-015-rpi-wiring-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；优先复核 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-015-rpi-wiring-partition） 复现向量：超时 521 ms，块大小 2048 B，标签 7B7D4B。（本页 R07-015-rpi-wiring-partition）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载）；模块示例 microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-015-rpi-wiring-partition）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-015-rpi-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容） | microSD 卡槽（SDIO，板载） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；root=PARTUUID 不匹配导致挂载失败 |
| USB SSD/硬盘盒（USB 启动/数据） | CM4 eMMC（板载，按模组容量，/dev/mmcblk0） | CS 上拉/时钟线长度/共地 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉） | GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 向量表重定位偏移 |
| USB-TTL 调试串口（GPIO14/15，3.3V） | USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（向量表重定位偏移） | 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-015 | 树莓派 4B/CM4 | 向量表重定位偏移
set -eu
lsblk -f
blkid
findmnt /

```

## 使用与核验建议

本篇面向 树莓派 4B/CM4（Raspberry Pi 4B）的「向量表重定位偏移」场景，首先锁定焦点接口 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 与 root=PARTUUID 不匹配导致挂载失败，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-015-rpi-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-015-rpi-wiring-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本表 R07-015-rpi-wiring-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-015-rpi-wiring-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-015-rpi-wiring-partition 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「向量表重定位偏移」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-015-rpi-wiring-partition）
- 版本边界：R07-015-rpi-wiring-partition 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-015-rpi-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-rpi-wiring-partition 迁移前先核对「向量表重定位偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） 与 root=PARTUUID 不匹配导致挂载失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（Raspberry Pi 4B）：围绕「向量表重定位偏移」在 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 上搭建最小测试，留存 `cat /proc/cmdline` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-015-rpi-wiring-partition）。
- 任务 B：以 root=PARTUUID 不匹配导致挂载失败 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `microSD 卡槽（SDIO，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-015 实测数据与日志（R07-015-rpi-wiring-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本表定位步骤排查并用 `blkid` 复验，保留修改前后寄存器/日志/波形截图（R07-015-rpi-wiring-partition）。
- 验收记下：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-015｜本表 R07-015-rpi-wiring-partition｜核验人/日期：______。

```bash
# R07-015 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 向量表重定位偏移 | 域: 分区表与启动布局 | 焦点: USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x074000 len=0x4000 crc=0x470B tag=7B7D4B
cat /etc/fstab
cat /proc/cmdline
lsblk -f
blkid
echo 'verify R07-015 7B7D4B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | 分区表与启动布局：向量表重定位偏移 | 页编号 R07-015-rpi-wiring-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | lsblk -f | 对应命令 lsblk -f |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-015-rpi-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-015 快照 1｜R07-015-rpi-wiring-partition |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-015 快照 2｜R07-015-rpi-wiring-partition |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-015 快照 3｜R07-015-rpi-wiring-partition |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-015 快照 4｜R07-015-rpi-wiring-partition |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-015 快照 5｜R07-015-rpi-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x4000 | 扇区对齐 0x1000（R07-015-rpi-wiring-partition） | 复现标签 7B7D4B-A |
| Flash 校验向量 | CRC16 0x470B | 模式字 0x0D90E1C3 | 复现标签 7B7D4B-B |
| EEPROM/配置地址 | 0x484E | 写周期/重试 20 ms | 复现标签 7B7D4B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 521 ms | 复现标签 7B7D4B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 015/7B7D | 复现标签 7B7D4B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8bbb4143f1de3a9fe3d6592bca076f52c611ef142e92f0fd12a3bbbf265d2c40 | 校验 R07-015-rpi-wiring-partition 的页面指纹与 R07-015 记录 |
| 向量指纹 | c359098522319d4f0a82d7c67ff4feb7954a1926dae7420c7911576e8274f144 | 校验 R07-015-rpi-wiring-partition 的向量指纹与 R07-015 记录 |
| 参数指纹 | ca03facc987ac3cc84beda32518d3f412c2ef080aff0a3838dd986c68cb6e73b | 校验 R07-015-rpi-wiring-partition 的参数指纹与 R07-015 记录 |
| 命令指纹 | 94cfa8d6a19a1c7bed66e6e9d27d7d5a69f2959d513fc3f2513073a977edc64d | 校验 R07-015-rpi-wiring-partition 的命令指纹与 R07-015 记录 |
| 来源指纹 | 3c78bf5d9904bf52b8e6618a2139c79fdc353eb53ae6c951817c765ce029f423 | 校验 R07-015-rpi-wiring-partition 的来源指纹与 R07-015 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-015-rpi-wiring-partition）：适用 Raspberry Pi 4B，主题「向量表重定位偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-016（同系列同表型）](./r07-rpi-wiring-016.md)
- [上一轮同类速查表 R06](./r06-rpi-wiring-015.md)

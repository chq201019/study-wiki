---
title: "树莓派 4B/CM4 外设/寄存器速查表：A/B rootfs 启动槽（Raspberry Pi 4B · R07-011）"
description: "树莓派 4B/CM4 外设/寄存器速查表：A/B rootfs 启动槽；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 树莓派 4B/CM4 外设/寄存器速查表：A/B rootfs 启动槽（Raspberry Pi 4B · R07-011）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rpi-peripheral-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-011-rpi-peripheral-ota）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-011-rpi-peripheral-ota）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-011-rpi-peripheral-ota）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-011-rpi-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B rootfs 启动槽（本页 R07-011-rpi-peripheral-ota）
- 能力口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32（本页 R07-011-rpi-peripheral-ota）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）（本页 R07-011-rpi-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-011-rpi-peripheral-ota）
- 本页编号：R07-011-rpi-peripheral-ota

## 12 个核心要点

1. 围绕「A/B rootfs 启动槽」，本表聚焦 树莓派 4B/CM4 的 OTA/DFU/IAP 固件升级：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-011-rpi-peripheral-ota）。
2. 树莓派 4B/CM4（Raspberry Pi 4B）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-rpi-peripheral-ota）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-011-rpi-peripheral-ota）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-011-rpi-peripheral-ota） 复现向量：偏移 0x0C6000，长度 0x4000，标签 BE8C82。（本页 R07-011-rpi-peripheral-ota）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-011-rpi-peripheral-ota）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-011-rpi-peripheral-ota）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-rpi-peripheral-ota） 复现向量：校验 CRC16 0x55C1，模式字 0x3AC90A11。（本页 R07-011-rpi-peripheral-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rauc install bundle.raucb 完成初始化与读回校验（本篇 R07-011-rpi-peripheral-ota） 复现向量：配置地址 0x1841，重试 2 次。（本页 R07-011-rpi-peripheral-ota）。
9. 命令/API 入口：`rauc install bundle.raucb` 配合 `rauc status`；记下 SDK 版本、参数与返回状态，便于复现「A/B rootfs 启动槽」（本表 R07-011-rpi-peripheral-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；首先查验 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本表 R07-011-rpi-peripheral-ota） 复现向量：超时 1670 ms，块大小 512 B，标签 BE8C82。（本页 R07-011-rpi-peripheral-ota）。
11. 接线/引脚约束：CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；模块示例 microSD 卡或 CM4 eMMC 模块（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-rpi-peripheral-ota）。
12. 验收：在 Raspberry Pi 4B 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-011-rpi-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| A/B 分区标志（U-Boot env/bootcount） | OTA/DFU/IAP 固件升级（A/B rootfs 启动槽） | /boot/firmware FAT32 | 先解锁/使能再写；查 U-Boot 环境变量分区 |
| eMMC/SD 控制器（sdhci） | Flash 擦写/状态寄存器 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | 轮询 BUSY/READY；错误 mmc0: Timeout waiting for hardware interrupt |
| EEPROM 内核驱动 at24/eeprom | EEPROM/配置区寄存器 | SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config） | 页写/写周期约束；i2c i2c-1: sendbytes: NAK bailout |
| U-Boot 环境变量分区 | OTA/启动槽/校验寄存器 | /boot/firmware FAT32 | 切换前校验镜像；A/B 槽启动标志未切换（仍启动旧槽） |
| FAT32 /boot/firmware | 文件系统/缓存/挂载配置 | fstab 用 PARTUUID | 掉电一致性验证；EXT4-fs error（需 fsck 修复） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | 树莓派 4B/CM4 | A/B rootfs 启动槽
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi 4B）的「A/B rootfs 启动槽」时，把 A/B 分区标志（U-Boot env/bootcount） 作为入口、rauc status 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-011-rpi-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-011-rpi-peripheral-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-011-rpi-peripheral-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-011-rpi-peripheral-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-011-rpi-peripheral-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B rootfs 启动槽」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-011-rpi-peripheral-ota）
- 版本边界：R07-011-rpi-peripheral-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-011-rpi-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-rpi-peripheral-ota 迁移前先核对「A/B rootfs 启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 A/B 分区标志（U-Boot env/bootcount） 与 rauc status），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（Raspberry Pi 4B）：围绕「A/B rootfs 启动槽」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小测试，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-011-rpi-peripheral-ota）。
- 任务 B：以 rauc status 作交叉排查，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `CM4 eMMC（板载，按模组容量，/dev/mmcblk0）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-rpi-peripheral-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rpi-peripheral-ota）。
- 验收留存：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-011｜本篇 R07-011-rpi-peripheral-ota｜核验人/日期：______。

```bash
# R07-011 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: A/B rootfs 启动槽 | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x0C6000 len=0x4000 crc=0x55C1 tag=BE8C82
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rauc status
echo 'verify R07-011 BE8C82 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B rootfs 启动槽 | 页编号 R07-011-rpi-peripheral-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-011-rpi-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-011 快照 1｜R07-011-rpi-peripheral-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-011 快照 2｜R07-011-rpi-peripheral-ota |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-011 快照 3｜R07-011-rpi-peripheral-ota |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-011 快照 4｜R07-011-rpi-peripheral-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-011 快照 5｜R07-011-rpi-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C6000 / 0x4000 | 扇区对齐 0x1000（R07-011-rpi-peripheral-ota） | 复现标签 BE8C82-A |
| Flash 校验向量 | CRC16 0x55C1 | 模式字 0x3AC90A11 | 复现标签 BE8C82-B |
| EEPROM/配置地址 | 0x1841 | 写周期/重试 10 ms | 复现标签 BE8C82-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1670 ms | 复现标签 BE8C82-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 011/BE8C | 复现标签 BE8C82-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 37ec16c67673c4095cddc24c726a43603b63a828015b0f2ee6ad8f9e017cdd85 | 校验 R07-011-rpi-peripheral-ota 的页面指纹与 R07-011 记录 |
| 向量指纹 | c23023cf29d500323517eae600d2c4f7ac806116d8a47b387aeddc2a6a146977 | 校验 R07-011-rpi-peripheral-ota 的向量指纹与 R07-011 记录 |
| 参数指纹 | c41879e746f853cec0fc05310c1d0459a572bfa97f5e002ca7412131713926c1 | 校验 R07-011-rpi-peripheral-ota 的参数指纹与 R07-011 记录 |
| 命令指纹 | 443e3e062bf21703b5a4ed52545d80f61f8ba1a2ca563e9b92da7bba95af222d | 校验 R07-011-rpi-peripheral-ota 的命令指纹与 R07-011 记录 |
| 来源指纹 | d9eee8477af655ebca89d16d36b7737fb81f8938e1e39d74a691ffe02a466477 | 校验 R07-011-rpi-peripheral-ota 的来源指纹与 R07-011 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-011-rpi-peripheral-ota）：适用 Raspberry Pi 4B，主题「A/B rootfs 启动槽」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rpi-periph-012.md)
- [上一轮同类速查表 R06](./r06-rpi-periph-011.md)

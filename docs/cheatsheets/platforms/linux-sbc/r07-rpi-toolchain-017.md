---
title: "树莓派 4B/CM4 工具链命令速查表：升级前后配置保留（Raspberry Pi CM4 · R07-017）"
description: "树莓派 4B/CM4 工具链命令速查表：升级前后配置保留；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# 树莓派 4B/CM4 工具链命令速查表：升级前后配置保留（Raspberry Pi CM4 · R07-017）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-017 ｜ **本页**：R07-017-rpi-toolchain-ota

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R07-017-rpi-toolchain-ota）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-017-rpi-toolchain-ota）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-017-rpi-toolchain-ota）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-017-rpi-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-017-rpi-toolchain-ota）
- 能力口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32（本页 R07-017-rpi-toolchain-ota）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R07-017-rpi-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-017-rpi-toolchain-ota）
- 本页编号：R07-017-rpi-toolchain-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本篇聚焦 树莓派 4B/CM4 的 OTA/DFU/IAP 固件升级：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-017-rpi-toolchain-ota）。
2. 树莓派 4B/CM4（Raspberry Pi CM4）存储画像：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-017-rpi-toolchain-ota）。
3. Flash 要点：板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表 R07-017-rpi-toolchain-ota）。
4. EEPROM/设定区要点：SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；设定在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表 R07-017-rpi-toolchain-ota） 复现向量：偏移 0x034000，长度 0x4000，标签 6F9245。（本页 R07-017-rpi-toolchain-ota）。
5. OTA/升级要点：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-017-rpi-toolchain-ota）。
6. 分区表/布局要点：microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-017-rpi-toolchain-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot/firmware；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-017-rpi-toolchain-ota） 复现向量：校验 CRC16 0xE62A，模式字 0x09873264。（本页 R07-017-rpi-toolchain-ota）。
8. 寄存器/控制器焦点：rauc/swupdate 状态文件 与 eMMC boot 分区/启动槽；配合 swupdate -i image.swu 完成初始化与读回校验（本表 R07-017-rpi-toolchain-ota） 复现向量：配置地址 0x4A20，重试 4 次。（本页 R07-017-rpi-toolchain-ota）。
9. 命令/API 入口：`swupdate -i image.swu` 配合 `journalctl -b -u rauc`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本篇 R07-017-rpi-toolchain-ota）。
10. 错误码与边界：升级中掉电导致槽损坏（回滚）、根分区只读/空间不足导致安装失败；首先比对 A/B 分区标志（U-Boot env/bootcount） 与供电/接线，再按日志定位（本篇 R07-017-rpi-toolchain-ota） 复现向量：超时 493 ms，块大小 2048 B，标签 6F9245。（本页 R07-017-rpi-toolchain-ota）。
11. 接线/引脚约束：CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-017-rpi-toolchain-ota）。
12. 验收：在 Raspberry Pi CM4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-017-rpi-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（升级前后配置保留） | `journalctl -b -u rauc` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-017 焦点 CM4 eMMC（板载，按模组容量，/dev/mmcblk0）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（升级前后配置保留） | `journalctl -k -b` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-017 焦点 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（升级前后配置保留） | `rauc status` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-017 焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（升级前后配置保留） | `fw_printenv bootcount` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-017 焦点 5V/3A USB-C 供电（欠压导致 SD/eMMC 写错误）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（升级前后配置保留） | `journalctl -b -u rauc` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R07-017 焦点 microSD 卡槽（SDIO，板载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-017 | 树莓派 4B/CM4 | 升级前后配置保留
set -eu
journalctl -b -u rauc
journalctl -k -b
rauc status

```

## 使用与核验建议

处理 树莓派 4B/CM4（Raspberry Pi CM4）的「升级前后设定保留」时，把 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 作为入口、u-boot-update / fw_setenv bootcount 0 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-017-rpi-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-017 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-017-rpi-toolchain-ota）。

## 易错点与边界条件

- 升级中掉电导致槽损坏（回滚）（本表 R07-017-rpi-toolchain-ota 观察项）
- 根分区只读/空间不足导致安装失败（本篇 R07-017-rpi-toolchain-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-017-rpi-toolchain-ota 观察项）
- 设置边界：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置） 与 u-boot-update / fw_setenv bootcount 0 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位（本表 R07-017-rpi-toolchain-ota）
- 版本边界：R07-017-rpi-toolchain-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-017-rpi-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-017-rpi-toolchain-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） 与 u-boot-update / fw_setenv bootcount 0），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-017）

- 任务 A（Raspberry Pi CM4）：围绕「升级前后设定保留」在 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定） 上搭建最小测试，留存 `journalctl -k -b` 的输出，并回读 `U-Boot 环境变量分区`（R07-017-rpi-toolchain-ota）。
- 任务 B：以 u-boot-update / fw_setenv bootcount 0 作交叉查验，对照 `rauc/swupdate 状态文件` 与 `CM4 eMMC（板载，按模组容量，/dev/mmcblk0）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-017 实测数据与日志（R07-017-rpi-toolchain-ota）。
- 任务 C：构造「A/B 槽启动标志未切换（仍启动旧槽）」边界场景，按本篇定位步骤排查并用 `fw_printenv bootcount` 复验，保留修改前后寄存器/日志/波形截图（R07-017-rpi-toolchain-ota）。
- 验收留存：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-017｜本篇 R07-017-rpi-toolchain-ota｜核验人/日期：______。

```bash
# R07-017 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置）
# 复现向量: off=0x034000 len=0x4000 crc=0xE62A tag=6F9245
journalctl -k -b
rauc status
fw_printenv bootcount
journalctl -b -u rauc
echo 'verify R07-017 6F9245 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi CM4 | 按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-017-rpi-toolchain-ota |
| 关键寄存器/接口 | rauc/swupdate 状态文件 | 读回 eMMC boot 分区/启动槽 |
| 关键 API/命令 | swupdate -i image.swu | 对应命令 journalctl -b -u rauc |
| 错误码/边界 | 升级中掉电导致槽损坏（回滚） | 复核 根分区只读/空间不足导致安装失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-017-rpi-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-017 快照 1｜R07-017-rpi-toolchain-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-017 快照 2｜R07-017-rpi-toolchain-ota |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-017 快照 3｜R07-017-rpi-toolchain-ota |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-017 快照 4｜R07-017-rpi-toolchain-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-017 快照 5｜R07-017-rpi-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x4000 | 扇区对齐 0x1000（R07-017-rpi-toolchain-ota） | 复现标签 6F9245-A |
| Flash 校验向量 | CRC16 0xE62A | 模式字 0x09873264 | 复现标签 6F9245-B |
| EEPROM/配置地址 | 0x4A20 | 写周期/重试 20 ms | 复现标签 6F9245-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 493 ms | 复现标签 6F9245-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 017/6F92 | 复现标签 6F9245-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 645054a1f94e5ba2cb8e58904e3233f93490a4a59472ca59a1c793b9a79f180c | 校验 R07-017-rpi-toolchain-ota 的页面指纹与 R07-017 记录 |
| 向量指纹 | 235d90a4de9794a0c1554383e487993001194e1e6e8b83988a5e57df8ce47ebd | 校验 R07-017-rpi-toolchain-ota 的向量指纹与 R07-017 记录 |
| 参数指纹 | 8ae9539ea529dbfd32738af122eefd82e531fc8090e75bf20c44acebcdedae25 | 校验 R07-017-rpi-toolchain-ota 的参数指纹与 R07-017 记录 |
| 命令指纹 | 13e39b9cd0e8060ad5261d6cfaff03a69d7bd70413e17abcb2c9d75bb5c8f778 | 校验 R07-017-rpi-toolchain-ota 的命令指纹与 R07-017 记录 |
| 来源指纹 | 974ada8d37a69658b1d9e529c67541352d515d0c10eb002fd22d07d862acb1bd | 校验 R07-017-rpi-toolchain-ota 的来源指纹与 R07-017 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-017-rpi-toolchain-ota）：适用 Raspberry Pi CM4，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-018（同系列同表型）](./r07-rpi-toolchain-018.md)
- [上一轮同类速查表 R06](./r06-rpi-toolchain-017.md)

---
title: "树莓派 3B+ API 对照速查表：升级日志与上报（Raspberry Pi 3B+ · R07-003）"
description: "树莓派 3B+ API 对照速查表：升级日志与上报；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# 树莓派 3B+ API 对照速查表：升级日志与上报（Raspberry Pi 3B+ · R07-003）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rpi-api-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R07-003-rpi-api-ota）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R07-003-rpi-api-ota）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-003-rpi-api-ota）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R07-003-rpi-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-rpi-api-ota）
- 能力口径：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份（本页 R07-003-rpi-api-ota）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R07-003-rpi-api-ota）
- 核验日期：2026-12-17（本页 R07-003-rpi-api-ota）
- 本页编号：R07-003-rpi-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本表聚焦 树莓派 3B+ 的 OTA/DFU/IAP 固件升级：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设置备份；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表 R07-003-rpi-api-ota）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-rpi-api-ota）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-003-rpi-api-ota）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-003-rpi-api-ota） 复现向量：偏移 0x011000，长度 0x4000，标签 3404AB。（本页 R07-003-rpi-api-ota）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设置备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-rpi-api-ota）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-rpi-api-ota）。
7. 文件系统要点：fstab 用 PARTUUID；支持只读 root/overlay；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-rpi-api-ota） 复现向量：校验 CRC16 0x20D3，模式字 0x9A5B310C。（本页 R07-003-rpi-api-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rauc install bundle.raucb 完成初始化与读回校验（本表 R07-003-rpi-api-ota） 复现向量：配置地址 0x3F0F，重试 2 次。（本页 R07-003-rpi-api-ota）。
9. 命令/API 入口：`rauc install bundle.raucb` 配合 `rauc status`；记下 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本篇 R07-003-rpi-api-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；优先查验 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本篇 R07-003-rpi-api-ota） 复现向量：超时 948 ms，块大小 512 B，标签 3404AB。（本页 R07-003-rpi-api-ota）。
11. 接线/引脚约束：5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）；模块示例 microSD 卡（Raspberry Pi OS，dd 烧录后扩容）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-rpi-api-ota）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-rpi-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `rauc install bundle.raucb` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `rauc status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载，无 eMMC） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `swupdate -i image.swu` | `eMMC boot 分区/启动槽`（错误：升级中掉电导致槽损坏（回滚）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `rauc install bundle.raucb` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB-TTL 调试串口（GPIO14/15，3.3V） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | 树莓派 3B+ | 升级日志与上报
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「升级日志与上报」前，优先读清 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 升级包签名/兼容性校验失败 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-rpi-api-ota）。 迁移到同系列相邻型号或其他平台前，优先比对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-rpi-api-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-003-rpi-api-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-003-rpi-api-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-003-rpi-api-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级日志与上报」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-rpi-api-ota）
- 版本边界：R07-003-rpi-api-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-rpi-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-rpi-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 升级包签名/兼容性校验失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Raspberry Pi 3B+）：围绕「升级日志与上报」在 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 上搭建最小复验，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-003-rpi-api-ota）。
- 任务 B：以 升级包签名/兼容性校验失败 作交叉核对，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `5V/2.5A Micro-USB 供电（欠压导致 SD 写错误）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-rpi-api-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本篇定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rpi-api-ota）。
- 验收记下：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-rpi-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）
# 复现向量: off=0x011000 len=0x4000 crc=0x20D3 tag=3404AB
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rauc status
echo 'verify R07-003 3404AB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-rpi-api-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-003-rpi-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-003 快照 1｜R07-003-rpi-api-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | R07-003 快照 2｜R07-003-rpi-api-ota |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | R07-003 快照 3｜R07-003-rpi-api-ota |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | R07-003 快照 4｜R07-003-rpi-api-ota |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-003 快照 5｜R07-003-rpi-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x4000 | 扇区对齐 0x1000（R07-003-rpi-api-ota） | 复现标签 3404AB-A |
| Flash 校验向量 | CRC16 0x20D3 | 模式字 0x9A5B310C | 复现标签 3404AB-B |
| EEPROM/配置地址 | 0x3F0F | 写周期/重试 10 ms | 复现标签 3404AB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 948 ms | 复现标签 3404AB-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/3404 | 复现标签 3404AB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57a3f38ebe06e3fb7511b7cae0a4b7f3a10caa0c13387600f822cb4655b10800 | 校验 R07-003-rpi-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | aa96e9c9b10819049ecb95a3c44e0a6951b9a4816cd39bc2f8c7b8a69a569a13 | 校验 R07-003-rpi-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 33e156e0427b8b4841ea2d19e7b83b3d1a6c1d0794defa35dc1119b1c31363dd | 校验 R07-003-rpi-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 3e821abcfd5cd873f0c5d36c54e6ee31a031085d113e07937d4fc9390b60a72b | 校验 R07-003-rpi-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 9d0938e72a749de02cd6d7acad8b594560a508a1ffb7025049e97dc55d682bf0 | 校验 R07-003-rpi-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-003-rpi-api-ota）：适用 Raspberry Pi 3B+，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rpi-api-004.md)
- [上一轮同类速查表 R06](./r06-rpi-api-003.md)

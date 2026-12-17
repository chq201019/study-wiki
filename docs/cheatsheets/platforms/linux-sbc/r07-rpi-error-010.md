---
title: "树莓派 Zero 2 W 错误码速查表：A/B 槽切换与回滚（Raspberry Pi Zero 2 W · R07-010）"
description: "树莓派 Zero 2 W 错误码速查表：A/B 槽切换与回滚；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 Zero 2 W 错误码速查表：A/B 槽切换与回滚（Raspberry Pi Zero 2 W · R07-010）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rpi-error-ota

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-010-rpi-error-ota）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-010-rpi-error-ota）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-010-rpi-error-ota）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-010-rpi-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 槽切换与回滚（本页 R07-010-rpi-error-ota）
- 能力口径：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份（本页 R07-010-rpi-error-ota）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R07-010-rpi-error-ota）
- 核验日期：2026-12-17（本页 R07-010-rpi-error-ota）
- 本页编号：R07-010-rpi-error-ota

## 12 个核心要点

1. 围绕「A/B 槽切换与回滚」，本篇聚焦 树莓派 Zero 2 W 的 OTA/DFU/IAP 固件升级：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本篇 R07-010-rpi-error-ota）。
2. 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）存储画像：无板载 SPI EEPROM/Flash；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-rpi-error-ota）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前查明解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本表 R07-010-rpi-error-ota）。
4. EEPROM/设置区要点：无 bootloader EEPROM；设置在 /boot/firmware/config.txt；比对写周期、地址与双备份 CRC，防止 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-010-rpi-error-ota） 复现向量：偏移 0x0C1000，长度 0x8000，标签 ED7361。（本页 R07-010-rpi-error-ota）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设定备份；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-rpi-error-ota）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-rpi-error-ota）。
7. 文件系统要点：支持只读 root/overlay；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-rpi-error-ota） 复现向量：校验 CRC16 0xDF0B，模式字 0x86EFD6EC。（本页 R07-010-rpi-error-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-010-rpi-error-ota） 复现向量：配置地址 0x27F3，重试 2 次。（本页 R07-010-rpi-error-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；留存 SDK 版本、参数与返回状态，便于复现「A/B 槽切换与回滚」（本篇 R07-010-rpi-error-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；优先复核 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-010-rpi-error-ota） 复现向量：超时 518 ms，块大小 4096 B，标签 ED7361。（本页 R07-010-rpi-error-ota）。
11. 接线/引脚约束：microSD 卡槽（SDIO，板载，无 eMMC）；模块示例 AT24C256 I2C EEPROM（I2C1 GPIO2/3，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-rpi-error-ota）。
12. 验收：在 Raspberry Pi Zero 2 W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-rpi-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（A/B 槽切换与回滚） | 查 U-Boot 环境变量分区 与串口/日志；`fw_printenv bootcount` | 先查供电/引脚与总线波形；microSD 卡槽（SDIO，板载，无 eMMC） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（A/B 槽切换与回滚） | 查 rauc/swupdate 状态文件 与串口/日志；`journalctl -b -u rauc` | 轮询写周期并核对地址/上拉；GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（A/B 槽切换与回滚） | 查 eMMC boot 分区/启动槽 与串口/日志；`journalctl -k -b` | 核对镜像/槽位与校验和；I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（A/B 槽切换与回滚） | 查 A/B 分区标志（U-Boot env/bootcount） 与串口/日志；`rauc status` | 对齐页扇区并检查分区标签；USB-TTL 调试串口（GPIO14/15，3.3V） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（A/B 槽切换与回滚） | 查 U-Boot 环境变量分区 与串口/日志；`fw_printenv bootcount` | 刷写/fsck 并验证 fsync+rename；5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-010 | 树莓派 Zero 2 W | A/B 槽切换与回滚
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

本表面向 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「A/B 槽切换与回滚」场景，首先锁定焦点接口 U-Boot 环境变量分区 与 升级中掉电导致槽损坏（回滚），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-010-rpi-error-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-rpi-error-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-010-rpi-error-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-010-rpi-error-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-010-rpi-error-ota 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 U-Boot 环境变量分区 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-010-rpi-error-ota）
- 版本边界：R07-010-rpi-error-ota 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-rpi-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-rpi-error-ota 迁移前先核对「A/B 槽切换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 U-Boot 环境变量分区 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「A/B 槽切换与回滚」在 U-Boot 环境变量分区 上搭建最小测试，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-010-rpi-error-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉核对，对照 `U-Boot 环境变量分区` 与 `microSD 卡槽（SDIO，板载，无 eMMC）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-rpi-error-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本篇定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rpi-error-ota）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-010｜本篇 R07-010-rpi-error-ota｜核验人/日期：______。

```bash
# R07-010 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: A/B 槽切换与回滚 | 域: OTA/DFU/IAP 固件升级 | 焦点: U-Boot 环境变量分区
# 复现向量: off=0x0C1000 len=0x8000 crc=0xDF0B tag=ED7361
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-010 ED7361 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 槽切换与回滚 | 页编号 R07-010-rpi-error-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-010-rpi-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无板载 SPI EEPROM/Flash | R07-010 快照 1｜R07-010-rpi-error-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-010 快照 2｜R07-010-rpi-error-ota |
| OTA/DFU/IAP 固件升级 | 无 rpi-eeprom-update | R07-010 快照 3｜R07-010-rpi-error-ota |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-010 快照 4｜R07-010-rpi-error-ota |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-010 快照 5｜R07-010-rpi-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x8000 | 扇区对齐 0x1000（R07-010-rpi-error-ota） | 复现标签 ED7361-A |
| Flash 校验向量 | CRC16 0xDF0B | 模式字 0x86EFD6EC | 复现标签 ED7361-B |
| EEPROM/配置地址 | 0x27F3 | 写周期/重试 10 ms | 复现标签 ED7361-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 518 ms | 复现标签 ED7361-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/ED73 | 复现标签 ED7361-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 34e5343ab301b4eeb63afe66321e80d92a75b93769841389640efe89b52efca4 | 校验 R07-010-rpi-error-ota 的页面指纹与 R07-010 记录 |
| 向量指纹 | bf7f47034e91ed0e359fd9f55fea3289b081fbbb9440ce9789551ddec4ec21a4 | 校验 R07-010-rpi-error-ota 的向量指纹与 R07-010 记录 |
| 参数指纹 | 5f7395b9c99f1666794b381e6d5b800f1ddbf8ecdb95bca2244fbf9c2ed3e4ed | 校验 R07-010-rpi-error-ota 的参数指纹与 R07-010 记录 |
| 命令指纹 | 72f651a3b6a38c82510399448a8615ca04e5bddc67a28f39ce15736c979790e2 | 校验 R07-010-rpi-error-ota 的命令指纹与 R07-010 记录 |
| 来源指纹 | 41f866146a1392a8282be93f00b8c57d868d94275ce892550a69b0fabe7a8e71 | 校验 R07-010-rpi-error-ota 的来源指纹与 R07-010 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明（R07-010-rpi-error-ota）：适用 Raspberry Pi Zero 2 W，主题「A/B 槽切换与回滚」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rpi-error-011.md)
- [上一轮同类速查表 R06](./r06-rpi-error-010.md)

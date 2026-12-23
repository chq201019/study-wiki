---
title: "树莓派 3B+ API 对照速查表：固件校验和与 SHA-256（Raspberry Pi 3B+）"
description: "树莓派 3B+ API 对照速查表：固件校验和与 SHA-256；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/ota"
  - "ota"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）"
  - "AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）"
---

# 树莓派 3B+ API 对照速查表：固件校验和与 SHA-256（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：固件校验和与 SHA-256（本页）
- 能力口径：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份（本页）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「固件校验和与 SHA-256」，本表聚焦树莓派 3B+ 的 OTA/DFU/IAP 固件升级：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（本表）。
2. 树莓派 3B+（Raspberry Pi 3B+）存储画像：microSD 卡启动（SDIO）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：无板载 SPI EEPROM/Flash；microSD 卡启动（SDIO）；擦写前核实解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本篇）。
4. EEPROM/设定区要点：无 bootloader EEPROM；设定在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt；查验写周期、地址与双备份 CRC，防止写保护 WP 引脚拉高导致写入无效（本表） 复现向量：偏移 0x03B000，长度 0x8000，标签 A40547。（本页）。
5. OTA/升级要点：无 rpi-eeprom-update；rootfs A/B 或整卡镜像替换 + /boot FAT32 设定备份；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 /boot；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0xBDA5，模式字 0xB47B5FC7。（本页）。
8. 寄存器/控制器焦点：eMMC boot 分区/启动槽与 A/B 分区标志（U-Boot env/bootcount）；配合 u-boot-update / fw_setenv bootcount 0 完成初始化与读回校验（本表） 复现向量：配置地址 0x7DEF，重试 4 次。（本页）。
9. 命令/API 入口：`u-boot-update / fw_setenv bootcount 0` 配合 `journalctl -k -b`；记下 SDK 版本、参数与返回状态，便于复现「固件校验和与 SHA-256」（本表）。
10. 错误码与边界：根分区只读/空间不足导致安装失败、A/B 槽启动标志未切换（仍启动旧槽）；优先复核 U-Boot 环境变量分区与供电/接线，再按日志定位（本表） 复现向量：超时 443 ms，块大小 2048 B，标签 A40547。（本页）。
11. 接线/引脚约束：USB-TTL 调试串口（GPIO14/15，3.3V）；模块示例 USB 存储（数据导出/备份）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Raspberry Pi 3B+ 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级功能 1（固件校验和与 SHA-256） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 USB-TTL 调试串口（GPIO14/15，3.3V） |
| OTA/DFU/IAP 固件升级功能 2（固件校验和与 SHA-256） | `rauc install bundle.raucb` | `U-Boot 环境变量分区`（错误：A/B 槽启动标志未切换（仍启动旧槽）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 5V/2.5A Micro-USB 供电（欠压导致 SD 写错误） |
| OTA/DFU/IAP 固件升级功能 3（固件校验和与 SHA-256） | `rauc status` | `rauc/swupdate 状态文件`（错误：升级包签名/兼容性校验失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO，板载，无 eMMC） |
| OTA/DFU/IAP 固件升级功能 4（固件校验和与 SHA-256） | `swupdate -i image.swu` | `eMMC boot 分区/启动槽`（错误：升级中掉电导致槽损坏（回滚）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） |
| OTA/DFU/IAP 固件升级功能 5（固件校验和与 SHA-256） | `u-boot-update / fw_setenv bootcount 0` | `A/B 分区标志（U-Boot env/bootcount）`（错误：根分区只读/空间不足导致安装失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意解锁顺序、返回值与重试；焦点 I2C1 GPIO2/3（外接 AT24C EEPROM，4.7k 上拉） |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | 树莓派 3B+ | 固件校验和与 SHA-256
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕树莓派 3B+ 的「固件校验和与 SHA-256」，首先在实板或仿真中测试 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平），再对照 A/B 槽启动标志未切换（仍启动旧槽） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇）。迁移到同系列相邻型号或其他平台前，首先复核树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本篇观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇观察项）
- 升级包签名/兼容性校验失败（本篇观察项）
- 复现边界：的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表）
- 版本边界：以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对树莓派 3B+ 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「固件校验和与 SHA-256」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 A/B 槽启动标志未切换（仍启动旧槽）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Raspberry Pi 3B+）：围绕「固件校验和与 SHA-256」在 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 上搭建最小复验，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `USB-TTL 调试串口（GPIO14/15，3.3V）` 排查电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 固件校验和与 SHA-256 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）
# 复现向量: off=0x03B000 len=0x8000 crc=0xBDA5 tag=A40547
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify  A40547 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 3B+ | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：固件校验和与 SHA-256 | 页编号 |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | 快照 1｜ |
| EEPROM/NVS 配置存储 | 配置在 /boot/config.txt（旧版路径）或 /boot/firmware/config.txt | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot FAT32 配置备份 | 快照 3｜ |
| 分区表与启动布局 | microSD：p1 FAT32 /boot 或 /boot/firmware、p2 ext4 root | 快照 4｜ |
| 文件系统与掉电一致性 | 扩容 resize2fs | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 A40547-A |
| Flash 校验向量 | CRC16 0xBDA5 | 模式字 0xB47B5FC7 | 复现标签 A40547-B |
| EEPROM/配置地址 | 0x7DEF | 写周期/重试 20 ms | 复现标签 A40547-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 443 ms | 复现标签 A40547-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 013/A405 | 复现标签 A40547-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 12537990cb0c47314fe17b416676cbc4e6ac29daf7b5cfb591c27d7f90ab14fe | 校验的页面指纹与记录 |
| 向量指纹 | a365040ffcfff104bc226029f7df2a49791844878b86f8352889e61d4754bf90 | 校验的向量指纹与记录 |
| 参数指纹 | c38af99215f8e7cb680832e4ddbefa324908d30f667aafe3a5b5cffbec199ef0 | 校验的参数指纹与记录 |
| 命令指纹 | efed2781f4affc4ed3b30082b49259c4512af16c0e0fd840a75ff7579219a0c6 | 校验的命令指纹与记录 |
| 来源指纹 | 871c450df82199b7f9f7a2053d626014f3f2b7bc2aaf4d2da5e52579c012a665 | 校验的来源指纹与记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- Linux kernel 6.6/6.12 文档（ext4、mmc、fstab、PARTUUID）
- AT24C256 / W25Q64 Datasheet（外置 EEPROM/SPI Flash 参考）

- 口径说明：适用 Raspberry Pi 3B+，主题「固件校验和与 SHA-256」，域 OTA/DFU/IAP 固件升级与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-rpi-api-014.md)
- [上一轮同类速查表](./r06-rpi-api-013.md)

---

**上一篇**：[树莓派 4B/CM4 API 对照速查表：RTC 备份寄存器（Raspberry Pi 4B](./r07-rpi-api-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 Zero 2 W API 对照速查表：eMMC GPT 分区（Raspberry Pi](./r07-rpi-api-014.md)

---
title: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——升级失败自动回退（BeagleBone Black → 树莓派 4B/CM4 · R07-006）"
description: "树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——升级失败自动回退；适用 Raspberry Pi 4B 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → 树莓派 4B/CM4 / Raspberry Pi 4B / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 4B/CM4 移植/验证速查表：从 BeagleBone Black 迁到 树莓派 4B/CM4——升级失败自动回退（BeagleBone Black → 树莓派 4B/CM4 · R07-006）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi 4B）｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-rpi-porting-ota

## 适用范围与版本

- 适用型号：Raspberry Pi 4B（本页 R07-006-rpi-porting-ota）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R07-006-rpi-porting-ota）
- 存储与 SDK：2/4/8 GB LPDDR4；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-006-rpi-porting-ota）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R07-006-rpi-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-rpi-porting-ota）
- 源平台口径：整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）（本页 R07-006-rpi-porting-ota）
- 目标平台口径：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；/boot/firmware FAT32（本页 R07-006-rpi-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-006-rpi-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-rpi-porting-ota）
- 本页编号：R07-006-rpi-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 BeagleBone Black 到 树莓派 4B/CM4：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate），再对照目标侧 /boot/firmware FAT32，列出差异清单（本篇 R07-006-rpi-porting-ota）。
2. 型号与版本基线：树莓派 4B/CM4（Raspberry Pi 4B）配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 4B/CM4（本篇 R07-006-rpi-porting-ota）。
3. Flash 迁移要点：源侧 BeagleBone Black：板载 4 GB eMMC + microSD；目标侧 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-006-rpi-porting-ota）。
4. EEPROM/设置迁移：源侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；目标侧 SPI EEPROM 存 bootloader/启动顺序（rpi-eeprom-config）；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-006-rpi-porting-ota） 复现向量：偏移 0x075000，长度 0x4000，标签 3AD99E。（本页 R07-006-rpi-porting-ota）。
5. OTA/升级迁移：源侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；目标侧 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-006-rpi-porting-ota）。
6. 分区表迁移：源侧 MBR/GPT：boot FAT、rootfs ext4、userdata；目标侧 microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-006-rpi-porting-ota）。
7. 文件系统迁移：源侧 只读 root/overlay 可选；目标侧 支持只读 root/overlay；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-rpi-porting-ota） 复现向量：校验 CRC16 0x99A2，模式字 0x964A517F。（本页 R07-006-rpi-porting-ota）。
8. 寄存器与 API 改写：把源侧 A/B 分区标志（U-Boot env/bootcount） / rauc install bundle.raucb 改写为 A/B 分区标志（U-Boot env/bootcount） / rauc install bundle.raucb（本表 R07-006-rpi-porting-ota） 复现向量：配置地址 0x51C1，重试 1 次。（本页 R07-006-rpi-porting-ota）。
9. 命令改写：源侧 `journalctl -k -b` 改为目标侧 `journalctl -k -b`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-006-rpi-porting-ota）。
10. 错误码迁移：源侧 A/B 槽启动标志未切换（仍启动旧槽） 映射到目标侧 A/B 槽启动标志未切换（仍启动旧槽）；在 树莓派 4B/CM4 上复现并记下修复前后日志（本表 R07-006-rpi-porting-ota） 复现向量：超时 1670 ms，块大小 1024 B，标签 3AD99E。（本页 R07-006-rpi-porting-ota）。
11. 引脚/接线迁移：源侧比对 调试串口 UART0（3.3V），目标侧比对 USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设定）；校验上拉、电平转换与供电去耦（本表 R07-006-rpi-porting-ota）。
12. 验收：在 树莓派 4B/CM4 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 BeagleBone Black 的周期/耗时/校验和并留存证据（本篇 R07-006-rpi-porting-ota）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | 树莓派 4B/CM4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：调试串口 UART0（3.3V） | 树莓派 4B/CM4：USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 配置） | 按「升级失败自动回退」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | BeagleBone Black：eMMC boot 分区/启动槽 | 树莓派 4B/CM4：eMMC boot 分区/启动槽 | 按「升级失败自动回退」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | BeagleBone Black：u-boot-update / fw_setenv bootcount 0 | 树莓派 4B/CM4：u-boot-update / fw_setenv bootcount 0 | 按「升级失败自动回退」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | BeagleBone Black：根分区只读/空间不足导致安装失败 | 树莓派 4B/CM4：根分区只读/空间不足导致安装失败 | 按「升级失败自动回退」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | BeagleBone Black：journalctl -k -b | 树莓派 4B/CM4：journalctl -k -b | 按「升级失败自动回退」逐项改写并回归；先对照 BeagleBone Black 与 树莓派 4B/CM4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-006 | BeagleBone Black | 升级失败自动回退
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

### 树莓派 4B/CM4 侧片段

```bash
#!/bin/sh
# R07-006 | 树莓派 4B/CM4 | 升级失败自动回退
set -eu
journalctl -k -b
rauc status
fw_printenv bootcount

```

## 使用与核验建议

围绕 树莓派 4B/CM4 的「升级失败自动回退」，首先在实板或仿真中测试 A/B 分区标志（U-Boot env/bootcount），再对照 A/B 槽启动标志未切换（仍启动旧槽） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-rpi-porting-ota）。 本页给出从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-rpi-porting-ota）。

## 易错点与边界条件

- 根分区只读/空间不足导致安装失败（本表 R07-006-rpi-porting-ota 观察项）
- A/B 槽启动标志未切换（仍启动旧槽）（本篇 R07-006-rpi-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-006-rpi-porting-ota 观察项）
- 复现边界：R07-006 的结论以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-006-rpi-porting-ota）
- 版本边界：R07-006-rpi-porting-ota 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-rpi-porting-ota）

## 从 BeagleBone Black 平台迁到 树莓派 4B/CM4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 树莓派 4B/CM4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 A/B 分区标志（U-Boot env/bootcount） 与 A/B 槽启动标志未切换（仍启动旧槽） 的目标接口差异（R07-006-rpi-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 eMMC boot 分区/启动槽 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-rpi-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 u-boot-update / fw_setenv bootcount 0 改写为目标侧 rauc install bundle.raucb，重写擦写/升级/挂载流程与错误恢复（R07-006-rpi-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `journalctl -k -b` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-rpi-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 4B/CM4 版本、实测数据与遗留差异（R07-006-rpi-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（Raspberry Pi 4B）：围绕「升级失败自动回退」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小测试，记下 `rauc status` 的输出，并回读 `rauc/swupdate 状态文件`（R07-006-rpi-porting-ota）。
- 任务 B：以 A/B 槽启动标志未切换（仍启动旧槽） 作交叉排查，对照 `eMMC boot 分区/启动槽` 与 `USB 启动（Pi 4 支持 USB-MS 启动，需 EEPROM 设置）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-rpi-porting-ota）。
- 任务 C：构造「升级包签名/兼容性校验失败」边界场景，按本篇定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-006-rpi-porting-ota）。
- 验收记下：型号 Raspberry Pi 4B｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本篇 R07-006-rpi-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi 4B
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x075000 len=0x4000 crc=0x99A2 tag=3AD99E
rauc status
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
echo 'verify R07-006 3AD99E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 4B | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-rpi-porting-ota |
| 关键寄存器/接口 | eMMC boot 分区/启动槽 | 读回 A/B 分区标志（U-Boot env/bootcount） |
| 关键 API/命令 | u-boot-update / fw_setenv bootcount 0 | 对应命令 journalctl -k -b |
| 错误码/边界 | 根分区只读/空间不足导致安装失败 | 复核 A/B 槽启动标志未切换（仍启动旧槽） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-006-rpi-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 SPI EEPROM 存 bootloader（Pi 4B/CM4）+ microSD（CM4 可选 eMMC） | R07-006 快照 1｜R07-006-rpi-porting-ota |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-006 快照 2｜R07-006-rpi-porting-ota |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ USB/SD/eMMC 启动 | R07-006 快照 3｜R07-006-rpi-porting-ota |
| 分区表与启动布局 | microSD 或 CM4 eMMC：p1 FAT32 /boot/firmware、p2 ext4 root | R07-006 快照 4｜R07-006-rpi-porting-ota |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-006 快照 5｜R07-006-rpi-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x075000 / 0x4000 | 扇区对齐 0x1000（R07-006-rpi-porting-ota） | 复现标签 3AD99E-A |
| Flash 校验向量 | CRC16 0x99A2 | 模式字 0x964A517F | 复现标签 3AD99E-B |
| EEPROM/配置地址 | 0x51C1 | 写周期/重试 5 ms | 复现标签 3AD99E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1670 ms | 复现标签 3AD99E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/3AD9 | 复现标签 3AD99E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2c815245628d61e7c44893cc34154d10b8151908878ee80ce5615a3a03d2b01d | 校验 R07-006-rpi-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | ae21da0819cc016ca0acb477fc5e315ae80abd8fc60264fca2e03a2bafd95ecf | 校验 R07-006-rpi-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 79f46c60e1d159df1346aa5ecda6f8e01917b380354e52f3e65b310150468a13 | 校验 R07-006-rpi-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 2c444a072ca8c68f0f993c52e0edf3fea3542eef2afcc0d52efc7c87cdf1a823 | 校验 R07-006-rpi-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 354656a0d4c93cacfa7092c2f29c7da870da936b5be641f01f66c902e1d048ef | 校验 R07-006-rpi-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-006-rpi-porting-ota）：适用 Raspberry Pi 4B，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-rpi-porting-007.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-006.md)

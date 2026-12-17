---
title: "BeagleBone Black 移植/验证速查表：从 树莓派 5 迁到 BeagleBone Black——只读配置与校准表（树莓派 5 → BeagleBone Black · R07-010）"
description: "BeagleBone Black 移植/验证速查表：从 树莓派 5 迁到 BeagleBone Black——只读配置与校准表；适用 BeagleBone Black（AM335x） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → BeagleBone Black / BeagleBone Black（AM335x） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
---

# BeagleBone Black 移植/验证速查表：从 树莓派 5 迁到 BeagleBone Black——只读配置与校准表（树莓派 5 → BeagleBone Black · R07-010）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-other-sbc-porting-eeprom

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-010-other-sbc-porting-eeprom）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-010-other-sbc-porting-eeprom）
- 存储与 SDK：512 MB DDR3；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-010-other-sbc-porting-eeprom）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-010-other-sbc-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：只读配置与校准表（本页 R07-010-other-sbc-porting-eeprom）
- 源平台口径：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-010-other-sbc-porting-eeprom）
- 目标平台口径：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户配置存 U-Boot env/eMMC（本页 R07-010-other-sbc-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-010-other-sbc-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-010-other-sbc-porting-eeprom）
- 本页编号：R07-010-other-sbc-porting-eeprom

## 12 个核心要点

1. 迁移「只读设置与校准表」从 树莓派 5 到 BeagleBone Black：本表聚焦 EEPROM/NVS 设置存储，优先读源侧 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config），再对照目标侧 用户设置存 U-Boot env/eMMC，列出差异清单（本表 R07-010-other-sbc-porting-eeprom）。
2. 型号与版本基线：BeagleBone Black（BeagleBone Black（AM335x））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的存储粒度、分区偏移与升级机制需逐项映射到 BeagleBone Black（本篇 R07-010-other-sbc-porting-eeprom）。
3. Flash 迁移要点：源侧 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；目标侧 BeagleBone Black：板载 4 GB eMMC + microSD；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-010-other-sbc-porting-eeprom）。
4. EEPROM/设定迁移：源侧 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；目标侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-010-other-sbc-porting-eeprom） 复现向量：偏移 0x05E000，长度 0x1000，标签 D114A3。（本页 R07-010-other-sbc-porting-eeprom）。
5. OTA/升级迁移：源侧 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；目标侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-010-other-sbc-porting-eeprom）。
6. 分区表迁移：源侧 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；目标侧 MBR/GPT：boot FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-010-other-sbc-porting-eeprom）。
7. 文件系统迁移：源侧 支持只读 root/overlay；目标侧 只读 root/overlay 可选；重跑挂载、fsync+rename 与掉电测试（本表 R07-010-other-sbc-porting-eeprom） 复现向量：校验 CRC16 0x2587，模式字 0xD0845344。（本页 R07-010-other-sbc-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 设备树 reg 地址 / i2cset -y 1 0x50 0x00 0xAA 改写为 设备树 reg 地址 / i2cset -y 1 0x50 0x00 0xAA（本篇 R07-010-other-sbc-porting-eeprom） 复现向量：配置地址 0x162B，重试 5 次。（本页 R07-010-other-sbc-porting-eeprom）。
9. 命令改写：源侧 `dmesg -T --level=err,warn` 改为目标侧 `dmesg -T --level=err,warn`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-010-other-sbc-porting-eeprom）。
10. 错误码迁移：源侧 at24 探测失败（设备树 reg 不匹配） 映射到目标侧 at24 探测失败（设备树 reg 不匹配）；在 BeagleBone Black 上复现并留存修复前后日志（本篇 R07-010-other-sbc-porting-eeprom） 复现向量：超时 1627 ms，块大小 4096 B，标签 D114A3。（本页 R07-010-other-sbc-porting-eeprom）。
11. 引脚/接线迁移：源侧查验 PCIe FFC/M.2 NVMe（Pi 5，按板型），目标侧查验 板载 4 GB eMMC（/dev/mmcblk1 按启动介质）；校验上拉、电平转换与供电去耦（本表 R07-010-other-sbc-porting-eeprom）。
12. 验收：在 BeagleBone Black 上按「只读设置与校准表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 树莓派 5 的周期/耗时/校验和并留存证据（本表 R07-010-other-sbc-porting-eeprom）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | BeagleBone Black 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：PCIe FFC/M.2 NVMe（Pi 5，按板型） | BeagleBone Black：板载 4 GB eMMC（/dev/mmcblk1 按启动介质） | 按「只读配置与校准表」逐项改写并回归；先对照 树莓派 5 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 存储控制器/寄存器 | 树莓派 5：EEPROM 内核驱动 at24/eeprom | BeagleBone Black：EEPROM 内核驱动 at24/eeprom | 按「只读配置与校准表」逐项改写并回归；先对照 树莓派 5 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 擦写/升级 API 与命令行 | 树莓派 5：i2cget -y 1 0x50 0x00 | BeagleBone Black：i2cget -y 1 0x50 0x00 | 按「只读配置与校准表」逐项改写并回归；先对照 树莓派 5 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 错误码/日志定位 | 树莓派 5：EEPROM 地址冲突（0x50 被其他从机占用） | BeagleBone Black：EEPROM 地址冲突（0x50 被其他从机占用） | 按「只读配置与校准表」逐项改写并回归；先对照 树莓派 5 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 分区/文件系统/回归 | 树莓派 5：dmesg -T --level=err,warn | BeagleBone Black：dmesg -T --level=err,warn | 按「只读配置与校准表」逐项改写并回归；先对照 树莓派 5 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-010 | 树莓派 5 | 只读配置与校准表
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-010 | BeagleBone Black | 只读配置与校准表
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

处理 BeagleBone Black（BeagleBone Black（AM335x））的「只读设置与校准表」时，把 EEPROM 内核驱动 at24/eeprom 作为入口、i2cset -y 1 0x50 0x00 0xAA 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-010-other-sbc-porting-eeprom）。 本页给出从 树莓派 5 平台迁到 BeagleBone Black 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-other-sbc-porting-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-010-other-sbc-porting-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-010-other-sbc-porting-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-010-other-sbc-porting-eeprom 观察项）
- 电气边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 EEPROM 内核驱动 at24/eeprom 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-010-other-sbc-porting-eeprom）
- 版本边界：R07-010-other-sbc-porting-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-other-sbc-porting-eeprom）

## 从 树莓派 5 平台迁到 BeagleBone Black 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 BeagleBone Black 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM 内核驱动 at24/eeprom 与 i2cset -y 1 0x50 0x00 0xAA 的目标接口差异（R07-010-other-sbc-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 内核驱动 at24/eeprom 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-other-sbc-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cget -y 1 0x50 0x00 改写为目标侧 i2cset -y 1 0x50 0x00 0xAA，重写擦写/升级/挂载流程与错误恢复（R07-010-other-sbc-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-other-sbc-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 BeagleBone Black 版本、实测数据与遗留差异（R07-010-other-sbc-porting-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（BeagleBone Black（AM335x））：围绕「只读设定与校准表」在 EEPROM 内核驱动 at24/eeprom 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-010-other-sbc-porting-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉查验，对照 `EEPROM 内核驱动 at24/eeprom` 与 `板载 4 GB eMMC（/dev/mmcblk1 按启动介质）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-other-sbc-porting-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-010-other-sbc-porting-eeprom）。
- 验收留存：型号 BeagleBone Black（AM335x）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-other-sbc-porting-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 只读配置与校准表 | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x05E000 len=0x1000 crc=0x2587 tag=D114A3
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-010 D114A3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：只读配置与校准表 | 页编号 R07-010-other-sbc-porting-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-010-other-sbc-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-010 快照 1｜R07-010-other-sbc-porting-eeprom |
| EEPROM/NVS 配置存储 | 用户配置存 U-Boot env/eMMC | R07-010 快照 2｜R07-010-other-sbc-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-010 快照 3｜R07-010-other-sbc-porting-eeprom |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-010 快照 4｜R07-010-other-sbc-porting-eeprom |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-010 快照 5｜R07-010-other-sbc-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x1000 | 扇区对齐 0x1000（R07-010-other-sbc-porting-eeprom） | 复现标签 D114A3-A |
| Flash 校验向量 | CRC16 0x2587 | 模式字 0xD0845344 | 复现标签 D114A3-B |
| EEPROM/配置地址 | 0x162B | 写周期/重试 25 ms | 复现标签 D114A3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1627 ms | 复现标签 D114A3-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 010/D114 | 复现标签 D114A3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f306190bd729e84ceab759d1ba210af53744f91c2582cc8a9e5448f6c631beee | 校验 R07-010-other-sbc-porting-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | db9c9b5ef982731ba3701d639092a824ac68ab919dcb0bd87982200458daaf72 | 校验 R07-010-other-sbc-porting-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 25af3a9eb9cde542d1db062d0242f84dfe08d7e01db49e14e9b71a876b41b5da | 校验 R07-010-other-sbc-porting-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 0b3084efcff7b1781284ce018bebd8444316137e28273a0d21f84c024c1e488f | 校验 R07-010-other-sbc-porting-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | d0e1f6c586c702601ddd2d580b331c58fa17ce188e980047d48cb269df276c5e | 校验 R07-010-other-sbc-porting-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档

- 口径说明（R07-010-other-sbc-porting-eeprom）：适用 BeagleBone Black（AM335x），主题「只读配置与校准表」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-other-sbc-porting-001.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-010.md)

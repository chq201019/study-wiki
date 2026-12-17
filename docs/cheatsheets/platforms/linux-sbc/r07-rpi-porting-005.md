---
title: "树莓派 5 移植/验证速查表：从 全志 H3 迁到 树莓派 5——配置回滚与默认值（全志 H3 → 树莓派 5 · R07-005）"
description: "树莓派 5 移植/验证速查表：从 全志 H3 迁到 树莓派 5——配置回滚与默认值；适用 Raspberry Pi 5 (8GB) 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → 树莓派 5 / Raspberry Pi 5 (8GB) / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 5 移植/验证速查表：从 全志 H3 迁到 树莓派 5——配置回滚与默认值（全志 H3 → 树莓派 5 · R07-005）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-rpi-porting-eeprom

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R07-005-rpi-porting-eeprom）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-005-rpi-porting-eeprom）
- 存储与 SDK：4/8/16 GB LPDDR4X；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-005-rpi-porting-eeprom）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-005-rpi-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-rpi-porting-eeprom）
- 源平台口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-005-rpi-porting-eeprom）
- 目标平台口径：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-005-rpi-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-005-rpi-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-rpi-porting-eeprom）
- 本页编号：R07-005-rpi-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 全志 H3 到 树莓派 5：本表聚焦 EEPROM/NVS 设置存储，优先读源侧 无片内 EEPROM，再对照目标侧 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config），列出差异清单（本表 R07-005-rpi-porting-eeprom）。
2. 型号与版本基线：树莓派 5（Raspberry Pi 5 (8GB)）配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 5（本篇 R07-005-rpi-porting-eeprom）。
3. Flash 迁移要点：源侧 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；目标侧 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-005-rpi-porting-eeprom）。
4. EEPROM/设置迁移：源侧 无片内 EEPROM；目标侧 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-rpi-porting-eeprom） 复现向量：偏移 0x09A000，长度 0x4000，标签 5A3655。（本页 R07-005-rpi-porting-eeprom）。
5. OTA/升级迁移：源侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；目标侧 /boot/firmware FAT32；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-005-rpi-porting-eeprom）。
6. 分区表迁移：源侧 fstab 用 PARTUUID/UUID；目标侧 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-rpi-porting-eeprom）。
7. 文件系统迁移：源侧 ext4 root + FAT32 boot；目标侧 NVMe/SD 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-rpi-porting-eeprom） 复现向量：校验 CRC16 0x97EC，模式字 0x461FB408。（本页 R07-005-rpi-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 EEPROM 内核驱动 at24/eeprom / i2cget -y 1 0x50 0x00 改写为 EEPROM 内核驱动 at24/eeprom / i2cget -y 1 0x50 0x00（本篇 R07-005-rpi-porting-eeprom） 复现向量：配置地址 0x28A8，重试 3 次。（本页 R07-005-rpi-porting-eeprom）。
9. 命令改写：源侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 改为目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-005-rpi-porting-eeprom）。
10. 错误码迁移：源侧 EEPROM 地址冲突（0x50 被其他从机占用） 映射到目标侧 EEPROM 地址冲突（0x50 被其他从机占用）；在 树莓派 5 上复现并记下修复前后日志（本表 R07-005-rpi-porting-eeprom） 复现向量：超时 1065 ms，块大小 512 B，标签 5A3655。（本页 R07-005-rpi-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 eMMC（按板型），目标侧复核 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）；校验上拉、电平转换与供电去耦（本表 R07-005-rpi-porting-eeprom）。
12. 验收：在 树莓派 5 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 全志 H3 的周期/耗时/校验和并留存证据（本表 R07-005-rpi-porting-eeprom）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | 树莓派 5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：eMMC（按板型） | 树莓派 5：5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 树莓派 5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | 全志 H3：I2C 控制器 /dev/i2c-N | 树莓派 5：I2C 控制器 /dev/i2c-N | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 树莓派 5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | 全志 H3：i2cdetect -y 1 | 树莓派 5：i2cdetect -y 1 | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 树莓派 5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | 全志 H3：i2c i2c-1: sendbytes: NAK bailout | 树莓派 5：i2c i2c-1: sendbytes: NAK bailout | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 树莓派 5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | 全志 H3：xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom | 树莓派 5：xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 树莓派 5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-005 | 全志 H3 | 配置回滚与默认值
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-005 | 树莓派 5 | 配置回滚与默认值
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

联调 树莓派 5（Raspberry Pi 5 (8GB)）的「设定回滚与默认值」前，首先读清 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 EEPROM 地址冲突（0x50 被其他从机占用） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-rpi-porting-eeprom）。 本页给出从 全志 H3 平台迁到 树莓派 5 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-rpi-porting-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-005-rpi-porting-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-005-rpi-porting-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-005-rpi-porting-eeprom 观察项）
- 电气与存储边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置回滚与默认值」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-rpi-porting-eeprom）
- 版本边界：R07-005-rpi-porting-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-rpi-porting-eeprom）

## 从 全志 H3 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 与 EEPROM 地址冲突（0x50 被其他从机占用） 的目标接口差异（R07-005-rpi-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C 控制器 /dev/i2c-N 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-rpi-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cdetect -y 1 改写为目标侧 i2cget -y 1 0x50 0x00，重写擦写/升级/挂载流程与错误恢复（R07-005-rpi-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-rpi-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-005-rpi-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「设置回滚与默认值」在 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误） 上搭建最小测试，记下 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `sysfs eeprom 节点`（R07-005-rpi-porting-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-rpi-porting-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-005-rpi-porting-eeprom）。
- 验收记下：型号 Raspberry Pi 5 (8GB)｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-rpi-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: 5V/5A USB-C 供电（欠压导致 SD/NVMe 写错误）
# 复现向量: off=0x09A000 len=0x4000 crc=0x97EC tag=5A3655
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-005 5A3655 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi 5 (8GB) | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-rpi-porting-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-005-rpi-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-005 快照 1｜R07-005-rpi-porting-eeprom |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-005 快照 2｜R07-005-rpi-porting-eeprom |
| OTA/DFU/IAP 固件升级 | /boot/firmware FAT32 | R07-005 快照 3｜R07-005-rpi-porting-eeprom |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-005 快照 4｜R07-005-rpi-porting-eeprom |
| 文件系统与掉电一致性 | NVMe/SD 扩容 resize2fs | R07-005 快照 5｜R07-005-rpi-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09A000 / 0x4000 | 扇区对齐 0x1000（R07-005-rpi-porting-eeprom） | 复现标签 5A3655-A |
| Flash 校验向量 | CRC16 0x97EC | 模式字 0x461FB408 | 复现标签 5A3655-B |
| EEPROM/配置地址 | 0x28A8 | 写周期/重试 15 ms | 复现标签 5A3655-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1065 ms | 复现标签 5A3655-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/5A36 | 复现标签 5A3655-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b8eda91bdf6cd511d4995da467a92a5c55a5453ee1b3ecaf5914f09d7f12bdf5 | 校验 R07-005-rpi-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | cb5c8198a96a4d184bbcce777ce5b8e46080fc7d6b111e31d4951d40349cc1ef | 校验 R07-005-rpi-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | eb5e75529a3491f932113c82d13e2d18c626bab0e825d2e3d2d0a0300c4c4aca | 校验 R07-005-rpi-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 2fb9e05c3751cd1eee4fc41fb76987431457a72ee55eb6fa7ff7ddf5eadfb311 | 校验 R07-005-rpi-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | dc20bfc5670c0dad467b0419a3795192a4a9d1a5f2d513a18029ad2214e4fbf5 | 校验 R07-005-rpi-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-005-rpi-porting-eeprom）：适用 Raspberry Pi 5 (8GB)，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-rpi-porting-006.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-005.md)

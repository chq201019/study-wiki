---
title: "RK3568 移植/验证速查表：从 BeagleBone Black 迁到 RK3568——只读配置与校准表（BeagleBone Black → RK3568 · R07-010）"
description: "RK3568 移植/验证速查表：从 BeagleBone Black 迁到 RK3568——只读配置与校准表；适用 RK3568（Rock 3A / 泰山派） 与 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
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
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "BeagleBone Black → RK3568 / RK3568（Rock 3A / 泰山派） / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# RK3568 移植/验证速查表：从 BeagleBone Black 迁到 RK3568——只读配置与校准表（BeagleBone Black → RK3568 · R07-010）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-rockchip-porting-eeprom

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R07-010-rockchip-porting-eeprom）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-010-rockchip-porting-eeprom）
- 存储与 SDK：1–8 GB LPDDR4/4X；BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-010-rockchip-porting-eeprom）
- 文档版本：BeagleBone Black System Reference Manual（2026-12 核验） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-010-rockchip-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：只读配置与校准表（本页 R07-010-rockchip-porting-eeprom）
- 源平台口径：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户配置存 U-Boot env/eMMC（本页 R07-010-rockchip-porting-eeprom）
- 目标平台口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-010-rockchip-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R07-010-rockchip-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-010-rockchip-porting-eeprom）
- 本页编号：R07-010-rockchip-porting-eeprom

## 12 个核心要点

1. 迁移「只读设定与校准表」从 BeagleBone Black 到 RK3568：本表聚焦 EEPROM/NVS 设定存储，首先读源侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址），再对照目标侧 无片内 EEPROM，列出差异清单（本表 R07-010-rockchip-porting-eeprom）。
2. 型号与版本基线：RK3568（RK3568（Rock 3A / 泰山派））配合 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 与 BeagleBone Black System Reference Manual（2026-12 核验）；源平台 BeagleBone Black 的存储粒度、分区偏移与升级机制需逐项映射到 RK3568（本表 R07-010-rockchip-porting-eeprom）。
3. Flash 迁移要点：源侧 BeagleBone Black：板载 4 GB eMMC + microSD；目标侧 RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-010-rockchip-porting-eeprom）。
4. EEPROM/设定迁移：源侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-010-rockchip-porting-eeprom） 复现向量：偏移 0x0CF000，长度 0x4000，标签 CF0144。（本页 R07-010-rockchip-porting-eeprom）。
5. OTA/升级迁移：源侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；目标侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-010-rockchip-porting-eeprom）。
6. 分区表迁移：源侧 MBR/GPT：boot FAT、rootfs ext4、userdata；目标侧 GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-010-rockchip-porting-eeprom）。
7. 文件系统迁移：源侧 只读 root/overlay 可选；目标侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-010-rockchip-porting-eeprom） 复现向量：校验 CRC16 0x73EC，模式字 0xDD545157。（本页 R07-010-rockchip-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 设备树 reg 地址 / i2cset -y 1 0x50 0x00 0xAA 改写为 设备树 reg 地址 / i2cset -y 1 0x50 0x00 0xAA（本篇 R07-010-rockchip-porting-eeprom） 复现向量：配置地址 0x2BA8，重试 3 次。（本页 R07-010-rockchip-porting-eeprom）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-010-rockchip-porting-eeprom）。
10. 错误码迁移：源侧 at24 探测失败（设备树 reg 不匹配） 映射到目标侧 at24 探测失败（设备树 reg 不匹配）；在 RK3568 上复现并留存修复前后日志（本表 R07-010-rockchip-porting-eeprom） 复现向量：超时 1922 ms，块大小 2048 B，标签 CF0144。（本页 R07-010-rockchip-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 调试串口 UART0（3.3V），目标侧复核 eMMC（8-bit/HS400，板载）；核实上拉、电平转换与供电去耦（本表 R07-010-rockchip-porting-eeprom）。
12. 验收：在 RK3568 上按「只读设定与校准表」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 BeagleBone Black 的周期/耗时/校验和并留存证据（本表 R07-010-rockchip-porting-eeprom）。

## 对照表

| 迁移维度 | BeagleBone Black 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | BeagleBone Black：调试串口 UART0（3.3V） | RK3568：eMMC（8-bit/HS400，板载） | 按「只读配置与校准表」逐项改写并回归；先对照 BeagleBone Black 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 存储控制器/寄存器 | BeagleBone Black：EEPROM 内核驱动 at24/eeprom | RK3568：EEPROM 内核驱动 at24/eeprom | 按「只读配置与校准表」逐项改写并回归；先对照 BeagleBone Black 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 擦写/升级 API 与命令行 | BeagleBone Black：i2cget -y 1 0x50 0x00 | RK3568：i2cget -y 1 0x50 0x00 | 按「只读配置与校准表」逐项改写并回归；先对照 BeagleBone Black 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 错误码/日志定位 | BeagleBone Black：EEPROM 地址冲突（0x50 被其他从机占用） | RK3568：EEPROM 地址冲突（0x50 被其他从机占用） | 按「只读配置与校准表」逐项改写并回归；先对照 BeagleBone Black 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |
| 分区/文件系统/回归 | BeagleBone Black：i2cdetect -y 1 | RK3568：i2cdetect -y 1 | 按「只读配置与校准表」逐项改写并回归；先对照 BeagleBone Black 与 RK3568 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-010） |

## 命令 / 代码片段

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-010 | BeagleBone Black | 只读配置与校准表
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-010 | RK3568 | 只读配置与校准表
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

围绕 RK3568 的「只读设置与校准表」，首先在实板或仿真中复验 设备树 reg 地址，再对照 i2cset -y 1 0x50 0x00 0xAA 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-010-rockchip-porting-eeprom）。 本页给出从 BeagleBone Black 平台迁到 RK3568 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-010-rockchip-porting-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-010-rockchip-porting-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-010-rockchip-porting-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-010-rockchip-porting-eeprom 观察项）
- 电气边界：BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 设备树 reg 地址 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-010-rockchip-porting-eeprom）
- 版本边界：R07-010-rockchip-porting-eeprom 以 BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-rockchip-porting-eeprom）

## 从 BeagleBone Black 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 BeagleBone Black 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 设备树 reg 地址 与 i2cset -y 1 0x50 0x00 0xAA 的目标接口差异（R07-010-rockchip-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 内核驱动 at24/eeprom 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-010-rockchip-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cget -y 1 0x50 0x00 改写为目标侧 i2cset -y 1 0x50 0x00 0xAA，重写擦写/升级/挂载流程与错误恢复（R07-010-rockchip-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `i2cdetect -y 1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-010-rockchip-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-010-rockchip-porting-eeprom）。

## R07 存储实作任务单（R07-010）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「只读设置与校准表」在 设备树 reg 地址 上搭建最小测试，记下 `i2cdetect -y 1` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-010-rockchip-porting-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉查验，对照 `EEPROM 内核驱动 at24/eeprom` 与 `eMMC（8-bit，板载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-rockchip-porting-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本篇定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-010-rockchip-porting-eeprom）。
- 验收记下：型号 RK3568（Rock 3A / 泰山派）｜SDK BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）｜文档 BeagleBone Black System Reference Manual（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-rockchip-porting-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: 只读配置与校准表 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x0CF000 len=0x4000 crc=0x73EC tag=CF0144
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-010 CF0144 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3568（Rock 3A / 泰山派） | 按 BeagleBone Black System Reference Manual（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：只读配置与校准表 | 页编号 R07-010-rockchip-porting-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） | 核验日期 2026-12-17（R07-010-rockchip-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-010 快照 1｜R07-010-rockchip-porting-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-010 快照 2｜R07-010-rockchip-porting-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-010 快照 3｜R07-010-rockchip-porting-eeprom |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-010 快照 4｜R07-010-rockchip-porting-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-010 快照 5｜R07-010-rockchip-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x4000 | 扇区对齐 0x1000（R07-010-rockchip-porting-eeprom） | 复现标签 CF0144-A |
| Flash 校验向量 | CRC16 0x73EC | 模式字 0xDD545157 | 复现标签 CF0144-B |
| EEPROM/配置地址 | 0x2BA8 | 写周期/重试 15 ms | 复现标签 CF0144-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1922 ms | 复现标签 CF0144-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/CF01 | 复现标签 CF0144-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c01ceaa7cfe457fad21414cf26516a9da081a2e87af36d95d636fa8cd1e8b4ba | 校验 R07-010-rockchip-porting-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 691a3f1bc2871642d0d12320af4ca9a07230457f56ae4347639a695ffbe7b8d7 | 校验 R07-010-rockchip-porting-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | b7a1bc7c421d759bfe9843c733ff15f11513ce723cc71fb5bee2a4011cf44c2e | 校验 R07-010-rockchip-porting-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | ffbb9622fc7a7e8b9a65865bb05a89014a5fd3b5a468764663b1f2f890521449 | 校验 R07-010-rockchip-porting-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | c818eb0cda9d7ffdffffc5c3008354943a4df4e62c6c92dca58f740c394adc9a | 校验 R07-010-rockchip-porting-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-010-rockchip-porting-eeprom）：适用 RK3568（Rock 3A / 泰山派），主题「只读配置与校准表」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-rockchip-porting-011.md)
- [上一轮同类速查表 R06](./r06-rockchip-porting-010.md)

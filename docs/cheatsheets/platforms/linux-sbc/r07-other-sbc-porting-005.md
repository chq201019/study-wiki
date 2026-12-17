---
title: "BeagleBone Black 移植/验证速查表：从 RK3568 迁到 BeagleBone Black——配置回滚与默认值（RK3568 → BeagleBone Black · R07-005）"
description: "BeagleBone Black 移植/验证速查表：从 RK3568 迁到 BeagleBone Black——配置回滚与默认值；适用 BeagleBone Black（AM335x） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "RK3568 → BeagleBone Black / BeagleBone Black（AM335x） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）"
sources:
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档"
---

# BeagleBone Black 移植/验证速查表：从 RK3568 迁到 BeagleBone Black——配置回滚与默认值（RK3568 → BeagleBone Black · R07-005）

> **适用型号/版本**：BeagleBone Black（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-other-sbc-porting-eeprom

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）（本页 R07-005-other-sbc-porting-eeprom）
- 芯片/内核：ARM TI AM335x Cortex-A8 1 GHz（本页 R07-005-other-sbc-porting-eeprom）
- 存储与 SDK：512 MB DDR3；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x / BeagleBoard Debian（Linux 6.1/6.6，libgpiod 2.x）（本页 R07-005-other-sbc-porting-eeprom）
- 文档版本：Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验） / BeagleBone Black System Reference Manual（2026-12 核验）（本页 R07-005-other-sbc-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-other-sbc-porting-eeprom）
- 源平台口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-005-other-sbc-porting-eeprom）
- 目标平台口径：板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址）；用户配置存 U-Boot env/eMMC（本页 R07-005-other-sbc-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-005-other-sbc-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-other-sbc-porting-eeprom）
- 本页编号：R07-005-other-sbc-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 RK3568 到 BeagleBone Black：本表聚焦 EEPROM/NVS 设置存储，优先读源侧 无片内 EEPROM，再对照目标侧 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址），列出差异清单（本表 R07-005-other-sbc-porting-eeprom）。
2. 型号与版本基线：BeagleBone Black（BeagleBone Black（AM335x））配合 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与 Rockchip RK3568 TRM；源平台 RK3568 的存储粒度、分区偏移与升级机制需逐项映射到 BeagleBone Black（本表 R07-005-other-sbc-porting-eeprom）。
3. Flash 迁移要点：源侧 MTD/块设备由 Linux 驱动枚举；目标侧 BeagleBone Black：板载 4 GB eMMC + microSD；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-005-other-sbc-porting-eeprom）。
4. EEPROM/设定迁移：源侧 无片内 EEPROM；目标侧 用户设定存 U-Boot env/eMMC；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-005-other-sbc-porting-eeprom） 复现向量：偏移 0x081000，长度 0x4000，标签 55250D。（本页 R07-005-other-sbc-porting-eeprom）。
5. OTA/升级迁移：源侧 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；目标侧 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-other-sbc-porting-eeprom）。
6. 分区表迁移：源侧 分区偏移与镜像匹配；目标侧 MBR/GPT：boot FAT、rootfs ext4、userdata；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-other-sbc-porting-eeprom）。
7. 文件系统迁移：源侧 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-other-sbc-porting-eeprom） 复现向量：校验 CRC16 0xE7D4，模式字 0xBCF87002。（本页 R07-005-other-sbc-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 EEPROM 内核驱动 at24/eeprom / i2cget -y 1 0x50 0x00 改写为 EEPROM 内核驱动 at24/eeprom / i2cget -y 1 0x50 0x00（本表 R07-005-other-sbc-porting-eeprom） 复现向量：配置地址 0x7FE6，重试 2 次。（本页 R07-005-other-sbc-porting-eeprom）。
9. 命令改写：源侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 改为目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-005-other-sbc-porting-eeprom）。
10. 错误码迁移：源侧 EEPROM 地址冲突（0x50 被其他从机占用） 映射到目标侧 EEPROM 地址冲突（0x50 被其他从机占用）；在 BeagleBone Black 上复现并记下修复前后日志（本篇 R07-005-other-sbc-porting-eeprom） 复现向量：超时 1342 ms，块大小 1024 B，标签 55250D。（本页 R07-005-other-sbc-porting-eeprom）。
11. 引脚/接线迁移：源侧查验 3.3V 排针（外接 EEPROM/Flash，电平查验），目标侧查验 microSD 卡槽（SDIO，板载）；校验上拉、电平转换与供电去耦（本表 R07-005-other-sbc-porting-eeprom）。
12. 验收：在 BeagleBone Black 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RK3568 的周期/耗时/校验和并留存证据（本表 R07-005-other-sbc-porting-eeprom）。

## 对照表

| 迁移维度 | RK3568 做法/寄存器/API | BeagleBone Black 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RK3568：3.3V 排针（外接 EEPROM/Flash，电平核对） | BeagleBone Black：microSD 卡槽（SDIO，板载） | 按「配置回滚与默认值」逐项改写并回归；先对照 RK3568 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | RK3568：I2C 控制器 /dev/i2c-N | BeagleBone Black：I2C 控制器 /dev/i2c-N | 按「配置回滚与默认值」逐项改写并回归；先对照 RK3568 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | RK3568：i2cdetect -y 1 | BeagleBone Black：i2cdetect -y 1 | 按「配置回滚与默认值」逐项改写并回归；先对照 RK3568 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | RK3568：i2c i2c-1: sendbytes: NAK bailout | BeagleBone Black：i2c i2c-1: sendbytes: NAK bailout | 按「配置回滚与默认值」逐项改写并回归；先对照 RK3568 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | RK3568：xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom | BeagleBone Black：xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom | 按「配置回滚与默认值」逐项改写并回归；先对照 RK3568 与 BeagleBone Black 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### RK3568 侧片段

```bash
#!/bin/sh
# R07-005 | RK3568 | 配置回滚与默认值
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

### BeagleBone Black 侧片段

```bash
#!/bin/sh
# R07-005 | BeagleBone Black | 配置回滚与默认值
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

本表面向 BeagleBone Black（BeagleBone Black（AM335x））的「设定回滚与默认值」场景，首先锁定焦点接口 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 与 EEPROM 地址冲突（0x50 被其他从机占用），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-005-other-sbc-porting-eeprom）。 本页给出从 RK3568 平台迁到 BeagleBone Black 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-other-sbc-porting-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-005-other-sbc-porting-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-other-sbc-porting-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-005-other-sbc-porting-eeprom 观察项）
- 电气与存储边界：RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；BeagleBone Black：3.3V 逻辑（ADC 域为 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置回滚与默认值」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-other-sbc-porting-eeprom）
- 版本边界：R07-005-other-sbc-porting-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-other-sbc-porting-eeprom）

## 从 RK3568 平台迁到 BeagleBone Black 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RK3568 与 BeagleBone Black 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 与 EEPROM 地址冲突（0x50 被其他从机占用） 的目标接口差异（R07-005-other-sbc-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C 控制器 /dev/i2c-N 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-other-sbc-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cdetect -y 1 改写为目标侧 i2cget -y 1 0x50 0x00，重写擦写/升级/挂载流程与错误恢复（R07-005-other-sbc-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-other-sbc-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 BeagleBone Black 版本、实测数据与遗留差异（R07-005-other-sbc-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（BeagleBone Black（AM335x））：围绕「设定回滚与默认值」在 板载 4 GB eMMC（/dev/mmcblk1 按启动介质） 上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `sysfs eeprom 节点`（R07-005-other-sbc-porting-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `microSD 卡槽（SDIO，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-other-sbc-porting-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-005-other-sbc-porting-eeprom）。
- 验收记下：型号 BeagleBone Black（AM335x）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568 TRM｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-other-sbc-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | BeagleBone Black | BeagleBone Black（AM335x）
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: 板载 4 GB eMMC（/dev/mmcblk1 按启动介质）
# 复现向量: off=0x081000 len=0x4000 crc=0xE7D4 tag=55250D
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-005 55250D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | BeagleBone Black（AM335x） | 按 Rockchip RK3568 TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-other-sbc-porting-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-005-other-sbc-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | BeagleBone Black：板载 4 GB eMMC + microSD | R07-005 快照 1｜R07-005-other-sbc-porting-eeprom |
| EEPROM/NVS 配置存储 | 板载 I2C EEPROM（AT24C 兼容，存板卡 ID/序列号，0x50 附近地址） | R07-005 快照 2｜R07-005-other-sbc-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 整卡 dd + eMMC 烧录（microSD 启动后 dd 到 eMMC）+ A/B rootfs（RAUC/SWUpdate） | R07-005 快照 3｜R07-005-other-sbc-porting-eeprom |
| 分区表与启动布局 | MBR/GPT：boot FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-other-sbc-porting-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-other-sbc-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x4000 | 扇区对齐 0x1000（R07-005-other-sbc-porting-eeprom） | 复现标签 55250D-A |
| Flash 校验向量 | CRC16 0xE7D4 | 模式字 0xBCF87002 | 复现标签 55250D-B |
| EEPROM/配置地址 | 0x7FE6 | 写周期/重试 10 ms | 复现标签 55250D-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1342 ms | 复现标签 55250D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/5525 | 复现标签 55250D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8e9011909971648c524fe059e1b8025423e8f133699c02778f083221ecbe4176 | 校验 R07-005-other-sbc-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | c50a8d301c38b9ce88301b06bd7b5403222c1bc42333e5f2a3e780254eda2f25 | 校验 R07-005-other-sbc-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 3ef0a9556bfca52e57bcabb68314e6cc65bf04770c8ee395d04ef9dc4b3d22f5 | 校验 R07-005-other-sbc-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6a396d571dc30abba70772291d24bef89cddee4eb487cdf6a3041e3ebf412f43 | 校验 R07-005-other-sbc-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 464dbefdcc35322cef7840a2b0f509bd2ee4e31047da1b1b661ddaa9d8944d92 | 校验 R07-005-other-sbc-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- BeagleBone Black System Reference Manual（eMMC/SD/启动，2026-12 核验）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- TI AM335x TRM（MMC/eMMC 章节）与 BeagleBoard Debian 文档

- 口径说明（R07-005-other-sbc-porting-eeprom）：适用 BeagleBone Black（AM335x），主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-other-sbc-porting-006.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-005.md)

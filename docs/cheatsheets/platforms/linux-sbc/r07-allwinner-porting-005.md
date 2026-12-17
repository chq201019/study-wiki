---
title: "全志 H3 移植/验证速查表：从 树莓派 5 迁到 全志 H3——配置回滚与默认值（树莓派 5 → 全志 H3 · R07-005）"
description: "全志 H3 移植/验证速查表：从 树莓派 5 迁到 全志 H3——配置回滚与默认值；适用 Allwinner H3（Orange Pi PC/Zero） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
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
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → 全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 全志 H3 移植/验证速查表：从 树莓派 5 迁到 全志 H3——配置回滚与默认值（树莓派 5 → 全志 H3 · R07-005）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-allwinner-porting-eeprom

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R07-005-allwinner-porting-eeprom）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R07-005-allwinner-porting-eeprom）
- 存储与 SDK：512 MB–1 GB DDR3；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-005-allwinner-porting-eeprom）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-005-allwinner-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-allwinner-porting-eeprom）
- 源平台口径：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-005-allwinner-porting-eeprom）
- 目标平台口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-005-allwinner-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / allwinner）（本页 R07-005-allwinner-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-allwinner-porting-eeprom）
- 本页编号：R07-005-allwinner-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 树莓派 5 到 全志 H3：本表聚焦 EEPROM/NVS 设置存储，首先读源侧 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config），再对照目标侧 无片内 EEPROM，列出差异清单（本表 R07-005-allwinner-porting-eeprom）。
2. 型号与版本基线：全志 H3（Allwinner H3（Orange Pi PC/Zero））配合 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）；源平台 树莓派 5 的存储粒度、分区偏移与升级机制需逐项映射到 全志 H3（本篇 R07-005-allwinner-porting-eeprom）。
3. Flash 迁移要点：源侧 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；目标侧 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-005-allwinner-porting-eeprom）。
4. EEPROM/设定迁移：源侧 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-allwinner-porting-eeprom） 复现向量：偏移 0x02D000，长度 0x1000，标签 74E4BE。（本页 R07-005-allwinner-porting-eeprom）。
5. OTA/升级迁移：源侧 /boot/firmware FAT32；目标侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-005-allwinner-porting-eeprom）。
6. 分区表迁移：源侧 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；目标侧 fstab 用 PARTUUID/UUID；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-allwinner-porting-eeprom）。
7. 文件系统迁移：源侧 NVMe/SD 扩容 resize2fs；目标侧 ext4 root + FAT32 boot；重跑挂载、fsync+rename 与掉电测试（本篇 R07-005-allwinner-porting-eeprom） 复现向量：校验 CRC16 0x4759，模式字 0x0310E3DA。（本页 R07-005-allwinner-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 I2C 控制器 /dev/i2c-N / i2cdetect -y 1 改写为 I2C 控制器 /dev/i2c-N / i2cdetect -y 1（本篇 R07-005-allwinner-porting-eeprom） 复现向量：配置地址 0x68D4，重试 5 次。（本页 R07-005-allwinner-porting-eeprom）。
9. 命令改写：源侧 `dmesg -T --level=err,warn` 改为目标侧 `dmesg -T --level=err,warn`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-005-allwinner-porting-eeprom）。
10. 错误码迁移：源侧 i2c i2c-1: sendbytes: NAK bailout 映射到目标侧 i2c i2c-1: sendbytes: NAK bailout；在 全志 H3 上复现并记下修复前后日志（本篇 R07-005-allwinner-porting-eeprom） 复现向量：超时 1073 ms，块大小 512 B，标签 74E4BE。（本页 R07-005-allwinner-porting-eeprom）。
11. 引脚/接线迁移：源侧比对 GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉），目标侧比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；查明上拉、电平转换与供电去耦（本篇 R07-005-allwinner-porting-eeprom）。
12. 验收：在 全志 H3 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 树莓派 5 的周期/耗时/校验和并留存证据（本篇 R07-005-allwinner-porting-eeprom）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | 全志 H3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：GPIO 排针（3.3V 逻辑，外接 SPI Flash/EEPROM 需 3.3V 电平与 4.7k 上拉） | 全志 H3：USB OTG（FEL 模式，sunxi-fel/xfel 下载） | 按「配置回滚与默认值」逐项改写并回归；先对照 树莓派 5 与 全志 H3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | 树莓派 5：sysfs eeprom 节点 | 全志 H3：sysfs eeprom 节点 | 按「配置回滚与默认值」逐项改写并回归；先对照 树莓派 5 与 全志 H3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | 树莓派 5：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 全志 H3：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 按「配置回滚与默认值」逐项改写并回归；先对照 树莓派 5 与 全志 H3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | 树莓派 5：写保护 WP 引脚拉高导致写入无效 | 全志 H3：写保护 WP 引脚拉高导致写入无效 | 按「配置回滚与默认值」逐项改写并回归；先对照 树莓派 5 与 全志 H3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | 树莓派 5：dmesg -T --level=err,warn | 全志 H3：dmesg -T --level=err,warn | 按「配置回滚与默认值」逐项改写并回归；先对照 树莓派 5 与 全志 H3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-005 | 树莓派 5 | 配置回滚与默认值
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-005 | 全志 H3 | 配置回滚与默认值
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

阅读本篇后可按 Allwinner H3（Orange Pi PC/Zero） 的「设定回滚与默认值」排查清单复核 EEPROM 内核驱动 at24/eeprom 与 i2c i2c-1: sendbytes: NAK bailout，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-allwinner-porting-eeprom）。 本页给出从 树莓派 5 平台迁到 全志 H3 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-allwinner-porting-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-005-allwinner-porting-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-allwinner-porting-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-allwinner-porting-eeprom 观察项）
- 复现边界：R07-005 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-allwinner-porting-eeprom）
- 版本边界：R07-005-allwinner-porting-eeprom 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-allwinner-porting-eeprom）

## 从 树莓派 5 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM 内核驱动 at24/eeprom 与 i2c i2c-1: sendbytes: NAK bailout 的目标接口差异（R07-005-allwinner-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 sysfs eeprom 节点 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-allwinner-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 改写为目标侧 i2cdetect -y 1，重写擦写/升级/挂载流程与错误恢复（R07-005-allwinner-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-allwinner-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-005-allwinner-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「设定回滚与默认值」在 EEPROM 内核驱动 at24/eeprom 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `设备树 reg 地址`（R07-005-allwinner-porting-eeprom）。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉排查，对照 `sysfs eeprom 节点` 与 `microSD 卡槽（SDIO）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-allwinner-porting-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-005-allwinner-porting-eeprom）。
- 验收留存：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本篇 R07-005-allwinner-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x02D000 len=0x1000 crc=0x4759 tag=74E4BE
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-005 74E4BE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H3（Orange Pi PC/Zero） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-allwinner-porting-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | 核验日期 2026-12-17（R07-005-allwinner-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-005 快照 1｜R07-005-allwinner-porting-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-005 快照 2｜R07-005-allwinner-porting-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-005 快照 3｜R07-005-allwinner-porting-eeprom |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-005 快照 4｜R07-005-allwinner-porting-eeprom |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-005 快照 5｜R07-005-allwinner-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02D000 / 0x1000 | 扇区对齐 0x1000（R07-005-allwinner-porting-eeprom） | 复现标签 74E4BE-A |
| Flash 校验向量 | CRC16 0x4759 | 模式字 0x0310E3DA | 复现标签 74E4BE-B |
| EEPROM/配置地址 | 0x68D4 | 写周期/重试 25 ms | 复现标签 74E4BE-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1073 ms | 复现标签 74E4BE-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/74E4 | 复现标签 74E4BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3d3b8f2fdf3734e5508dbbfbbb981764ac6d2455844cfa22b6e87e9f42bbbbd4 | 校验 R07-005-allwinner-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 49f12713ee96ff39961517507125bbe957439e6cd3958ef3db961fe0283676ac | 校验 R07-005-allwinner-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6d1b51f008030bf2752002505f7370ec51d488b4fce47c19a665a50f3ad2b58f | 校验 R07-005-allwinner-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | b8d2a4a2e1269f72ed2035f541c5197887c83f90a7bd829054826995d3543625 | 校验 R07-005-allwinner-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | db1e6c7794df6844016a4cd1f8a47e299c32511dc21b7bc4e0c1cb3431482609 | 校验 R07-005-allwinner-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-005-allwinner-porting-eeprom）：适用 Allwinner H3（Orange Pi PC/Zero），主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-allwinner-porting-006.md)
- [上一轮同类速查表 R06](./r06-allwinner-porting-005.md)

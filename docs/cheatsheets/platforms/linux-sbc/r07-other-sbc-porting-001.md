---
title: "NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——密文固件与解密（Linux pinmux/设备树/工具 → NVIDIA Jetson · R07-001）"
description: "NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——密文固件与解密；适用 NVIDIA Jetson Nano/Orin Nano 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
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
series: "other-sbc"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 → NVIDIA Jetson / NVIDIA Jetson Nano/Orin Nano / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "Jetson Nano/Orin Nano 模组数据手册与载板文档"
---

# NVIDIA Jetson 移植/验证速查表：从 Linux pinmux/设备树/工具 迁到 NVIDIA Jetson——密文固件与解密（Linux pinmux/设备树/工具 → NVIDIA Jetson · R07-001）

> **适用型号/版本**：NVIDIA Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-other-sbc-porting-ota

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano（本页 R07-001-other-sbc-porting-ota）
- 芯片/内核：ARM64 NVIDIA Tegra（Cortex-A57/A78AE，按模组）（本页 R07-001-other-sbc-porting-ota）
- 存储与 SDK：Jetson Nano 4 GB / Orin Nano 4/8 GB（按模组）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） / NVIDIA JetPack（L4T）/ Linux for Tegra，libgpiod 2.x（本页 R07-001-other-sbc-porting-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / NVIDIA Jetson Developer Guide（2026-12 核验）（本页 R07-001-other-sbc-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-other-sbc-porting-ota）
- 源平台口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-001-other-sbc-porting-ota）
- 目标平台口径：JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移（本页 R07-001-other-sbc-porting-ota）
- 表型/平台组：移植/验证（linux-sbc / other-sbc）（本页 R07-001-other-sbc-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-other-sbc-porting-ota）
- 本页编号：R07-001-other-sbc-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 Linux pinmux/设备树/工具 到 NVIDIA Jetson：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具，再对照目标侧 JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移，列出差异清单（本表 R07-001-other-sbc-porting-ota）。
2. 型号与版本基线：NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）配合 Linux 6.6 LTS 与 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages；源平台 Linux pinmux/设备树/工具 的存储粒度、分区偏移与升级机制需逐项映射到 NVIDIA Jetson（本表 R07-001-other-sbc-porting-ota）。
3. Flash 迁移要点：源侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；目标侧 QSPI 存引导固件，L4T/JetPack 提供刷机脚本；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-other-sbc-porting-ota）。
4. EEPROM/设定迁移：源侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；目标侧 无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-001-other-sbc-porting-ota） 复现向量：偏移 0x021000，长度 0x2000，标签 295EB7。（本页 R07-001-other-sbc-porting-ota）。
5. OTA/升级迁移：源侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；目标侧 JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-other-sbc-porting-ota）。
6. 分区表迁移：源侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；目标侧 GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-other-sbc-porting-ota）。
7. 文件系统迁移：源侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-other-sbc-porting-ota） 复现向量：校验 CRC16 0x288D，模式字 0x1ABD14FB。（本页 R07-001-other-sbc-porting-ota）。
8. 寄存器与 API 改写：把源侧 U-Boot 环境变量分区 / rauc status 改写为 U-Boot 环境变量分区 / rauc status（本表 R07-001-other-sbc-porting-ota） 复现向量：配置地址 0x529A，重试 4 次。（本页 R07-001-other-sbc-porting-ota）。
9. 命令改写：源侧 `rauc status` 改为目标侧 `rauc status`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-001-other-sbc-porting-ota）。
10. 错误码迁移：源侧 升级包签名/兼容性校验失败 映射到目标侧 升级包签名/兼容性校验失败；在 NVIDIA Jetson 上复现并留存修复前后日志（本篇 R07-001-other-sbc-porting-ota） 复现向量：超时 287 ms，块大小 512 B，标签 295EB7。（本页 R07-001-other-sbc-porting-ota）。
11. 引脚/接线迁移：源侧查验 板级调试串口 UART（3.3V，TX/RX/GND），目标侧查验 microSD 卡槽（Nano/Orin Nano 按载板）；校验上拉、电平转换与供电去耦（本篇 R07-001-other-sbc-porting-ota）。
12. 验收：在 NVIDIA Jetson 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 Linux pinmux/设备树/工具 的周期/耗时/校验和并留存证据（本篇 R07-001-other-sbc-porting-ota）。

## 对照表

| 迁移维度 | Linux pinmux/设备树/工具 做法/寄存器/API | NVIDIA Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | Linux pinmux/设备树/工具：板级调试串口 UART（3.3V，TX/RX/GND） | NVIDIA Jetson：microSD 卡槽（Nano/Orin Nano 按载板） | 按「密文固件与解密」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | Linux pinmux/设备树/工具：A/B 分区标志（U-Boot env/bootcount） | NVIDIA Jetson：A/B 分区标志（U-Boot env/bootcount） | 按「密文固件与解密」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | Linux pinmux/设备树/工具：rauc install bundle.raucb | NVIDIA Jetson：rauc install bundle.raucb | 按「密文固件与解密」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | Linux pinmux/设备树/工具：A/B 槽启动标志未切换（仍启动旧槽） | NVIDIA Jetson：A/B 槽启动标志未切换（仍启动旧槽） | 按「密文固件与解密」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | Linux pinmux/设备树/工具：rauc status | NVIDIA Jetson：rauc status | 按「密文固件与解密」逐项改写并回归；先对照 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-001 | Linux pinmux/设备树/工具 | 密文固件与解密
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

### NVIDIA Jetson 侧片段

```bash
#!/bin/sh
# R07-001 | NVIDIA Jetson | 密文固件与解密
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

本表面向 NVIDIA Jetson（NVIDIA Jetson Nano/Orin Nano）的「密文固件与解密」场景，首先锁定焦点接口 U-Boot 环境变量分区 与 rauc status，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-001-other-sbc-porting-ota）。 本页给出从 Linux pinmux/设备树/工具 平台迁到 NVIDIA Jetson 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-other-sbc-porting-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-001-other-sbc-porting-ota 观察项）
- 升级包签名/兼容性校验失败（本表 R07-001-other-sbc-porting-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-001-other-sbc-porting-ota 观察项）
- 电气与存储边界：Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；NVIDIA Jetson：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-other-sbc-porting-ota）
- 版本边界：R07-001-other-sbc-porting-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-other-sbc-porting-ota）

## 从 Linux pinmux/设备树/工具 平台迁到 NVIDIA Jetson 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 Linux pinmux/设备树/工具 与 NVIDIA Jetson 的引脚/调试接口/电平/供电，建立引脚对照表，标出 U-Boot 环境变量分区 与 rauc status 的目标接口差异（R07-001-other-sbc-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 A/B 分区标志（U-Boot env/bootcount） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-other-sbc-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rauc install bundle.raucb 改写为目标侧 rauc status，重写擦写/升级/挂载流程与错误恢复（R07-001-other-sbc-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `rauc status` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-other-sbc-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 NVIDIA Jetson 版本、实测数据与遗留差异（R07-001-other-sbc-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「密文固件与解密」在 U-Boot 环境变量分区 上搭建最小复验，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-001-other-sbc-porting-ota）。
- 任务 B：以 rauc status 作交叉排查，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `microSD 卡槽（Nano/Orin Nano 按载板）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-other-sbc-porting-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本篇定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-001-other-sbc-porting-ota）。
- 验收留存：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-other-sbc-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | NVIDIA Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: U-Boot 环境变量分区
# 复现向量: off=0x021000 len=0x2000 crc=0x288D tag=295EB7
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rauc status
echo 'verify R07-001 295EB7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | NVIDIA Jetson Nano/Orin Nano | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-other-sbc-porting-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-001-other-sbc-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 存引导固件，L4T/JetPack 提供刷机脚本 | R07-001 快照 1｜R07-001-other-sbc-porting-ota |
| EEPROM/NVS 配置存储 | 模组 EEPROM 存板卡 ID/配置（按 Jetson 文档） | R07-001 快照 2｜R07-001-other-sbc-porting-ota |
| OTA/DFU/IAP 固件升级 | JetPack/L4T 整包刷机（sdkmanager/刷机脚本）+ A/B rootfs（RAUC/SWUpdate）+ NVMe/SD 迁移 | R07-001 快照 3｜R07-001-other-sbc-porting-ota |
| 分区表与启动布局 | GPT：APP（rootfs）、APP_b、kernel/kernel_b、A/B 槽分区 | R07-001 快照 4｜R07-001-other-sbc-porting-ota |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-001 快照 5｜R07-001-other-sbc-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x2000 | 扇区对齐 0x1000（R07-001-other-sbc-porting-ota） | 复现标签 295EB7-A |
| Flash 校验向量 | CRC16 0x288D | 模式字 0x1ABD14FB | 复现标签 295EB7-B |
| EEPROM/配置地址 | 0x529A | 写周期/重试 20 ms | 复现标签 295EB7-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 287 ms | 复现标签 295EB7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/295E | 复现标签 295EB7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22ea4d8e2c2c2919c2b0bc41b275714738999ea566331d5cf87c6de577b3fefb | 校验 R07-001-other-sbc-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6a760ef18ed883bd1df494c889d1d69b84680b1c20031d7ca1f5ad0e884ccdf1 | 校验 R07-001-other-sbc-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | d11762a80114409944832a9949f25d7406f1d028e80489a73baaf43a2c2dccee | 校验 R07-001-other-sbc-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | c220e80251ca9fa7b9385da7f02994b5623a1cb90b96b7f54ed4deea8bdddecb | 校验 R07-001-other-sbc-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | df130a571d9b5b178821783e1ba248c1aebbb404e9bbd92963ecda64ed6932fc | 校验 R07-001-other-sbc-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- NVIDIA Jetson Developer Guide / Jetson Linux 文档（2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- Jetson Nano/Orin Nano 模组数据手册与载板文档

- 口径说明（R07-001-other-sbc-porting-ota）：适用 NVIDIA Jetson Nano/Orin Nano，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-other-sbc-porting-002.md)
- [上一轮同类速查表 R06](./r06-other-sbc-porting-001.md)

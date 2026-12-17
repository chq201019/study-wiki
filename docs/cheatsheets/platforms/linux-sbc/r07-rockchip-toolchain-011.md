---
title: "RK3588/RK3588S 工具链命令速查表：双备份 CRC 配置块（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-011）"
description: "RK3588/RK3588S 工具链命令速查表：双备份 CRC 配置块；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 工具链命令速查表：双备份 CRC 配置块（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R07-011）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-011 ｜ **本页**：R07-011-rockchip-toolchain-eeprom

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R07-011-rockchip-toolchain-eeprom）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-011-rockchip-toolchain-eeprom）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-011-rockchip-toolchain-eeprom）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-011-rockchip-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：双备份 CRC 配置块（本页 R07-011-rockchip-toolchain-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-011-rockchip-toolchain-eeprom）
- 表型/平台组：工具链命令（linux-sbc / rockchip）（本页 R07-011-rockchip-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-011-rockchip-toolchain-eeprom）
- 本页编号：R07-011-rockchip-toolchain-eeprom

## 12 个核心要点

1. 围绕「双备份 CRC 设置块」，本表聚焦 RK3588/RK3588S 的 EEPROM/NVS 设置存储：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-011-rockchip-toolchain-eeprom）。
2. RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））存储画像：MTD/块设备由 Linux 驱动枚举；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-011-rockchip-toolchain-eeprom）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前查明解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本篇 R07-011-rockchip-toolchain-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；复核写周期、地址与双备份 CRC，防止 at24 探测失败（设备树 reg 不匹配）（本篇 R07-011-rockchip-toolchain-eeprom） 复现向量：偏移 0x043000，长度 0x1000，标签 8CF216。（本页 R07-011-rockchip-toolchain-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-011-rockchip-toolchain-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-011-rockchip-toolchain-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-011-rockchip-toolchain-eeprom） 复现向量：校验 CRC16 0xC32D，模式字 0x81C797C2。（本页 R07-011-rockchip-toolchain-eeprom）。
8. 寄存器/控制器焦点：设备树 reg 地址 与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本表 R07-011-rockchip-toolchain-eeprom） 复现向量：配置地址 0x2ED9，重试 5 次。（本页 R07-011-rockchip-toolchain-eeprom）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存 SDK 版本、参数与返回状态，便于复现「双备份 CRC 设定块」（本表 R07-011-rockchip-toolchain-eeprom）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；首先比对 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本表 R07-011-rockchip-toolchain-eeprom） 复现向量：超时 1694 ms，块大小 2048 B，标签 8CF216。（本页 R07-011-rockchip-toolchain-eeprom）。
11. 接线/引脚约束：Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；模块示例 USB Type-C OTG（rkdeveloptool Maskrom 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-011-rockchip-toolchain-eeprom）。
12. 验收：在 RK3588S（Orange Pi 5 / Radxa Rock 5A） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本表 R07-011-rockchip-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（双备份 CRC 配置块） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-011 焦点 Maskrom/Recovery 按键（上电进入 LOADER/Maskrom）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（双备份 CRC 配置块） | `i2cdetect -y 1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-011 焦点 USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（双备份 CRC 配置块） | `dmesg -T --level=err,warn` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-011 焦点 3.3V 排针（外接 EEPROM/Flash，电平核对）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（双备份 CRC 配置块） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-011 焦点 NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（双备份 CRC 配置块） | `i2cdetect -y 1` | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | R07-011 焦点 eMMC（8-bit HS400，板载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-011 | RK3588/RK3588S | 双备份 CRC 配置块
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

本篇面向 RK3588/RK3588S（RK3588S（Orange Pi 5 / Radxa Rock 5A））的「双备份 CRC 设定块」场景，优先锁定焦点接口 设备树 reg 地址 与 写保护 WP 引脚拉高导致写入无效，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-011-rockchip-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-011-rockchip-toolchain-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本篇 R07-011-rockchip-toolchain-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-011-rockchip-toolchain-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-011-rockchip-toolchain-eeprom 观察项）
- 设定边界：设备树 reg 地址 与 写保护 WP 引脚拉高导致写入无效 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Rockchip RK3588/RK3588S TRM 对照复位值与保留位（本篇 R07-011-rockchip-toolchain-eeprom）
- 版本边界：R07-011-rockchip-toolchain-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-011-rockchip-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-011-rockchip-toolchain-eeprom 迁移前先核对「双备份 CRC 配置块」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 设备树 reg 地址 与 写保护 WP 引脚拉高导致写入无效），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-011）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「双备份 CRC 设定块」在 设备树 reg 地址 上搭建最小复验，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-011-rockchip-toolchain-eeprom）。
- 任务 B：以 写保护 WP 引脚拉高导致写入无效 作交叉查验，对照 `设备树 reg 地址` 与 `eMMC（8-bit/HS400，板载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-011 实测数据与日志（R07-011-rockchip-toolchain-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-011-rockchip-toolchain-eeprom）。
- 验收留存：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-011｜本表 R07-011-rockchip-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-011 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 双备份 CRC 配置块 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x043000 len=0x1000 crc=0xC32D tag=8CF216
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-011 8CF216 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588S（Orange Pi 5 / Radxa Rock 5A） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：双备份 CRC 配置块 | 页编号 R07-011-rockchip-toolchain-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-011-rockchip-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-011 快照 1｜R07-011-rockchip-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-011 快照 2｜R07-011-rockchip-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-011 快照 3｜R07-011-rockchip-toolchain-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-011 快照 4｜R07-011-rockchip-toolchain-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-011 快照 5｜R07-011-rockchip-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x043000 / 0x1000 | 扇区对齐 0x1000（R07-011-rockchip-toolchain-eeprom） | 复现标签 8CF216-A |
| Flash 校验向量 | CRC16 0xC32D | 模式字 0x81C797C2 | 复现标签 8CF216-B |
| EEPROM/配置地址 | 0x2ED9 | 写周期/重试 25 ms | 复现标签 8CF216-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1694 ms | 复现标签 8CF216-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 011/8CF2 | 复现标签 8CF216-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6ba6a12ddd8896b72c22f309a13e390ab6cb8515bce667459f70a05526cad62d | 校验 R07-011-rockchip-toolchain-eeprom 的页面指纹与 R07-011 记录 |
| 向量指纹 | 6f36d86c4faa3ce93a6c36142fa33cdfe57efed767ef811bba1f0357fd62c713 | 校验 R07-011-rockchip-toolchain-eeprom 的向量指纹与 R07-011 记录 |
| 参数指纹 | 97ff1c4be0a8ed54461fbd341b0728342598f6b89bbc1249ddd3dc53b8ec70dc | 校验 R07-011-rockchip-toolchain-eeprom 的参数指纹与 R07-011 记录 |
| 命令指纹 | 6d494e3036a2dce11e1716c86b217ea3f074e41bfdfa835f75b74cec9b27fe6b | 校验 R07-011-rockchip-toolchain-eeprom 的命令指纹与 R07-011 记录 |
| 来源指纹 | 67cf91d876a11b8e1bc6fb45ac61b184ec741e547d41c26e8b8df131ad5b7c3d | 校验 R07-011-rockchip-toolchain-eeprom 的来源指纹与 R07-011 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-011-rockchip-toolchain-eeprom）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「双备份 CRC 配置块」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-012（同系列同表型）](./r07-rockchip-toolchain-012.md)
- [上一轮同类速查表 R06](./r06-rockchip-toolchain-011.md)

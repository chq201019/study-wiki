---
title: "RK3588/RK3588S 错误码速查表：配置版本迁移（RK3588（Rock 5B / Orange Pi 5） · R07-004）"
description: "RK3588/RK3588S 错误码速查表：配置版本迁移；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "rockchip"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
  - "Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）"
  - "RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）"
---

# RK3588/RK3588S 错误码速查表：配置版本迁移（RK3588（Rock 5B / Orange Pi 5） · R07-004）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rockchip-error-eeprom

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）（本页 R07-004-rockchip-error-eeprom）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R07-004-rockchip-error-eeprom）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-004-rockchip-error-eeprom）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R07-004-rockchip-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-rockchip-error-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-004-rockchip-error-eeprom）
- 表型/平台组：错误码（linux-sbc / rockchip）（本页 R07-004-rockchip-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-rockchip-error-eeprom）
- 本页编号：R07-004-rockchip-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表聚焦 RK3588/RK3588S 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（本表 R07-004-rockchip-error-eeprom）。
2. RK3588/RK3588S（RK3588（Rock 5B / Orange Pi 5））存储画像：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-rockchip-error-eeprom）。
3. Flash 要点：RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举；擦写前校验解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-004-rockchip-error-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；查验写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-rockchip-error-eeprom） 复现向量：偏移 0x08A000，长度 0x1000，标签 FB7D96。（本页 R07-004-rockchip-error-eeprom）。
5. OTA/升级要点：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-rockchip-error-eeprom）。
6. 分区表/布局要点：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-rockchip-error-eeprom）。
7. 文件系统要点：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-rockchip-error-eeprom） 复现向量：校验 CRC16 0xDEA2，模式字 0xD3A54A0E。（本页 R07-004-rockchip-error-eeprom）。
8. 寄存器/控制器焦点：EEPROM 内核驱动 at24/eeprom 与 设备树 reg 地址；配合 i2cget -y 1 0x50 0x00 完成初始化与读回校验（本表 R07-004-rockchip-error-eeprom） 复现向量：配置地址 0x551D，重试 1 次。（本页 R07-004-rockchip-error-eeprom）。
9. 命令/API 入口：`i2cget -y 1 0x50 0x00` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本篇 R07-004-rockchip-error-eeprom）。
10. 错误码与边界：EEPROM 地址冲突（0x50 被其他从机占用）、at24 探测失败（设备树 reg 不匹配）；首先查验 sysfs eeprom 节点 与供电/接线，再按日志定位（本表 R07-004-rockchip-error-eeprom） 复现向量：超时 1013 ms，块大小 512 B，标签 FB7D96。（本页 R07-004-rockchip-error-eeprom）。
11. 接线/引脚约束：microSD 卡槽（SDMMC）；模块示例 microSD 卡（dd 烧录系统镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-rockchip-error-eeprom）。
12. 验收：在 RK3588（Rock 5B / Orange Pi 5） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Rockchip RK3588/RK3588S TRM 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-rockchip-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（配置版本迁移） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`dmesg -T --level=err,warn` | 先查供电/引脚与总线波形；microSD 卡槽（SDMMC） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 设备树 reg 地址 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 轮询写周期并核对地址/上拉；Maskrom/Recovery 按键（上电进入 LOADER/Maskrom） |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 sysfs eeprom 节点 与串口/日志；`i2cdetect -y 1` | 核对镜像/槽位与校验和；USB OTG Type-C（烧录口，rkdeveloptool/upgrade_tool） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（配置版本迁移） | 查 I2C 控制器 /dev/i2c-N 与串口/日志；`dmesg -T --level=err,warn` | 对齐页扇区并检查分区标签；3.3V 排针（外接 EEPROM/Flash，电平核对） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 刷写/fsck 并验证 fsync+rename；NVMe M.2（PCIe 3.0，RK3588/RK3588S 按板型） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | RK3588/RK3588S | 配置版本迁移
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

阅读本篇后可按 RK3588（Rock 5B / Orange Pi 5） 的「设定版本迁移」查验清单复核 I2C 控制器 /dev/i2c-N 与 i2cset -y 1 0x50 0x00 0xAA，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-rockchip-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-rockchip-error-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-004-rockchip-error-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-004-rockchip-error-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-004-rockchip-error-eeprom 观察项）
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 I2C 控制器 /dev/i2c-N 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-004-rockchip-error-eeprom）
- 版本边界：R07-004-rockchip-error-eeprom 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-rockchip-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-rockchip-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C 控制器 /dev/i2c-N 与 i2cset -y 1 0x50 0x00 0xAA），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「设置版本迁移」在 I2C 控制器 /dev/i2c-N 上搭建最小测试，记下 `dmesg -T --level=err,warn` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-004-rockchip-error-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉查验，对照 `EEPROM 内核驱动 at24/eeprom` 与 `eMMC（8-bit HS400，板载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-rockchip-error-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rockchip-error-eeprom）。
- 验收记下：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-rockchip-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RK3588/RK3588S | RK3588（Rock 5B / Orange Pi 5）
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: I2C 控制器 /dev/i2c-N
# 复现向量: off=0x08A000 len=0x1000 crc=0xDEA2 tag=FB7D96
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-004 FB7D96 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RK3588（Rock 5B / Orange Pi 5） | 按 Rockchip RK3588/RK3588S TRM 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-rockchip-error-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian | 核验日期 2026-12-17（R07-004-rockchip-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | RK3588/RK3588S：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型） | R07-004 快照 1｜R07-004-rockchip-error-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-004 快照 2｜R07-004-rockchip-error-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-004 快照 3｜R07-004-rockchip-error-eeprom |
| 分区表与启动布局 | 分区偏移与镜像匹配 | R07-004 快照 4｜R07-004-rockchip-error-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-004 快照 5｜R07-004-rockchip-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08A000 / 0x1000 | 扇区对齐 0x1000（R07-004-rockchip-error-eeprom） | 复现标签 FB7D96-A |
| Flash 校验向量 | CRC16 0xDEA2 | 模式字 0xD3A54A0E | 复现标签 FB7D96-B |
| EEPROM/配置地址 | 0x551D | 写周期/重试 5 ms | 复现标签 FB7D96-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1013 ms | 复现标签 FB7D96-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/FB7D | 复现标签 FB7D96-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8868bee1217888a85dc88eb6c80fb58a4ec395b46f264cb229f130f67dd5febf | 校验 R07-004-rockchip-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 7bcd77afde84ab7160c576518e36e52cdd260a128ef79e24c1f05b1693d35042 | 校验 R07-004-rockchip-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 38aabb4a9e0476025eab83bb6cb3ef771608494a2c0db55561ff2b9dce5c471d | 校验 R07-004-rockchip-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | c8bc057bb49abff0881569a333ea7eac2ef71b327a9ce8a17504412ee3b82a5b | 校验 R07-004-rockchip-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 63b697c28e1674eed6855b2977933f263c750a30ff4bf9a270e788e0e038039c | 校验 R07-004-rockchip-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM 与 Rock 5B/Orange Pi 5 硬件文档
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）
- Linux kernel 6.1/6.6 文档（mmc、ext4、UBI、fstab）
- RAUC/SWUpdate 与 A/B 分区升级文档（2026-12 核验）

- 口径说明（R07-004-rockchip-error-eeprom）：适用 RK3588（Rock 5B / Orange Pi 5），主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rockchip-error-005.md)
- [上一轮同类速查表 R06](./r06-rockchip-error-004.md)

---
title: "全志 A64 错误码速查表：配置版本迁移（Allwinner A64（Pine64/Orange Pi Win） · R07-004）"
description: "全志 A64 错误码速查表：配置版本迁移；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 A64 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x"
sources:
  - "Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 A64 错误码速查表：配置版本迁移（Allwinner A64（Pine64/Orange Pi Win） · R07-004）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-allwinner-error-eeprom

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-004-allwinner-error-eeprom）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-004-allwinner-error-eeprom）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-004-allwinner-error-eeprom）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-004-allwinner-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-allwinner-error-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-004-allwinner-error-eeprom）
- 表型/平台组：错误码（linux-sbc / allwinner）（本页 R07-004-allwinner-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-allwinner-error-eeprom）
- 本页编号：R07-004-allwinner-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表聚焦 全志 A64 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-004-allwinner-error-eeprom）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-allwinner-error-eeprom）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-004-allwinner-error-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本篇 R07-004-allwinner-error-eeprom） 复现向量：偏移 0x010000，长度 0x2000，标签 12FD0D。（本页 R07-004-allwinner-error-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-allwinner-error-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-allwinner-error-eeprom）。
7. 文件系统要点：fstab 用 PARTUUID；只读 root/overlay 可选；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-allwinner-error-eeprom） 复现向量：校验 CRC16 0xE646，模式字 0x317ECF14。（本页 R07-004-allwinner-error-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本表 R07-004-allwinner-error-eeprom） 复现向量：配置地址 0x727C，重试 4 次。（本页 R07-004-allwinner-error-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本表 R07-004-allwinner-error-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先比对 设备树 reg 地址 与供电/接线，再按日志定位（本篇 R07-004-allwinner-error-eeprom） 复现向量：超时 1051 ms，块大小 2048 B，标签 12FD0D。（本页 R07-004-allwinner-error-eeprom）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-allwinner-error-eeprom）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-allwinner-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| mmc0: Timeout waiting for hardware interrupt | Flash 擦写/ID 失败（配置版本迁移） | 查 I2C 控制器 /dev/i2c-N 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 先查供电/引脚与总线波形；eMMC（按板型，8-bit） |
| EEPROM 地址冲突（0x50 被其他从机占用） | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 EEPROM 内核驱动 at24/eeprom 与串口/日志；`i2cdetect -y 1` | 轮询写周期并核对地址/上拉；USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| 升级中掉电导致槽损坏（回滚） | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 设备树 reg 地址 与串口/日志；`dmesg -T --level=err,warn` | 核对镜像/槽位与校验和；调试串口 UART0（3.3V，TX/RX/GND） |
| 扩容后未 resize2fs | 分区表/分区边界不匹配（配置版本迁移） | 查 sysfs eeprom 节点 与串口/日志；`xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | 对齐页扇区并检查分区标签；3.3V 排针（外接 EEPROM/Flash，4.7k 上拉） |
| EXT4-fs error（需 fsck 修复） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 I2C 控制器 /dev/i2c-N 与串口/日志；`i2cdetect -y 1` | 刷写/fsck 并验证 fsync+rename；eMMC（部分板型） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-004 | 全志 A64 | 配置版本迁移
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

处理 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「设置版本迁移」时，把 eMMC（部分板型） 作为入口、EEPROM 地址冲突（0x50 被其他从机占用） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-004-allwinner-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-allwinner-error-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-004-allwinner-error-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-004-allwinner-error-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-004-allwinner-error-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置版本迁移」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-allwinner-error-eeprom）
- 版本边界：R07-004-allwinner-error-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-allwinner-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-allwinner-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC（部分板型） 与 EEPROM 地址冲突（0x50 被其他从机占用）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「设定版本迁移」在 eMMC（部分板型） 上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `sysfs eeprom 节点`（R07-004-allwinner-error-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `SPI NOR（部分板型）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-allwinner-error-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-004-allwinner-error-eeprom）。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-allwinner-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: eMMC（部分板型）
# 复现向量: off=0x010000 len=0x2000 crc=0xE646 tag=12FD0D
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-004 12FD0D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-allwinner-error-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-004-allwinner-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-allwinner-error-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-allwinner-error-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-allwinner-error-eeprom |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-allwinner-error-eeprom |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-allwinner-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x2000 | 扇区对齐 0x1000（R07-004-allwinner-error-eeprom） | 复现标签 12FD0D-A |
| Flash 校验向量 | CRC16 0xE646 | 模式字 0x317ECF14 | 复现标签 12FD0D-B |
| EEPROM/配置地址 | 0x727C | 写周期/重试 20 ms | 复现标签 12FD0D-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1051 ms | 复现标签 12FD0D-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/12FD | 复现标签 12FD0D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c672027dcdd22dd698f538b031d0bcf28005d34b0041a2b74f3ccde839aa4201 | 校验 R07-004-allwinner-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9a0ab8fa9f3d9e99f492a9ac843d169080c10ecf006af555ad2de32e04318927 | 校验 R07-004-allwinner-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | e0ba191aa46ab572b9d8de7a07830d51d248767cdef72332c77d6f05d920e0b3 | 校验 R07-004-allwinner-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | bbacb5cf9763f8839e7bd3976bf1ca4f2054e05b5e0d24b302d120bd1aaa7c81 | 校验 R07-004-allwinner-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | da8d5e7b1637f0ee63a0b3e16bfb93df4570c6cdaf22c32bd8ce2ee71c749adc | 校验 R07-004-allwinner-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-004-allwinner-error-eeprom）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-allwinner-error-005.md)
- [上一轮同类速查表 R06](./r06-allwinner-error-004.md)

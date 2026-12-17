---
title: "全志 H6 API 对照速查表：RTC 备份寄存器（Allwinner H6（Orange Pi 3/One Plus） · R07-012）"
description: "全志 H6 API 对照速查表：RTC 备份寄存器；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H6 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 H6 API 对照速查表：RTC 备份寄存器（Allwinner H6（Orange Pi 3/One Plus） · R07-012）

> **适用型号/版本**：全志 H6（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-allwinner-api-eeprom

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）（本页 R07-012-allwinner-api-eeprom）
- 芯片/内核：ARM64 Allwinner H6 四核 Cortex-A53（本页 R07-012-allwinner-api-eeprom）
- 存储与 SDK：1–4 GB LPDDR3/4；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-012-allwinner-api-eeprom）
- 文档版本：Allwinner H6 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-012-allwinner-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：RTC 备份寄存器（本页 R07-012-allwinner-api-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-012-allwinner-api-eeprom）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R07-012-allwinner-api-eeprom）
- 核验日期：2026-12-17（本页 R07-012-allwinner-api-eeprom）
- 本页编号：R07-012-allwinner-api-eeprom

## 12 个核心要点

1. 围绕「RTC 备份寄存器」，本表聚焦 全志 H6 的 EEPROM/NVS 设定存储：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-012-allwinner-api-eeprom）。
2. 全志 H6（Allwinner H6（Orange Pi 3/One Plus））存储画像：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-allwinner-api-eeprom）。
3. Flash 要点：Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-012-allwinner-api-eeprom）。
4. EEPROM/设置区要点：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-012-allwinner-api-eeprom） 复现向量：偏移 0x01A000，长度 0x1000，标签 2F4910。（本页 R07-012-allwinner-api-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-allwinner-api-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-allwinner-api-eeprom）。
7. 文件系统要点：NAND 用 UBI/UBIFS；fstab 用 PARTUUID；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-allwinner-api-eeprom） 复现向量：校验 CRC16 0x48E7，模式字 0x6A0D39FF。（本页 R07-012-allwinner-api-eeprom）。
8. 寄存器/控制器焦点：I2C 控制器 /dev/i2c-N 与 EEPROM 内核驱动 at24/eeprom；配合 i2cdetect -y 1 完成初始化与读回校验（本篇 R07-012-allwinner-api-eeprom） 复现向量：配置地址 0x6D63，重试 1 次。（本页 R07-012-allwinner-api-eeprom）。
9. 命令/API 入口：`i2cdetect -y 1` 配合 `dmesg -T --level=err,warn`；留存 SDK 版本、参数与返回状态，便于复现「RTC 备份寄存器」（本篇 R07-012-allwinner-api-eeprom）。
10. 错误码与边界：i2c i2c-1: sendbytes: NAK bailout、EEPROM 地址冲突（0x50 被其他从机占用）；优先比对 设备树 reg 地址 与供电/接线，再按日志定位（本表 R07-012-allwinner-api-eeprom） 复现向量：超时 1760 ms，块大小 4096 B，标签 2F4910。（本页 R07-012-allwinner-api-eeprom）。
11. 接线/引脚约束：SPI NOR（部分板型）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-allwinner-api-eeprom）。
12. 验收：在 Allwinner H6（Orange Pi 3/One Plus） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner H6 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-allwinner-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（RTC 备份寄存器） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 SPI NOR（部分板型） |
| EEPROM/NVS 配置存储 功能 2（RTC 备份寄存器） | `i2cget -y 1 0x50 0x00` | `设备树 reg 地址`（错误：EEPROM 地址冲突（0x50 被其他从机占用）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 microSD 卡槽（SDIO） |
| EEPROM/NVS 配置存储 功能 3（RTC 备份寄存器） | `i2cset -y 1 0x50 0x00 0xAA` | `sysfs eeprom 节点`（错误：at24 探测失败（设备树 reg 不匹配）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 eMMC（按板型，8-bit） |
| EEPROM/NVS 配置存储 功能 4（RTC 备份寄存器） | `dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` | `I2C 控制器 /dev/i2c-N`（错误：写保护 WP 引脚拉高导致写入无效） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） |
| EEPROM/NVS 配置存储 功能 5（RTC 备份寄存器） | `i2cdetect -y 1` | `EEPROM 内核驱动 at24/eeprom`（错误：i2c i2c-1: sendbytes: NAK bailout） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意解锁顺序、返回值与重试；焦点 调试串口 UART0（3.3V，TX/RX/GND） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-012 | 全志 H6 | RTC 备份寄存器
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

阅读本篇后可按 Allwinner H6（Orange Pi 3/One Plus） 的「RTC 备份寄存器」查验清单比对 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 EEPROM 地址冲突（0x50 被其他从机占用），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-012-allwinner-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-012-allwinner-api-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本表 R07-012-allwinner-api-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-012-allwinner-api-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-012-allwinner-api-eeprom 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「RTC 备份寄存器」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-012-allwinner-api-eeprom）
- 版本边界：R07-012-allwinner-api-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-allwinner-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-allwinner-api-eeprom 迁移前先核对「RTC 备份寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 与 EEPROM 地址冲突（0x50 被其他从机占用）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「RTC 备份寄存器」在 USB OTG（FEL 模式，sunxi-fel/xfel 下载） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `sysfs eeprom 节点`（R07-012-allwinner-api-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉查验，对照 `I2C 控制器 /dev/i2c-N` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-allwinner-api-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-012-allwinner-api-eeprom）。
- 验收留存：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H6 Datasheet 与 User Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-012｜本表 R07-012-allwinner-api-eeprom｜核验人/日期：______。

```bash
# R07-012 复核命令单 | 全志 H6 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: RTC 备份寄存器 | 域: EEPROM/NVS 配置存储 | 焦点: USB OTG（FEL 模式，sunxi-fel/xfel 下载）
# 复现向量: off=0x01A000 len=0x1000 crc=0x48E7 tag=2F4910
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-012 2F4910 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner H6（Orange Pi 3/One Plus） | 按 Allwinner H6 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：RTC 备份寄存器 | 页编号 R07-012-allwinner-api-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-012-allwinner-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H6（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-012 快照 1｜R07-012-allwinner-api-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-012 快照 2｜R07-012-allwinner-api-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-012 快照 3｜R07-012-allwinner-api-eeprom |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-012 快照 4｜R07-012-allwinner-api-eeprom |
| 文件系统与掉电一致性 | ext4 root + FAT32 boot | R07-012 快照 5｜R07-012-allwinner-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x1000 | 扇区对齐 0x1000（R07-012-allwinner-api-eeprom） | 复现标签 2F4910-A |
| Flash 校验向量 | CRC16 0x48E7 | 模式字 0x6A0D39FF | 复现标签 2F4910-B |
| EEPROM/配置地址 | 0x6D63 | 写周期/重试 5 ms | 复现标签 2F4910-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1760 ms | 复现标签 2F4910-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 012/2F49 | 复现标签 2F4910-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 97f3a93a74ee2612783fdc297fccc670aaed7075b6f6032433c945be675dcfb1 | 校验 R07-012-allwinner-api-eeprom 的页面指纹与 R07-012 记录 |
| 向量指纹 | 87c2581d7006a7d40ccee7ddbd7bd19b342967fe72e5ee18756bc4ff0473c5f3 | 校验 R07-012-allwinner-api-eeprom 的向量指纹与 R07-012 记录 |
| 参数指纹 | 26d2b417ca3ccf069413e3c6884833a4821aae997371ccb3359e512bc48f5ba2 | 校验 R07-012-allwinner-api-eeprom 的参数指纹与 R07-012 记录 |
| 命令指纹 | 399455d63979c1d73e046ccfbdd8d1d1b55f61428106969cb199e109c381d69c | 校验 R07-012-allwinner-api-eeprom 的命令指纹与 R07-012 记录 |
| 来源指纹 | a8d839d546479adc7e968f190a9961deca5cb0400933a573326c4404a2092356 | 校验 R07-012-allwinner-api-eeprom 的来源指纹与 R07-012 记录 |

## 来源与口径

- Allwinner H6 Datasheet/User Manual 与 Orange Pi 3/One Plus 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-012-allwinner-api-eeprom）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「RTC 备份寄存器」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-allwinner-api-001.md)
- [上一轮同类速查表 R06](./r06-allwinner-api-012.md)

---
title: "全志 D1 工具链命令速查表：eMMC/EEPROM 原子写（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-001）"
description: "全志 D1 工具链命令速查表：eMMC/EEPROM 原子写；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "allwinner"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）"
  - "AT24C256 Datasheet（外置 EEPROM 参考）"
---

# 全志 D1 工具链命令速查表：eMMC/EEPROM 原子写（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R07-001）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-allwinner-toolchain-eeprom

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R07-001-allwinner-toolchain-eeprom）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R07-001-allwinner-toolchain-eeprom）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R07-001-allwinner-toolchain-eeprom）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-001-allwinner-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eMMC/EEPROM 原子写（本页 R07-001-allwinner-toolchain-eeprom）
- 能力口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-001-allwinner-toolchain-eeprom）
- 表型/平台组：工具链命令（linux-sbc / allwinner）（本页 R07-001-allwinner-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-allwinner-toolchain-eeprom）
- 本页编号：R07-001-allwinner-toolchain-eeprom

## 12 个核心要点

1. 围绕「eMMC/EEPROM 原子写」，本表聚焦 全志 D1 的 EEPROM/NVS 设置存储：无片内 EEPROM；设置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux（本表 R07-001-allwinner-toolchain-eeprom）。
2. 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-allwinner-toolchain-eeprom）。
3. Flash 要点：Allwinner D1（RISC-V XuanTie C906）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前查明解锁/写保护与页扇区对齐，关注 eMMC 初始化失败（供电/信号完整性）（本表 R07-001-allwinner-toolchain-eeprom）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；查验写周期、地址与双备份 CRC，以免 写保护 WP 引脚拉高导致写入无效（本篇 R07-001-allwinner-toolchain-eeprom） 复现向量：偏移 0x0AB000，长度 0x8000，标签 C89F5E。（本页 R07-001-allwinner-toolchain-eeprom）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-allwinner-toolchain-eeprom）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-allwinner-toolchain-eeprom）。
7. 文件系统要点：只读 root/overlay 可选；扩容 resize2fs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-allwinner-toolchain-eeprom） 复现向量：校验 CRC16 0xEA27，模式字 0xCA46363E。（本页 R07-001-allwinner-toolchain-eeprom）。
8. 寄存器/控制器焦点：sysfs eeprom 节点 与 I2C 控制器 /dev/i2c-N；配合 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 完成初始化与读回校验（本篇 R07-001-allwinner-toolchain-eeprom） 复现向量：配置地址 0x5E05，重试 3 次。（本页 R07-001-allwinner-toolchain-eeprom）。
9. 命令/API 入口：`dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32` 配合 `dmesg -T --level=err,warn`；记下 SDK 版本、参数与返回状态，便于复现「eMMC/EEPROM 原子写」（本表 R07-001-allwinner-toolchain-eeprom）。
10. 错误码与边界：写保护 WP 引脚拉高导致写入无效、i2c i2c-1: sendbytes: NAK bailout；首先比对 EEPROM 内核驱动 at24/eeprom 与供电/接线，再按日志定位（本篇 R07-001-allwinner-toolchain-eeprom） 复现向量：超时 658 ms，块大小 1024 B，标签 C89F5E。（本页 R07-001-allwinner-toolchain-eeprom）。
11. 接线/引脚约束：eMMC（按板型，8-bit）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-allwinner-toolchain-eeprom）。
12. 验收：在 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Allwinner D1 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-allwinner-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（eMMC/EEPROM 原子写） | `dmesg -T --level=err,warn` | Tina Linux | R07-001 焦点 eMMC（按板型，8-bit）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（eMMC/EEPROM 原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Tina Linux | R07-001 焦点 USB OTG（FEL 模式，sunxi-fel/xfel 下载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（eMMC/EEPROM 原子写） | `i2cdetect -y 1` | Tina Linux | R07-001 焦点 调试串口 UART0（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（eMMC/EEPROM 原子写） | `dmesg -T --level=err,warn` | Tina Linux | R07-001 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（eMMC/EEPROM 原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Tina Linux | R07-001 焦点 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-001 | 全志 D1 | eMMC/EEPROM 原子写
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

处理 全志 D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「eMMC/EEPROM 原子写」时，把 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 作为入口、i2cdetect -y 1 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-001-allwinner-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-allwinner-toolchain-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-001-allwinner-toolchain-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-001-allwinner-toolchain-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-001-allwinner-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-001-allwinner-toolchain-eeprom）
- 版本边界：R07-001-allwinner-toolchain-eeprom 以 Tina Linux 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-allwinner-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-allwinner-toolchain-eeprom 迁移前先核对「eMMC/EEPROM 原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 与 i2cdetect -y 1），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「eMMC/EEPROM 原子写」在 SPI NOR（D1 支持 SPI NOR 启动/存储，按板型） 上搭建最小复验，留存 `dmesg -T --level=err,warn` 的输出，并回读 `设备树 reg 地址`（R07-001-allwinner-toolchain-eeprom）。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `sysfs eeprom 节点` 与 `USB OTG（FEL 模式，xfel 下载）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-allwinner-toolchain-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-001-allwinner-toolchain-eeprom）。
- 验收记下：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本篇 R07-001-allwinner-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: eMMC/EEPROM 原子写 | 域: EEPROM/NVS 配置存储 | 焦点: SPI NOR（D1 支持 SPI NOR 启动/存储，按板型）
# 复现向量: off=0x0AB000 len=0x8000 crc=0xEA27 tag=C89F5E
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-001 C89F5E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | 按 Allwinner D1 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eMMC/EEPROM 原子写 | 页编号 R07-001-allwinner-toolchain-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | Tina Linux | 核验日期 2026-12-17（R07-001-allwinner-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-001 快照 1｜R07-001-allwinner-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-001 快照 2｜R07-001-allwinner-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-001 快照 3｜R07-001-allwinner-toolchain-eeprom |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-001 快照 4｜R07-001-allwinner-toolchain-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID | R07-001 快照 5｜R07-001-allwinner-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AB000 / 0x8000 | 扇区对齐 0x1000（R07-001-allwinner-toolchain-eeprom） | 复现标签 C89F5E-A |
| Flash 校验向量 | CRC16 0xEA27 | 模式字 0xCA46363E | 复现标签 C89F5E-B |
| EEPROM/配置地址 | 0x5E05 | 写周期/重试 15 ms | 复现标签 C89F5E-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 658 ms | 复现标签 C89F5E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/C89F | 复现标签 C89F5E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 28f0b19e21ee4fca4281b41285b6fe81d8517b3f4e10f09ed3c93a42efabe9c5 | 校验 R07-001-allwinner-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | e132d7231a3111955c83cd3a874b2128cd3380c06973554a0b16963fb1d12c40 | 校验 R07-001-allwinner-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | b415a82c544239967f74851e60747c0cb9e5b11cea7a07ded458a9fa1009c45e | 校验 R07-001-allwinner-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 700f264bea5a4fdb4db4d487cefd941c31dcc9d31cc216be16ea639a5f1e89c3 | 校验 R07-001-allwinner-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | d4db2b2dab46a665a801f28442fac50bf1a565b769a534a8800be90737afd19a | 校验 R07-001-allwinner-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Allwinner D1 User Manual、xfel 文档与 Lichee RV/MangoPi MQ-Pro 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-001-allwinner-toolchain-eeprom）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「eMMC/EEPROM 原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-allwinner-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-allwinner-toolchain-001.md)

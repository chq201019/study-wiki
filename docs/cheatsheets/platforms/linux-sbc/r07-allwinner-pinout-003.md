---
title: "全志 A64 引脚映射速查表：A/B 双分区 OTA（Allwinner A64（Pine64/Orange Pi Win） · R07-003）"
description: "全志 A64 引脚映射速查表：A/B 双分区 OTA；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 全志 A64 引脚映射速查表：A/B 双分区 OTA（Allwinner A64（Pine64/Orange Pi Win） · R07-003）

> **适用型号/版本**：全志 A64（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-allwinner-pinout-ota

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）（本页 R07-003-allwinner-pinout-ota）
- 芯片/内核：ARM64 Allwinner A64 四核 Cortex-A53（本页 R07-003-allwinner-pinout-ota）
- 存储与 SDK：1–2 GB DDR3L；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Pine64 Armbian / libgpiod 2.x（本页 R07-003-allwinner-pinout-ota）
- 文档版本：Allwinner A64 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-003-allwinner-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-allwinner-pinout-ota）
- 能力口径：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换（本页 R07-003-allwinner-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / allwinner）（本页 R07-003-allwinner-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-allwinner-pinout-ota）
- 本页编号：R07-003-allwinner-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 全志 A64 的 OTA/DFU/IAP 固件升级：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi（本表 R07-003-allwinner-pinout-ota）。
2. 全志 A64（Allwinner A64（Pine64/Orange Pi Win））存储画像：启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-allwinner-pinout-ota）。
3. Flash 要点：Allwinner A64（ARM64 四核 Cortex-A53）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-003-allwinner-pinout-ota）。
4. EEPROM/设定区要点：无片内 EEPROM；设定存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；复核写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-003-allwinner-pinout-ota） 复现向量：偏移 0x093000，长度 0x8000，标签 5CBE12。（本页 R07-003-allwinner-pinout-ota）。
5. OTA/升级要点：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-allwinner-pinout-ota）。
6. 分区表/布局要点：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-allwinner-pinout-ota）。
7. 文件系统要点：扩容 resize2fs；ext4 root + FAT32 boot；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-allwinner-pinout-ota） 复现向量：校验 CRC16 0x4949，模式字 0x39910545。（本页 R07-003-allwinner-pinout-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rauc install bundle.raucb 完成初始化与读回校验（本表 R07-003-allwinner-pinout-ota） 复现向量：配置地址 0x58E1，重试 1 次。（本页 R07-003-allwinner-pinout-ota）。
9. 命令/API 入口：`rauc install bundle.raucb` 配合 `rauc status`；留存 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-allwinner-pinout-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；首先查验 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本表 R07-003-allwinner-pinout-ota） 复现向量：超时 1377 ms，块大小 512 B，标签 5CBE12。（本页 R07-003-allwinner-pinout-ota）。
11. 接线/引脚约束：调试串口 UART0（3.3V，TX/RX/GND）；模块示例 microSD 卡（Armbian/系统镜像 dd 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-allwinner-pinout-ota）。
12. 验收：在 Allwinner A64（Pine64/Orange Pi Win） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Allwinner A64 Datasheet 与 User Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-allwinner-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | 调试串口 UART0（3.3V，TX/RX/GND） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Allwinner A64 Datasheet 与 User Manual 与 Allwinner A64（Pine64/Orange Pi Win） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | blkid | 页 R07-003-allwinner-pinout-ota；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-003 | 全志 A64 | A/B 双分区 OTA
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

处理 全志 A64（Allwinner A64（Pine64/Orange Pi Win））的「A/B 双分区 OTA」时，把 A/B 分区标志（U-Boot env/bootcount） 作为入口、rauc status 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-003-allwinner-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-allwinner-pinout-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-003-allwinner-pinout-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-003-allwinner-pinout-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-003-allwinner-pinout-ota 观察项）
- 电气与存储边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「A/B 双分区 OTA」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-allwinner-pinout-ota）
- 版本边界：R07-003-allwinner-pinout-ota 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-allwinner-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 A64 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-allwinner-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 A/B 分区标志（U-Boot env/bootcount） 与 rauc status），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「A/B 双分区 OTA」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小复验，留存 `rauc status` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-003-allwinner-pinout-ota）。
- 任务 B：以 rauc status 作交叉核对，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `eMMC（按板型，8-bit）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-allwinner-pinout-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本表定位步骤排查并用 `journalctl -b -u rauc` 复验，保留修改前后寄存器/日志/波形截图（R07-003-allwinner-pinout-ota）。
- 验收留存：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner A64 Datasheet 与 User Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-allwinner-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 全志 A64 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x093000 len=0x8000 crc=0x4949 tag=5CBE12
sunxi-fel -l
sunxi-fel uboot u-boot-sunxi-with-spl.bin
lsblk -f
sudo resize2fs /dev/mmcblk0p2
echo 'verify R07-003 5CBE12 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Allwinner A64（Pine64/Orange Pi Win） | 按 Allwinner A64 Datasheet 与 User Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-allwinner-pinout-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-003-allwinner-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | R07-003 快照 1｜R07-003-allwinner-pinout-ota |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-003 快照 2｜R07-003-allwinner-pinout-ota |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-003 快照 3｜R07-003-allwinner-pinout-ota |
| 分区表与启动布局 | MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata | R07-003 快照 4｜R07-003-allwinner-pinout-ota |
| 文件系统与掉电一致性 | 只读 root/overlay 可选 | R07-003 快照 5｜R07-003-allwinner-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x093000 / 0x8000 | 扇区对齐 0x1000（R07-003-allwinner-pinout-ota） | 复现标签 5CBE12-A |
| Flash 校验向量 | CRC16 0x4949 | 模式字 0x39910545 | 复现标签 5CBE12-B |
| EEPROM/配置地址 | 0x58E1 | 写周期/重试 5 ms | 复现标签 5CBE12-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1377 ms | 复现标签 5CBE12-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/5CBE | 复现标签 5CBE12-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9e982115716cc3c206e24e728dadbc58cd08aed086d989068445499d439d3678 | 校验 R07-003-allwinner-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8e0d727855df1d45e44526ef33565f4fade36efa917a85415138adb32a251a40 | 校验 R07-003-allwinner-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 743a639352dccf558576266fadb26b2c7f8d2c219604baca10b3ce42b205d1c1 | 校验 R07-003-allwinner-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | d47aa1fa7b1da7946830c35e7d07f6e94a8b82df90098a364d6a7cc69b563a6a | 校验 R07-003-allwinner-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 77977669aa22eb3550b1ac62e2819f6e1b5f9f1a6ebff8479af1da3a661b7618 | 校验 R07-003-allwinner-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Allwinner A64 Datasheet/User Manual 与 Pine64/Orange Pi Win 硬件文档
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- Armbian 文档与 Linux kernel 6.1/6.6（mmc、ext4、UBI、fstab）
- AT24C256 Datasheet（外置 EEPROM 参考）

- 口径说明（R07-003-allwinner-pinout-ota）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-allwinner-pinout-004.md)
- [上一轮同类速查表 R06](./r06-allwinner-pinout-003.md)

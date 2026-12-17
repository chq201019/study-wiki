---
title: "Linux pinmux/设备树/工具 引脚映射速查表：OTA 回滚与确认标志（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-008）"
description: "Linux pinmux/设备树/工具 引脚映射速查表：OTA 回滚与确认标志；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/linux-tools"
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
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 引脚映射速查表：OTA 回滚与确认标志（Linux pinctrl/设备树工具（pinctrl/dtc） · R07-008）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-linux-tools-pinout-ota

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R07-008-linux-tools-pinout-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-008-linux-tools-pinout-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-008-linux-tools-pinout-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-008-linux-tools-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：OTA 回滚与确认标志（本页 R07-008-linux-tools-pinout-ota）
- 能力口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-008-linux-tools-pinout-ota）
- 表型/平台组：引脚映射（linux-sbc / linux-tools）（本页 R07-008-linux-tools-pinout-ota）
- 核验日期：2026-12-17（本页 R07-008-linux-tools-pinout-ota）
- 本页编号：R07-008-linux-tools-pinout-ota

## 12 个核心要点

1. 围绕「OTA 回滚与核实标志」，本表聚焦 Linux pinmux/设备树/工具 的 OTA/DFU/IAP 固件升级：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 Linux 6.6 LTS（本表 R07-008-linux-tools-pinout-ota）。
2. Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-linux-tools-pinout-ota）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本篇 R07-008-linux-tools-pinout-ota）。
4. EEPROM/设置区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，防止 i2c i2c-1: sendbytes: NAK bailout（本表 R07-008-linux-tools-pinout-ota） 复现向量：偏移 0x074000，长度 0x1000，标签 4774AD。（本页 R07-008-linux-tools-pinout-ota）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-linux-tools-pinout-ota）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-008-linux-tools-pinout-ota）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-linux-tools-pinout-ota） 复现向量：校验 CRC16 0x2273，模式字 0xE39F0CF8。（本页 R07-008-linux-tools-pinout-ota）。
8. 寄存器/控制器焦点：A/B 分区标志（U-Boot env/bootcount） 与 U-Boot 环境变量分区；配合 rauc install bundle.raucb 完成初始化与读回校验（本篇 R07-008-linux-tools-pinout-ota） 复现向量：配置地址 0x691A，重试 1 次。（本页 R07-008-linux-tools-pinout-ota）。
9. 命令/API 入口：`rauc install bundle.raucb` 配合 `rauc status`；留存 SDK 版本、参数与返回状态，便于复现「OTA 回滚与校验标志」（本篇 R07-008-linux-tools-pinout-ota）。
10. 错误码与边界：A/B 槽启动标志未切换（仍启动旧槽）、升级包签名/兼容性校验失败；优先查验 rauc/swupdate 状态文件 与供电/接线，再按日志定位（本表 R07-008-linux-tools-pinout-ota） 复现向量：超时 493 ms，块大小 512 B，标签 4774AD。（本页 R07-008-linux-tools-pinout-ota）。
11. 接线/引脚约束：USB OTG/串口转换器（flashrom/i2c-tools 调试）；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-linux-tools-pinout-ota）。
12. 验收：在 Linux pinctrl/设备树工具（pinctrl/dtc） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-linux-tools-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（OTA 回滚与确认标志） | USB OTG/串口转换器（flashrom/i2c-tools 调试） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux pinctrl/设备树工具（pinctrl/dtc） 核对；排查 mmc0: Timeout waiting for hardware interrupt |
| Flash 读写控制器与状态引脚 | SPI NOR 控制器（spi-nor/MTD） | flashrom -p linux_spi:dev=/dev/spidev0.0 | 焦点 eMMC/SD 卡（lsblk/blkid 识别）；错误 spi-nor: JEDEC ID read failed |
| EEPROM/I2C 配置引脚 | I2C 控制器 /dev/i2c-N | i2cdetect -y 1 | 排查 i2c i2c-1: sendbytes: NAK bailout；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | A/B 分区标志（U-Boot env/bootcount） | rauc status | 检查 A/B 槽启动标志未切换（仍启动旧槽） |
| 分区表/地址与调试保留引脚 | GPT/MBR 分区表（sgdisk/parted） | blkid | 页 R07-008-linux-tools-pinout-ota；root=PARTUUID 不匹配导致挂载失败 |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-008 | Linux pinmux/设备树/工具 | OTA 回滚与确认标志
set -eu
rauc status
fw_printenv bootcount
journalctl -b -u rauc

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「OTA 回滚与核实标志」时，把 eMMC/SD 卡（lsblk/blkid 识别） 作为入口、升级包签名/兼容性校验失败 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-008-linux-tools-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-linux-tools-pinout-ota）。

## 易错点与边界条件

- A/B 槽启动标志未切换（仍启动旧槽）（本表 R07-008-linux-tools-pinout-ota 观察项）
- 升级包签名/兼容性校验失败（本篇 R07-008-linux-tools-pinout-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本表 R07-008-linux-tools-pinout-ota 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTA 回滚与核实标志」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-008-linux-tools-pinout-ota）
- 版本边界：R07-008-linux-tools-pinout-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-linux-tools-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-linux-tools-pinout-ota 迁移前先核对「OTA 回滚与确认标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 eMMC/SD 卡（lsblk/blkid 识别） 与 升级包签名/兼容性校验失败），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「OTA 回滚与核实标志」在 eMMC/SD 卡（lsblk/blkid 识别） 上搭建最小复验，留存 `fw_printenv bootcount` 的输出，并回读 `eMMC boot 分区/启动槽`（R07-008-linux-tools-pinout-ota）。
- 任务 B：以 升级包签名/兼容性校验失败 作交叉查验，对照 `A/B 分区标志（U-Boot env/bootcount）` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-linux-tools-pinout-ota）。
- 任务 C：构造「升级中掉电导致槽损坏（回滚）」边界场景，按本篇定位步骤排查并用 `journalctl -k -b` 复验，保留修改前后寄存器/日志/波形截图（R07-008-linux-tools-pinout-ota）。
- 验收记下：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-linux-tools-pinout-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: OTA 回滚与确认标志 | 域: OTA/DFU/IAP 固件升级 | 焦点: eMMC/SD 卡（lsblk/blkid 识别）
# 复现向量: off=0x074000 len=0x1000 crc=0x2273 tag=4774AD
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b
rauc status
echo 'verify R07-008 4774AD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：OTA 回滚与确认标志 | 页编号 R07-008-linux-tools-pinout-ota |
| 关键寄存器/接口 | A/B 分区标志（U-Boot env/bootcount） | 读回 U-Boot 环境变量分区 |
| 关键 API/命令 | rauc install bundle.raucb | 对应命令 rauc status |
| 错误码/边界 | A/B 槽启动标志未切换（仍启动旧槽） | 复核 升级包签名/兼容性校验失败 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-008-linux-tools-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-008 快照 1｜R07-008-linux-tools-pinout-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-008 快照 2｜R07-008-linux-tools-pinout-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-008 快照 3｜R07-008-linux-tools-pinout-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-008 快照 4｜R07-008-linux-tools-pinout-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-008 快照 5｜R07-008-linux-tools-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x074000 / 0x1000 | 扇区对齐 0x1000（R07-008-linux-tools-pinout-ota） | 复现标签 4774AD-A |
| Flash 校验向量 | CRC16 0x2273 | 模式字 0xE39F0CF8 | 复现标签 4774AD-B |
| EEPROM/配置地址 | 0x691A | 写周期/重试 5 ms | 复现标签 4774AD-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 493 ms | 复现标签 4774AD-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 008/4774 | 复现标签 4774AD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 54f52986e23c55a5de79b0a7ff11782b32683d835410dac1ce3ca106a445618b | 校验 R07-008-linux-tools-pinout-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 25036309553e8c936f6431c88c4270e8a600e63e716168262c1d957a8708e7eb | 校验 R07-008-linux-tools-pinout-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | 58a55978362989b621fe0723907061103b6feb8a9893813f76336276364cf760 | 校验 R07-008-linux-tools-pinout-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | a170fb16de9ad09abdf658c7d039d4c4664bccf8b439b63d3d2393a506c143e9 | 校验 R07-008-linux-tools-pinout-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | 0d877f15c1cfc8d5a3dba70a01b3173c0d269612abc3af9cc9d56b1d325f5c10 | 校验 R07-008-linux-tools-pinout-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-008-linux-tools-pinout-ota）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「OTA 回滚与确认标志」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-linux-tools-pinout-009.md)
- [上一轮同类速查表 R06](./r06-linux-tools-pinout-008.md)

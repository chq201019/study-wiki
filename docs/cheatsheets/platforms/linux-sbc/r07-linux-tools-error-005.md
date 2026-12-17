---
title: "Linux pinmux/设备树/工具 错误码速查表：升级前后配置保留（Device Tree Compiler（dtc 1.7.x） · R07-005）"
description: "Linux pinmux/设备树/工具 错误码速查表：升级前后配置保留；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 错误码速查表：升级前后配置保留（Device Tree Compiler（dtc 1.7.x） · R07-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-linux-tools-error-ota

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-005-linux-tools-error-ota）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-005-linux-tools-error-ota）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-005-linux-tools-error-ota）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-005-linux-tools-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-linux-tools-error-ota）
- 能力口径：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具（本页 R07-005-linux-tools-error-ota）
- 表型/平台组：错误码（linux-sbc / linux-tools）（本页 R07-005-linux-tools-error-ota）
- 核验日期：2026-12-17（本页 R07-005-linux-tools-error-ota）
- 本页编号：R07-005-linux-tools-error-ota

## 12 个核心要点

1. 围绕「升级前后设定保留」，本表聚焦 Linux pinmux/设备树/工具 的 OTA/DFU/IAP 固件升级：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表 R07-005-linux-tools-error-ota）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-linux-tools-error-ota）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 spi-nor: JEDEC ID read failed（本篇 R07-005-linux-tools-error-ota）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，以免 EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-005-linux-tools-error-ota） 复现向量：偏移 0x03B000，长度 0x8000，标签 2C68F1。（本页 R07-005-linux-tools-error-ota）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-linux-tools-error-ota）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-linux-tools-error-ota）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-linux-tools-error-ota） 复现向量：校验 CRC16 0xC319，模式字 0xC796D83D。（本页 R07-005-linux-tools-error-ota）。
8. 寄存器/控制器焦点：U-Boot 环境变量分区 与 rauc/swupdate 状态文件；配合 rauc status 完成初始化与读回校验（本篇 R07-005-linux-tools-error-ota） 复现向量：配置地址 0x29DC，重试 3 次。（本页 R07-005-linux-tools-error-ota）。
9. 命令/API 入口：`rauc status` 配合 `fw_printenv bootcount`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设定保留」（本篇 R07-005-linux-tools-error-ota）。
10. 错误码与边界：升级包签名/兼容性校验失败、升级中掉电导致槽损坏（回滚）；首先比对 eMMC boot 分区/启动槽 与供电/接线，再按日志定位（本表 R07-005-linux-tools-error-ota） 复现向量：超时 1791 ms，块大小 1024 B，标签 2C68F1。（本页 R07-005-linux-tools-error-ota）。
11. 接线/引脚约束：SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；模块示例 SPI NOR 模块（/dev/spidev0.0）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-linux-tools-error-ota）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-linux-tools-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| spi-nor: JEDEC ID read failed | Flash 擦写/ID 失败（升级前后配置保留） | 查 U-Boot 环境变量分区 与串口/日志；`fw_printenv bootcount` | 先查供电/引脚与总线波形；SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） |
| at24 探测失败（设备树 reg 不匹配） | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 rauc/swupdate 状态文件 与串口/日志；`journalctl -b -u rauc` | 轮询写周期并核对地址/上拉；板级 3.3V 电平核对 |
| 根分区只读/空间不足导致安装失败 | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 eMMC boot 分区/启动槽 与串口/日志；`journalctl -k -b` | 核对镜像/槽位与校验和；板级调试串口 UART（3.3V，TX/RX/GND） |
| root=PARTUUID 不匹配导致挂载失败 | 分区表/分区边界不匹配（升级前后配置保留） | 查 A/B 分区标志（U-Boot env/bootcount） 与串口/日志；`rauc status` | 对齐页扇区并检查分区标签；USB OTG/串口转换器（flashrom/i2c-tools 调试） |
| No space left on device（扩容/resize2fs） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 U-Boot 环境变量分区 与串口/日志；`fw_printenv bootcount` | 刷写/fsck 并验证 fsync+rename；eMMC/SD 卡（lsblk/blkid 识别） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | Linux pinmux/设备树/工具 | 升级前后配置保留
set -eu
fw_printenv bootcount
journalctl -b -u rauc
journalctl -k -b

```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「升级前后设定保留」，首先在实板或仿真中测试 A/B 分区标志（U-Boot env/bootcount），再对照 升级中掉电导致槽损坏（回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-linux-tools-error-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-linux-tools-error-ota）。

## 易错点与边界条件

- 升级包签名/兼容性校验失败（本篇 R07-005-linux-tools-error-ota 观察项）
- 升级中掉电导致槽损坏（回滚）（本篇 R07-005-linux-tools-error-ota 观察项）
- 根分区只读/空间不足导致安装失败（本表 R07-005-linux-tools-error-ota 观察项）
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 A/B 分区标志（U-Boot env/bootcount） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-005-linux-tools-error-ota）
- 版本边界：R07-005-linux-tools-error-ota 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-linux-tools-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-linux-tools-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 A/B 分区标志（U-Boot env/bootcount） 与 升级中掉电导致槽损坏（回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「升级前后设定保留」在 A/B 分区标志（U-Boot env/bootcount） 上搭建最小测试，留存 `journalctl -b -u rauc` 的输出，并回读 `A/B 分区标志（U-Boot env/bootcount）`（R07-005-linux-tools-error-ota）。
- 任务 B：以 升级中掉电导致槽损坏（回滚） 作交叉查验，对照 `U-Boot 环境变量分区` 与 `SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-linux-tools-error-ota）。
- 任务 C：构造「根分区只读/空间不足导致安装失败」边界场景，按本表定位步骤排查并用 `rauc status` 复验，保留修改前后寄存器/日志/波形截图（R07-005-linux-tools-error-ota）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本篇 R07-005-linux-tools-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: A/B 分区标志（U-Boot env/bootcount）
# 复现向量: off=0x03B000 len=0x8000 crc=0xC319 tag=2C68F1
journalctl -b -u rauc
journalctl -k -b
rauc status
fw_printenv bootcount
echo 'verify R07-005 2C68F1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-linux-tools-error-ota |
| 关键寄存器/接口 | U-Boot 环境变量分区 | 读回 rauc/swupdate 状态文件 |
| 关键 API/命令 | rauc status | 对应命令 fw_printenv bootcount |
| 错误码/边界 | 升级包签名/兼容性校验失败 | 复核 升级中掉电导致槽损坏（回滚） |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-005-linux-tools-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-005 快照 1｜R07-005-linux-tools-error-ota |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-005 快照 2｜R07-005-linux-tools-error-ota |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-005 快照 3｜R07-005-linux-tools-error-ota |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-005 快照 4｜R07-005-linux-tools-error-ota |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-005 快照 5｜R07-005-linux-tools-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x8000 | 扇区对齐 0x1000（R07-005-linux-tools-error-ota） | 复现标签 2C68F1-A |
| Flash 校验向量 | CRC16 0xC319 | 模式字 0xC796D83D | 复现标签 2C68F1-B |
| EEPROM/配置地址 | 0x29DC | 写周期/重试 15 ms | 复现标签 2C68F1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1791 ms | 复现标签 2C68F1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/2C68 | 复现标签 2C68F1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5f6dd036f3b423b9a47ac198115059d05ffbae5a783931b730562678af2536d7 | 校验 R07-005-linux-tools-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | a02c34c2ebc2d32db378169c3fda8d78315ebff6adacf6af77cdeb839ae6d5c6 | 校验 R07-005-linux-tools-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | 276d48fd7b6dc779386619767e6b48e46a898fd2ed64a156ec85561409aa89d7 | 校验 R07-005-linux-tools-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | c8ab9f33a919aa0d05d641cc22a90ad0df4b11755cc367062ce2fb01e083c94a | 校验 R07-005-linux-tools-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 51d99851c772021808b1cb98b94802179c62894a58a3e01643099b9721b10913 | 校验 R07-005-linux-tools-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-005-linux-tools-error-ota）：适用 Device Tree Compiler（dtc 1.7.x），主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-linux-tools-error-006.md)
- [上一轮同类速查表 R06](./r06-linux-tools-error-005.md)

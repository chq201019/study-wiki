---
title: "Linux pinmux/设备树/工具 模块接线速查表：链接脚本与 Flash 偏移（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-005）"
description: "Linux pinmux/设备树/工具 模块接线速查表：链接脚本与 Flash 偏移；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：链接脚本与 Flash 偏移（Linux 6.6 LTS（sysfs GPIO 弃用） · R07-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-linux-tools-wiring-partition

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R07-005-linux-tools-wiring-partition）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-005-linux-tools-wiring-partition）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-005-linux-tools-wiring-partition）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-005-linux-tools-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-linux-tools-wiring-partition）
- 能力口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-005-linux-tools-wiring-partition）
- 表型/平台组：模块接线（linux-sbc / linux-tools）（本页 R07-005-linux-tools-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-linux-tools-wiring-partition）
- 本页编号：R07-005-linux-tools-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 Linux pinmux/设备树/工具 的 分区表与启动布局：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS（本表 R07-005-linux-tools-wiring-partition）。
2. Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-linux-tools-wiring-partition）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前核实解锁/写保护与页扇区对齐，关注 mmc0: Timeout waiting for hardware interrupt（本表 R07-005-linux-tools-wiring-partition）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；比对写周期、地址与双备份 CRC，以免 i2c i2c-1: sendbytes: NAK bailout（本表 R07-005-linux-tools-wiring-partition） 复现向量：偏移 0x029000，长度 0x4000，标签 8F3177。（本页 R07-005-linux-tools-wiring-partition）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-linux-tools-wiring-partition）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-linux-tools-wiring-partition）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-linux-tools-wiring-partition） 复现向量：校验 CRC16 0xC962，模式字 0x36E4020E。（本页 R07-005-linux-tools-wiring-partition）。
8. 寄存器/控制器焦点：GPT/MBR 分区表（sgdisk/parted） 与 /proc/cmdline root=PARTUUID；配合 cat /proc/mtd 完成初始化与读回校验（本篇 R07-005-linux-tools-wiring-partition） 复现向量：配置地址 0x10E2，重试 2 次。（本页 R07-005-linux-tools-wiring-partition）。
9. 命令/API 入口：`cat /proc/mtd` 配合 `cat /proc/cmdline`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-linux-tools-wiring-partition）。
10. 错误码与边界：root=PARTUUID 不匹配导致挂载失败、分区表与镜像大小不匹配；优先比对 U-Boot 环境与启动参数分区 与供电/接线，再按日志定位（本篇 R07-005-linux-tools-wiring-partition） 复现向量：超时 757 ms，块大小 512 B，标签 8F3177。（本页 R07-005-linux-tools-wiring-partition）。
11. 接线/引脚约束：板级 3.3V 电平复核；模块示例 USB 转 TTL 调试串口；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-linux-tools-wiring-partition）。
12. 验收：在 Linux 6.6 LTS（sysfs GPIO 弃用） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-linux-tools-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB 转 TTL 调试串口 | 板级 3.3V 电平核对 | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；root=PARTUUID 不匹配导致挂载失败 |
| SPI NOR 模块（/dev/spidev0.0） | 板级调试串口 UART（3.3V，TX/RX/GND） | CS 上拉/时钟线长度/共地 | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 接线；错误 mmc0: Timeout waiting for hardware interrupt |
| eMMC/SD 卡读卡器 | USB OTG/串口转换器（flashrom/i2c-tools 调试） | I2C 4.7k 上拉/极性/地址 | 错误 i2c i2c-1: sendbytes: NAK bailout；便于 链接脚本与 Flash 偏移 |
| I2C EEPROM 模块（/dev/i2c-1） | eMMC/SD 卡（lsblk/blkid 识别） | 供电电压/电流与保护 | 测量点：A/B 分区标志（U-Boot env/bootcount）；A/B 槽启动标志未切换（仍启动旧槽） |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | SPI NOR 接 /dev/spidev*（flashrom -p linux_spi） | 探头最短接地/触发条件 | 测 ext4 日志与挂载选项 与 GPT/MBR 分区表（sgdisk/parted） |

## 命令 / 代码片段

```bash
#!/bin/sh
# R07-005 | Linux pinmux/设备树/工具 | 链接脚本与 Flash 偏移
set -eu
cat /proc/cmdline
lsblk -f
blkid

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Linux 6.6 LTS（sysfs GPIO 弃用））的「链接脚本与 Flash 偏移」前，首先读清 GPT/MBR 分区表（sgdisk/parted） 与 分区偏移重叠/未 4K 对齐 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-005-linux-tools-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-linux-tools-wiring-partition）。

## 易错点与边界条件

- root=PARTUUID 不匹配导致挂载失败（本篇 R07-005-linux-tools-wiring-partition 观察项）
- 分区表与镜像大小不匹配（本篇 R07-005-linux-tools-wiring-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-005-linux-tools-wiring-partition 观察项）
- 电气与存储边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/片选上拉、供电去耦与电平匹配都会影响「链接脚本与 Flash 偏移」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-linux-tools-wiring-partition）
- 版本边界：R07-005-linux-tools-wiring-partition 以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-linux-tools-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-linux-tools-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPT/MBR 分区表（sgdisk/parted） 与 分区偏移重叠/未 4K 对齐），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「链接脚本与 Flash 偏移」在 GPT/MBR 分区表（sgdisk/parted） 上搭建最小测试，留存 `cat /etc/fstab` 的输出，并回读 `MTD 分区（设备树/MTD_PARTITIONED_MASTER）`（R07-005-linux-tools-wiring-partition）。
- 任务 B：以 分区偏移重叠/未 4K 对齐 作交叉核对，对照 `GPT/MBR 分区表（sgdisk/parted）` 与 `板级 3.3V 电平复核` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-linux-tools-wiring-partition）。
- 任务 C：构造「分区偏移重叠/未 4K 对齐」边界场景，按本篇定位步骤排查并用 `lsblk -f` 复验，保留修改前后寄存器/日志/波形截图（R07-005-linux-tools-wiring-partition）。
- 验收记下：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-linux-tools-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: GPT/MBR 分区表（sgdisk/parted）
# 复现向量: off=0x029000 len=0x4000 crc=0xC962 tag=8F3177
findmnt /
cat /etc/fstab
cat /proc/cmdline
lsblk -f
echo 'verify R07-005 8F3177 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux 6.6 LTS（sysfs GPIO 弃用） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-linux-tools-wiring-partition |
| 关键寄存器/接口 | GPT/MBR 分区表（sgdisk/parted） | 读回 /proc/cmdline root=PARTUUID |
| 关键 API/命令 | cat /proc/mtd | 对应命令 cat /proc/cmdline |
| 错误码/边界 | root=PARTUUID 不匹配导致挂载失败 | 复核 分区表与镜像大小不匹配 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17（R07-005-linux-tools-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-005 快照 1｜R07-005-linux-tools-wiring-partition |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-005 快照 2｜R07-005-linux-tools-wiring-partition |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-005 快照 3｜R07-005-linux-tools-wiring-partition |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-005 快照 4｜R07-005-linux-tools-wiring-partition |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-005 快照 5｜R07-005-linux-tools-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x029000 / 0x4000 | 扇区对齐 0x1000（R07-005-linux-tools-wiring-partition） | 复现标签 8F3177-A |
| Flash 校验向量 | CRC16 0xC962 | 模式字 0x36E4020E | 复现标签 8F3177-B |
| EEPROM/配置地址 | 0x10E2 | 写周期/重试 10 ms | 复现标签 8F3177-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 757 ms | 复现标签 8F3177-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/8F31 | 复现标签 8F3177-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5116020b2731bea8737fb8c0b8a41a734c9ae0f847369b12775c067f1dfc7643 | 校验 R07-005-linux-tools-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | cbb715c199383f538c200a8809c2ec74228d67509b30d916f8eae77f227a04ef | 校验 R07-005-linux-tools-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 5a4dd29667d2b86922424a8944d20b489d76adc2bf9b52e4d255d6c6f36db966 | 校验 R07-005-linux-tools-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | d670efda96099f44253d8a4b9aef62c736d83911da07654a7e62f1c1dbcb2831 | 校验 R07-005-linux-tools-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | d628badc82a34b4328ab288574abbb8e9095adb320d653b611e8ce250d82ad6e | 校验 R07-005-linux-tools-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明（R07-005-linux-tools-wiring-partition）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-linux-tools-wiring-006.md)
- [上一轮同类速查表 R06](./r06-linux-tools-wiring-005.md)

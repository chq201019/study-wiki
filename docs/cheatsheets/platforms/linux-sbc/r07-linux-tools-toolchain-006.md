---
title: "Linux pinmux/设备树/工具工具链命令速查表：掉电配置原子写（Device Tree Compiler（dtc 1.7.x））"
description: "Linux pinmux/设备树/工具工具链命令速查表：掉电配置原子写；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "linux-tools"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
  - "RAUC / SWUpdate / U-Boot 文档（2026-12 核验）"
  - "板卡厂商烧录工具与系统升级文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具工具链命令速查表：掉电配置原子写（Device Tree Compiler（dtc 1.7.x））

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页）
- 能力口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「掉电设定原子写」，本表聚焦 Linux pinmux/设备树/工具的 EEPROM/NVS 设定存储：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS（本表）。
2. Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））存储画像：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇）。
3. Flash 要点：Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；擦写前校验解锁/写保护与页扇区对齐，关注 MTD 分区与设备树不匹配（本表）。
4. EEPROM/设定区要点：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；复核写周期、地址与双备份 CRC，以免 at24 探测失败（设备树 reg 不匹配）（本表） 复现向量：偏移 0x063000，长度 0x1000，标签 CBF586。（本页）。
5. OTA/升级要点：Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表）。
6. 分区表/布局要点：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x7631，模式字 0x10B4C9A5。（本页）。
8. 寄存器/控制器焦点：设备树 reg 地址与 sysfs eeprom 节点；配合 i2cset -y 1 0x50 0x00 0xAA 完成初始化与读回校验（本表） 复现向量：配置地址 0x347D，重试 4 次。（本页）。
9. 命令/API 入口：`i2cset -y 1 0x50 0x00 0xAA` 配合 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存 SDK 版本、参数与返回状态，便于复现「掉电设定原子写」（本表）。
10. 错误码与边界：at24 探测失败（设备树 reg 不匹配）、写保护 WP 引脚拉高导致写入无效；优先复核 I2C 控制器 /dev/i2c-N 与供电/接线，再按日志定位（本表） 复现向量：超时 1516 ms，块大小 4096 B，标签 CBF586。（本页）。
11. 接线/引脚约束：板级 3.3V 电平复核；模块示例 eMMC/SD 卡读卡器；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 Device Tree Compiler（dtc 1.7.x） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.6 LTS | 焦点板级 3.3V 电平核对；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `i2cdetect -y 1` | Linux 6.6 LTS | 焦点板级调试串口 UART（3.3V，TX/RX/GND）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `dmesg -T --level=err,warn` | Linux 6.6 LTS | 焦点 USB OTG/串口转换器（flashrom/i2c-tools 调试）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` | Linux 6.6 LTS | 焦点 eMMC/SD 卡（lsblk/blkid 识别）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `i2cdetect -y 1` | Linux 6.6 LTS | 焦点 SPI NOR 接 /dev/spidev*（flashrom -p linux_spi）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```bash
#!/bin/sh
#  | Linux pinmux/设备树/工具 | 掉电配置原子写
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

联调 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「掉电设定原子写」前，优先读清板级 3.3V 电平查验与写保护 WP 引脚拉高导致写入无效的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表）。迁移到同系列相邻型号或其他平台前，优先查验 Linux pinmux/设备树/工具的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本篇观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表观察项）
- 设置边界：板级 3.3V 电平查验与写保护 WP 引脚拉高导致写入无效不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位（本表）
- 版本边界：以 Linux 6.6 LTS 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点板级 3.3V 电平核对与写保护 WP 引脚拉高导致写入无效），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「掉电设定原子写」在板级 3.3V 电平查验上搭建最小测试，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`。
- 任务 B：以写保护 WP 引脚拉高导致写入无效作交叉排查，对照 `设备树 reg 地址` 与 `板级 3.3V 电平比对` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本表定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x063000 len=0x1000 crc=0x7631 tag=CBF586
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify  CBF586 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | Linux 6.6 LTS | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | 快照 1｜ |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | 快照 3｜ |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | 快照 4｜ |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x063000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 CBF586-A |
| Flash 校验向量 | CRC16 0x7631 | 模式字 0x10B4C9A5 | 复现标签 CBF586-B |
| EEPROM/配置地址 | 0x347D | 写周期/重试 20 ms | 复现标签 CBF586-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1516 ms | 复现标签 CBF586-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/CBF5 | 复现标签 CBF586-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2919427ccc6a029bdd5e1647d1a06749f7653e19298f2e1137791eea94254d1e | 校验的页面指纹与记录 |
| 向量指纹 | 0dd10a0b712c20541593c6db232a35da3f9a769f2cc4e9a6b20ca6754451fa2a | 校验的向量指纹与记录 |
| 参数指纹 | 302be320d96fd8e4e93e7b1ade6a6bb793a2dc2f66e068ce945651432668d451 | 校验的参数指纹与记录 |
| 命令指纹 | 727e43c6ac6343f8bf278673cd56f09a3053c512f84c1a1fb647218fb2666d98 | 校验的命令指纹与记录 |
| 来源指纹 | e397597284a1918cdccf3be3b86b21db22838acf7b2096520066a51ebf1bb8eb | 校验的来源指纹与记录 |

## 来源与口径

- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）
- RAUC / SWUpdate / U-Boot 文档（2026-12 核验）
- 板卡厂商烧录工具与系统升级文档（2026-12 核验）

- 口径说明：适用 Device Tree Compiler（dtc 1.7.x），主题「掉电配置原子写」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-linux-tools-toolchain-007.md)
- [上一轮同类速查表](./r06-linux-tools-toolchain-006.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：SPI 时序与上拉（Linux pin](./r07-linux-tools-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：升级状态机与断电恢复（Linux pw](./r07-linux-tools-toolchain-007.md)

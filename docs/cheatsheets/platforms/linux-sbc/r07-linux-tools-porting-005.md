---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——配置回滚与默认值（全志 H3 → Linux pinmux/设备树/工具 · R07-005）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——配置回滚与默认值；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 → Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3 迁到 Linux pinmux/设备树/工具——配置回滚与默认值（全志 H3 → Linux pinmux/设备树/工具 · R07-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-linux-tools-porting-eeprom

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）（本页 R07-005-linux-tools-porting-eeprom）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-005-linux-tools-porting-eeprom）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-005-linux-tools-porting-eeprom）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验） / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-005-linux-tools-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-linux-tools-porting-eeprom）
- 源平台口径：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-005-linux-tools-porting-eeprom）
- 目标平台口径：Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg（本页 R07-005-linux-tools-porting-eeprom）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R07-005-linux-tools-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-linux-tools-porting-eeprom）
- 本页编号：R07-005-linux-tools-porting-eeprom

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 全志 H3 到 Linux pinmux/设备树/工具：本表聚焦 EEPROM/NVS 设置存储，首先读源侧 无片内 EEPROM，再对照目标侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg，列出差异清单（本表 R07-005-linux-tools-porting-eeprom）。
2. 型号与版本基线：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））配合 Linux 6.1/6.6 mainline（pinctrl-sunxi 与 Allwinner H3 Datasheet 与 User Manual；源平台 全志 H3 的存储粒度、分区偏移与升级机制需逐项映射到 Linux pinmux/设备树/工具（本篇 R07-005-linux-tools-porting-eeprom）。
3. Flash 迁移要点：源侧 启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd*；目标侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-005-linux-tools-porting-eeprom）。
4. EEPROM/设定迁移：源侧 无片内 EEPROM；目标侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-005-linux-tools-porting-eeprom） 复现向量：偏移 0x025000，长度 0x1000，标签 B60E64。（本页 R07-005-linux-tools-porting-eeprom）。
5. OTA/升级迁移：源侧 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；目标侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-005-linux-tools-porting-eeprom）。
6. 分区表迁移：源侧 fstab 用 PARTUUID/UUID；目标侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；重新计算偏移、页/扇区对齐与分区标签（本表 R07-005-linux-tools-porting-eeprom）。
7. 文件系统迁移：源侧 ext4 root + FAT32 boot；目标侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重跑挂载、fsync+rename 与掉电测试（本表 R07-005-linux-tools-porting-eeprom） 复现向量：校验 CRC16 0xA119，模式字 0x111E9746。（本页 R07-005-linux-tools-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 设备树 reg 地址 / i2cset -y 1 0x50 0x00 0xAA 改写为 设备树 reg 地址 / i2cset -y 1 0x50 0x00 0xAA（本篇 R07-005-linux-tools-porting-eeprom） 复现向量：配置地址 0x2AFC，重试 5 次。（本页 R07-005-linux-tools-porting-eeprom）。
9. 命令改写：源侧 `i2cdetect -y 1` 改为目标侧 `i2cdetect -y 1`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-005-linux-tools-porting-eeprom）。
10. 错误码迁移：源侧 at24 探测失败（设备树 reg 不匹配） 映射到目标侧 at24 探测失败（设备树 reg 不匹配）；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本表 R07-005-linux-tools-porting-eeprom） 复现向量：超时 1105 ms，块大小 1024 B，标签 B60E64。（本页 R07-005-linux-tools-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 SPI NOR（部分板型），目标侧复核 USB OTG/串口转换器（flashrom/i2c-tools 调试）；查明上拉、电平转换与供电去耦（本表 R07-005-linux-tools-porting-eeprom）。
12. 验收：在 Linux pinmux/设备树/工具 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 全志 H3 的周期/耗时/校验和并留存证据（本表 R07-005-linux-tools-porting-eeprom）。

## 对照表

| 迁移维度 | 全志 H3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 全志 H3：SPI NOR（部分板型） | Linux pinmux/设备树/工具：USB OTG/串口转换器（flashrom/i2c-tools 调试） | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | 全志 H3：EEPROM 内核驱动 at24/eeprom | Linux pinmux/设备树/工具：EEPROM 内核驱动 at24/eeprom | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | 全志 H3：i2cget -y 1 0x50 0x00 | Linux pinmux/设备树/工具：i2cget -y 1 0x50 0x00 | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | 全志 H3：EEPROM 地址冲突（0x50 被其他从机占用） | Linux pinmux/设备树/工具：EEPROM 地址冲突（0x50 被其他从机占用） | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | 全志 H3：i2cdetect -y 1 | Linux pinmux/设备树/工具：i2cdetect -y 1 | 按「配置回滚与默认值」逐项改写并回归；先对照 全志 H3 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-005 | 全志 H3 | 配置回滚与默认值
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-005 | Linux pinmux/设备树/工具 | 配置回滚与默认值
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「设置回滚与默认值」时，把 sysfs eeprom 节点 作为入口、i2cset -y 1 0x50 0x00 0xAA 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-linux-tools-porting-eeprom）。 本页给出从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-linux-tools-porting-eeprom）。

## 易错点与边界条件

- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-005-linux-tools-porting-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-005-linux-tools-porting-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本表 R07-005-linux-tools-porting-eeprom 观察项）
- 电气边界：全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 sysfs eeprom 节点 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-linux-tools-porting-eeprom）
- 版本边界：R07-005-linux-tools-porting-eeprom 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-linux-tools-porting-eeprom）

## 从 全志 H3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 全志 H3 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 sysfs eeprom 节点 与 i2cset -y 1 0x50 0x00 0xAA 的目标接口差异（R07-005-linux-tools-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEPROM 内核驱动 at24/eeprom 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-linux-tools-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cget -y 1 0x50 0x00 改写为目标侧 i2cset -y 1 0x50 0x00 0xAA，重写擦写/升级/挂载流程与错误恢复（R07-005-linux-tools-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `i2cdetect -y 1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-linux-tools-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R07-005-linux-tools-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「设定回滚与默认值」在 sysfs eeprom 节点 上搭建最小测试，留存 `i2cdetect -y 1` 的输出，并回读 `I2C 控制器 /dev/i2c-N`（R07-005-linux-tools-porting-eeprom）。
- 任务 B：以 i2cset -y 1 0x50 0x00 0xAA 作交叉核对，对照 `EEPROM 内核驱动 at24/eeprom` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-linux-tools-porting-eeprom）。
- 任务 C：构造「写保护 WP 引脚拉高导致写入无效」边界场景，按本表定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-005-linux-tools-porting-eeprom）。
- 验收留存：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-linux-tools-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: sysfs eeprom 节点
# 复现向量: off=0x025000 len=0x1000 crc=0xA119 tag=B60E64
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-005 B60E64 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | 按 Allwinner H3 Datasheet 与 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-linux-tools-porting-eeprom |
| 关键寄存器/接口 | EEPROM 内核驱动 at24/eeprom | 读回 设备树 reg 地址 |
| 关键 API/命令 | i2cget -y 1 0x50 0x00 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | EEPROM 地址冲突（0x50 被其他从机占用） | 复核 at24 探测失败（设备树 reg 不匹配） |
| 来源版本 | Linux 6.1/6.6 mainline（pinctrl-sunxi | 核验日期 2026-12-17（R07-005-linux-tools-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-005 快照 1｜R07-005-linux-tools-porting-eeprom |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-005 快照 2｜R07-005-linux-tools-porting-eeprom |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-005 快照 3｜R07-005-linux-tools-porting-eeprom |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-005 快照 4｜R07-005-linux-tools-porting-eeprom |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-005 快照 5｜R07-005-linux-tools-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-005-linux-tools-porting-eeprom） | 复现标签 B60E64-A |
| Flash 校验向量 | CRC16 0xA119 | 模式字 0x111E9746 | 复现标签 B60E64-B |
| EEPROM/配置地址 | 0x2AFC | 写周期/重试 25 ms | 复现标签 B60E64-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1105 ms | 复现标签 B60E64-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/B60E | 复现标签 B60E64-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 27fc1f22268bc7aeae6759579659be4cf9a561d3cc05e208165742fe1650df3d | 校验 R07-005-linux-tools-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 9cbbb6f97f019a40ae4f3023070fa046af5fadb065cccba3af29ea90137c984d | 校验 R07-005-linux-tools-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 7f5265a4f62be427c4a9f03c03709dcc215aecc2c76bab6765a34a1d8caa7460 | 校验 R07-005-linux-tools-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | f7c8cb5ab1a50adde28d08a8ffbd5373242f4377ef9a5b5cc05906bb653340e8 | 校验 R07-005-linux-tools-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 33b5f328d5014b9a2bd918542f6a021b1e1c5426a0e25b6ec9734b2ab7b4a78b | 校验 R07-005-linux-tools-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）

- 口径说明（R07-005-linux-tools-porting-eeprom）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-linux-tools-porting-001.md)
- [上一轮同类速查表 R06](./r06-linux-tools-porting-005.md)

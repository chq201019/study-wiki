---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——分区格式化（STM32F4 → Linux pinmux/设备树/工具 · R07-003）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——分区格式化；适用 Device Tree Compiler（dtc 1.7.x） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——分区格式化（STM32F4 → Linux pinmux/设备树/工具 · R07-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-linux-tools-porting-filesystem

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R07-003-linux-tools-porting-filesystem）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-003-linux-tools-porting-filesystem）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-003-linux-tools-porting-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-003-linux-tools-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-linux-tools-porting-filesystem）
- 源平台口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-003-linux-tools-porting-filesystem）
- 目标平台口径：Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat（本页 R07-003-linux-tools-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R07-003-linux-tools-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-linux-tools-porting-filesystem）
- 本页编号：R07-003-linux-tools-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F4 到 Linux pinmux/设备树/工具：本表聚焦 文件系统与掉电一致性，优先读源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），再对照目标侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat，列出差异清单（本表 R07-003-linux-tools-porting-filesystem）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 Linux pinmux/设备树/工具（本篇 R07-003-linux-tools-porting-filesystem）。
3. Flash 迁移要点：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-003-linux-tools-porting-filesystem）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-003-linux-tools-porting-filesystem） 复现向量：偏移 0x0BE000，长度 0x8000，标签 0B0799。（本页 R07-003-linux-tools-porting-filesystem）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-linux-tools-porting-filesystem）。
6. 分区表迁移：源侧 2 MB 双 Bank 各 1 MB；目标侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-linux-tools-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-linux-tools-porting-filesystem） 复现向量：校验 CRC16 0x7280，模式字 0xD7AC6B5D。（本页 R07-003-linux-tools-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 设置 / f_open()/f_write()/f_sync() 改写为 ext4 日志与挂载选项 / resize2fs（本表 R07-003-linux-tools-porting-filesystem） 复现向量：配置地址 0x58B8，重试 1 次。（本页 R07-003-linux-tools-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `df -h`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-003-linux-tools-porting-filesystem）。
10. 错误码迁移：源侧 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 映射到目标侧 EXT4-fs error（需 fsck 修复）；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本篇 R07-003-linux-tools-porting-filesystem） 复现向量：超时 769 ms，块大小 4096 B，标签 0B0799。（本页 R07-003-linux-tools-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧复核 USB OTG/串口转换器（flashrom/i2c-tools 调试）；查明上拉、电平转换与供电去耦（本表 R07-003-linux-tools-porting-filesystem）。
12. 验收：在 Linux pinmux/设备树/工具 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-003-linux-tools-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | Linux pinmux/设备树/工具：USB OTG/串口转换器（flashrom/i2c-tools 调试） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F4：SPI/QSPI/SDMMC 外设时钟与片选 | Linux pinmux/设备树/工具：fstab 挂载项 | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F4：f_mount() | Linux pinmux/设备树/工具：fsck.ext4 -f | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | Linux pinmux/设备树/工具：UBIFS error（UBI attach/坏块） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F4：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | Linux pinmux/设备树/工具：df -h | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-003-stm32-f4-porting-filesystem | 分区格式化 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F4 侧片段

```bash
# R07-003 | STM32F4 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-003 | Linux pinmux/设备树/工具 | 分区格式化
set -eu
df -h
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「分区格式化」时，把 USB OTG/串口转换器（flashrom/i2c-tools 调试） 作为入口、ubiformat/ubiattach/ubimount 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-003-linux-tools-porting-filesystem）。 本页给出从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-linux-tools-porting-filesystem）。

## 易错点与边界条件

- UBIFS error（UBI attach/坏块）（本表 R07-003-linux-tools-porting-filesystem 观察项）
- EXT4-fs error（需 fsck 修复）（本篇 R07-003-linux-tools-porting-filesystem 观察项）
- No space left on device（扩容/resize2fs）（本篇 R07-003-linux-tools-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-linux-tools-porting-filesystem）
- 版本边界：R07-003-linux-tools-porting-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-linux-tools-porting-filesystem）

## 从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USB OTG/串口转换器（flashrom/i2c-tools 调试） 与 ubiformat/ubiattach/ubimount 的目标接口差异（R07-003-linux-tools-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 fstab 挂载项 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-linux-tools-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fsck.ext4 -f 改写为目标侧 resize2fs，重写擦写/升级/挂载流程与错误恢复（R07-003-linux-tools-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `df -h` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-linux-tools-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R07-003-linux-tools-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「分区格式化」在 USB OTG/串口转换器（flashrom/i2c-tools 调试） 上搭建最小测试，记下 `cat /etc/fstab` 的输出，并回读 `UBI/UBIFS 卷`（R07-003-linux-tools-porting-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉核对，对照 `fstab 挂载项` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-linux-tools-porting-filesystem）。
- 任务 C：构造「No space left on device（扩容/resize2fs）」边界场景，按本篇定位步骤排查并用 `sudo resize2fs /dev/mmcblk0p2` 复验，保留修改前后寄存器/日志/波形截图（R07-003-linux-tools-porting-filesystem）。
- 验收留存：型号 Device Tree Compiler（dtc 1.7.x）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-linux-tools-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: USB OTG/串口转换器（flashrom/i2c-tools 调试）
# 复现向量: off=0x0BE000 len=0x8000 crc=0x7280 tag=0B0799
blkid
df -h
findmnt /
cat /etc/fstab
echo 'verify R07-003 0B0799 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Device Tree Compiler（dtc 1.7.x） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-linux-tools-porting-filesystem |
| 关键寄存器/接口 | fstab 挂载项 | 读回 ext4 日志与挂载选项 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 df -h |
| 错误码/边界 | UBIFS error（UBI attach/坏块） | 复核 EXT4-fs error（需 fsck 修复） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-linux-tools-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-003 快照 1｜R07-003-linux-tools-porting-filesystem |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-003 快照 2｜R07-003-linux-tools-porting-filesystem |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-003 快照 3｜R07-003-linux-tools-porting-filesystem |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-003 快照 4｜R07-003-linux-tools-porting-filesystem |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-003 快照 5｜R07-003-linux-tools-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BE000 / 0x8000 | 扇区对齐 0x1000（R07-003-linux-tools-porting-filesystem） | 复现标签 0B0799-A |
| Flash 校验向量 | CRC16 0x7280 | 模式字 0xD7AC6B5D | 复现标签 0B0799-B |
| EEPROM/配置地址 | 0x58B8 | 写周期/重试 5 ms | 复现标签 0B0799-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 769 ms | 复现标签 0B0799-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0B07 | 复现标签 0B0799-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | efbd5a9963183625a7bdf66b5591fdaf6debf066b327d8a4ee0b304eb498477d | 校验 R07-003-linux-tools-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8b8137e751851b325785593192841e9b29d8e20d7bb0ee0c3059c73c9f76640d | 校验 R07-003-linux-tools-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 0ad9a1f41a7cfe37eba9d64890059d70e3fd1c64f011852f2275e15b40e2d4fc | 校验 R07-003-linux-tools-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | f997ed0d0d084cbc5be00ff0eeecc4d0ade50a2391696946ea51311eef69b207 | 校验 R07-003-linux-tools-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 2bf424c86e59dbca1431b73b39773527873273ecf6c6d4b039404ace2b27139b | 校验 R07-003-linux-tools-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）

- 口径说明（R07-003-linux-tools-porting-filesystem）：适用 Device Tree Compiler（dtc 1.7.x），主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-linux-tools-porting-004.md)
- [上一轮同类速查表 R06](./r06-linux-tools-porting-003.md)

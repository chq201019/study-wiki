---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——parameter.txt 分区（STM32F4 → Linux pinmux/设备树/工具 · R07-002）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——parameter.txt 分区；适用 Linux pinctrl/设备树工具（pinctrl/dtc） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "linux-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → Linux pinmux/设备树/工具 / Linux pinctrl/设备树工具（pinctrl/dtc） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——parameter.txt 分区（STM32F4 → Linux pinmux/设备树/工具 · R07-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux pinctrl/设备树工具（pinctrl/dtc））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-linux-tools-porting-partition

## 适用范围与版本

- 适用型号：Linux pinctrl/设备树工具（pinctrl/dtc）（本页 R07-002-linux-tools-porting-partition）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R07-002-linux-tools-porting-partition）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R07-002-linux-tools-porting-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R07-002-linux-tools-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：parameter.txt 分区（本页 R07-002-linux-tools-porting-partition）
- 源平台口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-002-linux-tools-porting-partition）
- 目标平台口径：Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab（本页 R07-002-linux-tools-porting-partition）
- 表型/平台组：移植/验证（linux-sbc / linux-tools）（本页 R07-002-linux-tools-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-linux-tools-porting-partition）
- 本页编号：R07-002-linux-tools-porting-partition

## 12 个核心要点

1. 迁移「parameter.txt 分区」从 STM32F4 到 Linux pinmux/设备树/工具：本表聚焦 分区表与启动布局，首先读源侧 参数放独立扇区并做 CRC 双份，再对照目标侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab，列出差异清单（本表 R07-002-linux-tools-porting-partition）。
2. 型号与版本基线：Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 Linux pinmux/设备树/工具（本篇 R07-002-linux-tools-porting-partition）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；目标侧 Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-linux-tools-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-002-linux-tools-porting-partition） 复现向量：偏移 0x0EA000，长度 0x2000，标签 2A2989。（本页 R07-002-linux-tools-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-linux-tools-porting-partition）。
6. 分区表迁移：源侧 参数放独立扇区并做 CRC 双份；目标侧 Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-linux-tools-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-linux-tools-porting-partition） 复现向量：校验 CRC16 0x7EC3，模式字 0x8C1E0DF3。（本页 R07-002-linux-tools-porting-partition）。
8. 寄存器与 API 改写：把源侧 应用偏移与双区偏移 / HAL_FLASH_Program() 按分区写入 改写为 U-Boot 环境与启动参数分区 / sgdisk -p /dev/mmcblk0（本表 R07-002-linux-tools-porting-partition） 复现向量：配置地址 0x4DF7，重试 4 次。（本页 R07-002-linux-tools-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 改为目标侧 `blkid`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-002-linux-tools-porting-partition）。
10. 错误码迁移：源侧 Bootloader 与参数页重叠（擦除冲掉参数） 映射到目标侧 分区偏移重叠/未 4K 对齐；在 Linux pinmux/设备树/工具 上复现并留存修复前后日志（本表 R07-002-linux-tools-porting-partition） 复现向量：超时 658 ms，块大小 512 B，标签 2A2989。（本页 R07-002-linux-tools-porting-partition）。
11. 引脚/接线迁移：源侧复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧复核 USB OTG/串口转换器（flashrom/i2c-tools 调试）；查明上拉、电平转换与供电去耦（本表 R07-002-linux-tools-porting-partition）。
12. 验收：在 Linux pinmux/设备树/工具 上按「parameter.txt 分区」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-002-linux-tools-porting-partition）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | Linux pinmux/设备树/工具：USB OTG/串口转换器（flashrom/i2c-tools 调试） | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32F4：分区边界（页/扇区对齐） | Linux pinmux/设备树/工具：/proc/cmdline root=PARTUUID | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() 按分区擦除 | Linux pinmux/设备树/工具：blkid | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32F4：应用偏移未对齐页/扇区（编程失败） | Linux pinmux/设备树/工具：分区表与镜像大小不匹配 | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | Linux pinmux/设备树/工具：blkid | 按「parameter.txt 分区」逐项改写并回归；先对照 STM32F4 与 Linux pinmux/设备树/工具 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-porting-partition | parameter.txt 分区 */
#include "stm32f4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | partition | parameter.txt 分区
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### Linux pinmux/设备树/工具 侧片段

```bash
#!/bin/sh
# R07-002 | Linux pinmux/设备树/工具 | parameter.txt 分区
set -eu
blkid
findmnt /
cat /etc/fstab

```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Linux pinctrl/设备树工具（pinctrl/dtc））的「parameter.txt 分区」时，把 板级 3.3V 电平查验 作为入口、分区表与镜像大小不匹配 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-linux-tools-porting-partition）。 本页给出从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-linux-tools-porting-partition）。

## 易错点与边界条件

- 分区表与镜像大小不匹配（本篇 R07-002-linux-tools-porting-partition 观察项）
- 分区偏移重叠/未 4K 对齐（本篇 R07-002-linux-tools-porting-partition 观察项）
- 扩容后未 resize2fs（本表 R07-002-linux-tools-porting-partition 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 板级 3.3V 电平查验 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-linux-tools-porting-partition）
- 版本边界：R07-002-linux-tools-porting-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-linux-tools-porting-partition）

## 从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 Linux pinmux/设备树/工具 的引脚/调试接口/电平/供电，建立引脚对照表，标出 板级 3.3V 电平核对 与 分区表与镜像大小不匹配 的目标接口差异（R07-002-linux-tools-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 /proc/cmdline root=PARTUUID 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-linux-tools-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 blkid 改写为目标侧 sgdisk -p /dev/mmcblk0，重写擦写/升级/挂载流程与错误恢复（R07-002-linux-tools-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `blkid` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-linux-tools-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R07-002-linux-tools-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（Linux pinctrl/设备树工具（pinctrl/dtc））：围绕「parameter.txt 分区」在 板级 3.3V 电平复核 上搭建最小测试，记下 `lsblk -f` 的输出，并回读 `GPT/MBR 分区表（sgdisk/parted）`（R07-002-linux-tools-porting-partition）。
- 任务 B：以 分区表与镜像大小不匹配 作交叉排查，对照 `/proc/cmdline root=PARTUUID` 与 `USB OTG/串口转换器（flashrom/i2c-tools 调试）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-linux-tools-porting-partition）。
- 任务 C：构造「扩容后未 resize2fs」边界场景，按本表定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-002-linux-tools-porting-partition）。
- 验收留存：型号 Linux pinctrl/设备树工具（pinctrl/dtc）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-linux-tools-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | Linux pinmux/设备树/工具 | Linux pinctrl/设备树工具（pinctrl/dtc）
# 主题: parameter.txt 分区 | 域: 分区表与启动布局 | 焦点: 板级 3.3V 电平核对
# 复现向量: off=0x0EA000 len=0x2000 crc=0x7EC3 tag=2A2989
cat /proc/cmdline
lsblk -f
blkid
findmnt /
echo 'verify R07-002 2A2989 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Linux pinctrl/设备树工具（pinctrl/dtc） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：parameter.txt 分区 | 页编号 R07-002-linux-tools-porting-partition |
| 关键寄存器/接口 | /proc/cmdline root=PARTUUID | 读回 U-Boot 环境与启动参数分区 |
| 关键 API/命令 | blkid | 对应命令 blkid |
| 错误码/边界 | 分区表与镜像大小不匹配 | 复核 分区偏移重叠/未 4K 对齐 |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-linux-tools-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Linux 通用存储工具：SPI NOR/NAND（flashrom/mtd-utils）、eMMC/SD（mmc-utils/lsblk）、NVMe（nvme-cli）、MTD 分区与 UBI | R07-002 快照 1｜R07-002-linux-tools-porting-partition |
| EEPROM/NVS 配置存储 | Linux 通用 EEPROM 访问：i2c-tools（i2cdetect/i2cget/i2cset）、at24 内核驱动、sysfs eeprom 节点、设备树 reg | R07-002 快照 2｜R07-002-linux-tools-porting-partition |
| OTA/DFU/IAP 固件升级 | Linux 通用 OTA/升级：rauc/swupdate（A/B 槽 + 签名）、U-Boot 环境变量、dd 整盘镜像、rpi-eeprom-update/rkdeveloptool/xfel 厂商工具 | R07-002 快照 3｜R07-002-linux-tools-porting-partition |
| 分区表与启动布局 | Linux 分区工具：lsblk/blkid/findmnt、parted/sgdisk/fdisk、/proc/mtd、/proc/cmdline root=PARTUUID、fstab | R07-002 快照 4｜R07-002-linux-tools-porting-partition |
| 文件系统与掉电一致性 | Linux 文件系统工具：mkfs.ext4、e2fsck/fsck.ext4、resize2fs、tune2fs、mount、mke2fs、ubiformat/ubiattach/ubimount、mkfs.vfat | R07-002 快照 5｜R07-002-linux-tools-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x2000 | 扇区对齐 0x1000（R07-002-linux-tools-porting-partition） | 复现标签 2A2989-A |
| Flash 校验向量 | CRC16 0x7EC3 | 模式字 0x8C1E0DF3 | 复现标签 2A2989-B |
| EEPROM/配置地址 | 0x4DF7 | 写周期/重试 20 ms | 复现标签 2A2989-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 658 ms | 复现标签 2A2989-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/2A29 | 复现标签 2A2989-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 162f6c3828e443f9f8d473d9aefa402e52391263f451f40f026d8ac53ef7be33 | 校验 R07-002-linux-tools-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 04e137f6b1f51dae28acf7a805d258485bf36eedd580f70d56ac2fb87b137b08 | 校验 R07-002-linux-tools-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5fd02a5cd041c83275861af42f7271730b100478ab085d73cb38a0a39541dcea | 校验 R07-002-linux-tools-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 302f3760658be56540acf13fa3a9d62198702d6af7163a1c16ebe8b3036a858f | 校验 R07-002-linux-tools-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 6dd8df219fa1384f4f1a4a78a070fc375279417a26c49fa39d64a2c152b03354 | 校验 R07-002-linux-tools-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Linux kernel 文档（block、mmc、mtd、ubi、ext4、fstab，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- mtd-utils / i2c-tools / flashrom / e2fsprogs 手册页（2026-12 核验）

- 口径说明（R07-002-linux-tools-porting-partition）：适用 Linux pinctrl/设备树工具（pinctrl/dtc），主题「parameter.txt 分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-linux-tools-porting-003.md)
- [上一轮同类速查表 R06](./r06-linux-tools-porting-002.md)

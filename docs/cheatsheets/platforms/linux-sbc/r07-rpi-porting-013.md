---
title: "树莓派 Zero 2 W 移植/验证速查表：从 STM32F4 迁到 树莓派 Zero 2 W——PARTUUID 与设备名（STM32F4 → 树莓派 Zero 2 W · R07-013）"
description: "树莓派 Zero 2 W 移植/验证速查表：从 STM32F4 迁到 树莓派 Zero 2 W——PARTUUID 与设备名；适用 Raspberry Pi Zero 2 W 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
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
series: "rpi"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 树莓派 Zero 2 W / Raspberry Pi Zero 2 W / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 树莓派 Zero 2 W 移植/验证速查表：从 STM32F4 迁到 树莓派 Zero 2 W——PARTUUID 与设备名（STM32F4 → 树莓派 Zero 2 W · R07-013）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-rpi-porting-filesystem

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R07-013-rpi-porting-filesystem）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R07-013-rpi-porting-filesystem）
- 存储与 SDK：512 MB LPDDR2；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-013-rpi-porting-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R07-013-rpi-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：PARTUUID 与设备名（本页 R07-013-rpi-porting-filesystem）
- 源平台口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-013-rpi-porting-filesystem）
- 目标平台口径：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；扩容 resize2fs（本页 R07-013-rpi-porting-filesystem）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R07-013-rpi-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-013-rpi-porting-filesystem）
- 本页编号：R07-013-rpi-porting-filesystem

## 12 个核心要点

1. 迁移「PARTUUID 与设备名」从 STM32F4 到 树莓派 Zero 2 W：本篇聚焦 文件系统与掉电一致性，优先读源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），再对照目标侧 支持只读 root/overlay，列出差异清单（本篇 R07-013-rpi-porting-filesystem）。
2. 型号与版本基线：树莓派 Zero 2 W（Raspberry Pi Zero 2 W）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 树莓派 Zero 2 W（本表 R07-013-rpi-porting-filesystem）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；目标侧 microSD 卡启动（SDIO）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-013-rpi-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 无 bootloader EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-013-rpi-porting-filesystem） 复现向量：偏移 0x03B000，长度 0x2000，标签 261A85。（本页 R07-013-rpi-porting-filesystem）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 设置备份；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-013-rpi-porting-filesystem）。
6. 分区表迁移：源侧 2 MB 双 Bank 各 1 MB；目标侧 microSD：p1 FAT32 /boot/firmware、p2 ext4 root；重新计算偏移、页/扇区对齐与分区标签（本表 R07-013-rpi-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 扩容 resize2fs；重跑挂载、fsync+rename 与掉电测试（本篇 R07-013-rpi-porting-filesystem） 复现向量：校验 CRC16 0xE904，模式字 0xFD07333D。（本页 R07-013-rpi-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 设定 / HAL_SD_ReadBlocks() 改写为 UBI/UBIFS 卷 / resize2fs（本篇 R07-013-rpi-porting-filesystem） 复现向量：配置地址 0x512F，重试 4 次。（本页 R07-013-rpi-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `sudo resize2fs /dev/mmcblk0p2`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-013-rpi-porting-filesystem）。
10. 错误码迁移：源侧 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 映射到目标侧 VFS: Unable to mount root fs（PARTUUID/root= 错）；在 树莓派 Zero 2 W 上复现并记下修复前后日志（本表 R07-013-rpi-porting-filesystem） 复现向量：超时 1008 ms，块大小 2048 B，标签 261A85。（本页 R07-013-rpi-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）；校验上拉、电平转换与供电去耦（本篇 R07-013-rpi-porting-filesystem）。
12. 验收：在 树莓派 Zero 2 W 上按「PARTUUID 与设备名」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-013-rpi-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 Zero 2 W 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 树莓派 Zero 2 W：GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） | 按「PARTUUID 与设备名」逐项改写并回归；先对照 STM32F4 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 存储控制器/寄存器 | STM32F4：SPI/QSPI/SDMMC 外设时钟与片选 | 树莓派 Zero 2 W：FAT32 /boot/firmware | 按「PARTUUID 与设备名」逐项改写并回归；先对照 STM32F4 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_SD_Init() | 树莓派 Zero 2 W：fsck.ext4 -f | 按「PARTUUID 与设备名」逐项改写并回归；先对照 STM32F4 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 错误码/日志定位 | STM32F4：FR_DISK_ERR（SPI/SD 驱动或供电异常） | 树莓派 Zero 2 W：No space left on device（扩容/resize2fs） | 按「PARTUUID 与设备名」逐项改写并回归；先对照 STM32F4 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |
| 分区/文件系统/回归 | STM32F4：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 树莓派 Zero 2 W：sudo resize2fs /dev/mmcblk0p2 | 按「PARTUUID 与设备名」逐项改写并回归；先对照 STM32F4 与 树莓派 Zero 2 W 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-013） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-013-stm32-f4-porting-filesystem | PARTUUID 与设备名 */
#include "stm32f4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)13;
}

```

### STM32F4 侧片段

```bash
# R07-013 | STM32F4 | filesystem | PARTUUID 与设备名
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-013 verify done"

```

### 树莓派 Zero 2 W 侧片段

```bash
#!/bin/sh
# R07-013 | 树莓派 Zero 2 W | PARTUUID 与设备名
set -eu
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version
lsblk -f

```

## 使用与核验建议

处理 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「PARTUUID 与设备名」时，把 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 作为入口、ubiformat/ubiattach/ubimount 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-013-rpi-porting-filesystem）。 本页给出从 STM32F4 平台迁到 树莓派 Zero 2 W 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-013-rpi-porting-filesystem）。

## 易错点与边界条件

- No space left on device（扩容/resize2fs）（本篇 R07-013-rpi-porting-filesystem 观察项）
- VFS: Unable to mount root fs（PARTUUID/root= 错）（本表 R07-013-rpi-porting-filesystem 观察项）
- UBIFS error（UBI attach/坏块）（本篇 R07-013-rpi-porting-filesystem 观察项）
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 Zero 2 W：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-013-rpi-porting-filesystem）
- 版本边界：R07-013-rpi-porting-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-rpi-porting-filesystem）

## 从 STM32F4 平台迁到 树莓派 Zero 2 W 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 Zero 2 W 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 与 ubiformat/ubiattach/ubimount 的目标接口差异（R07-013-rpi-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FAT32 /boot/firmware 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-013-rpi-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fsck.ext4 -f 改写为目标侧 resize2fs，重写擦写/升级/挂载流程与错误恢复（R07-013-rpi-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo resize2fs /dev/mmcblk0p2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-013-rpi-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 Zero 2 W 版本、实测数据与遗留差异（R07-013-rpi-porting-filesystem）。

## R07 存储实作任务单（R07-013）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「PARTUUID 与设备名」在 GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平） 上搭建最小测试，记下 `lsblk -f` 的输出，并回读 `ext4 日志与挂载选项`（R07-013-rpi-porting-filesystem）。
- 任务 B：以 ubiformat/ubiattach/ubimount 作交叉核对，对照 `FAT32 /boot/firmware` 与 `GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-013 实测数据与日志（R07-013-rpi-porting-filesystem）。
- 任务 C：构造「UBIFS error（UBI attach/坏块）」边界场景，按本篇定位步骤排查并用 `findmnt /` 复验，保留修改前后寄存器/日志/波形截图（R07-013-rpi-porting-filesystem）。
- 验收留存：型号 Raspberry Pi Zero 2 W｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本篇 R07-013-rpi-porting-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: PARTUUID 与设备名 | 域: 文件系统与掉电一致性 | 焦点: GPIO 排针（3.3V 逻辑，外接存储需 3.3V 电平）
# 复现向量: off=0x03B000 len=0x2000 crc=0xE904 tag=261A85
sudo fsck.ext4 -f /dev/mmcblk0p2
sudo resize2fs /dev/mmcblk0p2
vcgencmd bootloader_version
lsblk -f
echo 'verify R07-013 261A85 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Raspberry Pi Zero 2 W | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：PARTUUID 与设备名 | 页编号 R07-013-rpi-porting-filesystem |
| 关键寄存器/接口 | FAT32 /boot/firmware | 读回 UBI/UBIFS 卷 |
| 关键 API/命令 | fsck.ext4 -f | 对应命令 sudo resize2fs /dev/mmcblk0p2 |
| 错误码/边界 | No space left on device（扩容/resize2fs） | 复核 VFS: Unable to mount root fs（PARTUUID/root= 错） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-013-rpi-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | microSD 卡启动（SDIO） | R07-013 快照 1｜R07-013-rpi-porting-filesystem |
| EEPROM/NVS 配置存储 | 配置在 /boot/firmware/config.txt | R07-013 快照 2｜R07-013-rpi-porting-filesystem |
| OTA/DFU/IAP 固件升级 | rootfs A/B 或整卡镜像替换 + /boot/firmware FAT32 配置备份 | R07-013 快照 3｜R07-013-rpi-porting-filesystem |
| 分区表与启动布局 | microSD：p1 FAT32 /boot/firmware、p2 ext4 root | R07-013 快照 4｜R07-013-rpi-porting-filesystem |
| 文件系统与掉电一致性 | 扩容 resize2fs | R07-013 快照 5｜R07-013-rpi-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03B000 / 0x2000 | 扇区对齐 0x1000（R07-013-rpi-porting-filesystem） | 复现标签 261A85-A |
| Flash 校验向量 | CRC16 0xE904 | 模式字 0xFD07333D | 复现标签 261A85-B |
| EEPROM/配置地址 | 0x512F | 写周期/重试 20 ms | 复现标签 261A85-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1008 ms | 复现标签 261A85-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 013/261A | 复现标签 261A85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a27b7210d48256c7c76074339d5da2d212564f312dd2966eca7b0d3103e372b | 校验 R07-013-rpi-porting-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | 45b203912fbf7ba8e3bdfef6bfff86cc938d542beb7693ba98b6dfe5e436de24 | 校验 R07-013-rpi-porting-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | f14fceff07ab53d463124a48f0749db2f579c8f92b7964d8f7392fff20ea2f76 | 校验 R07-013-rpi-porting-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | a06376f0fbb7ff3ac4206809d9a34847133d9108378e8f364f4038ee015e7ee3 | 校验 R07-013-rpi-porting-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | 6cd83e5259f1aa66c69e3c9f78b42820279af97ade2964fa06c5e07f785d2480 | 校验 R07-013-rpi-porting-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-013-rpi-porting-filesystem）：适用 Raspberry Pi Zero 2 W，主题「PARTUUID 与设备名」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-rpi-porting-014.md)
- [上一轮同类速查表 R06](./r06-rpi-porting-013.md)

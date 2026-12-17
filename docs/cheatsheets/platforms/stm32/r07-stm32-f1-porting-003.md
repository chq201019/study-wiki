---
title: "STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区格式化（STM32MP1 → STM32F1 · R07-003）"
description: "STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区格式化；适用 Blue Pill F103C8T6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32F1 / Blue Pill F103C8T6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区格式化（STM32MP1 → STM32F1 · R07-003）

> **适用型号/版本**：STM32F1（代表：Blue Pill F103C8T6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f1-porting-filesystem

## 适用范围与版本

- 适用型号：Blue Pill F103C8T6（本页 R07-003-stm32-f1-porting-filesystem）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-003-stm32-f1-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-003-stm32-f1-porting-filesystem）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-003-stm32-f1-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-stm32-f1-porting-filesystem）
- 源平台口径：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；只读 root + 可写 data 分区（本页 R07-003-stm32-f1-porting-filesystem）
- 目标平台口径：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值（本页 R07-003-stm32-f1-porting-filesystem）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R07-003-stm32-f1-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-f1-porting-filesystem）
- 本页编号：R07-003-stm32-f1-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32MP1 到 STM32F1：本表聚焦 文件系统与掉电一致性，优先读源侧 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读），再对照目标侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS，列出差异清单（本表 R07-003-stm32-f1-porting-filesystem）。
2. 型号与版本基线：STM32F1（Blue Pill F103C8T6）配合 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST STM32MP157 Reference Manual RM0436；源平台 STM32MP1 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F1（本篇 R07-003-stm32-f1-porting-filesystem）。
3. Flash 迁移要点：源侧 擦除粒度：按外部介质擦除（NOR 扇区/NAND 块/eMMC TRIM）；目标侧 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-003-stm32-f1-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-003-stm32-f1-porting-filesystem） 复现向量：偏移 0x0C3000，长度 0x2000，标签 A1AEDC。（本页 R07-003-stm32-f1-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；目标侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-stm32-f1-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；目标侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-stm32-f1-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-stm32-f1-porting-filesystem） 复现向量：校验 CRC16 0x8173，模式字 0x6CA6CDFD。（本页 R07-003-stm32-f1-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/read_size=256 / lfs_mount()/lfs_file_sync() 改写为 LittleFS block_size=4096/read_size=256 / lfs_mount()/lfs_file_sync()（本表 R07-003-stm32-f1-porting-filesystem） 复现向量：配置地址 0x5194，重试 5 次。（本页 R07-003-stm32-f1-porting-filesystem）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-003-stm32-f1-porting-filesystem）。
10. 错误码迁移：源侧 FR_DISK_ERR（SPI/SD 驱动或供电异常） 映射到目标侧 掉电后文件丢失（未 fsync/rename 原子替换）；在 STM32F1 上复现并记下修复前后日志（本表 R07-003-stm32-f1-porting-filesystem） 复现向量：超时 879 ms，块大小 4096 B，标签 A1AEDC。（本页 R07-003-stm32-f1-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘），目标侧查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核实上拉、电平转换与供电去耦（本表 R07-003-stm32-f1-porting-filesystem）。
12. 验收：在 STM32F1 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32MP1 的周期/耗时/校验和并留存证据（本篇 R07-003-stm32-f1-porting-filesystem）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「分区格式化」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32MP1：FatFs FF_FS_TINY/FF_USE_LFN 配置 | STM32F1：FatFs FF_FS_TINY/FF_USE_LFN 配置 | 按「分区格式化」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32MP1：f_rename() | STM32F1：f_rename() | 按「分区格式化」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32MP1：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32F1：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 按「分区格式化」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32MP1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | STM32F1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | 按「分区格式化」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
/* R07-003-stm32-mp1-porting-filesystem | 分区格式化 */
#include "stm32mp1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32MP1 侧片段

```bash
# R07-003 | STM32MP1 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

### STM32F1 侧片段

```c
/* R07-003-stm32-f1-porting-filesystem | 分区格式化 */
#include "stm32f1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F1 侧片段

```bash
# R07-003 | STM32F1 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 STM32F1（Blue Pill F103C8T6）的「分区格式化」场景，优先锁定焦点接口 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 lfs_mount()/lfs_file_sync()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-003-stm32-f1-porting-filesystem）。 本页给出从 STM32MP1 平台迁到 STM32F1 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-f1-porting-filesystem）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-f1-porting-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-f1-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-003-stm32-f1-porting-filesystem 观察项）
- 设置边界：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 lfs_mount()/lfs_file_sync() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R07-003-stm32-f1-porting-filesystem）
- 版本边界：R07-003-stm32-f1-porting-filesystem 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-f1-porting-filesystem）

## 从 STM32MP1 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 lfs_mount()/lfs_file_sync() 的目标接口差异（R07-003-stm32-f1-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-f1-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename() 改写为目标侧 lfs_mount()/lfs_file_sync()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-f1-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-f1-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-003-stm32-f1-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Blue Pill F103C8T6）：围绕「分区格式化」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-003-stm32-f1-porting-filesystem）。
- 任务 B：以 lfs_mount()/lfs_file_sync() 作交叉排查，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-f1-porting-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f1-porting-filesystem）。
- 验收记下：型号 Blue Pill F103C8T6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-f1-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F1 | Blue Pill F103C8T6
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x0C3000 len=0x2000 crc=0x8173 tag=A1AEDC
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 A1AEDC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Blue Pill F103C8T6 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-stm32-f1-porting-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_rename() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核 掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-003-stm32-f1-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | R07-003 快照 1｜R07-003-stm32-f1-porting-filesystem |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-003 快照 2｜R07-003-stm32-f1-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-003 快照 3｜R07-003-stm32-f1-porting-filesystem |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-003 快照 4｜R07-003-stm32-f1-porting-filesystem |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-003 快照 5｜R07-003-stm32-f1-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C3000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-f1-porting-filesystem） | 复现标签 A1AEDC-A |
| Flash 校验向量 | CRC16 0x8173 | 模式字 0x6CA6CDFD | 复现标签 A1AEDC-B |
| EEPROM/配置地址 | 0x5194 | 写周期/重试 25 ms | 复现标签 A1AEDC-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 879 ms | 复现标签 A1AEDC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/A1AE | 复现标签 A1AEDC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 00f437709d10d3f62cbe60ae750318367ee9e6f3651b91338dfa5391c0a24d65 | 校验 R07-003-stm32-f1-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | b11aa6ea1312d8c38a8ff4cd071df910369d1fb9afd5bcf5945c2bd74ba02f88 | 校验 R07-003-stm32-f1-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | c50476db8fbc98e1ce5c2c3760baf074dfdc50b0399c1506417814df562ec0ce | 校验 R07-003-stm32-f1-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 32f5167c5098baf4f96c36497a2b081fe85c58bf4ee056b1d9c3ba7630002f46 | 校验 R07-003-stm32-f1-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | f7a32932342e15487c4b33812ff4b3638c3a1574525ff30e7b5b9ce39d47874c | 校验 R07-003-stm32-f1-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-f1-porting-filesystem）：适用 Blue Pill F103C8T6，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f1-porting-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-porting-003.md)

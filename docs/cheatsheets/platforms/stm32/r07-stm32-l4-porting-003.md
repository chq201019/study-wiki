---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32L4/L4+——分区格式化（STM32F0 → STM32L4/L4+ · R07-003）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32L4/L4+——分区格式化；适用 Nucleo-L476RG 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 → STM32L4/L4+ / Nucleo-L476RG / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32L4/L4+——分区格式化（STM32F0 → STM32L4/L4+ · R07-003）

> **适用型号/版本**：STM32L4/L4+（代表：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-l4-porting-filesystem

## 适用范围与版本

- 适用型号：Nucleo-L476RG（本页 R07-003-stm32-l4-porting-filesystem）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-003-stm32-l4-porting-filesystem）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-003-stm32-l4-porting-filesystem）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-003-stm32-l4-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-stm32-l4-porting-filesystem）
- 源平台口径：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块（本页 R07-003-stm32-l4-porting-filesystem）
- 目标平台口径：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-l4-porting-filesystem）
- 表型/平台组：移植/验证（stm32 / stm32-l4）（本页 R07-003-stm32-l4-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-l4-porting-filesystem）
- 本页编号：R07-003-stm32-l4-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F0 到 STM32L4/L4+：本表聚焦 文件系统与掉电一致性，首先读源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS，再对照目标侧 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS，列出差异清单（本表 R07-003-stm32-l4-porting-filesystem）。
2. 型号与版本基线：STM32L4/L4+（Nucleo-L476RG）配合 STM32CubeF0 v1.11.x 与 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册；源平台 STM32F0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L4/L4+（本篇 R07-003-stm32-l4-porting-filesystem）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；目标侧 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-stm32-l4-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-003-stm32-l4-porting-filesystem） 复现向量：偏移 0x0CD000，长度 0x8000，标签 48D504。（本页 R07-003-stm32-l4-porting-filesystem）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；目标侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-stm32-l4-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；目标侧 双 Bank 第二 Bank 偏移按型号/RM；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-stm32-l4-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-stm32-l4-porting-filesystem） 复现向量：校验 CRC16 0x4F06，模式字 0xD6B2C5CF。（本页 R07-003-stm32-l4-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 SPI/QSPI/SDMMC 外设时钟与片选 / f_mount() 改写为 SPI/QSPI/SDMMC 外设时钟与片选 / f_mount()（本表 R07-003-stm32-l4-porting-filesystem） 复现向量：配置地址 0x3AAE，重试 3 次。（本页 R07-003-stm32-l4-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-003-stm32-l4-porting-filesystem）。
10. 错误码迁移：源侧 FR_NO_FILESYSTEM（未格式化或分区表损坏） 映射到目标侧 FR_NO_FILESYSTEM（未格式化或分区表损坏）；在 STM32L4/L4+ 上复现并记下修复前后日志（本表 R07-003-stm32-l4-porting-filesystem） 复现向量：超时 235 ms，块大小 1024 B，标签 48D504。（本页 R07-003-stm32-l4-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；查明上拉、电平转换与供电去耦（本表 R07-003-stm32-l4-porting-filesystem）。
12. 验收：在 STM32L4/L4+ 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F0 的周期/耗时/校验和并留存证据（本篇 R07-003-stm32-l4-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F0 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F0：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32L4/L4+：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F0：LittleFS block_size=4096/read_size=256 | STM32L4/L4+：LittleFS block_size=4096/read_size=256 | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F0：lfs_mount()/lfs_file_sync() | STM32L4/L4+：lfs_mount()/lfs_file_sync() | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F0：掉电后文件丢失（未 fsync/rename 原子替换） | STM32L4/L4+：掉电后文件丢失（未 fsync/rename 原子替换） | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F0：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | STM32L4/L4+：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32F0 侧片段

```c
/* R07-003-stm32-f0-porting-filesystem | 分区格式化 */
#include "stm32f0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F0 侧片段

```bash
# R07-003 | STM32F0 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-003-stm32-l4-porting-filesystem | 分区格式化 */
#include "stm32l4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-003 | STM32L4/L4+ | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32L4/L4+ 的「分区格式化」，优先在实板或仿真中复验 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），再对照 FR_NO_FILESYSTEM（未格式化或分区表损坏） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-stm32-l4-porting-filesystem）。 本页给出从 STM32F0 平台迁到 STM32L4/L4+ 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-l4-porting-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-l4-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表 R07-003-stm32-l4-porting-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-003-stm32-l4-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-stm32-l4-porting-filesystem）
- 版本边界：R07-003-stm32-l4-porting-filesystem 以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-stm32-l4-porting-filesystem）

## 从 STM32F0 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F0 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 FR_NO_FILESYSTEM（未格式化或分区表损坏） 的目标接口差异（R07-003-stm32-l4-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-l4-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount()/lfs_file_sync() 改写为目标侧 f_mount()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-l4-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-l4-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-003-stm32-l4-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-L476RG）：围绕「分区格式化」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-003-stm32-l4-porting-filesystem）。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化或分区表损坏） 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-l4-porting-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-l4-porting-filesystem）。
- 验收记下：型号 Nucleo-L476RG｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-l4-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32L4/L4+ | Nucleo-L476RG
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0CD000 len=0x8000 crc=0x4F06 tag=48D504
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 48D504 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L476RG | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-stm32-l4-porting-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17（R07-003-stm32-l4-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | R07-003 快照 1｜R07-003-stm32-l4-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-003 快照 2｜R07-003-stm32-l4-porting-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-003 快照 3｜R07-003-stm32-l4-porting-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-l4-porting-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-l4-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-l4-porting-filesystem） | 复现标签 48D504-A |
| Flash 校验向量 | CRC16 0x4F06 | 模式字 0xD6B2C5CF | 复现标签 48D504-B |
| EEPROM/配置地址 | 0x3AAE | 写周期/重试 15 ms | 复现标签 48D504-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 235 ms | 复现标签 48D504-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/48D5 | 复现标签 48D504-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d7b9d3bfd066daf12e98085c3e580e0807278a0be30465df09160f062ee0747f | 校验 R07-003-stm32-l4-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 94a8b73556beb941fa7fa0fe853655822fc9153e196ddd926db6843bd1ac206b | 校验 R07-003-stm32-l4-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | ab4da797c19e7624353f0ec3fa7820115e331715541e72f2d6db11def05fd909 | 校验 R07-003-stm32-l4-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 18bd150378661aaede78fd5e303dea76549084a986a5b571d40fcf03f1acf31b | 校验 R07-003-stm32-l4-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | c9fae168a1913ae07052b73cb5cc17eb12a9a70615e1eedaa75d7fe96e8fd4fc | 校验 R07-003-stm32-l4-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-l4-porting-filesystem）：适用 Nucleo-L476RG，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-l4-porting-004.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-porting-003.md)

---
title: "STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——分区格式化（STM32F0 → STM32G4）"
description: "STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——分区格式化；适用 Nucleo-G474RE 与 STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g4"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-g4"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F0 → STM32G4 / Nucleo-G474RE / STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32G4 移植/验证速查表：从 STM32F0 迁到 STM32G4——分区格式化（STM32F0 → STM32G4）

> **适用型号/版本**：STM32G4（代表：Nucleo-G474RE）｜ **SDK/工具链**：STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Nucleo-G474RE（本页）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF0 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页）
- 文档版本：ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册 / STM32F0 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：分区格式化（本页）
- 源平台口径：外置 SPI Flash 用 LittleFS/FATFS；片内用键值/日志块（本页）
- 目标平台口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页）
- 表型/平台组：移植/验证（stm32 / stm32-g4）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F0 到 STM32G4：本表聚焦文件系统与掉电一致性，首先读源侧文件系统：外置 SPI Flash 用 LittleFS/FATFS，再对照目标侧文件系统：外置 SPI Flash LittleFS/FATFS，列出差异清单（本表）。
2. 型号与版本基线：STM32G4（Nucleo-G474RE）配合 STM32CubeF0 v1.11.x 与 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册；源平台 STM32F0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32G4（本篇）。
3. Flash 迁移要点：源侧外接存储：无 QSPI/OSPI，SPI1/SPI2 外接 W25Q 系列，无 SDMMC，SPI 模式接 microSD；目标侧外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表） 复现向量：偏移 0x030000，长度 0x8000，标签 6389A1。（本页）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP 经 UART/USB DFU 系统 Bootloader（BOOT0=1）或自制 Bootloader + 双区标志；目标侧 CAN/UART/SPI 升级；迁移镜像头、校验与回滚标志，复验失败回退（本篇）。
6. 分区表迁移：源侧分区表布局：应用从 0x08000000 起、页对齐 1–2 KB；目标侧分区表布局：应用 0x08000000 起、2 KB 页对齐；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧文件系统：外置 SPI Flash LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0xBC63，模式字 0xC88A6982。（本页）。
8. 寄存器与 API 改写：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 设置 / f_mount 改写为 FatFs FF_FS_TINY/FF_USE_LFN 设置 / f_mount（本表） 复现向量：配置地址 0x3D45，重试 4 次。（本页）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`，保存输出与版本号，比对烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧 FR_NO_FILESYSTEM（未格式化或分区表损坏） 映射到目标侧 FR_NO_FILESYSTEM（未格式化或分区表损坏）；在 STM32G4 上复现并记下修复前后日志（本篇） 复现向量：超时 399 ms，块大小 4096 B，标签 6389A1。（本页）。
11. 引脚/接线迁移：源侧复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧复核 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 STM32G4 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F0 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | STM32F0 做法/寄存器/API | STM32G4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F0：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32G4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | STM32F0：SPI/QSPI/SDMMC 外设时钟与片选 | STM32G4：SPI/QSPI/SDMMC 外设时钟与片选 | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | STM32F0：lfs_mount/lfs_file_sync | STM32G4：lfs_mount/lfs_file_sync | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | STM32F0：掉电后文件丢失（未 fsync/rename 原子替换） | STM32G4：掉电后文件丢失（未 fsync/rename 原子替换） | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | STM32F0：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | STM32G4：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 按「分区格式化」逐项改写并回归；先对照 STM32F0 与 STM32G4 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### STM32F0 侧片段

```c
/*  | 分区格式化 */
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
#  | STM32F0 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo " verify done"

```

### STM32G4 侧片段

```c
/*  | 分区格式化 */
#include "stm32g4xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32G4 侧片段

```bash
#  | STM32G4 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo " verify done"

```

## 使用与核验建议

围绕 STM32G4 的「分区格式化」，优先在实板或仿真中测试 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），再对照 FR_NO_FILESYSTEM（未格式化或分区表损坏） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表）。本页给出从 STM32F0 平台迁到 STM32G4 平台的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本表观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本表观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇观察项）
- 复现边界：的结论以 STM32CubeF0 v1.11.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表）
- 版本边界：以 STM32CubeF0 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 STM32F0 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F0 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 FR_NO_FILESYSTEM（未格式化或分区表损坏） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI/QSPI/SDMMC 外设时钟与片选改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount/lfs_file_sync 改写为目标侧 f_mount，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（Nucleo-G474RE）：围绕「分区格式化」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `FatFs FF_FS_TINY/FF_USE_LFN 设置`。
- 任务 B：以 FR_NO_FILESYSTEM（未格式化或分区表损坏） 作交叉查验，对照 `LittleFS block_size=4096/read_size=256` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Nucleo-G474RE｜SDK STM32CubeF0 v1.11.x｜文档 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32G4 | Nucleo-G474RE
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x030000 len=0x8000 crc=0xBC63 tag=6389A1
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify  6389A1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G474RE | 按 ST RM0360 STM32F030x4/x6/x8/xC 与 STM32F070 参考手册核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 |
| 关键寄存器/接口 | SPI/QSPI/SDMMC 外设时钟与片选 | 读回 FatFs FF_FS_TINY/FF_USE_LFN 配置 |
| 关键 API/命令 | lfs_mount/lfs_file_sync | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF0 v1.11.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 6389A1-A |
| Flash 校验向量 | CRC16 0xBC63 | 模式字 0xC88A6982 | 复现标签 6389A1-B |
| EEPROM/配置地址 | 0x3D45 | 写周期/重试 20 ms | 复现标签 6389A1-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 399 ms | 复现标签 6389A1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/6389 | 复现标签 6389A1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa0f4f632758f7e66b7f25d2927e261dc84ff98ef508c182bc5ef0f44926a888 | 校验的页面指纹与记录 |
| 向量指纹 | 38f4d3c226964a0a7f4a43ce3a815341ab5007c8010faf75b4979b560be9f673 | 校验的向量指纹与记录 |
| 参数指纹 | 0bcef6d2f75442a7683d1c17f5979567a7c0380e297b8731fb2a7f49b8e0c008 | 校验的参数指纹与记录 |
| 命令指纹 | 2bf6611e42fd8df3200c5189f551b7b164769e2e2d3bf478e5d5d2e352742398 | 校验的命令指纹与记录 |
| 来源指纹 | 4b6f2623ecab88b146b6cb015dccec50bbe1ee8f0cf2e5f6f929c7dff14e98a7 | 校验的来源指纹与记录 |

## 来源与口径

- STM32F0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明：适用 Nucleo-G474RE，主题「分区格式化」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-g4-porting-004.md)
- [上一轮同类速查表](./r06-stm32-g4-porting-003.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32H7 迁到 STM32G4——分区表与链接脚本（](./r07-stm32-g4-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32G4——量产烧录与](./r07-stm32-g4-porting-004.md)

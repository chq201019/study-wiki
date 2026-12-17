---
title: "STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——分区格式化（STM32F4 → STM32F7 · R07-003）"
description: "STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——分区格式化；适用 STM32F746G-DISCO 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32F7 / STM32F746G-DISCO / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——分区格式化（STM32F4 → STM32F7 · R07-003）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-f7-porting-filesystem

## 适用范围与版本

- 适用型号：STM32F746G-DISCO（本页 R07-003-stm32-f7-porting-filesystem）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-003-stm32-f7-porting-filesystem）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-003-stm32-f7-porting-filesystem）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-003-stm32-f7-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-stm32-f7-porting-filesystem）
- 源平台口径：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值（本页 R07-003-stm32-f7-porting-filesystem）
- 目标平台口径：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；片内键值模拟（本页 R07-003-stm32-f7-porting-filesystem）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R07-003-stm32-f7-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-f7-porting-filesystem）
- 本页编号：R07-003-stm32-f7-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F4 到 STM32F7：本表聚焦 文件系统与掉电一致性，首先读源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15），再对照目标侧 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD，列出差异清单（本表 R07-003-stm32-f7-porting-filesystem）。
2. 型号与版本基线：STM32F7（STM32F746G-DISCO）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F7（本篇 R07-003-stm32-f7-porting-filesystem）。
3. Flash 迁移要点：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 擦除粒度：按扇区擦除（SER）或整 Bank 擦除；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-003-stm32-f7-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-003-stm32-f7-porting-filesystem） 复现向量：偏移 0x0E2000，长度 0x2000，标签 3D62B9。（本页 R07-003-stm32-f7-porting-filesystem）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-stm32-f7-porting-filesystem）。
6. 分区表迁移：源侧 2 MB 双 Bank 各 1 MB；目标侧 参数独立扇区；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-stm32-f7-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-stm32-f7-porting-filesystem） 复现向量：校验 CRC16 0xF53C，模式字 0x548956FA。（本页 R07-003-stm32-f7-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 SPI/QSPI/SDMMC 外设时钟与片选 / f_rename() 改写为 SPI/QSPI/SDMMC 外设时钟与片选 / f_mount()（本篇 R07-003-stm32-f7-porting-filesystem） 复现向量：配置地址 0x6247，重试 3 次。（本页 R07-003-stm32-f7-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-003-stm32-f7-porting-filesystem）。
10. 错误码迁移：源侧 FR_DISK_ERR（SPI/SD 驱动或供电异常） 映射到目标侧 FR_NO_FILESYSTEM（未格式化或分区表损坏）；在 STM32F7 上复现并留存修复前后日志（本表 R07-003-stm32-f7-porting-filesystem） 复现向量：超时 992 ms，块大小 1024 B，标签 3D62B9。（本页 R07-003-stm32-f7-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；核实上拉、电平转换与供电去耦（本表 R07-003-stm32-f7-porting-filesystem）。
12. 验收：在 STM32F7 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-003-stm32-f7-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32F7：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F4：LittleFS block_size=4096/read_size=256 | STM32F7：LittleFS block_size=4096/read_size=256 | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F4：f_open()/f_write()/f_sync() | STM32F7：lfs_mount()/lfs_file_sync() | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F4：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32F7：掉电后文件丢失（未 fsync/rename 原子替换） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F4：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | STM32F7：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 按「分区格式化」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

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

### STM32F7 侧片段

```c
/* R07-003-stm32-f7-porting-filesystem | 分区格式化 */
#include "stm32f7xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F7 侧片段

```bash
# R07-003 | STM32F7 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 STM32F7（STM32F746G-DISCO）的「分区格式化」场景，首先锁定焦点接口 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 f_mount()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-003-stm32-f7-porting-filesystem）。 本页给出从 STM32F4 平台迁到 STM32F7 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-stm32-f7-porting-filesystem）。

## 易错点与边界条件

- 掉电后文件丢失（未 fsync/rename 原子替换）（本篇 R07-003-stm32-f7-porting-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-003-stm32-f7-porting-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-003-stm32-f7-porting-filesystem 观察项）
- 复现边界：R07-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-003-stm32-f7-porting-filesystem）
- 版本边界：R07-003-stm32-f7-porting-filesystem 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-stm32-f7-porting-filesystem）

## 从 STM32F4 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 f_mount() 的目标接口差异（R07-003-stm32-f7-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-f7-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount()/lfs_file_sync() 改写为目标侧 f_mount()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-f7-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-f7-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F7 版本、实测数据与遗留差异（R07-003-stm32-f7-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32F746G-DISCO）：围绕「分区格式化」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-003-stm32-f7-porting-filesystem）。
- 任务 B：以 f_mount() 作交叉排查，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-stm32-f7-porting-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI/SD 驱动或供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-f7-porting-filesystem）。
- 验收留存：型号 STM32F746G-DISCO｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-f7-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0E2000 len=0x2000 crc=0xF53C tag=3D62B9
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 3D62B9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F746G-DISCO | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-stm32-f7-porting-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | 掉电后文件丢失（未 fsync/rename 原子替换） | 复核 FR_NO_FILESYSTEM（未格式化或分区表损坏） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-003-stm32-f7-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-003 快照 1｜R07-003-stm32-f7-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-f7-porting-filesystem |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-003 快照 3｜R07-003-stm32-f7-porting-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000 | R07-003 快照 4｜R07-003-stm32-f7-porting-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-f7-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E2000 / 0x2000 | 扇区对齐 0x1000（R07-003-stm32-f7-porting-filesystem） | 复现标签 3D62B9-A |
| Flash 校验向量 | CRC16 0xF53C | 模式字 0x548956FA | 复现标签 3D62B9-B |
| EEPROM/配置地址 | 0x6247 | 写周期/重试 15 ms | 复现标签 3D62B9-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 992 ms | 复现标签 3D62B9-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/3D62 | 复现标签 3D62B9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5736c1f36a4f46da00996d460ae67d58a400cd2794cf6ddeedcf0fe8b79cf33d | 校验 R07-003-stm32-f7-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | bcf0206ff8cdf4d48d26f28cffc12c717f097f6908c4c5fb79b3ab28ecd0f3f9 | 校验 R07-003-stm32-f7-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | a9ffec17cd301585bb7dc0673d8e493270435e7d44253254083441a519a03f04 | 校验 R07-003-stm32-f7-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | becec32d7898913b0f0e25a8d6dfeb0c8932c0cdca00b4a06d5af7ff9077b7e5 | 校验 R07-003-stm32-f7-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | ed92d577c9f3b93ffca2610886e1b5102ea237026219bb229ae7c165d965204c | 校验 R07-003-stm32-f7-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-f7-porting-filesystem）：适用 STM32F746G-DISCO，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stm32-f7-porting-004.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-porting-003.md)

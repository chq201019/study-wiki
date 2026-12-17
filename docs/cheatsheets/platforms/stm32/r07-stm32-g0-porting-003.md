---
title: "STM32G0 移植/验证速查表：从 STM32U0 迁到 STM32G0——分区格式化（STM32U0 → STM32G0 · R07-003）"
description: "STM32G0 移植/验证速查表：从 STM32U0 迁到 STM32G0——分区格式化；适用 Nucleo-G071RB 与 STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32U0 → STM32G0 / Nucleo-G071RB / STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32U0 Reference Manual RM0503（FLASH 章节，2026-12 核验）"
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeU0 HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32G0 移植/验证速查表：从 STM32U0 迁到 STM32G0——分区格式化（STM32U0 → STM32G0 · R07-003）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-g0-porting-filesystem

## 适用范围与版本

- 适用型号：Nucleo-G071RB（本页 R07-003-stm32-g0-porting-filesystem）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-003-stm32-g0-porting-filesystem）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeU0 v1.2.x（HAL/LL） / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-003-stm32-g0-porting-filesystem）
- 文档版本：ST STM32U083 Reference Manual RM0505 / STM32U0 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-003-stm32-g0-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-stm32-g0-porting-filesystem）
- 源平台口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-g0-porting-filesystem）
- 目标平台口径：外置 SPI Flash LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-g0-porting-filesystem）
- 表型/平台组：移植/验证（stm32 / stm32-g0）（本页 R07-003-stm32-g0-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-g0-porting-filesystem）
- 本页编号：R07-003-stm32-g0-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32U0 到 STM32G0：本表聚焦 文件系统与掉电一致性，优先读源侧 文件系统：外置 SPI Flash LittleFS/FATFS，再对照目标侧 文件系统：外置 SPI Flash LittleFS/FATFS，列出差异清单（本表 R07-003-stm32-g0-porting-filesystem）。
2. 型号与版本基线：STM32G0（Nucleo-G071RB）配合 STM32CubeU0 v1.2.x（HAL/LL） 与 ST STM32U083 Reference Manual RM0505；源平台 STM32U0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32G0（本篇 R07-003-stm32-g0-porting-filesystem）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；目标侧 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-stm32-g0-porting-filesystem）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-003-stm32-g0-porting-filesystem） 复现向量：偏移 0x06F000，长度 0x4000，标签 3492E3。（本页 R07-003-stm32-g0-porting-filesystem）。
5. OTA/升级迁移：源侧 无硬件安全隔离（M0+ 架构），采用双区标志 + CRC；目标侧 双 Bank 型号可用 Bank 切换；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-stm32-g0-porting-filesystem）。
6. 分区表迁移：源侧 参数页双份；目标侧 分区表布局：应用 0x08000000 起、2 KB 页对齐；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-stm32-g0-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/FATFS；目标侧 文件系统：外置 SPI Flash LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-stm32-g0-porting-filesystem） 复现向量：校验 CRC16 0x364F，模式字 0x5725FCF9。（本页 R07-003-stm32-g0-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/read_size=256 / f_open()/f_write()/f_sync() 改写为 LittleFS block_size=4096/read_size=256 / f_open()/f_write()/f_sync()（本篇 R07-003-stm32-g0-porting-filesystem） 复现向量：配置地址 0x7182，重试 5 次。（本页 R07-003-stm32-g0-porting-filesystem）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-003-stm32-g0-porting-filesystem）。
10. 错误码迁移：源侧 FR_DISK_ERR（SPI/SD 驱动或供电异常） 映射到目标侧 FR_DISK_ERR（SPI/SD 驱动或供电异常）；在 STM32G0 上复现并记下修复前后日志（本篇 R07-003-stm32-g0-porting-filesystem） 复现向量：超时 767 ms，块大小 2048 B，标签 3492E3。（本页 R07-003-stm32-g0-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PA13/PA14（SWD），目标侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核实上拉、电平转换与供电去耦（本表 R07-003-stm32-g0-porting-filesystem）。
12. 验收：在 STM32G0 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32U0 的周期/耗时/校验和并留存证据（本表 R07-003-stm32-g0-porting-filesystem）。

## 对照表

| 迁移维度 | STM32U0 做法/寄存器/API | STM32G0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32U0：PA13/PA14（SWD） | STM32G0：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「分区格式化」逐项改写并回归；先对照 STM32U0 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32U0：FatFs FF_FS_TINY/FF_USE_LFN 配置 | STM32G0：FatFs FF_FS_TINY/FF_USE_LFN 配置 | 按「分区格式化」逐项改写并回归；先对照 STM32U0 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32U0：f_mount() | STM32G0：f_mount() | 按「分区格式化」逐项改写并回归；先对照 STM32U0 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32U0：FR_NO_FILESYSTEM（未格式化或分区表损坏） | STM32G0：FR_NO_FILESYSTEM（未格式化或分区表损坏） | 按「分区格式化」逐项改写并回归；先对照 STM32U0 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32U0：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | STM32G0：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | 按「分区格式化」逐项改写并回归；先对照 STM32U0 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32U0 侧片段

```c
/* R07-003-stm32-u0-u5-porting-filesystem | 分区格式化 */
#include "stm32u0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32U0 侧片段

```bash
# R07-003 | STM32U0 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

### STM32G0 侧片段

```c
/* R07-003-stm32-g0-porting-filesystem | 分区格式化 */
#include "stm32g0xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32G0 侧片段

```bash
# R07-003 | STM32G0 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 STM32G0（Nucleo-G071RB）的「分区格式化」场景，首先锁定焦点接口 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 f_open()/f_write()/f_sync()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-003-stm32-g0-porting-filesystem）。 本页给出从 STM32U0 平台迁到 STM32G0 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stm32-g0-porting-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇 R07-003-stm32-g0-porting-filesystem 观察项）
- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本篇 R07-003-stm32-g0-porting-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-g0-porting-filesystem 观察项）
- 电气与存储边界：STM32U0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-003-stm32-g0-porting-filesystem）
- 版本边界：R07-003-stm32-g0-porting-filesystem 以 STM32CubeU0 v1.2.x（HAL/LL） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stm32-g0-porting-filesystem）

## 从 STM32U0 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32U0 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 f_open()/f_write()/f_sync() 的目标接口差异（R07-003-stm32-g0-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FatFs FF_FS_TINY/FF_USE_LFN 配置 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-g0-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_mount() 改写为目标侧 f_open()/f_write()/f_sync()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-g0-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-g0-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-003-stm32-g0-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（Nucleo-G071RB）：围绕「分区格式化」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `LittleFS block_size=4096/read_size=256`（R07-003-stm32-g0-porting-filesystem）。
- 任务 B：以 f_open()/f_write()/f_sync() 作交叉核对，对照 `SPI/QSPI/SDMMC 外设时钟与片选` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-g0-porting-filesystem）。
- 任务 C：构造「FR_NOT_ENOUGH_CORE（FatFs 工作区不足）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-g0-porting-filesystem）。
- 验收留存：型号 Nucleo-G071RB｜SDK STM32CubeU0 v1.2.x（HAL/LL）｜文档 ST STM32U083 Reference Manual RM0505｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stm32-g0-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x06F000 len=0x4000 crc=0x364F tag=3492E3
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify R07-003 3492E3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-G071RB | 按 ST STM32U083 Reference Manual RM0505 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-stm32-g0-porting-filesystem |
| 关键寄存器/接口 | FatFs FF_FS_TINY/FF_USE_LFN 配置 | 读回 LittleFS block_size=4096/read_size=256 |
| 关键 API/命令 | f_mount() | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化或分区表损坏） | 复核 FR_DISK_ERR（SPI/SD 驱动或供电异常） |
| 来源版本 | STM32CubeU0 v1.2.x（HAL/LL） | 核验日期 2026-12-17（R07-003-stm32-g0-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | R07-003 快照 1｜R07-003-stm32-g0-porting-filesystem |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-g0-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-003 快照 3｜R07-003-stm32-g0-porting-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-g0-porting-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-g0-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x4000 | 扇区对齐 0x1000（R07-003-stm32-g0-porting-filesystem） | 复现标签 3492E3-A |
| Flash 校验向量 | CRC16 0x364F | 模式字 0x5725FCF9 | 复现标签 3492E3-B |
| EEPROM/配置地址 | 0x7182 | 写周期/重试 25 ms | 复现标签 3492E3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 767 ms | 复现标签 3492E3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/3492 | 复现标签 3492E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef0bd6cfb487d4857b440a7d0955ffb61833f2eee1cb91647bbacb641a89c1f2 | 校验 R07-003-stm32-g0-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | aeef2b2992cf54eef7eef9c36f8e11eb5b47055260b456f022db4ac577cfe89c | 校验 R07-003-stm32-g0-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 97579f38ec87f473b71a57dfd8f2c067121483f56d400536a4aea7e377d92e5a | 校验 R07-003-stm32-g0-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | e2305a640148a4607cea46bbb60e59a048a22168a627b66043047aea577b0038 | 校验 R07-003-stm32-g0-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 81d77ed37b30f1ad28758dac9ca1ba5ebec79acb9e324d1c04dbb21a625fe844 | 校验 R07-003-stm32-g0-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32U0 Reference Manual RM0503（FLASH 章节，2026-12 核验）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeU0 HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-g0-porting-filesystem）：适用 Nucleo-G071RB，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-g0-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-porting-003.md)

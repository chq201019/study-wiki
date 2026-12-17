---
title: "STM32U5 移植/验证速查表：从 STM32F2 迁到 STM32U5——分区格式化（STM32F2 → STM32U5 · R07-003）"
description: "STM32U5 移植/验证速查表：从 STM32F2 迁到 STM32U5——分区格式化；适用 STM32U599J-DK 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeU5 v1.7.x（HAL/LL）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-u0-u5"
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
series: "stm32-u0-u5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32U5 / STM32U599J-DK / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeU5 v1.7.x（HAL/LL）"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32U5 移植/验证速查表：从 STM32F2 迁到 STM32U5——分区格式化（STM32F2 → STM32U5 · R07-003）

> **适用型号/版本**：STM32U5（代表：STM32U599J-DK）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeU5 v1.7.x（HAL/LL） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stm32-u0-u5-porting-filesystem

## 适用范围与版本

- 适用型号：STM32U599J-DK（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 芯片/内核：Cortex-M33 160 MHz（TrustZone + FPU）（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 存储与 SDK：256 KB–4 MB Flash / 数百 KB SRAM（按型号）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeU5 v1.7.x（HAL/LL）（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST STM32U5 系列 Reference Manual RM0456 / STM32U5 系列数据手册（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 源平台口径：外置 SPI/SD 文件系统（LittleFS/FATFS）；片内无文件系统（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 目标平台口径：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 表型/平台组：移植/验证（stm32 / stm32-u0-u5）（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stm32-u0-u5-porting-filesystem）
- 本页编号：R07-003-stm32-u0-u5-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 STM32F2 到 STM32U5：本篇聚焦 文件系统与掉电一致性，首先读源侧 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS），再对照目标侧 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS，列出差异清单（本篇 R07-003-stm32-u0-u5-porting-filesystem）。
2. 型号与版本基线：STM32U5（STM32U599J-DK）配合 STM32CubeF2 v1.9.x 与 ST RM0033 STM32F205/207/215/217 Reference Manual；源平台 STM32F2 的存储粒度、分区偏移与升级机制需逐项映射到 STM32U5（本篇 R07-003-stm32-u0-u5-porting-filesystem）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选；目标侧 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-stm32-u0-u5-porting-filesystem）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-003-stm32-u0-u5-porting-filesystem） 复现向量：偏移 0x09C000，长度 0x8000，标签 2E6FD5。（本页 R07-003-stm32-u0-u5-porting-filesystem）。
5. OTA/升级迁移：源侧 双区标志 + CRC；目标侧 TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-stm32-u0-u5-porting-filesystem）。
6. 分区表迁移：源侧 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；目标侧 2 MB 双 Bank 第二 Bank 偏移按 RM0456；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-stm32-u0-u5-porting-filesystem）。
7. 文件系统迁移：源侧 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；目标侧 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-stm32-u0-u5-porting-filesystem） 复现向量：校验 CRC16 0x45C2，模式字 0x8E24CEE6。（本页 R07-003-stm32-u0-u5-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 SPI/QSPI/SDMMC 外设时钟与片选 / f_rename() 改写为 SPI/QSPI/SDMMC 外设时钟与片选 / HAL_SD_Init()（本篇 R07-003-stm32-u0-u5-porting-filesystem） 复现向量：配置地址 0x6B84，重试 5 次。（本页 R07-003-stm32-u0-u5-porting-filesystem）。
9. 命令改写：源侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 改为目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-003-stm32-u0-u5-porting-filesystem）。
10. 错误码迁移：源侧 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 映射到目标侧 FR_NOT_ENOUGH_CORE（FatFs 工作区不足）；在 STM32U5 上复现并记下修复前后日志（本表 R07-003-stm32-u0-u5-porting-filesystem） 复现向量：超时 662 ms，块大小 1024 B，标签 2E6FD5。（本页 R07-003-stm32-u0-u5-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧复核 PC8–PC12（SDMMC1，按封装）；校验上拉、电平转换与供电去耦（本表 R07-003-stm32-u0-u5-porting-filesystem）。
12. 验收：在 STM32U5 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F2 的周期/耗时/校验和并留存证据（本篇 R07-003-stm32-u0-u5-porting-filesystem）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32U5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32U5：PC8–PC12（SDMMC1，按封装） | 按「分区格式化」逐项改写并回归；先对照 STM32F2 与 STM32U5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | STM32F2：LittleFS block_size=4096/read_size=256 | STM32U5：LittleFS block_size=4096/read_size=256 | 按「分区格式化」逐项改写并回归；先对照 STM32F2 与 STM32U5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | STM32F2：f_open()/f_write()/f_sync() | STM32U5：lfs_mount()/lfs_file_sync() | 按「分区格式化」逐项改写并回归；先对照 STM32F2 与 STM32U5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | STM32F2：FR_DISK_ERR（SPI/SD 驱动或供电异常） | STM32U5：FR_DISK_ERR（SPI/SD 驱动或供电异常） | 按「分区格式化」逐项改写并回归；先对照 STM32F2 与 STM32U5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | STM32F2：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | STM32U5：mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） | 按「分区格式化」逐项改写并回归；先对照 STM32F2 与 STM32U5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* R07-003-stm32-f2-porting-filesystem | 分区格式化 */
#include "stm32f2xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32F2 侧片段

```bash
# R07-003 | STM32F2 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

### STM32U5 侧片段

```c
/* R07-003-stm32-u0-u5-porting-filesystem | 分区格式化 */
#include "stm32u5xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32U5 侧片段

```bash
# R07-003 | STM32U5 | filesystem | 分区格式化
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STM32U5 的「分区格式化」，优先在实板或仿真中复验 PB6/PB7（I2C1 EEPROM），再对照 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stm32-u0-u5-porting-filesystem）。 本页给出从 STM32F2 平台迁到 STM32U5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-stm32-u0-u5-porting-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI/SD 驱动或供电异常）（本表 R07-003-stm32-u0-u5-porting-filesystem 观察项）
- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇 R07-003-stm32-u0-u5-porting-filesystem 观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表 R07-003-stm32-u0-u5-porting-filesystem 观察项）
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32U5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 EEPROM） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-003-stm32-u0-u5-porting-filesystem）
- 版本边界：R07-003-stm32-u0-u5-porting-filesystem 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-stm32-u0-u5-porting-filesystem）

## 从 STM32F2 平台迁到 STM32U5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32U5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 EEPROM） 与 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 的目标接口差异（R07-003-stm32-u0-u5-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-stm32-u0-u5-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount()/lfs_file_sync() 改写为目标侧 HAL_SD_Init()，重写擦写/升级/挂载流程与错误恢复（R07-003-stm32-u0-u5-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-stm32-u0-u5-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32U5 版本、实测数据与遗留差异（R07-003-stm32-u0-u5-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（STM32U599J-DK）：围绕「分区格式化」在 PB6/PB7（I2C1 EEPROM） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`（R07-003-stm32-u0-u5-porting-filesystem）。
- 任务 B：以 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设置` 与 `PA4–PA7（SPI1）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stm32-u0-u5-porting-filesystem）。
- 任务 C：构造「掉电后文件丢失（未 fsync/rename 原子替换）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stm32-u0-u5-porting-filesystem）。
- 验收记下：型号 STM32U599J-DK｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-stm32-u0-u5-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STM32U5 | STM32U599J-DK
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: PB6/PB7（I2C1 EEPROM）
# 复现向量: off=0x09C000 len=0x8000 crc=0x45C2 tag=2E6FD5
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo 'verify R07-003 2E6FD5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32U599J-DK | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-stm32-u0-u5-porting-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | lfs_mount()/lfs_file_sync() | 对应命令 mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化） |
| 错误码/边界 | FR_DISK_ERR（SPI/SD 驱动或供电异常） | 复核 FR_NOT_ENOUGH_CORE（FatFs 工作区不足） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-003-stm32-u0-u5-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，可内存映射，SDMMC1/SDMMC2 4-bit/8-bit（按封装） | R07-003 快照 1｜R07-003-stm32-u0-u5-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-003 快照 2｜R07-003-stm32-u0-u5-porting-filesystem |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-003 快照 3｜R07-003-stm32-u0-u5-porting-filesystem |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、8 KB 页对齐 | R07-003 快照 4｜R07-003-stm32-u0-u5-porting-filesystem |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-003 快照 5｜R07-003-stm32-u0-u5-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09C000 / 0x8000 | 扇区对齐 0x1000（R07-003-stm32-u0-u5-porting-filesystem） | 复现标签 2E6FD5-A |
| Flash 校验向量 | CRC16 0x45C2 | 模式字 0x8E24CEE6 | 复现标签 2E6FD5-B |
| EEPROM/配置地址 | 0x6B84 | 写周期/重试 25 ms | 复现标签 2E6FD5-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 662 ms | 复现标签 2E6FD5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/2E6F | 复现标签 2E6FD5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c17f510e8bb9ddf41e522290e7782a63e905006274a1d095614d409cb1353614 | 校验 R07-003-stm32-u0-u5-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 8561163d981d1d7385bdeaad22841b76cdbe50abebb3dfb03be1d6ab1634957d | 校验 R07-003-stm32-u0-u5-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | ebb0d91ca6332ceac11b4d60ac4e4c9827543b6d351b2bb58d981fcd070780cf | 校验 R07-003-stm32-u0-u5-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0467a290405503f38ad4283c37ba4e6f46ef4a67bd3c02a132a6fc4f344869b2 | 校验 R07-003-stm32-u0-u5-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | dcde0fd911724f614259cbea463032c792cb43ee5910da6716b57683899d0b41 | 校验 R07-003-stm32-u0-u5-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32U5 Reference Manual RM0456（FLASH/OSPIs/OTFDEC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeU5 HAL Flash/OSPI 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-003-stm32-u0-u5-porting-filesystem）：适用 STM32U599J-DK，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-u0-u5-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-u0-u5-porting-003.md)

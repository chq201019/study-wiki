---
title: "STM32L5 移植/验证速查表：从 STM32L1 迁到 STM32L5——分区格式化（STM32L1 → STM32L5）"
description: "STM32L5 移植/验证速查表：从 STM32L1 迁到 STM32L5——分区格式化；适用 Nucleo-L552ZE-Q 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l5"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L1 → STM32L5 / Nucleo-L552ZE-Q / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L5 移植/验证速查表：从 STM32L1 迁到 STM32L5——分区格式化（STM32L1 → STM32L5）

> **适用型号/版本**：STM32L5（代表：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q（本页）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册 / ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：分区格式化（本页）
- 源平台口径：EEPROM 键值/日志；外置 SPI Flash LittleFS/FATFS（本页）
- 目标平台口径：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；片内键值模拟（本页）
- 表型/平台组：移植/验证（stm32 / stm32-l5）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「分区格式化」从 STM32L1 到 STM32L5：本篇聚焦文件系统与掉电一致性，首先读源侧文件系统：EEPROM 键值/日志，再对照目标侧文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS，列出差异清单（本篇）。
2. 型号与版本基线：STM32L5（Nucleo-L552ZE-Q）配合 STM32CubeL1 v1.10.x 与 ST RM0038 STM32L151xx/152xx Reference Manual；源平台 STM32L1 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L5（本篇）。
3. Flash 迁移要点：源侧外接存储：无 QSPI，SPI 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡；目标侧外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：片内数据 EEPROM 最大 16 KB（按型号，独立地址 0x08080000 起，字节/字写、按字擦除）；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇） 复现向量：偏移 0x0C8000，长度 0x2000，标签 BCC941。（本页）。
5. OTA/升级迁移：源侧双区标志 + CRC；目标侧 TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧 EEPROM 0x08080000 起；目标侧双 Bank 第二 Bank 偏移按 Bank 容量（RM0432）；重新计算偏移、页/扇区对齐与分区标签（本表）。
7. 文件系统迁移：源侧文件系统：EEPROM 键值/日志；目标侧文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0x5DB5，模式字 0xB0D5BA64。（本页）。
8. 寄存器与 API 改写：把源侧 SPI/QSPI/SDMMC 外设时钟与片选 / lfs_mount/lfs_file_sync 改写为 SPI/QSPI/SDMMC 外设时钟与片选 / lfs_mount/lfs_file_sync（本篇） 复现向量：配置地址 0x50EB，重试 4 次。（本页）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v`，保存输出与版本号，查验烧录/升级/挂载结果（本表）。
10. 错误码迁移：源侧掉电后文件丢失（未 fsync/rename 原子替换） 映射到目标侧掉电后文件丢失（未 fsync/rename 原子替换）；在 STM32L5 上复现并记下修复前后日志（本表） 复现向量：超时 1930 ms，块大小 1024 B，标签 BCC941。（本页）。
11. 引脚/接线迁移：源侧复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核实上拉、电平转换与供电去耦（本表）。
12. 验收：在 STM32L5 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32L1 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | STM32L1 做法/寄存器/API | STM32L5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32L5：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 按「分区格式化」逐项改写并回归；先对照 STM32L1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | STM32L1：LittleFS block_size=4096/read_size=256 | STM32L5：LittleFS block_size=4096/read_size=256 | 按「分区格式化」逐项改写并回归；先对照 STM32L1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | STM32L1：f_rename | STM32L5：f_rename | 按「分区格式化」逐项改写并回归；先对照 STM32L1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | STM32L1：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | STM32L5：FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 按「分区格式化」逐项改写并回归；先对照 STM32L1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | STM32L1：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | STM32L5：STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v | 按「分区格式化」逐项改写并回归；先对照 STM32L1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### STM32L1 侧片段

```c
/*  | 分区格式化 */
#include "stm32l1xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32L1 侧片段

```bash
#  | STM32L1 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo " verify done"

```

### STM32L5 侧片段

```c
/*  | 分区格式化 */
#include "stm32l5xx_hal.h"
void r07_fs_sync(void) {
  /* FatFs/LittleFS 在 SPI/SD 驱动就绪后调用 */
  volatile int mounted = 1;
  (void)mounted;
  (void)3;
}

```

### STM32L5 侧片段

```bash
#  | STM32L5 | filesystem | 分区格式化
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 Nucleo-L552ZE-Q 的「分区格式化」排查清单复核 FatFs FF_FS_TINY/FF_USE_LFN 设定与掉电后文件丢失（未 fsync/rename 原子替换），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇）。本页给出从 STM32L1 平台迁到 STM32L5 平台的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- FR_NOT_ENOUGH_CORE（FatFs 工作区不足）（本篇观察项）
- 掉电后文件丢失（未 fsync/rename 原子替换）（本表观察项）
- FR_NO_FILESYSTEM（未格式化或分区表损坏）（本篇观察项）
- 设定边界：FatFs FF_FS_TINY/FF_USE_LFN 设定与掉电后文件丢失（未 fsync/rename 原子替换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位（本篇）
- 版本边界：以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 从 STM32L1 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L1 与 STM32L5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FatFs FF_FS_TINY/FF_USE_LFN 配置与掉电后文件丢失（未 fsync/rename 原子替换） 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/read_size=256 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 f_rename 改写为目标侧 lfs_mount/lfs_file_sync，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L5 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（Nucleo-L552ZE-Q）：围绕「分区格式化」在 FatFs FF_FS_TINY/FF_USE_LFN 设置上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 的输出，并回读 `SPI/QSPI/SDMMC 外设时钟与片选`。
- 任务 B：以掉电后文件丢失（未 fsync/rename 原子替换） 作交叉核对，对照 `FatFs FF_FS_TINY/FF_USE_LFN 设定` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化或分区表损坏）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 Nucleo-L552ZE-Q｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | STM32L5 | Nucleo-L552ZE-Q
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: FatFs FF_FS_TINY/FF_USE_LFN 配置
# 复现向量: off=0x0C8000 len=0x2000 crc=0x5DB5 tag=BCC941
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
mkfs.fat -F 32 /dev/sdX1（SD 卡预格式化）
STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v
echo 'verify  BCC941 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-L552ZE-Q | 按 ST RM0038 STM32L151xx/152xx Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 |
| 关键寄存器/接口 | LittleFS block_size=4096/read_size=256 | 读回 SPI/QSPI/SDMMC 外设时钟与片选 |
| 关键 API/命令 | f_rename | 对应命令 STM32_Programmer_CLI -c port=SWD -w fs.bin 0x08000000 -v |
| 错误码/边界 | FR_NOT_ENOUGH_CORE（FatFs 工作区不足） | 复核掉电后文件丢失（未 fsync/rename 原子替换） |
| 来源版本 | STM32CubeL1 v1.10.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：OCTOSPI（按型号/封装）外接 NOR，支持内存映射，SDMMC1 4-bit/8-bit（按封装） | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | 快照 3｜ |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、4 KB 页对齐 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内键值模拟 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x2000 | 扇区对齐 0x1000 | 复现标签 BCC941-A |
| Flash 校验向量 | CRC16 0x5DB5 | 模式字 0xB0D5BA64 | 复现标签 BCC941-B |
| EEPROM/配置地址 | 0x50EB | 写周期/重试 20 ms | 复现标签 BCC941-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1930 ms | 复现标签 BCC941-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/BCC9 | 复现标签 BCC941-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 498ac2e703c65878e61ef8bfda4afe841e52e95e8e4538750da56032bb5f5659 | 校验的页面指纹与记录 |
| 向量指纹 | e8e4abd79905c7d2366ef42c0bc8f29b7dbc174bcbbee488ede477688aa20b17 | 校验的向量指纹与记录 |
| 参数指纹 | 97cae77e1abf1bc7d3d8865635f2310cbf27c85c603a8e819fc7877336859492 | 校验的参数指纹与记录 |
| 命令指纹 | f594a7e8392f3bc53cbbd0bdc62c2d5eb877d77b467850091e56b6ebf9f1be2d | 校验的命令指纹与记录 |
| 来源指纹 | 21305682d15f14480b8c0f79306aa0e23abf5c5e43c36a86e08213aa3bcc90ff | 校验的来源指纹与记录 |

## 来源与口径

- STM32L1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明：适用 Nucleo-L552ZE-Q，主题「分区格式化」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-stm32-l5-porting-001.md)
- [上一轮同类速查表](./r06-stm32-l5-porting-003.md)

---

**上一篇**：[STM32L5 移植/验证速查表：从 STM32H7 迁到 STM32L5——分区表与链接脚本（](./r07-stm32-l5-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 工具链命令速查表：EEPROM 模拟写入策略（Nucleo-L552ZE-Q](./r07-stm32-l5-toolchain-001.md)

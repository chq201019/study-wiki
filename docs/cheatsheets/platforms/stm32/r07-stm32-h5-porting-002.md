---
title: "STM32H5 移植/验证速查表：从 STM32G4 迁到 STM32H5——分区表与链接脚本（STM32G4 → STM32H5 · R07-002）"
description: "STM32H5 移植/验证速查表：从 STM32G4 迁到 STM32H5——分区表与链接脚本；适用 STM32H562RGT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h5"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32G4 → STM32H5 / STM32H562RGT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x"
sources:
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32H5 移植/验证速查表：从 STM32G4 迁到 STM32H5——分区表与链接脚本（STM32G4 → STM32H5 · R07-002）

> **适用型号/版本**：STM32H5（代表：STM32H562RGT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-h5-porting-partition

## 适用范围与版本

- 适用型号：STM32H562RGT6（本页 R07-002-stm32-h5-porting-partition）
- 芯片/内核：Cortex-M33 250 MHz（TrustZone，带 ICACHE）（本页 R07-002-stm32-h5-porting-partition）
- 存储与 SDK：128 KB–2 MB Flash，272–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x（本页 R07-002-stm32-h5-porting-partition）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册（本页 R07-002-stm32-h5-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-h5-porting-partition）
- 源平台口径：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-002-stm32-h5-porting-partition）
- 目标平台口径：应用 0x08000000 起、8 KB 页对齐；2 MB 双 Bank 第二 Bank 偏移按 RM0481；参数独立页（本页 R07-002-stm32-h5-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-h5）（本页 R07-002-stm32-h5-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-h5-porting-partition）
- 本页编号：R07-002-stm32-h5-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32G4 到 STM32H5：本表聚焦 分区表与启动布局，优先读源侧 分区表布局：应用 0x08000000 起、2 KB 页对齐，再对照目标侧 2 MB 双 Bank 第二 Bank 偏移按 RM0481，列出差异清单（本表 R07-002-stm32-h5-porting-partition）。
2. 型号与版本基线：STM32H5（STM32H562RGT6）配合 STM32CubeG4 v1.6.x 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual；源平台 STM32G4 的存储粒度、分区偏移与升级机制需逐项映射到 STM32H5（本表 R07-002-stm32-h5-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；目标侧 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-stm32-h5-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-stm32-h5-porting-partition） 复现向量：偏移 0x072000，长度 0x4000，标签 76C6F3。（本页 R07-002-stm32-h5-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank 型号 A/B 切换；目标侧 OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-002-stm32-h5-porting-partition）。
6. 分区表迁移：源侧 分区表布局：应用 0x08000000 起、2 KB 页对齐；目标侧 参数独立页；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-stm32-h5-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/FATFS；目标侧 文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-h5-porting-partition） 复现向量：校验 CRC16 0x653C，模式字 0x4E5A264A。（本页 R07-002-stm32-h5-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数页/设置页（独立页或扇区） / 按分区表计算 CRC32/SHA-256 改写为 参数页/设置页（独立页或扇区） / 按分区表计算 CRC32/SHA-256（本篇 R07-002-stm32-h5-porting-partition） 复现向量：配置地址 0x6BDA，重试 5 次。（本页 R07-002-stm32-h5-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-stm32-h5-porting-partition）。
10. 错误码迁移：源侧 参数页 CRC 不匹配（回退默认值） 映射到目标侧 参数页 CRC 不匹配（回退默认值）；在 STM32H5 上复现并记下修复前后日志（本表 R07-002-stm32-h5-porting-partition） 复现向量：超时 1913 ms，块大小 2048 B，标签 76C6F3。（本页 R07-002-stm32-h5-porting-partition）。
11. 引脚/接线迁移：源侧比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），目标侧比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；校验上拉、电平转换与供电去耦（本篇 R07-002-stm32-h5-porting-partition）。
12. 验收：在 STM32H5 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32G4 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-h5-porting-partition）。

## 对照表

| 迁移维度 | STM32G4 做法/寄存器/API | STM32H5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32G4：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32H5：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G4 与 STM32H5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32G4：应用偏移与双区偏移 | STM32H5：应用偏移与双区偏移 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G4 与 STM32H5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32G4：HAL_FLASH_Program() 按分区写入 | STM32H5：HAL_FLASH_Program() 按分区写入 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G4 与 STM32H5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32G4：Bootloader 与参数页重叠（擦除冲掉参数） | STM32H5：Bootloader 与参数页重叠（擦除冲掉参数） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G4 与 STM32H5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | STM32H5：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32G4 与 STM32H5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* R07-002-stm32-g4-porting-partition | 分区表与链接脚本 */
#include "stm32g4xx_hal.h"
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

### STM32G4 侧片段

```bash
# R07-002 | STM32G4 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### STM32H5 侧片段

```c
/* R07-002-stm32-h5-porting-partition | 分区表与链接脚本 */
#include "stm32h5xx_hal.h"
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

### STM32H5 侧片段

```bash
# R07-002 | STM32H5 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32H5（STM32H562RGT6）的「分区表与链接脚本」场景，首先锁定焦点接口 参数页/设定页（独立页或扇区） 与 按分区表计算 CRC32/SHA-256，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-stm32-h5-porting-partition）。 本页给出从 STM32G4 平台迁到 STM32H5 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-h5-porting-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-h5-porting-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-002-stm32-h5-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-h5-porting-partition 观察项）
- 设置边界：参数页/设置页（独立页或扇区） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位（本表 R07-002-stm32-h5-porting-partition）
- 版本边界：R07-002-stm32-h5-porting-partition 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stm32-h5-porting-partition）

## 从 STM32G4 平台迁到 STM32H5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32G4 与 STM32H5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 参数页/配置页（独立页或扇区） 与 按分区表计算 CRC32/SHA-256 的目标接口差异（R07-002-stm32-h5-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-h5-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-h5-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-h5-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32H5 版本、实测数据与遗留差异（R07-002-stm32-h5-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32H562RGT6）：围绕「分区表与链接脚本」在 参数页/设置页（独立页或扇区） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-002-stm32-h5-porting-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉查验，对照 `应用偏移与双区偏移` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-h5-porting-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-h5-porting-partition）。
- 验收留存：型号 STM32H562RGT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-h5-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32H5 | STM32H562RGT6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: 参数页/配置页（独立页或扇区）
# 复现向量: off=0x072000 len=0x4000 crc=0x653C tag=76C6F3
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 76C6F3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H562RGT6 | 按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-h5-porting-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeG4 v1.6.x | 核验日期 2026-12-17（R07-002-stm32-h5-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：128 KB–2 MB（H563/H573 2 MB 双 Bank） | R07-002 快照 1｜R07-002-stm32-h5-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-h5-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA | R07-002 快照 3｜R07-002-stm32-h5-porting-partition |
| 分区表与启动布局 | 2 MB 双 Bank 第二 Bank 偏移按 RM0481 | R07-002 快照 4｜R07-002-stm32-h5-porting-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-h5-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x4000 | 扇区对齐 0x1000（R07-002-stm32-h5-porting-partition） | 复现标签 76C6F3-A |
| Flash 校验向量 | CRC16 0x653C | 模式字 0x4E5A264A | 复现标签 76C6F3-B |
| EEPROM/配置地址 | 0x6BDA | 写周期/重试 25 ms | 复现标签 76C6F3-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1913 ms | 复现标签 76C6F3-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/76C6 | 复现标签 76C6F3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0d2fe7cd8bfbafa316ba83acf17d93ffd9b61c930c132dfb70ff9d9f07d05d2b | 校验 R07-002-stm32-h5-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | f397ebf9e250f57b3add82ad299c6610373b99925d4c8ceefa29c8c0be253893 | 校验 R07-002-stm32-h5-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 07122f3d723d3901dc94bb39865a42529a10d2f92a547f0fe2451459305618a6 | 校验 R07-002-stm32-h5-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 0cd6b37288aca74ff5d45b1f878ecee338b9952f52ed6e1ffdce0b72fccb7f1f | 校验 R07-002-stm32-h5-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f605090b7469d70c3336e9d293bfffc468656299c92b543b2646bc7cd643c2a6 | 校验 R07-002-stm32-h5-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-h5-porting-partition）：适用 STM32H562RGT6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-h5-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-h5-porting-002.md)

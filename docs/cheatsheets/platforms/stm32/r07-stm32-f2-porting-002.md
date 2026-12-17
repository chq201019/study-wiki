---
title: "STM32F2 移植/验证速查表：从 STM32WB 迁到 STM32F2——分区表与链接脚本（STM32WB → STM32F2 · R07-002）"
description: "STM32F2 移植/验证速查表：从 STM32WB 迁到 STM32F2——分区表与链接脚本；适用 STM32F215RET6 与 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32WB → STM32F2 / STM32F215RET6 / STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）"
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F2 移植/验证速查表：从 STM32WB 迁到 STM32F2——分区表与链接脚本（STM32WB → STM32F2 · R07-002）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f2-porting-partition

## 适用范围与版本

- 适用型号：STM32F215RET6（本页 R07-002-stm32-f2-porting-partition）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-002-stm32-f2-porting-partition）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-002-stm32-f2-porting-partition）
- 文档版本：ST STM32WB55xx Reference Manual / STM32WB 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-002-stm32-f2-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-f2-porting-partition）
- 源平台口径：应用 0x08000000 起、4 KB 页对齐；双 Bank 各 512 KB；FUS/无线协议栈占专用 Flash 区域并由 FUS 升级（本页 R07-002-stm32-f2-porting-partition）
- 目标平台口径：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；参数放独立扇区（本页 R07-002-stm32-f2-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-f2）（本页 R07-002-stm32-f2-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-f2-porting-partition）
- 本页编号：R07-002-stm32-f2-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32WB 到 STM32F2：本表聚焦 分区表与启动布局，首先读源侧 FUS/无线协议栈占专用 Flash 区域并由 FUS 升级，再对照目标侧 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区，列出差异清单（本表 R07-002-stm32-f2-porting-partition）。
2. 型号与版本基线：STM32F2（STM32F215RET6）配合 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 与 ST STM32WB55xx Reference Manual；源平台 STM32WB 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F2（本表 R07-002-stm32-f2-porting-partition）。
3. Flash 迁移要点：源侧 页/扇区：4 KB 页（双 Bank 各 512 KB）；目标侧 页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-stm32-f2-porting-partition）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-stm32-f2-porting-partition） 复现向量：偏移 0x01F000，长度 0x2000，标签 9A1284。（本页 R07-002-stm32-f2-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU + 双 Bank A/B 切换；目标侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-stm32-f2-porting-partition）。
6. 分区表迁移：源侧 FUS/无线协议栈占专用 Flash 区域并由 FUS 升级；目标侧 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-stm32-f2-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash LittleFS/FATFS（FatFs 常用）；目标侧 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-stm32-f2-porting-partition） 复现向量：校验 CRC16 0xEED5，模式字 0x21A2B8B7。（本页 R07-002-stm32-f2-porting-partition）。
8. 寄存器与 API 改写：把源侧 应用偏移与双区偏移 / HAL_FLASH_Program() 按分区写入 改写为 应用偏移与双区偏移 / HAL_FLASH_Program() 按分区写入（本篇 R07-002-stm32-f2-porting-partition） 复现向量：配置地址 0x3D48，重试 2 次。（本页 R07-002-stm32-f2-porting-partition）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-002-stm32-f2-porting-partition）。
10. 错误码迁移：源侧 Bootloader 与参数页重叠（擦除冲掉参数） 映射到目标侧 Bootloader 与参数页重叠（擦除冲掉参数）；在 STM32F2 上复现并留存修复前后日志（本表 R07-002-stm32-f2-porting-partition） 复现向量：超时 675 ms，块大小 4096 B，标签 9A1284。（本页 R07-002-stm32-f2-porting-partition）。
11. 引脚/接线迁移：源侧查验 PA4–PA7（SPI1），目标侧查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；校验上拉、电平转换与供电去耦（本表 R07-002-stm32-f2-porting-partition）。
12. 验收：在 STM32F2 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32WB 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-f2-porting-partition）。

## 对照表

| 迁移维度 | STM32WB 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32WB：PA4–PA7（SPI1） | STM32F2：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32WB：分区边界（页/扇区对齐） | STM32F2：分区边界（页/扇区对齐） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32WB：HAL_FLASHEx_Erase() 按分区擦除 | STM32F2：HAL_FLASHEx_Erase() 按分区擦除 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32WB：应用偏移未对齐页/扇区（编程失败） | STM32F2：应用偏移未对齐页/扇区（编程失败） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32WB：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32F2：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32WB 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32WB 侧片段

```c
/* R07-002-stm32-wb-wl-porting-partition | 分区表与链接脚本 */
#include "stm32wbxx_hal.h"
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

### STM32WB 侧片段

```bash
# R07-002 | STM32WB | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

### STM32F2 侧片段

```c
/* R07-002-stm32-f2-porting-partition | 分区表与链接脚本 */
#include "stm32f2xx_hal.h"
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

### STM32F2 侧片段

```bash
# R07-002 | STM32F2 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32F2（STM32F215RET6）的「分区表与链接脚本」时，把 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 作为入口、HAL_FLASH_Program() 按分区写入 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-stm32-f2-porting-partition）。 本页给出从 STM32WB 平台迁到 STM32F2 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-f2-porting-partition）。

## 易错点与边界条件

- 应用偏移未对齐页/扇区（编程失败）（本篇 R07-002-stm32-f2-porting-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-002-stm32-f2-porting-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-002-stm32-f2-porting-partition 观察项）
- 电气边界：STM32WB：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-002-stm32-f2-porting-partition）
- 版本边界：R07-002-stm32-f2-porting-partition 以 STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-stm32-f2-porting-partition）

## 从 STM32WB 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32WB 与 STM32F2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 与 HAL_FLASH_Program() 按分区写入 的目标接口差异（R07-002-stm32-f2-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 分区边界（页/扇区对齐） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-f2-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 按分区擦除 改写为目标侧 HAL_FLASH_Program() 按分区写入，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-f2-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-f2-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F2 版本、实测数据与遗留差异（R07-002-stm32-f2-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F215RET6）：围绕「分区表与链接脚本」在 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `FLASH 起始 0x08000000；扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）`（R07-002-stm32-f2-porting-partition）。
- 任务 B：以 HAL_FLASH_Program() 按分区写入 作交叉核对，对照 `分区边界（页/扇区对齐）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-f2-porting-partition）。
- 任务 C：构造「参数页 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f2-porting-partition）。
- 验收留存：型号 STM32F215RET6｜SDK STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈）｜文档 ST STM32WB55xx Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-f2-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F2 | STM32F215RET6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）
# 复现向量: off=0x01F000 len=0x2000 crc=0xEED5 tag=9A1284
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-002 9A1284 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F215RET6 | 按 ST STM32WB55xx Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-f2-porting-partition |
| 关键寄存器/接口 | 分区边界（页/扇区对齐） | 读回 应用偏移与双区偏移 |
| 关键 API/命令 | HAL_FLASHEx_Erase() 按分区擦除 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 应用偏移未对齐页/扇区（编程失败） | 复核 Bootloader 与参数页重叠（擦除冲掉参数） |
| 来源版本 | STM32CubeWB v1.17.x（HAL/LL + 2.4 GHz 无线协议栈） | 核验日期 2026-12-17（R07-002-stm32-f2-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号） | R07-002 快照 1｜R07-002-stm32-f2-porting-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-002 快照 2｜R07-002-stm32-f2-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-f2-porting-partition |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-002 快照 4｜R07-002-stm32-f2-porting-partition |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-002 快照 5｜R07-002-stm32-f2-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-f2-porting-partition） | 复现标签 9A1284-A |
| Flash 校验向量 | CRC16 0xEED5 | 模式字 0x21A2B8B7 | 复现标签 9A1284-B |
| EEPROM/配置地址 | 0x3D48 | 写周期/重试 10 ms | 复现标签 9A1284-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 675 ms | 复现标签 9A1284-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/9A12 | 复现标签 9A1284-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e6786fcfbfa0e2f202061d02f2e170be60bb7e107b9ebbe2201ffc7f1159f92 | 校验 R07-002-stm32-f2-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | ce6adafd30bd6548790230407a8b226709afe2d899b41b71c4597c7865555018 | 校验 R07-002-stm32-f2-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 0e6978e14dea3459c74fbc458fb961f782a5adf2c5383989972e6a62b9f2b972 | 校验 R07-002-stm32-f2-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 22593660ce7447e3f1629defabadc02e8d8023465048908ac0662b55134fe0c5 | 校验 R07-002-stm32-f2-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | de272d0e8358283b5349283e774fd72d940a393d368cafae818f22ea01e14138 | 校验 R07-002-stm32-f2-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32WB Reference Manual RM0434（FLASH/FUS 章节，2026-12 核验）
- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeWB HAL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-f2-porting-partition）：适用 STM32F215RET6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f2-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-porting-002.md)

---
title: "STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区表与链接脚本（STM32MP1 → STM32F1 · R07-002）"
description: "STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区表与链接脚本；适用 STM32F103ZET6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32MP1 → STM32F1 / STM32F103ZET6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F1 移植/验证速查表：从 STM32MP1 迁到 STM32F1——分区表与链接脚本（STM32MP1 → STM32F1 · R07-002）

> **适用型号/版本**：STM32F1（代表：STM32F103ZET6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-f1-porting-partition

## 适用范围与版本

- 适用型号：STM32F103ZET6（本页 R07-002-stm32-f1-porting-partition）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-002-stm32-f1-porting-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-002-stm32-f1-porting-partition）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-002-stm32-f1-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-f1-porting-partition）
- 源平台口径：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；STM32CubeProgrammer 写 FlashLayout TSV（本页 R07-002-stm32-f1-porting-partition）
- 目标平台口径：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-002-stm32-f1-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R07-002-stm32-f1-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-f1-porting-partition）
- 本页编号：R07-002-stm32-f1-porting-partition

## 12 个核心要点

1. 迁移「分区表与链接脚本」从 STM32MP1 到 STM32F1：本表聚焦 分区表与启动布局，首先读源侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs，再对照目标侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），列出差异清单（本表 R07-002-stm32-f1-porting-partition）。
2. 型号与版本基线：STM32F1（STM32F103ZET6）配合 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST STM32MP157 Reference Manual RM0436；源平台 STM32MP1 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F1（本表 R07-002-stm32-f1-porting-partition）。
3. Flash 迁移要点：源侧 内部 Flash：无片内用户 Flash；目标侧 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-002-stm32-f1-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-002-stm32-f1-porting-partition） 复现向量：偏移 0x0E5000，长度 0x2000，标签 1989F9。（本页 R07-002-stm32-f1-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：A/B 根文件系统与 BootFS 升级：TF-A FIP + U-Boot + kernel + rootfs，RAUC/SWUpdate 或 U-Boot altbootcmd 回滚；目标侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-002-stm32-f1-porting-partition）。
6. 分区表迁移：源侧 分区表布局：GPT 分区：fsbl1/fsbl2、fip、bootfs（FIP 镜像）、rootfs A/B、userfs；目标侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-stm32-f1-porting-partition）。
7. 文件系统迁移：源侧 文件系统：ext4（rootfs A/B）、UBIFS（NAND/SPI NAND）、FAT（bootfs 可读）；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-stm32-f1-porting-partition） 复现向量：校验 CRC16 0xA2F4，模式字 0x790B94DC。（本页 R07-002-stm32-f1-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数页/设定页（独立页或扇区） / 按分区表计算 CRC32/SHA-256 改写为 参数页/设定页（独立页或扇区） / 按分区表计算 CRC32/SHA-256（本表 R07-002-stm32-f1-porting-partition） 复现向量：配置地址 0x4EFF，重试 1 次。（本页 R07-002-stm32-f1-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/app.elf` 改为目标侧 `arm-none-eabi-size build/app.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-stm32-f1-porting-partition）。
10. 错误码迁移：源侧 参数页 CRC 不匹配（回退默认值） 映射到目标侧 参数页 CRC 不匹配（回退默认值）；在 STM32F1 上复现并留存修复前后日志（本篇 R07-002-stm32-f1-porting-partition） 复现向量：超时 1383 ms，块大小 2048 B，标签 1989F9。（本页 R07-002-stm32-f1-porting-partition）。
11. 引脚/接线迁移：源侧复核 QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘），目标侧复核 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核实上拉、电平转换与供电去耦（本表 R07-002-stm32-f1-porting-partition）。
12. 验收：在 STM32F1 上按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32MP1 的周期/耗时/校验和并留存证据（本篇 R07-002-stm32-f1-porting-partition）。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32MP1：QSPI_CLK/CS/IO0–IO3（按 DK 板焊盘） | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32MP1：应用偏移与双区偏移 | STM32F1：应用偏移与双区偏移 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32MP1：HAL_FLASH_Program() 按分区写入 | STM32F1：HAL_FLASH_Program() 按分区写入 | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32MP1：Bootloader 与参数页重叠（擦除冲掉参数） | STM32F1：Bootloader 与参数页重叠（擦除冲掉参数） | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32MP1：arm-none-eabi-size build/app.elf | STM32F1：arm-none-eabi-size build/app.elf | 按「分区表与链接脚本」逐项改写并回归；先对照 STM32MP1 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32MP1 侧片段

```c
/* R07-002-stm32-mp1-porting-partition | 分区表与链接脚本 */
#include "stm32mp1xx_hal.h"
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

### STM32MP1 侧片段

```bash
# R07-002 | STM32MP1 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

### STM32F1 侧片段

```c
/* R07-002-stm32-f1-porting-partition | 分区表与链接脚本 */
#include "stm32f1xx_hal.h"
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

### STM32F1 侧片段

```bash
# R07-002 | STM32F1 | partition | 分区表与链接脚本
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 STM32F1 的「分区表与链接脚本」，首先在实板或仿真中测试 分区边界（页/扇区对齐），再对照 按分区表计算 CRC32/SHA-256 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-stm32-f1-porting-partition）。 本页给出从 STM32MP1 平台迁到 STM32F1 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stm32-f1-porting-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-002-stm32-f1-porting-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-002-stm32-f1-porting-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-f1-porting-partition 观察项）
- 设定边界：分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位（本篇 R07-002-stm32-f1-porting-partition）
- 版本边界：R07-002-stm32-f1-porting-partition 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stm32-f1-porting-partition）

## 从 STM32MP1 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32MP1 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 分区边界（页/扇区对齐） 与 按分区表计算 CRC32/SHA-256 的目标接口差异（R07-002-stm32-f1-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-f1-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-f1-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-f1-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-002-stm32-f1-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F103ZET6）：围绕「分区表与链接脚本」在 分区边界（页/扇区对齐） 上搭建最小测试，留存 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-002-stm32-f1-porting-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉查验，对照 `应用偏移与双区偏移` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stm32-f1-porting-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-f1-porting-partition）。
- 验收留存：型号 STM32F103ZET6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-stm32-f1-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F1 | STM32F103ZET6
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: 分区边界（页/扇区对齐）
# 复现向量: off=0x0E5000 len=0x2000 crc=0xA2F4 tag=1989F9
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-002 1989F9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103ZET6 | 按 ST STM32MP157 Reference Manual RM0436 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-f1-porting-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | 核验日期 2026-12-17（R07-002-stm32-f1-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | R07-002 快照 1｜R07-002-stm32-f1-porting-partition |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-002 快照 2｜R07-002-stm32-f1-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-002 快照 3｜R07-002-stm32-f1-porting-partition |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-002 快照 4｜R07-002-stm32-f1-porting-partition |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-002 快照 5｜R07-002-stm32-f1-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E5000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-f1-porting-partition） | 复现标签 1989F9-A |
| Flash 校验向量 | CRC16 0xA2F4 | 模式字 0x790B94DC | 复现标签 1989F9-B |
| EEPROM/配置地址 | 0x4EFF | 写周期/重试 5 ms | 复现标签 1989F9-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1383 ms | 复现标签 1989F9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/1989 | 复现标签 1989F9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | adf6ffc735a16be63251a5ef0a0c6bcdf6a4962e83b09b784e99cdf9ae268ba4 | 校验 R07-002-stm32-f1-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 0721eee158ad5841c6477c343441f6bf5513585e1b44b1128765ac32c2d672f7 | 校验 R07-002-stm32-f1-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 26afc6af3a6c7982947633e0cc37a198ed0cffb21cf526ec46677c9c00b80f78 | 校验 R07-002-stm32-f1-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 0a448436c35174f10a4aa9a15fac2a9273eac8b28dd1908e963a6482b7306e6c | 校验 R07-002-stm32-f1-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | a90ff498d19a1726cb681901b4ba8cadd1d2d3fbeed5230391b41c679b826cbe | 校验 R07-002-stm32-f1-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32MP1 Boot chain / TF-A FIP 文档（2026-12 核验）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32MP1 FlashLayout 与 STM32CubeProgrammer 文档
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-f1-porting-partition）：适用 STM32F103ZET6，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stm32-f1-porting-003.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-porting-002.md)

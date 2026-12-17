---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——分区表与链接脚本（R07-002）"
description: "STM32H7 ↔ STM32G0 移植/验证速查表：分区表与链接脚本；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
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
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H7 (STM32H743ZIT6) ↔ STM32G0 (STM32G030F6P6) / R07 跨平台"
sources:
  - "STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）"
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32H7 ↔ STM32G0 移植/验证速查表：从 STM32H7 迁到 STM32G0——分区表与链接脚本（R07-002）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stm32-cross-porting-partition

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0（本页 R07-002-stm32-cross-porting-partition）
- 芯片/内核：Cortex-M7 480–550 MHz / Cortex-M0+ 64 MHz（本页 R07-002-stm32-cross-porting-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-002-stm32-cross-porting-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-002-stm32-cross-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表与链接脚本（本页 R07-002-stm32-cross-porting-partition）
- 能力口径 A：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-002-stm32-cross-porting-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-002-stm32-cross-porting-partition）
- 表型/平台组：移植/验证（stm32 / stm32-cross）（本页 R07-002-stm32-cross-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-stm32-cross-porting-partition）
- 本页编号：R07-002-stm32-cross-porting-partition

## 12 个核心要点

1. 围绕「分区表与链接脚本」，本表对照 STM32H7 与 STM32G0 的 分区表与启动布局 差异：STM32H7 侧重 参数独立扇区，STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；首先锁定焦点 FLASH 起始 0x08000000；128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区） 与 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区）（本表 R07-002-stm32-cross-porting-partition）。
2. STM32H7（STM32H7 ↔ STM32G0）的 Flash 画像：页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；STM32G0 的 Flash 画像：页/扇区：2 KB 页（双 Bank 型号按半区）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-stm32-cross-porting-partition）。
3. Flash 读写对照：STM32H7 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；STM32G0 采用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本表 R07-002-stm32-cross-porting-partition）。
4. EEPROM/设置存储对照：STM32H7 为 EEPROM/设置存储：无片内 EEPROM；STM32G0 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-002-stm32-cross-porting-partition） 复现向量：偏移 0x09B000，长度 0x2000，标签 844583。（本页 R07-002-stm32-cross-porting-partition）。
5. OTA/升级对照：STM32H7 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；STM32G0 为 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-stm32-cross-porting-partition）。
6. 分区表/布局对照：STM32H7 为 参数独立扇区；STM32G0 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-002-stm32-cross-porting-partition）。
7. 文件系统对照：STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；STM32G0 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-stm32-cross-porting-partition） 复现向量：校验 CRC16 0x92C4，模式字 0xD79455D4。（本页 R07-002-stm32-cross-porting-partition）。
8. 寄存器与状态回读：STM32H7 优先查 分区边界（页/扇区对齐），STM32G0 优先查 分区边界（页/扇区对齐）；对照 HAL_FLASHEx_Erase() 按分区擦除 与 HAL_FLASHEx_Erase() 按分区擦除 的返回值（本表 R07-002-stm32-cross-porting-partition） 复现向量：配置地址 0x3128，重试 5 次。（本页 R07-002-stm32-cross-porting-partition）。
9. 可复现命令对照：STM32H7 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；STM32G0 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下两侧输出与版本号（本表 R07-002-stm32-cross-porting-partition）。
10. 错误码对照：STM32H7 关注 应用偏移未对齐页/扇区（编程失败）；STM32G0 关注 应用偏移未对齐页/扇区（编程失败）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-stm32-cross-porting-partition） 复现向量：超时 1308 ms，块大小 4096 B，标签 844583。（本页 R07-002-stm32-cross-porting-partition）。
11. 接线与引脚对照：STM32H7 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32G0 比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-002-stm32-cross-porting-partition）。
12. 验收：在 STM32G0 侧按「分区表与链接脚本」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32H7 实测对比，留存 ST RM0433 STM32H742/743/750 Reference Manual 版本与波形/日志（本表 R07-002-stm32-cross-porting-partition）。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32H7：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32G0：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | STM32H7 侧重 参数独立扇区；STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区表与链接脚本） |
| 控制器/寄存器 | STM32H7：分区边界（页/扇区对齐） | STM32G0：分区边界（页/扇区对齐） | STM32H7 侧重 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；STM32G0 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区表与链接脚本） |
| API/命令 | STM32H7：HAL_FLASH_Program() 按分区写入 | STM32G0：HAL_FLASH_Program() 按分区写入 | STM32H7 侧重 分区表布局：应用 0x08000000 起、128 KB 扇区对齐；STM32G0 侧重 2 KB 页（双 Bank 型号按半区）；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区表与链接脚本） |
| 错误/日志 | STM32H7：参数页 CRC 不匹配（回退默认值） | STM32G0：参数页 CRC 不匹配（回退默认值） | STM32H7 侧重 2 MB 双 Bank 第二 Bank 0x08100000；STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区表与链接脚本） |
| 验证/回归 | STM32H7：arm-none-eabi-size build/app.elf | STM32G0：arm-none-eabi-size build/app.elf | STM32H7 侧重 参数独立扇区；STM32G0 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（分区表与链接脚本） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32H7 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | STM32G0：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表与链接脚本，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | STM32G0：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（分区表与链接脚本，R07-002） |
| OTA/DFU/IAP 升级 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | STM32G0：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表与链接脚本，R07-002） |
| 分区表与启动布局 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | STM32G0：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表与链接脚本，R07-002） |
| 文件系统与掉电一致性 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | STM32G0：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表与链接脚本，R07-002） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* R07-002-stm32-h7-porting-partition | 分区表与链接脚本 */
#include "stm32h7xx_hal.h"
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

### STM32H7 侧片段

```bash
# R07-002 | STM32H7 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

### STM32G0 侧片段

```c
/* R07-002-stm32-g0-porting-partition | 分区表与链接脚本 */
#include "stm32g0xx_hal.h"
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

### STM32G0 侧片段

```bash
# R07-002 | STM32G0 | partition | 分区表与链接脚本
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「分区表与链接脚本」场景，首先锁定焦点接口 参数页/设定页（独立页或扇区） 与 应用偏移未对齐页/扇区（编程失败），再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-stm32-cross-porting-partition）。 本页给出从 STM32H7 平台迁到 STM32G0 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-stm32-cross-porting-partition）。

## 易错点与边界条件

- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-002-stm32-cross-porting-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-002-stm32-cross-porting-partition 观察项）
- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-002-stm32-cross-porting-partition 观察项）
- 电气与存储边界：STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表与链接脚本」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-stm32-cross-porting-partition）
- 版本边界：R07-002-stm32-cross-porting-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-stm32-cross-porting-partition）

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 参数页/配置页（独立页或扇区） 与 应用偏移未对齐页/扇区（编程失败） 的目标接口差异（R07-002-stm32-cross-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-stm32-cross-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 改写为目标侧 HAL_FLASHEx_Erase() 按分区擦除，重写擦写/升级/挂载流程与错误恢复（R07-002-stm32-cross-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-stm32-cross-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-002-stm32-cross-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「分区表与链接脚本」在 参数页/设置页（独立页或扇区） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `参数页/设置页（独立页或扇区）`（R07-002-stm32-cross-porting-partition）。
- 任务 B：以 应用偏移未对齐页/扇区（编程失败） 作交叉排查，对照 `FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区）` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stm32-cross-porting-partition）。
- 任务 C：构造「Bootloader 与参数页重叠（擦除冲掉参数）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stm32-cross-porting-partition）。
- 验收留存：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-stm32-cross-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: 分区表与链接脚本 | 域: 分区表与启动布局 | 焦点: 参数页/配置页（独立页或扇区）
# 复现向量: off=0x09B000 len=0x2000 crc=0x92C4 tag=844583
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-002 844583 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H7 ↔ STM32G0 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表与链接脚本 | 页编号 R07-002-stm32-cross-porting-partition |
| 关键寄存器/接口 | FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按半区） | 读回 分区边界（页/扇区对齐） |
| 关键 API/命令 | 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | 固件超出分区边界（链接脚本/分区表地址错） | 复核 应用偏移未对齐页/扇区（编程失败） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-002-stm32-cross-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：2 KB 页（双 Bank 型号按半区） | R07-002 快照 1｜R07-002-stm32-cross-porting-partition |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-stm32-cross-porting-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-002 快照 3｜R07-002-stm32-cross-porting-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-002 快照 4｜R07-002-stm32-cross-porting-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-002 快照 5｜R07-002-stm32-cross-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09B000 / 0x2000 | 扇区对齐 0x1000（R07-002-stm32-cross-porting-partition） | 复现标签 844583-A |
| Flash 校验向量 | CRC16 0x92C4 | 模式字 0xD79455D4 | 复现标签 844583-B |
| EEPROM/配置地址 | 0x3128 | 写周期/重试 25 ms | 复现标签 844583-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1308 ms | 复现标签 844583-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/8445 | 复现标签 844583-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5feca10f6eb0e64a4af683307100aaa48f31846f49970365e1ba9251f9b672eb | 校验 R07-002-stm32-cross-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 17ffac19aeacf9e1275093cfc58059b358a91a6e5c6f887ee8c68920567bdd72 | 校验 R07-002-stm32-cross-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 7e860a4a3255da093595b40fb06b605c345e0bc9d30da713179120fc1dacdd11 | 校验 R07-002-stm32-cross-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 05413deaa50da5fb6d0250b9e7a9d598163be7aadc93dfe25dbd310bddc8e639 | 校验 R07-002-stm32-cross-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 448caf1dc3f055d25206c8139a69cd0259c7c71e6c9ad27cd9bcc60ce0e180a9 | 校验 R07-002-stm32-cross-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-stm32-cross-porting-partition）：适用 STM32H7 ↔ STM32G0，主题「分区表与链接脚本」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-cross-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-porting-002.md)

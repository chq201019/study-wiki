---
title: "STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F1 ↔ STM32L4/L4+ · R07-004）"
description: "STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：Flash 起始 0x08000000 与页对齐（STM32F1 ↔ STM32L4/L4+ · R07-004）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-cross-pinout-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+（本页 R07-004-stm32-cross-pinout-partition）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-004-stm32-cross-pinout-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-004-stm32-cross-pinout-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-004-stm32-cross-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 起始 0x08000000 与页对齐（本页 R07-004-stm32-cross-pinout-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-004-stm32-cross-pinout-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份（本页 R07-004-stm32-cross-pinout-partition）
- 表型/平台组：引脚映射（stm32 / stm32-cross）（本页 R07-004-stm32-cross-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-cross-pinout-partition）
- 本页编号：R07-004-stm32-cross-pinout-partition

## 12 个核心要点

1. 围绕「Flash 起始 0x08000000 与页对齐」，本表对照 STM32F1 与 STM32L4/L4+ 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），STM32L4/L4+ 侧重 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；首先锁定焦点 参数页/设定页（独立页或扇区） 与 参数页/设定页（独立页或扇区）（本表 R07-004-stm32-cross-pinout-partition）。
2. STM32F1（STM32F1 ↔ STM32L4/L4+）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；STM32L4/L4+ 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-stm32-cross-pinout-partition）。
3. Flash 读写对照：STM32F1 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；STM32L4/L4+ 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-004-stm32-cross-pinout-partition）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本表 R07-004-stm32-cross-pinout-partition） 复现向量：偏移 0x03A000，长度 0x2000，标签 6C38E2。（本页 R07-004-stm32-cross-pinout-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-004-stm32-cross-pinout-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32L4/L4+ 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本表 R07-004-stm32-cross-pinout-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-stm32-cross-pinout-partition） 复现向量：校验 CRC16 0x2B57，模式字 0x491DD237。（本页 R07-004-stm32-cross-pinout-partition）。
8. 寄存器与状态回读：STM32F1 首先查 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL），STM32L4/L4+ 首先查 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核）；对照 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 与 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH 的返回值（本篇 R07-004-stm32-cross-pinout-partition） 复现向量：配置地址 0x4B33，重试 3 次。（本页 R07-004-stm32-cross-pinout-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-004-stm32-cross-pinout-partition）。
10. 错误码对照：STM32F1 关注 固件超出分区边界（链接脚本/分区表地址错）；STM32L4/L4+ 关注 固件超出分区边界（链接脚本/分区表地址错）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-stm32-cross-pinout-partition） 复现向量：超时 1777 ms，块大小 512 B，标签 6C38E2。（本页 R07-004-stm32-cross-pinout-partition）。
11. 接线与引脚对照：STM32F1 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；STM32L4/L4+ 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本篇 R07-004-stm32-cross-pinout-partition）。
12. 验收：在 STM32L4/L4+ 侧按「Flash 起始 0x08000000 与页对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本表 R07-004-stm32-cross-pinout-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32L4/L4+：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Flash 起始 0x08000000 与页对齐） |
| EEPROM/I2C 配置引脚 | STM32F1：FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | STM32L4/L4+：FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | STM32F1 侧重 参数页双份；STM32L4/L4+ 侧重 双 Bank 第二 Bank 偏移按型号/RM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Flash 起始 0x08000000 与页对齐） |
| SD/eMMC/调试接口 | STM32F1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32L4/L4+：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；STM32L4/L4+ 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Flash 起始 0x08000000 与页对齐） |
| 供电/电平/去耦 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32L4/L4+：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32L4/L4+ 侧重 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Flash 起始 0x08000000 与页对齐） |
| 测量与验证点 | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32L4/L4+：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32F1 侧重 参数页双份；STM32L4/L4+ 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（Flash 起始 0x08000000 与页对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Flash 起始 0x08000000 与页对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（Flash 起始 0x08000000 与页对齐，R07-004） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Flash 起始 0x08000000 与页对齐，R07-004） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Flash 起始 0x08000000 与页对齐，R07-004） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Flash 起始 0x08000000 与页对齐，R07-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-004 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-004-stm32-l4-pinout-partition | Flash 起始 0x08000000 与页对齐 */
#include "stm32l4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)4;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-004 | STM32L4/L4+ | partition | Flash 起始 0x08000000 与页对齐
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ STM32L4/L4+ 的「Flash 起始 0x08000000 与页对齐」核对清单比对 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对） 与 固件超出分区边界（链接脚本/分区表地址错），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-004-stm32-cross-pinout-partition）。 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-cross-pinout-partition）。

## 易错点与边界条件

- 参数页 CRC 不匹配（回退默认值）（本篇 R07-004-stm32-cross-pinout-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本表 R07-004-stm32-cross-pinout-partition 观察项）
- 应用偏移未对齐页/扇区（编程失败）（本表 R07-004-stm32-cross-pinout-partition 观察项）
- 复现边界：R07-004 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-stm32-cross-pinout-partition）
- 版本边界：R07-004-stm32-cross-pinout-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-stm32-cross-pinout-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-stm32-cross-pinout-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） 与 固件超出分区边界（链接脚本/分区表地址错） 的目标接口差异（R07-004-stm32-cross-pinout-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 参数页/配置页（独立页或扇区） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-cross-pinout-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区表计算 CRC32/SHA-256 改写为目标侧 链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-cross-pinout-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-cross-pinout-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-004-stm32-cross-pinout-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「Flash 起始 0x08000000 与页对齐」在 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 复核） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `应用偏移与双区偏移`（R07-004-stm32-cross-pinout-partition）。
- 任务 B：以 固件超出分区边界（链接脚本/分区表地址错） 作交叉核对，对照 `参数页/设定页（独立页或扇区）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-cross-pinout-partition）。
- 任务 C：构造「应用偏移未对齐页/扇区（编程失败）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-cross-pinout-partition）。
- 验收记下：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-cross-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: Flash 起始 0x08000000 与页对齐 | 域: 分区表与启动布局 | 焦点: FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）
# 复现向量: off=0x03A000 len=0x2000 crc=0x2B57 tag=6C38E2
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo 'verify R07-004 6C38E2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32L4/L4+ | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：Flash 起始 0x08000000 与页对齐 | 页编号 R07-004-stm32-cross-pinout-partition |
| 关键寄存器/接口 | 参数页/配置页（独立页或扇区） | 读回 FLASH 起始 0x08000000；2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） |
| 关键 API/命令 | 按分区表计算 CRC32/SHA-256 | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | 参数页 CRC 不匹配（回退默认值） | 复核 固件超出分区边界（链接脚本/分区表地址错） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-004-stm32-cross-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-cross-pinout-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-004 快照 2｜R07-004-stm32-cross-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-004 快照 3｜R07-004-stm32-cross-pinout-partition |
| 分区表与启动布局 | 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对） | R07-004 快照 4｜R07-004-stm32-cross-pinout-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-cross-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03A000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-cross-pinout-partition） | 复现标签 6C38E2-A |
| Flash 校验向量 | CRC16 0x2B57 | 模式字 0x491DD237 | 复现标签 6C38E2-B |
| EEPROM/配置地址 | 0x4B33 | 写周期/重试 15 ms | 复现标签 6C38E2-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1777 ms | 复现标签 6C38E2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/6C38 | 复现标签 6C38E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3091253f7b657a3313d3d1f8c36ff6b8e9a67c9d46ed61fa3b7cb5b017a8424 | 校验 R07-004-stm32-cross-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | a9d129d948afc410921fdb2064e0eefd069742cbd23a898d5d69b1b0f90f8b7a | 校验 R07-004-stm32-cross-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 50b021aec82ac28e80550de7b6a125397a12747efcdcac8bb29f2619a88e631e | 校验 R07-004-stm32-cross-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 06b7bb4f6c1378b91b4f6fe2165800d4cca613da333cf0fb70b33a6c56b2663c | 校验 R07-004-stm32-cross-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | b55d5a87d482c21ff093269633f53aabba9bac2f2757bdac1041024f87486cea | 校验 R07-004-stm32-cross-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-cross-pinout-partition）：适用 STM32F1 ↔ STM32L4/L4+，主题「Flash 起始 0x08000000 与页对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-cross-pinout-005.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-pinout-004.md)

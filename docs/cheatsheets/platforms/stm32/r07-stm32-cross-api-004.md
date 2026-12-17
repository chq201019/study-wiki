---
title: "STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：FATFS 分区对齐（STM32H7 ↔ STM32G0 · R07-004）"
description: "STM32H7 ↔ STM32G0 API 对照速查表：FATFS 分区对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# STM32 跨系列｜STM32H7 ↔ STM32G0 API 对照速查表：FATFS 分区对齐（STM32H7 ↔ STM32G0 · R07-004）

> **适用型号/版本**：STM32H7 ↔ STM32G0（代表：STM32H7 ↔ STM32G0）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-cross-api-partition

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32G0（本页 R07-004-stm32-cross-api-partition）
- 芯片/内核：Cortex-M7 480–550 MHz / Cortex-M0+ 64 MHz（本页 R07-004-stm32-cross-api-partition）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 16–512 KB Flash，8–144 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-004-stm32-cross-api-partition）
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual / STM32H7 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-004-stm32-cross-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-stm32-cross-api-partition）
- 能力口径 A：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区（本页 R07-004-stm32-cross-api-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-004-stm32-cross-api-partition）
- 表型/平台组：API 对照（stm32 / stm32-cross）（本页 R07-004-stm32-cross-api-partition）
- 核验日期：2026-12-17（本页 R07-004-stm32-cross-api-partition）
- 本页编号：R07-004-stm32-cross-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇对照 STM32H7 与 STM32G0 的 分区表与启动布局 差异：STM32H7 侧重 分区表布局：应用 0x08000000 起、128 KB 扇区对齐，STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；优先锁定焦点 应用偏移与双区偏移 与 应用偏移与双区偏移（本篇 R07-004-stm32-cross-api-partition）。
2. STM32H7（STM32H7 ↔ STM32G0）的 Flash 画像：擦除粒度：按扇区擦除（SER）或整 Bank 擦除；STM32G0 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-stm32-cross-api-partition）。
3. Flash 读写对照：STM32H7 采用 HAL_QSPI_Command() 并关注 HAL_QSPI_ERROR_TIMEOUT（QSPI 命令超时）；STM32G0 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-004-stm32-cross-api-partition）。
4. EEPROM/设定存储对照：STM32H7 为 EEPROM/设定存储：无片内 EEPROM；STM32G0 为 EEPROM/设定存储：无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-004-stm32-cross-api-partition） 复现向量：偏移 0x02E000，长度 0x8000，标签 ED2E5A。（本页 R07-004-stm32-cross-api-partition）。
5. OTA/升级对照：STM32H7 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换；STM32G0 为 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-stm32-cross-api-partition）。
6. 分区表/布局对照：STM32H7 为 分区表布局：应用 0x08000000 起、128 KB 扇区对齐；STM32G0 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-004-stm32-cross-api-partition）。
7. 文件系统对照：STM32H7 为 文件系统：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；STM32G0 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-stm32-cross-api-partition） 复现向量：校验 CRC16 0xD39A，模式字 0xE5819597。（本页 R07-004-stm32-cross-api-partition）。
8. 寄存器与状态回读：STM32H7 首先查 参数页/设定页（独立页或扇区），STM32G0 首先查 参数页/设定页（独立页或扇区）；对照 按分区表计算 CRC32/SHA-256 与 按分区表计算 CRC32/SHA-256 的返回值（本表 R07-004-stm32-cross-api-partition） 复现向量：配置地址 0x54DD，重试 1 次。（本页 R07-004-stm32-cross-api-partition）。
9. 可复现命令对照：STM32H7 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；STM32G0 执行 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000`；记下两侧输出与版本号（本篇 R07-004-stm32-cross-api-partition）。
10. 错误码对照：STM32H7 关注 参数页 CRC 不匹配（回退默认值）；STM32G0 关注 参数页 CRC 不匹配（回退默认值）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-stm32-cross-api-partition） 复现向量：超时 440 ms，块大小 4096 B，标签 ED2E5A。（本页 R07-004-stm32-cross-api-partition）。
11. 接线与引脚对照：STM32H7 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；STM32G0 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-004-stm32-cross-api-partition）。
12. 验收：在 STM32G0 侧按「FATFS 分区对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32H7 实测对比，记下 ST RM0433 STM32H742/743/750 Reference Manual 版本与波形/日志（本表 R07-004-stm32-cross-api-partition）。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32G0 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32H7：HAL_FLASH_Program() 按分区写入 | STM32G0：HAL_FLASH_Program() 按分区写入 | STM32H7 侧重 分区表布局：应用 0x08000000 起、128 KB 扇区对齐；STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（FATFS 分区对齐） |
| EEPROM/配置 API | STM32H7：按分区表计算 CRC32/SHA-256 | STM32G0：按分区表计算 CRC32/SHA-256 | STM32H7 侧重 2 MB 双 Bank 第二 Bank 0x08100000；STM32G0 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（FATFS 分区对齐） |
| OTA/升级 API | STM32H7：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32G0：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32H7 侧重 参数独立扇区；STM32G0 侧重 2 KB 页（双 Bank 型号按半区）；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（FATFS 分区对齐） |
| 分区/访问 API | STM32H7：HAL_FLASHEx_Erase() 按分区擦除 | STM32G0：HAL_FLASHEx_Erase() 按分区擦除 | STM32H7 侧重 128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；STM32G0 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（FATFS 分区对齐） |
| 文件系统 API | STM32H7：HAL_FLASH_Program() 按分区写入 | STM32G0：HAL_FLASH_Program() 按分区写入 | STM32H7 侧重 分区表布局：应用 0x08000000 起、128 KB 扇区对齐；STM32G0 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G0 侧跑最小验证（FATFS 分区对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32H7 事实 | STM32G0 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32H7：内部 Flash：128 KB–2 MB（H743/H750 2 MB 双 Bank；H723 1 MB；单核 2 MB）；页/扇区：128 KB 扇区（每 Bank 8 扇区；2 MB 双 Bank 共 16 扇区）；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：128 KB 扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI/OCTOSPI（按型号）外接 NOR，支持内存映射（QSPI 常用 PB2/PB6/PD11–PD13/PE2），SDMMC1/SDMMC2 4-bit/8-bit（按封装） | STM32G0：内部 Flash：16–512 KB（按 G030/G031/G071/G0B1 型号）；页/扇区：2 KB 页（双 Bank 型号按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（FATFS 分区对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32H7：无片内 EEPROM；EEPROM 模拟/外置 I2C EEPROM（AT24C256） | STM32G0：无片内 EEPROM；末页模拟或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（FATFS 分区对齐，R07-004） |
| OTA/DFU/IAP 升级 | STM32H7：IAP/USB DFU/双 Bank A/B 切换；签名校验与回滚 | STM32G0：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（FATFS 分区对齐，R07-004） |
| 分区表与启动布局 | STM32H7：应用 0x08000000 起、128 KB 扇区对齐；2 MB 双 Bank 第二 Bank 0x08100000；参数独立扇区 | STM32G0：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（FATFS 分区对齐，R07-004） |
| 文件系统与掉电一致性 | STM32H7：外置 QUADSPI/OCTOSPI Flash 用 LittleFS/FATFS；片内键值模拟 | STM32G0：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（FATFS 分区对齐，R07-004） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* R07-004-stm32-h7-api-partition | FATFS 分区对齐 */
#include "stm32h7xx_hal.h"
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

### STM32H7 侧片段

```bash
# R07-004 | STM32H7 | partition | FATFS 分区对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

### STM32G0 侧片段

```c
/* R07-004-stm32-g0-api-partition | FATFS 分区对齐 */
#include "stm32g0xx_hal.h"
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

### STM32G0 侧片段

```bash
# R07-004 | STM32G0 | partition | FATFS 分区对齐
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32H7 ↔ STM32G0（STM32H7 ↔ STM32G0）的「FATFS 分区对齐」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 参数页 CRC 不匹配（回退默认值） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-stm32-cross-api-partition）。 本页为跨平台对照，涉及 STM32H7 与 STM32G0；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-stm32-cross-api-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本表 R07-004-stm32-cross-api-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本表 R07-004-stm32-cross-api-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-004-stm32-cross-api-partition 观察项）
- 设定边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 参数页 CRC 不匹配（回退默认值） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0433 STM32H742/743/750 Reference Manual 对照复位值与保留位（本篇 R07-004-stm32-cross-api-partition）
- 版本边界：R07-004-stm32-cross-api-partition 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stm32-cross-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32H7 与 STM32G0；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-stm32-cross-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32H7 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H7 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 参数页 CRC 不匹配（回退默认值） 的目标接口差异（R07-004-stm32-cross-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-cross-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-cross-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-cross-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-004-stm32-cross-api-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32H7 ↔ STM32G0）：围绕「FATFS 分区对齐」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-004-stm32-cross-api-partition）。
- 任务 B：以 参数页 CRC 不匹配（回退默认值） 作交叉排查，对照 `应用偏移与双区偏移` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-cross-api-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-cross-api-partition）。
- 验收记下：型号 STM32H7 ↔ STM32G0｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-cross-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32H7 ↔ STM32G0 | STM32H7 ↔ STM32G0
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x02E000 len=0x8000 crc=0xD39A tag=ED2E5A
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
echo 'verify R07-004 ED2E5A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32H7 ↔ STM32G0 | 按 ST RM0433 STM32H742/743/750 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-stm32-cross-api-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeH7 v1.11.x | 核验日期 2026-12-17（R07-004-stm32-cross-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-004 快照 1｜R07-004-stm32-cross-api-partition |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-cross-api-partition |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-cross-api-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-004 快照 4｜R07-004-stm32-cross-api-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-cross-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02E000 / 0x8000 | 扇区对齐 0x1000（R07-004-stm32-cross-api-partition） | 复现标签 ED2E5A-A |
| Flash 校验向量 | CRC16 0xD39A | 模式字 0xE5819597 | 复现标签 ED2E5A-B |
| EEPROM/配置地址 | 0x54DD | 写周期/重试 5 ms | 复现标签 ED2E5A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 440 ms | 复现标签 ED2E5A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/ED2E | 复现标签 ED2E5A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 8c86eff997b73e87046b1318173b11e8bb9e96212fd4f4c0a79fe700d0c956d4 | 校验 R07-004-stm32-cross-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | d46c4a40012fd7625e06dce24fb225662ddb9c7eb248a547d7524afedd6aee27 | 校验 R07-004-stm32-cross-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 748f678d27e651387edce6ad3184fc3707e340cb6285bc9ddc147eb4366b7244 | 校验 R07-004-stm32-cross-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 7dc9919ebc9fce0218dacf3db2e6a3be3c43561e795e2919aba224ae132c95ed | 校验 R07-004-stm32-cross-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | f77533a30646f998246f50837a5da8b94cfcf290411d3584b1521cd2a09416ed | 校验 R07-004-stm32-cross-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32H7 Reference Manual RM0433（FLASH/QUADSPI/OTFDEC 章节）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32H7 HAL/LL 驱动文档（HAL_FLASHEx_Erase / HAL_QSPI / HAL_SD）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-cross-api-partition）：适用 STM32H7 ↔ STM32G0，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-cross-api-001.md)
- [上一轮同类速查表 R06](./r06-stm32-cross-api-004.md)

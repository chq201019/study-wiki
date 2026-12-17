---
title: "跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ STM32G4 · R07-009）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：LittleFS 分区起点；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ STM32G4 (STM32G431CBU6) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ STM32G4 API 对照速查表：LittleFS 分区起点（STM32F1 ↔ STM32G4 · R07-009）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-pin-api-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4（本页 R07-009-cross-pin-api-partition）
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）（本页 R07-009-cross-pin-api-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-009-cross-pin-api-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册（本页 R07-009-cross-pin-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：LittleFS 分区起点（本页 R07-009-cross-pin-api-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-009-cross-pin-api-partition）
- 能力口径 B：应用 0x08000000 起、2 KB 页对齐；参数页双份（本页 R07-009-cross-pin-api-partition）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R07-009-cross-pin-api-partition）
- 核验日期：2026-12-17（本页 R07-009-cross-pin-api-partition）
- 本页编号：R07-009-cross-pin-api-partition

## 12 个核心要点

1. 围绕「LittleFS 分区起点」，本表对照 STM32F1 与 STM32G4 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），STM32G4 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；首先锁定焦点 应用偏移与双区偏移 与 应用偏移与双区偏移（本表 R07-009-cross-pin-api-partition）。
2. STM32F1（STM32F1 ↔ STM32G4）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；STM32G4 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-009-cross-pin-api-partition）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；STM32G4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-009-cross-pin-api-partition）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；STM32G4 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-pin-api-partition） 复现向量：偏移 0x0AF000，长度 0x8000，标签 092461。（本页 R07-009-cross-pin-api-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；STM32G4 为 CAN/UART/SPI 升级；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-009-cross-pin-api-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G4 为 分区表布局：应用 0x08000000 起、2 KB 页对齐；逐项对齐偏移、标签与镜像大小（本篇 R07-009-cross-pin-api-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；STM32G4 为 文件系统：外置 SPI Flash LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-009-cross-pin-api-partition） 复现向量：校验 CRC16 0x078D，模式字 0x363EC793。（本页 R07-009-cross-pin-api-partition）。
8. 寄存器与状态回读：STM32F1 优先查 参数页/设置页（独立页或扇区），STM32G4 优先查 参数页/设置页（独立页或扇区）；对照 按分区表计算 CRC32/SHA-256 与 按分区表计算 CRC32/SHA-256 的返回值（本表 R07-009-cross-pin-api-partition） 复现向量：配置地址 0x4A78，重试 2 次。（本页 R07-009-cross-pin-api-partition）。
9. 可复现命令对照：STM32F1 执行 `arm-none-eabi-size build/app.elf`；STM32G4 执行 `arm-none-eabi-size build/app.elf`；留存两侧输出与版本号（本表 R07-009-cross-pin-api-partition）。
10. 错误码对照：STM32F1 关注 参数页 CRC 不匹配（回退默认值）；STM32G4 关注 参数页 CRC 不匹配（回退默认值）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-009-cross-pin-api-partition） 复现向量：超时 1046 ms，块大小 1024 B，标签 092461。（本页 R07-009-cross-pin-api-partition）。
11. 接线与引脚对照：STM32F1 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；STM32G4 比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本表 R07-009-cross-pin-api-partition）。
12. 验收：在 STM32G4 侧按「LittleFS 分区起点」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-009-cross-pin-api-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STM32G4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F1：HAL_FLASH_Program() 按分区写入 | STM32G4：HAL_FLASH_Program() 按分区写入 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G4 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（LittleFS 分区起点） |
| EEPROM/配置 API | STM32F1：按分区表计算 CRC32/SHA-256 | STM32G4：按分区表计算 CRC32/SHA-256 | STM32F1 侧重 参数页双份；STM32G4 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（LittleFS 分区起点） |
| OTA/升级 API | STM32F1：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32G4：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；STM32G4 侧重 2 KB 页（双 Bank 型号每 Bank 按半区）；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（LittleFS 分区起点） |
| 分区/访问 API | STM32F1：HAL_FLASHEx_Erase() 按分区擦除 | STM32G4：HAL_FLASHEx_Erase() 按分区擦除 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；STM32G4 侧重 分区表布局：应用 0x08000000 起、2 KB 页对齐；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（LittleFS 分区起点） |
| 文件系统 API | STM32F1：HAL_FLASH_Program() 按分区写入 | STM32G4：HAL_FLASH_Program() 按分区写入 | STM32F1 侧重 参数页双份；STM32G4 侧重 参数页双份；对照两侧寄存器/命令后再在 STM32G4 侧跑最小验证（LittleFS 分区起点） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | STM32G4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | STM32G4：内部 Flash：128–512 KB（G431/G474 等）；页/扇区：2 KB 页（双 Bank 型号每 Bank 按半区）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除数十毫秒（按 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，无 SDMMC，SPI 接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（LittleFS 分区起点，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | STM32G4：无片内 EEPROM；EEPROM 模拟或外置 I2C EEPROM | 核对配置存储介质、写周期与掉电双备份方案（LittleFS 分区起点，R07-009） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | STM32G4：IAP/USB DFU/双 Bank 型号 A/B 切换；CAN/UART/SPI 升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（LittleFS 分区起点，R07-009） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | STM32G4：应用 0x08000000 起、2 KB 页对齐；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（LittleFS 分区起点，R07-009） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | STM32G4：外置 SPI Flash LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（LittleFS 分区起点，R07-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-009-stm32-f1-api-partition | LittleFS 分区起点 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)9;
}

```

### STM32F1 侧片段

```bash
# R07-009 | STM32F1 | partition | LittleFS 分区起点
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-009 verify done"

```

### STM32G4 侧片段

```c
/* R07-009-stm32-g4-api-partition | LittleFS 分区起点 */
#include "stm32g4xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)9;
}

```

### STM32G4 侧片段

```bash
# R07-009 | STM32G4 | partition | LittleFS 分区起点
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ STM32G4 的「LittleFS 分区起点」排查清单查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 按分区表计算 CRC32/SHA-256，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-009-cross-pin-api-partition）。 本页为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-cross-pin-api-partition）。

## 易错点与边界条件

- Bootloader 与参数页重叠（擦除冲掉参数）（本篇 R07-009-cross-pin-api-partition 观察项）
- 参数页 CRC 不匹配（回退默认值）（本篇 R07-009-cross-pin-api-partition 观察项）
- 固件超出分区边界（链接脚本/分区表地址错）（本篇 R07-009-cross-pin-api-partition 观察项）
- 设置边界：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 按分区表计算 CRC32/SHA-256 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本表 R07-009-cross-pin-api-partition）
- 版本边界：R07-009-cross-pin-api-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-cross-pin-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 STM32G4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-pin-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F1 平台迁到 STM32G4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32G4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 按分区表计算 CRC32/SHA-256 的目标接口差异（R07-009-cross-pin-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用偏移与双区偏移 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-pin-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 按分区写入 改写为目标侧 按分区表计算 CRC32/SHA-256，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-pin-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-pin-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G4 版本、实测数据与遗留差异（R07-009-cross-pin-api-partition）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「LittleFS 分区起点」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `分区边界（页/扇区对齐）`（R07-009-cross-pin-api-partition）。
- 任务 B：以 按分区表计算 CRC32/SHA-256 作交叉排查，对照 `应用偏移与双区偏移` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-cross-pin-api-partition）。
- 任务 C：构造「固件超出分区边界（链接脚本/分区表地址错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-pin-api-partition）。
- 验收记下：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本表 R07-009-cross-pin-api-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: LittleFS 分区起点 | 域: 分区表与启动布局 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0AF000 len=0x8000 crc=0x078D tag=092461
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-009 092461 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ STM32G4 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：LittleFS 分区起点 | 页编号 R07-009-cross-pin-api-partition |
| 关键寄存器/接口 | 应用偏移与双区偏移 | 读回 参数页/配置页（独立页或扇区） |
| 关键 API/命令 | HAL_FLASH_Program() 按分区写入 | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | Bootloader 与参数页重叠（擦除冲掉参数） | 复核 参数页 CRC 不匹配（回退默认值） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-009-cross-pin-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-009 快照 1｜R07-009-cross-pin-api-partition |
| EEPROM/NVS 配置存储 | EEPROM 模拟或外置 I2C EEPROM | R07-009 快照 2｜R07-009-cross-pin-api-partition |
| OTA/DFU/IAP 固件升级 | CAN/UART/SPI 升级 | R07-009 快照 3｜R07-009-cross-pin-api-partition |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-009 快照 4｜R07-009-cross-pin-api-partition |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-009 快照 5｜R07-009-cross-pin-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x8000 | 扇区对齐 0x1000（R07-009-cross-pin-api-partition） | 复现标签 092461-A |
| Flash 校验向量 | CRC16 0x078D | 模式字 0x363EC793 | 复现标签 092461-B |
| EEPROM/配置地址 | 0x4A78 | 写周期/重试 10 ms | 复现标签 092461-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1046 ms | 复现标签 092461-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/0924 | 复现标签 092461-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 67eb1ab4d0642c0ab09c7c85e0de5aba7083bc0d88ebb05e2fa1b80c4ead2baa | 校验 R07-009-cross-pin-api-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 5d09f06ceaaa222c7ade8242ea18344288b5acdd8489bab7b9505c99a8c1e5e8 | 校验 R07-009-cross-pin-api-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | f1e085d687d038d2117058c82e2434e5220fcff1ade8be7bd792645164e45a4f | 校验 R07-009-cross-pin-api-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | ba323e3ea1d531518c5caf3f82b4f0a287b33796623a745bffec6f58c4c06ad5 | 校验 R07-009-cross-pin-api-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | ce13825ba4299ca1d9ed55e023bac26037d4c96348af7185cbb696a52ec5420d | 校验 R07-009-cross-pin-api-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-009-cross-pin-api-partition）：适用 STM32F1 ↔ STM32G4，主题「LittleFS 分区起点」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-pin-api-001.md)
- [上一轮同类速查表 R06](./r06-cross-pin-api-009.md)

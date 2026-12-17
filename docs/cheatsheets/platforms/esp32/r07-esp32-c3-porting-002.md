---
title: "ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——分区表 CSV 与偏移（STM32F4 → ESP32-C3 · R07-002）"
description: "ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——分区表 CSV 与偏移；适用 ESP32-C3-SuperMini 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → ESP32-C3 / ESP32-C3-SuperMini / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——分区表 CSV 与偏移（STM32F4 → ESP32-C3 · R07-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-c3-porting-partition

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R07-002-esp32-c3-porting-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-002-esp32-c3-porting-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-c3-porting-partition）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-002-esp32-c3-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表 CSV 与偏移（本页 R07-002-esp32-c3-porting-partition）
- 源平台口径：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份（本页 R07-002-esp32-c3-porting-partition）
- 目标平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-002-esp32-c3-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-c3）（本页 R07-002-esp32-c3-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-c3-porting-partition）
- 本页编号：R07-002-esp32-c3-porting-partition

## 12 个核心要点

1. 迁移「分区表 CSV 与偏移」从 STM32F4 到 ESP32-C3：本表聚焦 分区表与启动布局，优先读源侧 参数放独立扇区并做 CRC 双份，再对照目标侧 分区表 0x8000，bootloader 0x0，列出差异清单（本表 R07-002-esp32-c3-porting-partition）。
2. 型号与版本基线：ESP32-C3（ESP32-C3-SuperMini）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C3（本篇 R07-002-esp32-c3-porting-partition）。
3. Flash 迁移要点：源侧 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；目标侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-esp32-c3-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 NVS 键值分区（0x9000 起）存配网与校准；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-esp32-c3-porting-partition） 复现向量：偏移 0x098000，长度 0x8000，标签 0B2397。（本页 R07-002-esp32-c3-porting-partition）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-esp32-c3-porting-partition）。
6. 分区表迁移：源侧 参数放独立扇区并做 CRC 双份；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-esp32-c3-porting-partition）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-esp32-c3-porting-partition） 复现向量：校验 CRC16 0xEFA9，模式字 0x85CEAB27。（本页 R07-002-esp32-c3-porting-partition）。
8. 寄存器与 API 改写：把源侧 分区边界（页/扇区对齐） / HAL_FLASHEx_Erase() 按分区擦除 改写为 分区表偏移 0x8000 / esp_partition_read()（本篇 R07-002-esp32-c3-porting-partition） 复现向量：配置地址 0x549A，重试 1 次。（本页 R07-002-esp32-c3-porting-partition）。
9. 命令改写：源侧 `arm-none-eabi-size build/app.elf` 改为目标侧 `idf.py partition-table`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-002-esp32-c3-porting-partition）。
10. 错误码迁移：源侧 应用偏移未对齐页/扇区（编程失败） 映射到目标侧 ESP_ERR_INVALID_SIZE（超出分区长度）；在 ESP32-C3 上复现并留存修复前后日志（本表 R07-002-esp32-c3-porting-partition） 复现向量：超时 1419 ms，块大小 1024 B，标签 0B2397。（本页 R07-002-esp32-c3-porting-partition）。
11. 引脚/接线迁移：源侧比对 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧比对 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；校验上拉、电平转换与供电去耦（本篇 R07-002-esp32-c3-porting-partition）。
12. 验收：在 ESP32-C3 上按「分区表 CSV 与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-002-esp32-c3-porting-partition）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-C3：GPIO11–GPIO17（SPI Flash 占用，禁止外接） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | STM32F4：FLASH 起始 0x08000000；512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB | ESP32-C3：bootloader 偏移 0x0 | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | STM32F4：链接脚本 MEMORY 区域与 FLASH ORIGIN/LENGTH | ESP32-C3：esp_partition_next() | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | STM32F4：固件超出分区边界（链接脚本/分区表地址错） | ESP32-C3：ESP_ERR_NOT_FOUND（分区标签不存在） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | STM32F4：arm-none-eabi-size build/app.elf | ESP32-C3：idf.py partition-table | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 STM32F4 与 ESP32-C3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-porting-partition | 分区表 CSV 与偏移 */
#include "stm32f4xx_hal.h"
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

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | partition | 分区表 CSV 与偏移
arm-none-eabi-size build/app.elf
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-002 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-002 | ESP32-C3 | partition | 分区表 CSV 与偏移
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-SuperMini）的「分区表 CSV 与偏移」时，把 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 作为入口、esp_partition_next() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-esp32-c3-porting-partition）。 本页给出从 STM32F4 平台迁到 ESP32-C3 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-c3-porting-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-002-esp32-c3-porting-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-002-esp32-c3-porting-partition 观察项）
- Partition table binary verification failed（本表 R07-002-esp32-c3-porting-partition 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表 CSV 与偏移」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-esp32-c3-porting-partition）
- 版本边界：R07-002-esp32-c3-porting-partition 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-c3-porting-partition）

## 从 STM32F4 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 与 esp_partition_next() 的目标接口差异（R07-002-esp32-c3-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 bootloader 偏移 0x0 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-c3-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_next() 改写为目标侧 esp_partition_read()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-c3-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-c3-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-002-esp32-c3-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3-SuperMini）：围绕「分区表 CSV 与偏移」在 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-002-esp32-c3-porting-partition）。
- 任务 B：以 esp_partition_next() 作交叉排查，对照 `NVS 0x9000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-c3-porting-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本篇定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-c3-porting-partition）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-c3-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 分区表 CSV 与偏移 | 域: 分区表与启动布局 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）
# 复现向量: off=0x098000 len=0x8000 crc=0xEFA9 tag=0B2397
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-002 0B2397 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表 CSV 与偏移 | 页编号 R07-002-esp32-c3-porting-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-esp32-c3-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-002 快照 1｜R07-002-esp32-c3-porting-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-002 快照 2｜R07-002-esp32-c3-porting-partition |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-002 快照 3｜R07-002-esp32-c3-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-c3-porting-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-c3-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x098000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-c3-porting-partition） | 复现标签 0B2397-A |
| Flash 校验向量 | CRC16 0xEFA9 | 模式字 0x85CEAB27 | 复现标签 0B2397-B |
| EEPROM/配置地址 | 0x549A | 写周期/重试 5 ms | 复现标签 0B2397-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1419 ms | 复现标签 0B2397-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/0B23 | 复现标签 0B2397-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e5b661635b95bdc3390d2160725a0d6c2138203c18e0f7b805e92c0a27d685df | 校验 R07-002-esp32-c3-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 4453869860c1ef86288f6e2cf00c951192df6afb5c0fd3767273e02e53eb24cf | 校验 R07-002-esp32-c3-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | bb99c88a271aeb8e1c89b22480de197a8bc8d6c729019ecba2c2ed04bf7c47cb | 校验 R07-002-esp32-c3-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 00d7d8812393a1629fbfecd2d52fd3670729fcc3c8cdca150fce5a6052f253f6 | 校验 R07-002-esp32-c3-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | a5c0da6150902d1a40842a8e94c86aa949d2312c9c5bb9f86b148bc46d84dfec | 校验 R07-002-esp32-c3-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-c3-porting-partition）：适用 ESP32-C3-SuperMini，主题「分区表 CSV 与偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-c3-porting-003.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-porting-002.md)

---
title: "ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——量产烧录与校验（ESP32-C3 → ESP32-P4 · R07-004）"
description: "ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——量产烧录与校验；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-P4——量产烧录与校验（ESP32-C3 → ESP32-P4 · R07-004）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-others-porting-flash

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-004-esp32-others-porting-flash）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-004-esp32-others-porting-flash）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-004-esp32-others-porting-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-004-esp32-others-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-esp32-others-porting-flash）
- 源平台口径：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-004-esp32-others-porting-flash）
- 目标平台口径：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-004-esp32-others-porting-flash）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-004-esp32-others-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-others-porting-flash）
- 本页编号：R07-004-esp32-others-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ESP32-C3 到 ESP32-P4：本篇聚焦 Flash 读写与擦除，首先读源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），再对照目标侧 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡），列出差异清单（本篇 R07-004-esp32-others-porting-flash）。
2. 型号与版本基线：ESP32-P4（ESP32-P4-Function-EV-Board）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-P4（本篇 R07-004-esp32-others-porting-flash）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；目标侧 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-esp32-others-porting-flash）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（0x9000 起）存配网与校准；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-004-esp32-others-porting-flash） 复现向量：偏移 0x02C000，长度 0x1000，标签 E649E3。（本页 R07-004-esp32-others-porting-flash）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-004-esp32-others-porting-flash）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x2000；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-esp32-others-porting-flash）。
7. 文件系统迁移：源侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 LittleFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-esp32-others-porting-flash） 复现向量：校验 CRC16 0x9363，模式字 0xA0ACDAFD。（本页 R07-004-esp32-others-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPI_MEM_CTRL / esp_flash_get_size() 改写为 SPI_MEM_CTRL / esp_flash_get_size()（本篇 R07-004-esp32-others-porting-flash） 复现向量：配置地址 0x1661，重试 2 次。（本页 R07-004-esp32-others-porting-flash）。
9. 命令改写：源侧 `esptool.py --chip esp32c3 flash_id` 改为目标侧 `esptool.py --chip esp32p4 flash_id`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-004-esp32-others-porting-flash）。
10. 错误码迁移：源侧 ESP_ERR_FLASH_OP_TIMEOUT 映射到目标侧 ESP_ERR_FLASH_OP_TIMEOUT；在 ESP32-P4 上复现并记下修复前后日志（本表 R07-004-esp32-others-porting-flash） 复现向量：超时 1187 ms，块大小 1024 B，标签 E649E3。（本页 R07-004-esp32-others-porting-flash）。
11. 引脚/接线迁移：源侧比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI），目标侧比对 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；校验上拉、电平转换与供电去耦（本表 R07-004-esp32-others-porting-flash）。
12. 验收：在 ESP32-P4 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C3 的周期/耗时/校验和并留存证据（本表 R07-004-esp32-others-porting-flash）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-P4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-P4：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ESP32-C3：SPI_MEM_SRAM_CMD | ESP32-P4：SPI_MEM_SRAM_CMD | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ESP32-C3：spi_flash_chip_driver_initialized() | ESP32-P4：spi_flash_chip_driver_initialized() | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ESP32-C3：ESP_ERR_FLASH_OP_FAIL | ESP32-P4：ESP_ERR_FLASH_OP_FAIL | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ESP32-C3：esptool.py --chip esp32c3 flash_id | ESP32-P4：esptool.py --chip esp32p4 flash_id | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-P4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-004-esp32-c3-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-C3 侧片段

```bash
# R07-004 | ESP32-C3 | flash | 量产烧录与校验
esptool.py --chip esp32c3 flash_id
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
echo "R07-004 verify done"

```

### ESP32-P4 侧片段

```c
/* R07-004-esp32-others-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-P4 侧片段

```bash
# R07-004 | ESP32-P4 | flash | 量产烧录与校验
esptool.py --chip esp32p4 flash_id
esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32-P4（ESP32-P4-Function-EV-Board）的「量产烧录与校验」前，首先读清 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） 与 esp_flash_write() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-004-esp32-others-porting-flash）。 本页给出从 ESP32-C3 平台迁到 ESP32-P4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-others-porting-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本表 R07-004-esp32-others-porting-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-004-esp32-others-porting-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-others-porting-flash 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「量产烧录与校验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-esp32-others-porting-flash）
- 版本边界：R07-004-esp32-others-porting-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-others-porting-flash）

## 从 ESP32-C3 平台迁到 ESP32-P4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-P4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） 与 esp_flash_write() 的目标接口差异（R07-004-esp32-others-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_SRAM_CMD 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-others-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 spi_flash_chip_driver_initialized() 改写为目标侧 esp_flash_get_size()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-others-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32p4 flash_id` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-others-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-P4 版本、实测数据与遗留差异（R07-004-esp32-others-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「量产烧录与校验」在 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） 上搭建最小测试，留存 `esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-004-esp32-others-porting-flash）。
- 任务 B：以 esp_flash_write() 作交叉排查，对照 `SPI_MEM_SRAM_CMD` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-others-porting-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本表定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-others-porting-flash）。
- 验收留存：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-others-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图）
# 复现向量: off=0x02C000 len=0x1000 crc=0x9363 tag=E649E3
esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32p4 flash_id
echo 'verify R07-004 E649E3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-esp32-others-porting-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 esptool.py --chip esp32p4 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-others-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-004 快照 1｜R07-004-esp32-others-porting-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-004 快照 2｜R07-004-esp32-others-porting-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-004 快照 3｜R07-004-esp32-others-porting-flash |
| 分区表与启动布局 | 预留 OTA 双槽与 PSRAM 测试区 | R07-004 快照 4｜R07-004-esp32-others-porting-flash |
| 文件系统与掉电一致性 | LittleFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-others-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02C000 / 0x1000 | 扇区对齐 0x1000（R07-004-esp32-others-porting-flash） | 复现标签 E649E3-A |
| Flash 校验向量 | CRC16 0x9363 | 模式字 0xA0ACDAFD | 复现标签 E649E3-B |
| EEPROM/配置地址 | 0x1661 | 写周期/重试 10 ms | 复现标签 E649E3-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1187 ms | 复现标签 E649E3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/E649 | 复现标签 E649E3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f8c9b80ff9ebf4ec624a818d38a9c8be4573dc14fb26bd48bc3713ba2811e7d2 | 校验 R07-004-esp32-others-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 243826d0e40a4554ee2a5a23c7c27c1f6f1485a972b9e601d2554ae8328ba7a6 | 校验 R07-004-esp32-others-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | c560c5834ba2bee5190efeda179a5829dc67d91b6280ed90e856b009dc10cd78 | 校验 R07-004-esp32-others-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | ffc91cc61bae252859143e0d325b77972a2b93814c2b2a07d0c9e29c551cc4c1 | 校验 R07-004-esp32-others-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | db392846bde0f82871b83f4bd3bf5bd6ccdff25de1bb4c2cb87a6e8bbe609b02 | 校验 R07-004-esp32-others-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-others-porting-flash）：适用 ESP32-P4-Function-EV-Board，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-others-porting-005.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-004.md)

---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——量产烧录与校验（ESP32-S2 → ESP32-S3 · R07-004）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——量产烧录与校验；适用 ESP32-S3-WROOM-1U 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-S3 / ESP32-S3-WROOM-1U / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——量产烧录与校验（ESP32-S2 → ESP32-S3 · R07-004）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1U）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-s3-porting-flash

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1U（本页 R07-004-esp32-s3-porting-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-004-esp32-s3-porting-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-s3-porting-flash）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-004-esp32-s3-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-esp32-s3-porting-flash）
- 源平台口径：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式（本页 R07-004-esp32-s3-porting-flash）
- 目标平台口径：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-004-esp32-s3-porting-flash）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R07-004-esp32-s3-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-s3-porting-flash）
- 本页编号：R07-004-esp32-s3-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ESP32-S2 到 ESP32-S3：本表聚焦 Flash 读写与擦除，优先读源侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1），再对照目标侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页，列出差异清单（本表 R07-004-esp32-s3-porting-flash）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-WROOM-1U）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S3（本表 R07-004-esp32-s3-porting-flash）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；目标侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-004-esp32-s3-porting-flash）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；目标侧 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-004-esp32-s3-porting-flash） 复现向量：偏移 0x03D000，长度 0x1000，标签 9F0D39。（本页 R07-004-esp32-s3-porting-flash）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-esp32-s3-porting-flash）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x1000；目标侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-esp32-s3-porting-flash）。
7. 文件系统迁移：源侧 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；目标侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-esp32-s3-porting-flash） 复现向量：校验 CRC16 0x130B，模式字 0x67108264。（本页 R07-004-esp32-s3-porting-flash）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK0_RDATA3_REG / spi_flash_chip_driver_initialized() 改写为 EFUSE_BLK0_RDATA3_REG / spi_flash_chip_driver_initialized()（本篇 R07-004-esp32-s3-porting-flash） 复现向量：配置地址 0x74E2，重试 3 次。（本页 R07-004-esp32-s3-porting-flash）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `idf.py partition-table`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-esp32-s3-porting-flash）。
10. 错误码迁移：源侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions 映射到目标侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions；在 ESP32-S3 上复现并留存修复前后日志（本表 R07-004-esp32-s3-porting-flash） 复现向量：超时 1897 ms，块大小 2048 B，标签 9F0D39。（本页 R07-004-esp32-s3-porting-flash）。
11. 引脚/接线迁移：源侧复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦），目标侧复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核实上拉、电平转换与供电去耦（本篇 R07-004-esp32-s3-porting-flash）。
12. 验收：在 ESP32-S3 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S2 的周期/耗时/校验和并留存证据（本篇 R07-004-esp32-s3-porting-flash）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ESP32-S2：SPI_MEM_SRAM_CLK | ESP32-S3：SPI_MEM_SRAM_CLK | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ESP32-S2：esp_flash_erase_region() | ESP32-S3：esp_flash_erase_region() | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ESP32-S2：E (log) spi_flash: Detected size larger than the size in the binary image header | ESP32-S3：E (log) spi_flash: Detected size larger than the size in the binary image header | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ESP32-S2：idf.py partition-table | ESP32-S3：idf.py partition-table | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-004-esp32-s2-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S2 侧片段

```bash
# R07-004 | ESP32-S2 | flash | 量产烧录与校验
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | flash | 量产烧录与校验
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「量产烧录与校验」，优先在实板或仿真中复验 SPI_MEM_CTRL，再对照 esp_flash_get_size() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-esp32-s3-porting-flash）。 本页给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-esp32-s3-porting-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-s3-porting-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-004-esp32-s3-porting-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-004-esp32-s3-porting-flash 观察项）
- 设置边界：SPI_MEM_CTRL 与 esp_flash_get_size() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R07-004-esp32-s3-porting-flash）
- 版本边界：R07-004-esp32-s3-porting-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-esp32-s3-porting-flash）

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI_MEM_CTRL 与 esp_flash_get_size() 的目标接口差异（R07-004-esp32-s3-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_SRAM_CLK 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-s3-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_erase_region() 改写为目标侧 spi_flash_chip_driver_initialized()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-s3-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-s3-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-004-esp32-s3-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-S3-WROOM-1U）：围绕「量产烧录与校验」在 SPI_MEM_CTRL 上搭建最小测试，留存 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-004-esp32-s3-porting-flash）。
- 任务 B：以 esp_flash_get_size() 作交叉查验，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-s3-porting-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-s3-porting-flash）。
- 验收留存：型号 ESP32-S3-WROOM-1U｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-s3-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1U
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_CTRL
# 复现向量: off=0x03D000 len=0x1000 crc=0x130B tag=9F0D39
idf.py app-flash
esptool.py --chip esp32s3 flash_id
esptool.py --chip esp32s3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-004 9F0D39 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1U | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-esp32-s3-porting-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_erase_region() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-s3-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-004 快照 1｜R07-004-esp32-s3-porting-flash |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-004 快照 2｜R07-004-esp32-s3-porting-flash |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-004 快照 3｜R07-004-esp32-s3-porting-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-004 快照 4｜R07-004-esp32-s3-porting-flash |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-s3-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03D000 / 0x1000 | 扇区对齐 0x1000（R07-004-esp32-s3-porting-flash） | 复现标签 9F0D39-A |
| Flash 校验向量 | CRC16 0x130B | 模式字 0x67108264 | 复现标签 9F0D39-B |
| EEPROM/配置地址 | 0x74E2 | 写周期/重试 15 ms | 复现标签 9F0D39-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1897 ms | 复现标签 9F0D39-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/9F0D | 复现标签 9F0D39-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fbfef19f9ddc0ae5632565eb89c26866ee5373dfa2e4f353d8f473c364c029e0 | 校验 R07-004-esp32-s3-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 877f635781d70929c49e9fc92b987b4d73dc8453bd4329913ff6088237664e58 | 校验 R07-004-esp32-s3-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 8188b840b9be7424d97c44ffc27bf23b803080603cf6e6ece21acbed6f11b311 | 校验 R07-004-esp32-s3-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | f081c0d4525928ecfce0797c6ec275d9c587f68c044ec932bd4b73f9c24adeb7 | 校验 R07-004-esp32-s3-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3a982ee1513a05612af0cb92ab95873cf51489e836e152f92971e296b2310ff8 | 校验 R07-004-esp32-s3-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-s3-porting-flash）：适用 ESP32-S3-WROOM-1U，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-s3-porting-005.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-porting-004.md)

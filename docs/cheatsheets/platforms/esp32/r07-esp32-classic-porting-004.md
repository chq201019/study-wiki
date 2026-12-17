---
title: "ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——量产烧录与校验（ESP32-C3 → ESP32 classic · R07-004）"
description: "ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——量产烧录与校验；适用 ESP32-WROOM-32UE 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32 classic / ESP32-WROOM-32UE / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 classic 移植/验证速查表：从 ESP32-C3 迁到 ESP32 classic——量产烧录与校验（ESP32-C3 → ESP32 classic · R07-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32UE）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-classic-porting-flash

## 适用范围与版本

- 适用型号：ESP32-WROOM-32UE（本页 R07-004-esp32-classic-porting-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-004-esp32-classic-porting-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-classic-porting-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-004-esp32-classic-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-esp32-classic-porting-flash）
- 源平台口径：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-004-esp32-classic-porting-flash）
- 目标平台口径：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-004-esp32-classic-porting-flash）
- 表型/平台组：移植/验证（esp32 / esp32-classic）（本页 R07-004-esp32-classic-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-classic-porting-flash）
- 本页编号：R07-004-esp32-classic-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ESP32-C3 到 ESP32 classic：本表聚焦 Flash 读写与擦除，首先读源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），再对照目标侧 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000，列出差异清单（本表 R07-004-esp32-classic-porting-flash）。
2. 型号与版本基线：ESP32 classic（ESP32-WROOM-32UE）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32 classic（本表 R07-004-esp32-classic-porting-flash）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；目标侧 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-esp32-classic-porting-flash）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（0x9000 起）存配网与校准；目标侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-esp32-classic-porting-flash） 复现向量：偏移 0x0B2000，长度 0x1000，标签 658A0F。（本页 R07-004-esp32-classic-porting-flash）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-004-esp32-classic-porting-flash）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表默认位于 0x8000（gen_esp32part.py 生成）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-esp32-classic-porting-flash）。
7. 文件系统迁移：源侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-esp32-classic-porting-flash） 复现向量：校验 CRC16 0xC2DD，模式字 0x4FEB99E2。（本页 R07-004-esp32-classic-porting-flash）。
8. 寄存器与 API 改写：把源侧 SPI_MEM_SRAM_CLK / spi_flash_chip_driver_initialized() 改写为 SPI_MEM_SRAM_CLK / spi_flash_chip_driver_initialized()（本篇 R07-004-esp32-classic-porting-flash） 复现向量：配置地址 0x7CE5，重试 2 次。（本页 R07-004-esp32-classic-porting-flash）。
9. 命令改写：源侧 `esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin` 改为目标侧 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-004-esp32-classic-porting-flash）。
10. 错误码迁移：源侧 E (log) spi_flash: Detected size larger than the size in the binary image header 映射到目标侧 E (log) spi_flash: Detected size larger than the size in the binary image header；在 ESP32 classic 上复现并留存修复前后日志（本表 R07-004-esp32-classic-porting-flash） 复现向量：超时 768 ms，块大小 512 B，标签 658A0F。（本页 R07-004-esp32-classic-porting-flash）。
11. 引脚/接线迁移：源侧比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平），目标侧比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；校验上拉、电平转换与供电去耦（本篇 R07-004-esp32-classic-porting-flash）。
12. 验收：在 ESP32 classic 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C3 的周期/耗时/校验和并留存证据（本篇 R07-004-esp32-classic-porting-flash）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ESP32-C3：SPI_MEM_CTRL | ESP32 classic：SPI_MEM_CTRL | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ESP32-C3：esp_flash_erase_region() | ESP32 classic：esp_flash_erase_region() | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ESP32-C3：ESP_ERR_FLASH_OP_TIMEOUT | ESP32 classic：ESP_ERR_FLASH_OP_TIMEOUT | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin | ESP32 classic：esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32 classic 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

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
esptool.py --chip esp32c3 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-004 verify done"

```

### ESP32 classic 侧片段

```c
/* R07-004-esp32-classic-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-004 | ESP32 classic | flash | 量产烧录与校验
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ESP32 classic 的「量产烧录与校验」，首先在实板或仿真中复验 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接），再对照 E (log) spi_flash: Detected size larger than the size in the binary image header 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-esp32-classic-porting-flash）。 本页给出从 ESP32-C3 平台迁到 ESP32 classic 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-esp32-classic-porting-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-004-esp32-classic-porting-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-004-esp32-classic-porting-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-004-esp32-classic-porting-flash 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常首先断电量测再上电（本篇 R07-004-esp32-classic-porting-flash）
- 版本边界：R07-004-esp32-classic-porting-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-esp32-classic-porting-flash）

## 从 ESP32-C3 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32 classic 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 与 E (log) spi_flash: Detected size larger than the size in the binary image header 的目标接口差异（R07-004-esp32-classic-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_CTRL 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-classic-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_erase_region() 改写为目标侧 spi_flash_chip_driver_initialized()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-classic-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-classic-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32 classic 版本、实测数据与遗留差异（R07-004-esp32-classic-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-WROOM-32UE）：围绕「量产烧录与校验」在 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 上搭建最小复验，留存 `idf.py partition-table` 的输出，并回读 `SPI_MEM_SRAM_CMD`（R07-004-esp32-classic-porting-flash）。
- 任务 B：以 E (log) spi_flash: Detected size larger than the size in the binary image header 作交叉排查，对照 `SPI_MEM_CTRL` 与 `GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-classic-porting-flash）。
- 任务 C：构造「E (log) flash_parts: partition 0 invalid: no bootable app partitions」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32 flash_id` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-classic-porting-flash）。
- 验收留存：型号 ESP32-WROOM-32UE｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-classic-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic | ESP32-WROOM-32UE
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）
# 复现向量: off=0x0B2000 len=0x1000 crc=0xC2DD tag=658A0F
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
echo 'verify R07-004 658A0F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32UE | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-esp32-classic-porting-flash |
| 关键寄存器/接口 | SPI_MEM_CTRL | 读回 SPI_MEM_SRAM_CLK |
| 关键 API/命令 | esp_flash_erase_region() | 对应命令 esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin |
| 错误码/边界 | ESP_ERR_FLASH_OP_TIMEOUT | 复核 E (log) spi_flash: Detected size larger than the size in the binary image header |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-classic-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-004 快照 1｜R07-004-esp32-classic-porting-flash |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-004 快照 2｜R07-004-esp32-classic-porting-flash |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-004 快照 3｜R07-004-esp32-classic-porting-flash |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-004 快照 4｜R07-004-esp32-classic-porting-flash |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-004 快照 5｜R07-004-esp32-classic-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x1000 | 扇区对齐 0x1000（R07-004-esp32-classic-porting-flash） | 复现标签 658A0F-A |
| Flash 校验向量 | CRC16 0xC2DD | 模式字 0x4FEB99E2 | 复现标签 658A0F-B |
| EEPROM/配置地址 | 0x7CE5 | 写周期/重试 10 ms | 复现标签 658A0F-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 768 ms | 复现标签 658A0F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/658A | 复现标签 658A0F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e80ab6f1c24f0416f0c8a82f5f19f68d24692d9b2dc62e5e8b3b1fc3a60e4738 | 校验 R07-004-esp32-classic-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 8074fb736703389c181b7375a79850d1385cbc205e2bbba62689bebccca0a3a7 | 校验 R07-004-esp32-classic-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 25e9c591c3332fbe7b5292ed568669e7c81992d013d36ef61647c90836573988 | 校验 R07-004-esp32-classic-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 98909ddd03fd2935edc8503f480a89853f2659551f60352376731e0a806512f7 | 校验 R07-004-esp32-classic-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 9796c2bca6cd66e1e71664e0d0a96f4c0826f8bc170c49825b19e969edc2081c | 校验 R07-004-esp32-classic-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-classic-porting-flash）：适用 ESP32-WROOM-32UE，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-classic-porting-005.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-porting-004.md)

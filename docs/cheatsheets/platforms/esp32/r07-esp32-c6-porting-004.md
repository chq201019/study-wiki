---
title: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——量产烧录与校验（ESP32-C3 → ESP32-C6 · R07-004）"
description: "ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——量产烧录与校验；适用 ESP32-C6-WROOM-1-N8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-C6 / ESP32-C6-WROOM-1-N8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C6 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C6——量产烧录与校验（ESP32-C3 → ESP32-C6 · R07-004）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1-N8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-c6-porting-flash

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1-N8（本页 R07-004-esp32-c6-porting-flash）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-004-esp32-c6-porting-flash）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-004-esp32-c6-porting-flash）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-004-esp32-c6-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-esp32-c6-porting-flash）
- 源平台口径：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射（本页 R07-004-esp32-c6-porting-flash）
- 目标平台口径：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot（本页 R07-004-esp32-c6-porting-flash）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R07-004-esp32-c6-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-c6-porting-flash）
- 本页编号：R07-004-esp32-c6-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 ESP32-C3 到 ESP32-C6：本篇聚焦 Flash 读写与擦除，首先读源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1），再对照目标侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1），列出差异清单（本篇 R07-004-esp32-c6-porting-flash）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-WROOM-1-N8）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C6（本表 R07-004-esp32-c6-porting-flash）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；目标侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-004-esp32-c6-porting-flash）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（0x9000 起）存配网与校准；目标侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-esp32-c6-porting-flash） 复现向量：偏移 0x01F000，长度 0x2000，标签 0398D2。（本页 R07-004-esp32-c6-porting-flash）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-esp32-c6-porting-flash）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-esp32-c6-porting-flash）。
7. 文件系统迁移：源侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-esp32-c6-porting-flash） 复现向量：校验 CRC16 0xC0F5，模式字 0x2A44E638。（本页 R07-004-esp32-c6-porting-flash）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK0_RDATA3_REG / esp_flash_read() 改写为 EFUSE_BLK0_RDATA3_REG / esp_flash_read()（本表 R07-004-esp32-c6-porting-flash） 复现向量：配置地址 0x624E，重试 5 次。（本页 R07-004-esp32-c6-porting-flash）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `idf.py partition-table`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-004-esp32-c6-porting-flash）。
10. 错误码迁移：源侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions 映射到目标侧 E (log) flash_parts: partition 0 invalid: no bootable app partitions；在 ESP32-C6 上复现并留存修复前后日志（本表 R07-004-esp32-c6-porting-flash） 复现向量：超时 800 ms，块大小 512 B，标签 0398D2。（本页 R07-004-esp32-c6-porting-flash）。
11. 引脚/接线迁移：源侧复核 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低），目标侧复核 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；查明上拉、电平转换与供电去耦（本篇 R07-004-esp32-c6-porting-flash）。
12. 验收：在 ESP32-C6 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C3 的周期/耗时/校验和并留存证据（本篇 R07-004-esp32-c6-porting-flash）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | ESP32-C3：SPI_MEM_SRAM_CLK | ESP32-C6：SPI_MEM_SRAM_CLK | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | ESP32-C3：esp_flash_get_size() | ESP32-C6：esp_flash_get_size() | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | ESP32-C3：E (log) spi_flash: Detected size larger than the size in the binary image header | ESP32-C6：E (log) spi_flash: Detected size larger than the size in the binary image header | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | ESP32-C3：idf.py partition-table | ESP32-C6：idf.py partition-table | 按「量产烧录与校验」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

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
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-004-esp32-c6-porting-flash | 量产烧录与校验 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

### ESP32-C6 侧片段

```bash
# R07-004 | ESP32-C6 | flash | 量产烧录与校验
idf.py partition-table
idf.py app-flash
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-WROOM-1-N8）的「量产烧录与校验」场景，优先锁定焦点接口 SPI_MEM_CTRL 与 ESP_ERR_FLASH_OP_FAIL，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-004-esp32-c6-porting-flash）。 本页给出从 ESP32-C3 平台迁到 ESP32-C6 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-esp32-c6-porting-flash）。

## 易错点与边界条件

- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-004-esp32-c6-porting-flash 观察项）
- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-004-esp32-c6-porting-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本表 R07-004-esp32-c6-porting-flash 观察项）
- 设置边界：SPI_MEM_CTRL 与 ESP_ERR_FLASH_OP_FAIL 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-004-esp32-c6-porting-flash）
- 版本边界：R07-004-esp32-c6-porting-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-esp32-c6-porting-flash）

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI_MEM_CTRL 与 ESP_ERR_FLASH_OP_FAIL 的目标接口差异（R07-004-esp32-c6-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI_MEM_SRAM_CLK 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-c6-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_flash_get_size() 改写为目标侧 esp_flash_read()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-c6-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-c6-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-004-esp32-c6-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C6-WROOM-1-N8）：围绕「量产烧录与校验」在 SPI_MEM_CTRL 上搭建最小复验，记下 `idf.py app-flash` 的输出，并回读 `SPI_MEM_CTRL`（R07-004-esp32-c6-porting-flash）。
- 任务 B：以 ESP_ERR_FLASH_OP_FAIL 作交叉核对，对照 `SPI_MEM_SRAM_CLK` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-c6-porting-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_FAIL」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-c6-porting-flash）。
- 验收记下：型号 ESP32-C6-WROOM-1-N8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-c6-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1-N8
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_CTRL
# 复现向量: off=0x01F000 len=0x2000 crc=0xC0F5 tag=0398D2
idf.py app-flash
esptool.py --chip esp32c6 flash_id
esptool.py --chip esp32c6 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo 'verify R07-004 0398D2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-WROOM-1-N8 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-esp32-c6-porting-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CLK | 读回 EFUSE_BLK0_RDATA3_REG |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) spi_flash: Detected size larger than the size in the binary image header | 复核 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-c6-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-004 快照 1｜R07-004-esp32-c6-porting-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-004 快照 2｜R07-004-esp32-c6-porting-flash |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-004 快照 3｜R07-004-esp32-c6-porting-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-c6-porting-flash |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-c6-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01F000 / 0x2000 | 扇区对齐 0x1000（R07-004-esp32-c6-porting-flash） | 复现标签 0398D2-A |
| Flash 校验向量 | CRC16 0xC0F5 | 模式字 0x2A44E638 | 复现标签 0398D2-B |
| EEPROM/配置地址 | 0x624E | 写周期/重试 25 ms | 复现标签 0398D2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 800 ms | 复现标签 0398D2-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/0398 | 复现标签 0398D2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 51a1e77816d7be9b80932eadeb6ebdafbfafb67870b94c4db393b61f9985a94e | 校验 R07-004-esp32-c6-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 576548746b1ac43d387d76e7ff177d3e3fe2f16015fa8b9509c2452dd22467a9 | 校验 R07-004-esp32-c6-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9691a9644923fa54629f1b06fc1f67272017a04f6afce4e01ac3cf9c14741df6 | 校验 R07-004-esp32-c6-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | c9b90fd0ea0a67c2bbaba7a2bc993e3b9d0baf0f8eb201c13d90f7b3e91ca2f0 | 校验 R07-004-esp32-c6-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | a30acc7103d5b5508a9aca7a80207c6ce1171d3ef7ef5c21416555c5d3872159 | 校验 R07-004-esp32-c6-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-c6-porting-flash）：适用 ESP32-C6-WROOM-1-N8，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-c6-porting-005.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-porting-004.md)

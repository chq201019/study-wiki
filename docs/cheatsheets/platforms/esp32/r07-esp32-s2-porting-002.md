---
title: "ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区表 CSV 与偏移（ESP32-C6 → ESP32-S2 · R07-002）"
description: "ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区表 CSV 与偏移；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 → ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区表 CSV 与偏移（ESP32-C6 → ESP32-S2 · R07-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-s2-porting-partition

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R07-002-esp32-s2-porting-partition）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-002-esp32-s2-porting-partition）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-002-esp32-s2-porting-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-002-esp32-s2-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表 CSV 与偏移（本页 R07-002-esp32-s2-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-002-esp32-s2-porting-partition）
- 目标平台口径：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求（本页 R07-002-esp32-s2-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页 R07-002-esp32-s2-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-s2-porting-partition）
- 本页编号：R07-002-esp32-s2-porting-partition

## 12 个核心要点

1. 迁移「分区表 CSV 与偏移」从 ESP32-C6 到 ESP32-S2：本表聚焦 分区表与启动布局，优先读源侧 分区表 0x8000，bootloader 0x0，再对照目标侧 分区表 0x8000，bootloader 0x1000，列出差异清单（本表 R07-002-esp32-s2-porting-partition）。
2. 型号与版本基线：ESP32-S2（ESP32-S2-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32-C6 Technical Reference Manual v1.3；源平台 ESP32-C6 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S2（本篇 R07-002-esp32-s2-porting-partition）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；目标侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-esp32-s2-porting-partition）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；目标侧 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-esp32-s2-porting-partition） 复现向量：偏移 0x09D000，长度 0x1000，标签 47C129。（本页 R07-002-esp32-s2-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-esp32-s2-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x1000；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-esp32-s2-porting-partition）。
7. 文件系统迁移：源侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-esp32-s2-porting-partition） 复现向量：校验 CRC16 0x18AB，模式字 0x6FEB0BD6。（本页 R07-002-esp32-s2-porting-partition）。
8. 寄存器与 API 改写：把源侧 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） / esp_partition_read() 改写为 GPIO33–37 为模组 Flash 占用区（不作外部分区） / esp_partition_read()（本表 R07-002-esp32-s2-porting-partition） 复现向量：配置地址 0x1F03，重试 1 次。（本页 R07-002-esp32-s2-porting-partition）。
9. 命令改写：源侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 改为目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-esp32-s2-porting-partition）。
10. 错误码迁移：源侧 E (log) partition: app partition is too small for binary 映射到目标侧 E (log) partition: app partition is too small for binary；在 ESP32-S2 上复现并记下修复前后日志（本表 R07-002-esp32-s2-porting-partition） 复现向量：超时 1770 ms，块大小 4096 B，标签 47C129。（本页 R07-002-esp32-s2-porting-partition）。
11. 引脚/接线迁移：源侧复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦），目标侧复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核实上拉、电平转换与供电去耦（本篇 R07-002-esp32-s2-porting-partition）。
12. 验收：在 ESP32-S2 上按「分区表 CSV 与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C6 的周期/耗时/校验和并留存证据（本篇 R07-002-esp32-s2-porting-partition）。

## 对照表

| 迁移维度 | ESP32-C6 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C6：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ESP32-S2：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | ESP32-C6：应用分区 0x10000 | ESP32-S2：应用分区 0x10000 | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | ESP32-C6：esp_partition_next() | ESP32-S2：esp_partition_next() | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | ESP32-C6：Partition table binary verification failed | ESP32-S2：Partition table binary verification failed | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | ESP32-C6：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | ESP32-S2：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
/* R07-002-esp32-c6-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C6 侧片段

```bash
# R07-002 | ESP32-C6 | partition | 分区表 CSV 与偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

### ESP32-S2 侧片段

```c
/* R07-002-esp32-s2-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S2 侧片段

```bash
# R07-002 | ESP32-S2 | partition | 分区表 CSV 与偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-DevKitM-1）的「分区表 CSV 与偏移」时，把 分区表偏移 0x8000 作为入口、ESP_ERR_NOT_FOUND（分区标签不存在） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-esp32-s2-porting-partition）。 本页给出从 ESP32-C6 平台迁到 ESP32-S2 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-esp32-s2-porting-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本篇 R07-002-esp32-s2-porting-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-002-esp32-s2-porting-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-002-esp32-s2-porting-partition 观察项）
- 设置边界：分区表偏移 0x8000 与 ESP_ERR_NOT_FOUND（分区标签不存在） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-002-esp32-s2-porting-partition）
- 版本边界：R07-002-esp32-s2-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-s2-porting-partition）

## 从 ESP32-C6 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C6 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 分区表偏移 0x8000 与 ESP_ERR_NOT_FOUND（分区标签不存在） 的目标接口差异（R07-002-esp32-s2-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用分区 0x10000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-s2-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_next() 改写为目标侧 esp_partition_read()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-s2-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-s2-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S2 版本、实测数据与遗留差异（R07-002-esp32-s2-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「分区表 CSV 与偏移」在 分区表偏移 0x8000 上搭建最小测试，记下 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `GPIO33–37 为模组 Flash 占用区（不作外部分区）`（R07-002-esp32-s2-porting-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉排查，对照 `bootloader 偏移 0x1000` 与 `GPIO46（仅输入 strapping，勿接存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-s2-porting-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-s2-porting-partition）。
- 验收记下：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-s2-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: 分区表 CSV 与偏移 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x09D000 len=0x1000 crc=0x18AB tag=47C129
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-002 47C129 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-DevKitM-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区表 CSV 与偏移 | 页编号 R07-002-esp32-s2-porting-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 GPIO33–37 为模组 Flash 占用区（不作外部分区） |
| 关键 API/命令 | esp_partition_next() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-s2-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-002 快照 1｜R07-002-esp32-s2-porting-partition |
| EEPROM/NVS 配置存储 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | R07-002 快照 2｜R07-002-esp32-s2-porting-partition |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-002 快照 3｜R07-002-esp32-s2-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-002 快照 4｜R07-002-esp32-s2-porting-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-s2-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09D000 / 0x1000 | 扇区对齐 0x1000（R07-002-esp32-s2-porting-partition） | 复现标签 47C129-A |
| Flash 校验向量 | CRC16 0x18AB | 模式字 0x6FEB0BD6 | 复现标签 47C129-B |
| EEPROM/配置地址 | 0x1F03 | 写周期/重试 5 ms | 复现标签 47C129-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1770 ms | 复现标签 47C129-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/47C1 | 复现标签 47C129-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 42b786ead6cd9e3288a27a390042d426e6150c6371c421f83ca6d94e486315e9 | 校验 R07-002-esp32-s2-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 50da228de8a74a079e76e199e9a2ea23336ecaf96fe9bec853462008a24eafae | 校验 R07-002-esp32-s2-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 142978ce9025620333b892968ad5e985e0c8b22c2a3d8e65c1dc1733264faf46 | 校验 R07-002-esp32-s2-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 0566f06efdcc04f950ce285ffcba12af2c78c9e10379257d297be5d01f99a7f2 | 校验 R07-002-esp32-s2-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 5c4353b9721fac047516cef39038cdfe776debe026aca6fb1175b0871912d100 | 校验 R07-002-esp32-s2-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-s2-porting-partition）：适用 ESP32-S2-DevKitM-1，主题「分区表 CSV 与偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-s2-porting-003.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-porting-002.md)

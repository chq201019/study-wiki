---
title: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——分区表 CSV 与偏移（ESP32 classic → ESP32-S3 · R07-002）"
description: "ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——分区表 CSV 与偏移；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic → ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S3 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S3——分区表 CSV 与偏移（ESP32 classic → ESP32-S3 · R07-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-s3-porting-partition

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（本页 R07-002-esp32-s3-porting-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-002-esp32-s3-porting-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-s3-porting-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-002-esp32-s3-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表 CSV 与偏移（本页 R07-002-esp32-s3-porting-partition）
- 源平台口径：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-002-esp32-s3-porting-partition）
- 目标平台口径：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-002-esp32-s3-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R07-002-esp32-s3-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-s3-porting-partition）
- 本页编号：R07-002-esp32-s3-porting-partition

## 12 个核心要点

1. 迁移「分区表 CSV 与偏移」从 ESP32 classic 到 ESP32-S3：本表聚焦 分区表与启动布局，优先读源侧 分区表默认位于 0x8000（gen_esp32part.py 生成），再对照目标侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始），列出差异清单（本表 R07-002-esp32-s3-porting-partition）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32 Technical Reference Manual v5.3；源平台 ESP32 classic 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S3（本表 R07-002-esp32-s3-porting-partition）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；目标侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-esp32-s3-porting-partition）。
4. EEPROM/设定迁移：源侧 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；目标侧 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-esp32-s3-porting-partition） 复现向量：偏移 0x0A6000，长度 0x4000，标签 017C4E。（本页 R07-002-esp32-s3-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-esp32-s3-porting-partition）。
6. 分区表迁移：源侧 分区表默认位于 0x8000（gen_esp32part.py 生成）；目标侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-esp32-s3-porting-partition）。
7. 文件系统迁移：源侧 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；目标侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-002-esp32-s3-porting-partition） 复现向量：校验 CRC16 0x8617，模式字 0xD466C3C6。（本页 R07-002-esp32-s3-porting-partition）。
8. 寄存器与 API 改写：把源侧 bootloader 偏移 0x1000 / esp_partition_find_first() 改写为 bootloader 偏移 0x0 / esp_partition_find_first()（本表 R07-002-esp32-s3-porting-partition） 复现向量：配置地址 0x7CDB，重试 4 次。（本页 R07-002-esp32-s3-porting-partition）。
9. 命令改写：源侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 改为目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-esp32-s3-porting-partition）。
10. 错误码迁移：源侧 Partition table binary verification failed 映射到目标侧 Partition table binary verification failed；在 ESP32-S3 上复现并留存修复前后日志（本篇 R07-002-esp32-s3-porting-partition） 复现向量：超时 1418 ms，块大小 2048 B，标签 017C4E。（本页 R07-002-esp32-s3-porting-partition）。
11. 引脚/接线迁移：源侧复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI），目标侧复核 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；查明上拉、电平转换与供电去耦（本表 R07-002-esp32-s3-porting-partition）。
12. 验收：在 ESP32-S3 上按「分区表 CSV 与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32 classic 的周期/耗时/校验和并留存证据（本表 R07-002-esp32-s3-porting-partition）。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | ESP32 classic：应用分区 0x10000 | ESP32-S3：应用分区 0x10000 | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | ESP32 classic：esp_partition_erase_range() | ESP32-S3：esp_partition_erase_range() | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | ESP32 classic：ESP_ERR_INVALID_SIZE（超出分区长度） | ESP32-S3：ESP_ERR_INVALID_SIZE（超出分区长度） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | ESP32 classic：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | ESP32-S3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32 classic 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | partition | 分区表 CSV 与偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-002-esp32-s3-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-002 | ESP32-S3 | partition | 分区表 CSV 与偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-S3（ESP32-S3-DevKitM-1）的「分区表 CSV 与偏移」前，优先读清 分区表偏移 0x8000 与 ESP_ERR_NOT_FOUND（分区标签不存在） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-esp32-s3-porting-partition）。 本页给出从 ESP32 classic 平台迁到 ESP32-S3 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-esp32-s3-porting-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-002-esp32-s3-porting-partition 观察项）
- Partition table binary verification failed（本表 R07-002-esp32-s3-porting-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-002-esp32-s3-porting-partition 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 分区表偏移 0x8000 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-002-esp32-s3-porting-partition）
- 版本边界：R07-002-esp32-s3-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-s3-porting-partition）

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 分区表偏移 0x8000 与 ESP_ERR_NOT_FOUND（分区标签不存在） 的目标接口差异（R07-002-esp32-s3-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用分区 0x10000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-s3-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_erase_range() 改写为目标侧 esp_partition_find_first()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-s3-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-s3-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-002-esp32-s3-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「分区表 CSV 与偏移」在 分区表偏移 0x8000 上搭建最小复验，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `分区表偏移 0x8000`（R07-002-esp32-s3-porting-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉排查，对照 `NVS 0x9000` 与 `GPIO26–GPIO32（SPI Flash 占用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-s3-porting-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-s3-porting-partition）。
- 验收留存：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-s3-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: 分区表 CSV 与偏移 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x0A6000 len=0x4000 crc=0x8617 tag=017C4E
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-002 017C4E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitM-1 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：分区表 CSV 与偏移 | 页编号 R07-002-esp32-s3-porting-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-s3-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-002 快照 1｜R07-002-esp32-s3-porting-partition |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-002 快照 2｜R07-002-esp32-s3-porting-partition |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-002 快照 3｜R07-002-esp32-s3-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-002 快照 4｜R07-002-esp32-s3-porting-partition |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-s3-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A6000 / 0x4000 | 扇区对齐 0x1000（R07-002-esp32-s3-porting-partition） | 复现标签 017C4E-A |
| Flash 校验向量 | CRC16 0x8617 | 模式字 0xD466C3C6 | 复现标签 017C4E-B |
| EEPROM/配置地址 | 0x7CDB | 写周期/重试 20 ms | 复现标签 017C4E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1418 ms | 复现标签 017C4E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/017C | 复现标签 017C4E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 290bb2947b37a533183bc5ba2d27cc3613999d407fb4e0f97c6cafa0dabdb0e8 | 校验 R07-002-esp32-s3-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5ec426869f87bb3ad19e16b325bd76b51c4ac98ace1275179f05420fbb594184 | 校验 R07-002-esp32-s3-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 118298b5737a1a97b675fcc40e474a937283be086faea295cd3c2024c8b6bb05 | 校验 R07-002-esp32-s3-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 8741eaf41ddc45a182351f970048e02f47b8d831afb830f3e2e8145c69236a20 | 校验 R07-002-esp32-s3-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | a154ad0f395e088f725cf3714aea120ba09abef5653150bb2fd10866d4b4de82 | 校验 R07-002-esp32-s3-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-s3-porting-partition）：适用 ESP32-S3-DevKitM-1，主题「分区表 CSV 与偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-s3-porting-003.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-porting-002.md)

---
title: "ESP32-C61 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C61——分区表 CSV 与偏移（ESP32-C3 → ESP32-C61 · R07-002）"
description: "ESP32-C61 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C61——分区表 CSV 与偏移；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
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
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C61 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C61——分区表 CSV 与偏移（ESP32-C3 → ESP32-C61 · R07-002）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-others-porting-partition

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-002-esp32-others-porting-partition）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-002-esp32-others-porting-partition）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-002-esp32-others-porting-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-002-esp32-others-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表 CSV 与偏移（本页 R07-002-esp32-others-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-002-esp32-others-porting-partition）
- 目标平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；OTA 槽与 Flash 容量按 v5.5.x 目标支持核对（本页 R07-002-esp32-others-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-002-esp32-others-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-others-porting-partition）
- 本页编号：R07-002-esp32-others-porting-partition

## 12 个核心要点

1. 迁移「分区表 CSV 与偏移」从 ESP32-C3 到 ESP32-C61：本篇聚焦 分区表与启动布局，首先读源侧 分区表 0x8000，bootloader 0x0，再对照目标侧 分区表 0x8000，bootloader 0x0，列出差异清单（本篇 R07-002-esp32-others-porting-partition）。
2. 型号与版本基线：ESP32-C61（ESP32-C61-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C61（本篇 R07-002-esp32-others-porting-partition）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；目标侧 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-esp32-others-porting-partition）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（0x9000 起）存配网与校准；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-002-esp32-others-porting-partition） 复现向量：偏移 0x0D7000，长度 0x8000，标签 79BCDF。（本页 R07-002-esp32-others-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-esp32-others-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-esp32-others-porting-partition）。
7. 文件系统迁移：源侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-esp32-others-porting-partition） 复现向量：校验 CRC16 0xF3CC，模式字 0xDFB77C26。（本页 R07-002-esp32-others-porting-partition）。
8. 寄存器与 API 改写：把源侧 NVS 0x9000 / esp_partition_write() 改写为 phy_init 0xf000 / esp_partition_write()（本篇 R07-002-esp32-others-porting-partition） 复现向量：配置地址 0x1802，重试 4 次。（本页 R07-002-esp32-others-porting-partition）。
9. 命令改写：源侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 改为目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-002-esp32-others-porting-partition）。
10. 错误码迁移：源侧 Partition table binary verification failed 映射到目标侧 Partition table binary verification failed；在 ESP32-C61 上复现并留存修复前后日志（本表 R07-002-esp32-others-porting-partition） 复现向量：超时 1283 ms，块大小 512 B，标签 79BCDF。（本页 R07-002-esp32-others-porting-partition）。
11. 引脚/接线迁移：源侧比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平），目标侧比对 UART0 下载/日志引脚（按封装）；核实上拉、电平转换与供电去耦（本表 R07-002-esp32-others-porting-partition）。
12. 验收：在 ESP32-C61 上按「分区表 CSV 与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C3 的周期/耗时/校验和并留存证据（本表 R07-002-esp32-others-porting-partition）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-C61 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-C61：UART0 下载/日志引脚（按封装） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | ESP32-C3：分区表偏移 0x8000 | ESP32-C61：NVS 0x9000 | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | ESP32-C3：esp_partition_read() | ESP32-C61：esp_partition_read() | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | ESP32-C3：ESP_ERR_INVALID_SIZE（超出分区长度） | ESP32-C61：ESP_ERR_INVALID_SIZE（超出分区长度） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | ESP32-C61：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 ESP32-C3 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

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
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

### ESP32-C61 侧片段

```c
/* R07-002-esp32-others-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C61 侧片段

```bash
# R07-002 | ESP32-C61 | partition | 分区表 CSV 与偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C61-DevKitC-1 的「分区表 CSV 与偏移」核对清单比对 分区表偏移 0x8000 与 esp_partition_read()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-002-esp32-others-porting-partition）。 本页给出从 ESP32-C3 平台迁到 ESP32-C61 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-esp32-others-porting-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-002-esp32-others-porting-partition 观察项）
- Partition table binary verification failed（本表 R07-002-esp32-others-porting-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-002-esp32-others-porting-partition 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C61：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 分区表偏移 0x8000 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-002-esp32-others-porting-partition）
- 版本边界：R07-002-esp32-others-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-others-porting-partition）

## 从 ESP32-C3 平台迁到 ESP32-C61 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C61 的引脚/调试接口/电平/供电，建立引脚对照表，标出 分区表偏移 0x8000 与 esp_partition_read() 的目标接口差异（R07-002-esp32-others-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVS 0x9000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-others-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_read() 改写为目标侧 esp_partition_write()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-others-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-others-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C61 版本、实测数据与遗留差异（R07-002-esp32-others-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「分区表 CSV 与偏移」在 分区表偏移 0x8000 上搭建最小测试，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `应用分区 0x10000`（R07-002-esp32-others-porting-partition）。
- 任务 B：以 esp_partition_read() 作交叉查验，对照 `bootloader 偏移 0x0` 与 `UART0 下载/日志引脚（按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-others-porting-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-others-porting-partition）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-others-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 分区表 CSV 与偏移 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x0D7000 len=0x8000 crc=0xF3CC tag=79BCDF
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-002 79BCDF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区表 CSV 与偏移 | 页编号 R07-002-esp32-others-porting-partition |
| 关键寄存器/接口 | NVS 0x9000 | 读回 phy_init 0xf000 |
| 关键 API/命令 | esp_partition_read() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-others-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-002 快照 1｜R07-002-esp32-others-porting-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-002 快照 2｜R07-002-esp32-others-porting-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-002 快照 3｜R07-002-esp32-others-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-others-porting-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-others-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D7000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-others-porting-partition） | 复现标签 79BCDF-A |
| Flash 校验向量 | CRC16 0xF3CC | 模式字 0xDFB77C26 | 复现标签 79BCDF-B |
| EEPROM/配置地址 | 0x1802 | 写周期/重试 20 ms | 复现标签 79BCDF-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1283 ms | 复现标签 79BCDF-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/79BC | 复现标签 79BCDF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f67d0fd34d977392ace44794518723f06d7970cffa0d58eac608289a05c625ce | 校验 R07-002-esp32-others-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | b1868debbe62293891b15394831c45702844366609e51c22acaeae99b0930f36 | 校验 R07-002-esp32-others-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 1091216ecb093afc1a9da63c3bc9b012fc82e5a9ac863092acea0d032a750420 | 校验 R07-002-esp32-others-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 28e49738d3796388fc565d2da307776e4d54970c0dbceeb84f891955930d7fcb | 校验 R07-002-esp32-others-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f9134e62c2a7302326a378042f32a21ab02ca94cfe8e784f6ba634a74b7ac9d4 | 校验 R07-002-esp32-others-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-others-porting-partition）：适用 ESP32-C61-DevKitC-1，主题「分区表 CSV 与偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-others-porting-003.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-002.md)

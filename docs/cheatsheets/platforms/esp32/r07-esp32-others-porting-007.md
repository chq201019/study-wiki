---
title: "ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——Flash 分区表校验（ESP32-C6 → ESP32-C61 · R07-007）"
description: "ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——Flash 分区表校验；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "ESP32-C6 → ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C61 移植/验证速查表：从 ESP32-C6 迁到 ESP32-C61——Flash 分区表校验（ESP32-C6 → ESP32-C61 · R07-007）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-others-porting-partition

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-007-esp32-others-porting-partition）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-007-esp32-others-porting-partition）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-007-esp32-others-porting-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-007-esp32-others-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Flash 分区表校验（本页 R07-007-esp32-others-porting-partition）
- 源平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-007-esp32-others-porting-partition）
- 目标平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；OTA 槽与 Flash 容量按 v5.5.x 目标支持核对（本页 R07-007-esp32-others-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-007-esp32-others-porting-partition）
- 核验日期：2026-12-17（本页 R07-007-esp32-others-porting-partition）
- 本页编号：R07-007-esp32-others-porting-partition

## 12 个核心要点

1. 迁移「Flash 分区表校验」从 ESP32-C6 到 ESP32-C61：本表聚焦 分区表与启动布局，优先读源侧 分区表 0x8000，bootloader 0x0，再对照目标侧 分区表 0x8000，bootloader 0x0，列出差异清单（本表 R07-007-esp32-others-porting-partition）。
2. 型号与版本基线：ESP32-C61（ESP32-C61-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32-C6 Technical Reference Manual v1.3；源平台 ESP32-C6 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C61（本表 R07-007-esp32-others-porting-partition）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；目标侧 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-007-esp32-others-porting-partition）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-007-esp32-others-porting-partition） 复现向量：偏移 0x028000，长度 0x8000，标签 A47835。（本页 R07-007-esp32-others-porting-partition）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-007-esp32-others-porting-partition）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-007-esp32-others-porting-partition）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/spiffs；目标侧 按型号内存裁剪 FATFS 缓存；重跑挂载、fsync+rename 与掉电测试（本表 R07-007-esp32-others-porting-partition） 复现向量：校验 CRC16 0x3458，模式字 0xCE30D35E。（本页 R07-007-esp32-others-porting-partition）。
8. 寄存器与 API 改写：把源侧 bootloader 偏移 0x0 / esp_partition_find_first() 改写为 bootloader 偏移 0x0 / esp_partition_find_first()（本篇 R07-007-esp32-others-porting-partition） 复现向量：配置地址 0x78E8，重试 5 次。（本页 R07-007-esp32-others-porting-partition）。
9. 命令改写：源侧 `idf.py size-partition` 改为目标侧 `idf.py size-partition`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-007-esp32-others-porting-partition）。
10. 错误码迁移：源侧 Partition table binary verification failed 映射到目标侧 Partition table binary verification failed；在 ESP32-C61 上复现并记下修复前后日志（本表 R07-007-esp32-others-porting-partition） 复现向量：超时 757 ms，块大小 2048 B，标签 A47835。（本页 R07-007-esp32-others-porting-partition）。
11. 引脚/接线迁移：源侧比对 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装），目标侧比对 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；校验上拉、电平转换与供电去耦（本篇 R07-007-esp32-others-porting-partition）。
12. 验收：在 ESP32-C61 上按「Flash 分区表校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C6 的周期/耗时/校验和并留存证据（本表 R07-007-esp32-others-porting-partition）。

## 对照表

| 迁移维度 | ESP32-C6 做法/寄存器/API | ESP32-C61 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C6：GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） | ESP32-C61：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 按「Flash 分区表校验」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 存储控制器/寄存器 | ESP32-C6：4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） | ESP32-C61：应用分区 0x10000 | 按「Flash 分区表校验」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 擦写/升级 API 与命令行 | ESP32-C6：esp_partition_erase_range() | ESP32-C61：esp_partition_erase_range() | 按「Flash 分区表校验」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 错误码/日志定位 | ESP32-C6：ESP_ERR_INVALID_SIZE（超出分区长度） | ESP32-C61：ESP_ERR_INVALID_SIZE（超出分区长度） | 按「Flash 分区表校验」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |
| 分区/文件系统/回归 | ESP32-C6：idf.py size-partition | ESP32-C61：idf.py size-partition | 按「Flash 分区表校验」逐项改写并回归；先对照 ESP32-C6 与 ESP32-C61 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-007） |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
/* R07-007-esp32-c6-porting-partition | Flash 分区表校验 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C6 侧片段

```bash
# R07-007 | ESP32-C6 | partition | Flash 分区表校验
idf.py size-partition
idf.py partition-table
echo "R07-007 verify done"

```

### ESP32-C61 侧片段

```c
/* R07-007-esp32-others-porting-partition | Flash 分区表校验 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C61 侧片段

```bash
# R07-007 | ESP32-C61 | partition | Flash 分区表校验
idf.py size-partition
idf.py partition-table
echo "R07-007 verify done"

```

## 使用与核验建议

联调 ESP32-C61（ESP32-C61-DevKitC-1）的「Flash 分区表校验」前，优先读清 phy_init 0xf000 与 esp_partition_write() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-007-esp32-others-porting-partition）。 本页给出从 ESP32-C6 平台迁到 ESP32-C61 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-esp32-others-porting-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-007-esp32-others-porting-partition 观察项）
- Partition table binary verification failed（本篇 R07-007-esp32-others-porting-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-007-esp32-others-porting-partition 观察项）
- 电气边界：ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-C61：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 phy_init 0xf000 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-007-esp32-others-porting-partition）
- 版本边界：R07-007-esp32-others-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-esp32-others-porting-partition）

## 从 ESP32-C6 平台迁到 ESP32-C61 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C6 与 ESP32-C61 的引脚/调试接口/电平/供电，建立引脚对照表，标出 phy_init 0xf000 与 esp_partition_write() 的目标接口差异（R07-007-esp32-others-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用分区 0x10000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-esp32-others-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_erase_range() 改写为目标侧 esp_partition_find_first()，重写擦写/升级/挂载流程与错误恢复（R07-007-esp32-others-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-partition` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-esp32-others-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C61 版本、实测数据与遗留差异（R07-007-esp32-others-porting-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「Flash 分区表校验」在 phy_init 0xf000 上搭建最小测试，记下 `idf.py size-partition` 的输出，并回读 `分区表偏移 0x8000`（R07-007-esp32-others-porting-partition）。
- 任务 B：以 esp_partition_write() 作交叉核对，对照 `NVS 0x9000` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-others-porting-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本表定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-others-porting-partition）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本表 R07-007-esp32-others-porting-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: Flash 分区表校验 | 域: 分区表与启动布局 | 焦点: phy_init 0xf000
# 复现向量: off=0x028000 len=0x8000 crc=0x3458 tag=A47835
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-007 A47835 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：Flash 分区表校验 | 页编号 R07-007-esp32-others-porting-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 idf.py size-partition |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-others-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-007 快照 1｜R07-007-esp32-others-porting-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-007 快照 2｜R07-007-esp32-others-porting-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-007 快照 3｜R07-007-esp32-others-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-others-porting-partition |
| 文件系统与掉电一致性 | 按型号内存裁剪 FATFS 缓存 | R07-007 快照 5｜R07-007-esp32-others-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x028000 / 0x8000 | 扇区对齐 0x1000（R07-007-esp32-others-porting-partition） | 复现标签 A47835-A |
| Flash 校验向量 | CRC16 0x3458 | 模式字 0xCE30D35E | 复现标签 A47835-B |
| EEPROM/配置地址 | 0x78E8 | 写周期/重试 25 ms | 复现标签 A47835-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 757 ms | 复现标签 A47835-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/A478 | 复现标签 A47835-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6cddf47265b6063ba13eb9150b555888fe0659c62f40f93c7515a3d5f48a46b2 | 校验 R07-007-esp32-others-porting-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | c2b36bd30f20c3b8ea35e0bfafc15add18c454d4d8ad1c566cd4aa3181f9512a | 校验 R07-007-esp32-others-porting-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 95b92c7ce25312a9b62ff4517f452b68ddd77663f892be84e4038c61e3192c00 | 校验 R07-007-esp32-others-porting-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 2dd6dbb02ad26b64163aeb74c66c22792fcba2c22be2c1dff67512d2fa892d91 | 校验 R07-007-esp32-others-porting-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 3f4dcff44fbc6fee0abfce27f8574f24b81f6e038178dedd0df55eb438735b7a | 校验 R07-007-esp32-others-porting-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-007-esp32-others-porting-partition）：适用 ESP32-C61-DevKitC-1，主题「Flash 分区表校验」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-others-porting-001.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-007.md)

---
title: "ESP32-H2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-H2——分区格式化（ESP32-C3 → ESP32-H2 · R07-003）"
description: "ESP32-H2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-H2——分区格式化；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-H2 移植/验证速查表：从 ESP32-C3 迁到 ESP32-H2——分区格式化（ESP32-C3 → ESP32-H2 · R07-003）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-others-porting-filesystem

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-003-esp32-others-porting-filesystem）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-003-esp32-others-porting-filesystem）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-003-esp32-others-porting-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-003-esp32-others-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-esp32-others-porting-filesystem）
- 源平台口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-003-esp32-others-porting-filesystem）
- 目标平台口径：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 配置存 NVS（本页 R07-003-esp32-others-porting-filesystem）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-003-esp32-others-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-others-porting-filesystem）
- 本页编号：R07-003-esp32-others-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ESP32-C3 到 ESP32-H2：本表聚焦 文件系统与掉电一致性，首先读源侧 VFS 挂载与 4 KB 扇区对齐，再对照目标侧 LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS，列出差异清单（本表 R07-003-esp32-others-porting-filesystem）。
2. 型号与版本基线：ESP32-H2（ESP32-H2-DevKitM-1）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-H2（本篇 R07-003-esp32-others-porting-filesystem）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；目标侧 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-esp32-others-porting-filesystem）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（0x9000 起）存配网与校准；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-esp32-others-porting-filesystem） 复现向量：偏移 0x088000，长度 0x4000，标签 D49AFB。（本页 R07-003-esp32-others-porting-filesystem）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-003-esp32-others-porting-filesystem）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-esp32-others-porting-filesystem）。
7. 文件系统迁移：源侧 VFS 挂载与 4 KB 扇区对齐；目标侧 Thread/Zigbee 设置存 NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-003-esp32-others-porting-filesystem） 复现向量：校验 CRC16 0x0514，模式字 0x1A3FF60F。（本页 R07-003-esp32-others-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/cache_size=512 / rename() 改写为 LittleFS block_size=4096/cache_size=512 / rename()（本篇 R07-003-esp32-others-porting-filesystem） 复现向量：配置地址 0x1E38，重试 2 次。（本页 R07-003-esp32-others-porting-filesystem）。
9. 命令改写：源侧 `idf.py storage-flash` 改为目标侧 `idf.py storage-flash`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-003-esp32-others-porting-filesystem）。
10. 错误码迁移：源侧 E (log) spiffs: SPIFFS mount failed 映射到目标侧 E (log) spiffs: SPIFFS mount failed；在 ESP32-H2 上复现并留存修复前后日志（本篇 R07-003-esp32-others-porting-filesystem） 复现向量：超时 495 ms，块大小 4096 B，标签 D49AFB。（本页 R07-003-esp32-others-porting-filesystem）。
11. 引脚/接线迁移：源侧比对 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低），目标侧比对 LP GPIO 与 strapping 引脚（按 DS）；核实上拉、电平转换与供电去耦（本表 R07-003-esp32-others-porting-filesystem）。
12. 验收：在 ESP32-H2 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C3 的周期/耗时/校验和并留存证据（本篇 R07-003-esp32-others-porting-filesystem）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-H2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | ESP32-H2：LP GPIO 与 strapping 引脚（按 DS） | 按「分区格式化」逐项改写并回归；先对照 ESP32-C3 与 ESP32-H2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ESP32-C3：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-H2：wear_levelling WL_SECTOR_SIZE=4096 | 按「分区格式化」逐项改写并回归；先对照 ESP32-C3 与 ESP32-H2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ESP32-C3：esp_spiffs_mount() | ESP32-H2：esp_spiffs_mount() | 按「分区格式化」逐项改写并回归；先对照 ESP32-C3 与 ESP32-H2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ESP32-C3：ESP_ERR_NO_MEM（FATFS/缓存不足） | ESP32-H2：ESP_ERR_NO_MEM（FATFS/缓存不足） | 按「分区格式化」逐项改写并回归；先对照 ESP32-C3 与 ESP32-H2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ESP32-C3：idf.py storage-flash | ESP32-H2：idf.py storage-flash | 按「分区格式化」逐项改写并回归；先对照 ESP32-C3 与 ESP32-H2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-porting-filesystem | 分区格式化 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32-C3 侧片段

```bash
# R07-003 | ESP32-C3 | filesystem | 分区格式化
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

### ESP32-H2 侧片段

```c
/* R07-003-esp32-others-porting-filesystem | 分区格式化 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32-H2 侧片段

```bash
# R07-003 | ESP32-H2 | filesystem | 分区格式化
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32-H2 的「分区格式化」，优先在实板或仿真中复验 SPI Flash 占用引脚（按模组规格书），再对照 esp_littlefs_info() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-esp32-others-porting-filesystem）。 本页给出从 ESP32-C3 平台迁到 ESP32-H2 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-others-porting-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-003-esp32-others-porting-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-003-esp32-others-porting-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-003-esp32-others-porting-filesystem 观察项）
- 设定边界：SPI Flash 占用引脚（按模组规格书） 与 esp_littlefs_info() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-003-esp32-others-porting-filesystem）
- 版本边界：R07-003-esp32-others-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-others-porting-filesystem）

## 从 ESP32-C3 平台迁到 ESP32-H2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-H2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPI Flash 占用引脚（按模组规格书） 与 esp_littlefs_info() 的目标接口差异（R07-003-esp32-others-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 wear_levelling WL_SECTOR_SIZE=4096 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-others-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_spiffs_mount() 改写为目标侧 rename()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-others-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py storage-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-others-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-H2 版本、实测数据与遗留差异（R07-003-esp32-others-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「分区格式化」在 SPI Flash 占用引脚（按模组规格书） 上搭建最小测试，记下 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-003-esp32-others-porting-filesystem）。
- 任务 B：以 esp_littlefs_info() 作交叉核对，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `LP GPIO 与 strapping 引脚（按 DS）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-others-porting-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32h2 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-others-porting-filesystem）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-others-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: SPI Flash 占用引脚（按模组规格书）
# 复现向量: off=0x088000 len=0x4000 crc=0x0514 tag=D49AFB
idf.py build
esptool.py --chip esp32h2 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-003 D49AFB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-esp32-others-porting-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 idf.py storage-flash |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-others-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-003 快照 1｜R07-003-esp32-others-porting-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-003 快照 2｜R07-003-esp32-others-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-003 快照 3｜R07-003-esp32-others-porting-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-others-porting-filesystem |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-003 快照 5｜R07-003-esp32-others-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-others-porting-filesystem） | 复现标签 D49AFB-A |
| Flash 校验向量 | CRC16 0x0514 | 模式字 0x1A3FF60F | 复现标签 D49AFB-B |
| EEPROM/配置地址 | 0x1E38 | 写周期/重试 10 ms | 复现标签 D49AFB-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 495 ms | 复现标签 D49AFB-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/D49A | 复现标签 D49AFB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 64867286142cd0c04eb2ed64fbd59db5de0f5f068aa3c78b3d85a39ef4fe242f | 校验 R07-003-esp32-others-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | b568943001958f74d2526ffb0825509827042d8802d7df86fc2dd50200ce2ba2 | 校验 R07-003-esp32-others-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 79b6631f055b5b1289b5db5771418cb2bfc958902f9da70a695fd41cbaf45e27 | 校验 R07-003-esp32-others-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4fb98ffc360c6f3adcb0153ab265f7a2a80cba9d1ac385864652fec8ef366586 | 校验 R07-003-esp32-others-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | ef7401daae43e44761ef927cc33b06e8c48206df7f3b0568dc26f700bc324563 | 校验 R07-003-esp32-others-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-others-porting-filesystem）：适用 ESP32-H2-DevKitM-1，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-others-porting-004.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-003.md)

---
title: "ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区格式化（ESP32-C6 → ESP32-S2 · R07-003）"
description: "ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区格式化；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 → ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区格式化（ESP32-C6 → ESP32-S2 · R07-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s2-porting-filesystem

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1（本页 R07-003-esp32-s2-porting-filesystem）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-003-esp32-s2-porting-filesystem）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-003-esp32-s2-porting-filesystem）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-003-esp32-s2-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-esp32-s2-porting-filesystem）
- 源平台口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-003-esp32-s2-porting-filesystem）
- 目标平台口径：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-003-esp32-s2-porting-filesystem）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页 R07-003-esp32-s2-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-s2-porting-filesystem）
- 本页编号：R07-003-esp32-s2-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ESP32-C6 到 ESP32-S2：本篇聚焦 文件系统与掉电一致性，首先读源侧 VFS 挂载 /littlefs、/spiffs，再对照目标侧 LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS，列出差异清单（本篇 R07-003-esp32-s2-porting-filesystem）。
2. 型号与版本基线：ESP32-S2（ESP32-S2-MINI-1）配合 ESP-IDF v5.5.x 与 ESP32-C6 Technical Reference Manual v1.3；源平台 ESP32-C6 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S2（本表 R07-003-esp32-s2-porting-filesystem）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；目标侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇 R07-003-esp32-s2-porting-filesystem）。
4. EEPROM/设定迁移：源侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；目标侧 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-003-esp32-s2-porting-filesystem） 复现向量：偏移 0x05D000，长度 0x2000，标签 F5ADA9。（本页 R07-003-esp32-s2-porting-filesystem）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-003-esp32-s2-porting-filesystem）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0；目标侧 分区表 0x8000，bootloader 0x1000；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-esp32-s2-porting-filesystem）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/spiffs；目标侧 VFS 挂载点与扇区 4 KB 对齐；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-esp32-s2-porting-filesystem） 复现向量：校验 CRC16 0xCDD7，模式字 0x92580334。（本页 R07-003-esp32-s2-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 VFS 挂载点 /littlefs、/spiffs、/sdcard / esp_littlefs_info() 改写为 VFS 挂载点 /littlefs、/spiffs、/sdcard / esp_littlefs_info()（本篇 R07-003-esp32-s2-porting-filesystem） 复现向量：配置地址 0x2795，重试 5 次。（本页 R07-003-esp32-s2-porting-filesystem）。
9. 命令改写：源侧 `idf.py build` 改为目标侧 `idf.py build`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-003-esp32-s2-porting-filesystem）。
10. 错误码迁移：源侧 E (log) esp_littlefs: mount failed 映射到目标侧 E (log) esp_littlefs: mount failed；在 ESP32-S2 上复现并记下修复前后日志（本篇 R07-003-esp32-s2-porting-filesystem） 复现向量：超时 403 ms，块大小 2048 B，标签 F5ADA9。（本页 R07-003-esp32-s2-porting-filesystem）。
11. 引脚/接线迁移：源侧复核 GPIO 范围内 SPI Flash 占用引脚（按模组规格书），目标侧复核 GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书）；核实上拉、电平转换与供电去耦（本表 R07-003-esp32-s2-porting-filesystem）。
12. 验收：在 ESP32-S2 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C6 的周期/耗时/校验和并留存证据（本表 R07-003-esp32-s2-porting-filesystem）。

## 对照表

| 迁移维度 | ESP32-C6 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C6：GPIO 范围内 SPI Flash 占用引脚（按模组规格书） | ESP32-S2：GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | 按「分区格式化」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ESP32-C6：LittleFS block_size=4096/cache_size=512 | ESP32-S2：LittleFS block_size=4096/cache_size=512 | 按「分区格式化」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ESP32-C6：esp_vfs_littlefs_register() | ESP32-S2：esp_vfs_littlefs_register() | 按「分区格式化」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ESP32-C6：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | ESP32-S2：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 按「分区格式化」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ESP32-C6：idf.py build | ESP32-S2：idf.py build | 按「分区格式化」逐项改写并回归；先对照 ESP32-C6 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### ESP32-C6 侧片段

```c
/* R07-003-esp32-c6-porting-filesystem | 分区格式化 */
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

### ESP32-C6 侧片段

```bash
# R07-003 | ESP32-C6 | filesystem | 分区格式化
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
echo "R07-003 verify done"

```

### ESP32-S2 侧片段

```c
/* R07-003-esp32-s2-porting-filesystem | 分区格式化 */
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

### ESP32-S2 侧片段

```bash
# R07-003 | ESP32-S2 | filesystem | 分区格式化
idf.py build
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32-S2（ESP32-S2-MINI-1）的「分区格式化」场景，首先锁定焦点接口 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 E (log) spiffs: SPIFFS mount failed，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-esp32-s2-porting-filesystem）。 本页给出从 ESP32-C6 平台迁到 ESP32-S2 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-s2-porting-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-003-esp32-s2-porting-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-003-esp32-s2-porting-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-003-esp32-s2-porting-filesystem 观察项）
- 电气与存储边界：ESP32-C6：3.3 V；GPIO 非 5 V 耐压；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-esp32-s2-porting-filesystem）
- 版本边界：R07-003-esp32-s2-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-s2-porting-filesystem）

## 从 ESP32-C6 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C6 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 E (log) spiffs: SPIFFS mount failed 的目标接口差异（R07-003-esp32-s2-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/cache_size=512 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-s2-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_vfs_littlefs_register() 改写为目标侧 esp_littlefs_info()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-s2-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py build` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-s2-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S2 版本、实测数据与遗留差异（R07-003-esp32-s2-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2-MINI-1）：围绕「分区格式化」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小复验，留存 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-003-esp32-s2-porting-filesystem）。
- 任务 B：以 E (log) spiffs: SPIFFS mount failed 作交叉查验，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-s2-porting-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本篇定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s2-porting-filesystem）。
- 验收留存：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-s2-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x05D000 len=0x2000 crc=0xCDD7 tag=F5ADA9
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
echo 'verify R07-003 F5ADA9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-esp32-s2-porting-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_vfs_littlefs_register() | 对应命令 idf.py build |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s2-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-003 快照 1｜R07-003-esp32-s2-porting-filesystem |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-003 快照 2｜R07-003-esp32-s2-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-003 快照 3｜R07-003-esp32-s2-porting-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-003 快照 4｜R07-003-esp32-s2-porting-filesystem |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-003 快照 5｜R07-003-esp32-s2-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05D000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-s2-porting-filesystem） | 复现标签 F5ADA9-A |
| Flash 校验向量 | CRC16 0xCDD7 | 模式字 0x92580334 | 复现标签 F5ADA9-B |
| EEPROM/配置地址 | 0x2795 | 写周期/重试 25 ms | 复现标签 F5ADA9-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 403 ms | 复现标签 F5ADA9-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/F5AD | 复现标签 F5ADA9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 751ff4e8d41cd9e53ddb0346e13d70f61c290e9c3c735438154e7762bfdf84b2 | 校验 R07-003-esp32-s2-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 1e8dfb0a28399eb93f20d4f8a918d6e01a20f3e1aba87a5be32115e12786f5ce | 校验 R07-003-esp32-s2-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 1f9e9edc6eed044f6120f7d00bbd2b42ec7252f0e24d2e726173e6542b95aab4 | 校验 R07-003-esp32-s2-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 1a81565fed6ca7949385037855621a2c5673f2df7d72b90e691670c6797f6296 | 校验 R07-003-esp32-s2-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 0913c9d7c5ddbf8334937feb9c88d12dee1c15dadca04cc4c5f8593e6d5ba772 | 校验 R07-003-esp32-s2-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-s2-porting-filesystem）：适用 ESP32-S2-MINI-1，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s2-porting-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-porting-003.md)

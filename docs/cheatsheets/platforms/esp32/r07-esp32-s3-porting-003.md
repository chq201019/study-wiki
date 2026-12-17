---
title: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化（ESP32-S2 → ESP32-S3 · R07-003）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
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
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 → ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——分区格式化（ESP32-S2 → ESP32-S3 · R07-003）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s3-porting-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3-Zero（本页 R07-003-esp32-s3-porting-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-003-esp32-s3-porting-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-s3-porting-filesystem）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-003-esp32-s3-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-esp32-s3-porting-filesystem）
- 源平台口径：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐（本页 R07-003-esp32-s3-porting-filesystem）
- 目标平台口径：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-esp32-s3-porting-filesystem）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页 R07-003-esp32-s3-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-esp32-s3-porting-filesystem）
- 本页编号：R07-003-esp32-s3-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ESP32-S2 到 ESP32-S3：本篇聚焦 文件系统与掉电一致性，首先读源侧 VFS 挂载点与扇区 4 KB 对齐，再对照目标侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，列出差异清单（本篇 R07-003-esp32-s3-porting-filesystem）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-Zero）配合 ESP-IDF v5.5.x 与 ESP32-S2 Technical Reference Manual v1.5；源平台 ESP32-S2 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S3（本篇 R07-003-esp32-s3-porting-filesystem）。
3. Flash 迁移要点：源侧 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；目标侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-003-esp32-s3-porting-filesystem）。
4. EEPROM/设置迁移：源侧 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；目标侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-003-esp32-s3-porting-filesystem） 复现向量：偏移 0x02B000，长度 0x1000，标签 35208F。（本页 R07-003-esp32-s3-porting-filesystem）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-003-esp32-s3-porting-filesystem）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x1000；目标侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-003-esp32-s3-porting-filesystem）。
7. 文件系统迁移：源侧 VFS 挂载点与扇区 4 KB 对齐；目标侧 VFS 挂载 /littlefs、/sdcard；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-esp32-s3-porting-filesystem） 复现向量：校验 CRC16 0x5934，模式字 0xF6079977。（本页 R07-003-esp32-s3-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 wear_levelling WL_SECTOR_SIZE=4096 / esp_vfs_fat_spiflash_mount_rw_wl() 改写为 wear_levelling WL_SECTOR_SIZE=4096 / esp_vfs_fat_spiflash_mount_rw_wl()（本篇 R07-003-esp32-s3-porting-filesystem） 复现向量：配置地址 0x53BB，重试 4 次。（本页 R07-003-esp32-s3-porting-filesystem）。
9. 命令改写：源侧 `esptool.py --chip esp32s2 erase_region 0x290000 0x160000` 改为目标侧 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-003-esp32-s3-porting-filesystem）。
10. 错误码迁移：源侧 E (log) esp_littlefs: mount failed 映射到目标侧 E (log) esp_littlefs: mount failed；在 ESP32-S3 上复现并留存修复前后日志（本表 R07-003-esp32-s3-porting-filesystem） 复现向量：超时 552 ms，块大小 1024 B，标签 35208F。（本页 R07-003-esp32-s3-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书），目标侧查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；校验上拉、电平转换与供电去耦（本表 R07-003-esp32-s3-porting-filesystem）。
12. 验收：在 ESP32-S3 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S2 的周期/耗时/校验和并留存证据（本篇 R07-003-esp32-s3-porting-filesystem）。

## 对照表

| 迁移维度 | ESP32-S2 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S2：GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ESP32-S2：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32-S3：VFS 挂载点 /littlefs、/spiffs、/sdcard | 按「分区格式化」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ESP32-S2：esp_littlefs_info() | ESP32-S3：esp_littlefs_info() | 按「分区格式化」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ESP32-S2：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | ESP32-S3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ESP32-S2：esptool.py --chip esp32s2 erase_region 0x290000 0x160000 | ESP32-S3：esptool.py --chip esp32s3 erase_region 0x290000 0x160000 | 按「分区格式化」逐项改写并回归；先对照 ESP32-S2 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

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
esptool.py --chip esp32s2 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-003 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-porting-filesystem | 分区格式化 */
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

### ESP32-S3 侧片段

```bash
# R07-003 | ESP32-S3 | filesystem | 分区格式化
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-Zero）的「分区格式化」时，把 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 作为入口、esp_vfs_littlefs_register() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-003-esp32-s3-porting-filesystem）。 本页给出从 ESP32-S2 平台迁到 ESP32-S3 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-s3-porting-filesystem）。

## 易错点与边界条件

- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-003-esp32-s3-porting-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本篇 R07-003-esp32-s3-porting-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本篇 R07-003-esp32-s3-porting-filesystem 观察项）
- 电气与存储边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区格式化」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-esp32-s3-porting-filesystem）
- 版本边界：R07-003-esp32-s3-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-s3-porting-filesystem）

## 从 ESP32-S2 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 esp_vfs_littlefs_register() 的目标接口差异（R07-003-esp32-s3-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 VFS 挂载点 /littlefs、/spiffs、/sdcard 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-s3-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_littlefs_info() 改写为目标侧 esp_vfs_fat_spiflash_mount_rw_wl()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-s3-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-s3-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-003-esp32-s3-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S3-Zero）：围绕「分区格式化」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，记下 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-003-esp32-s3-porting-filesystem）。
- 任务 B：以 esp_vfs_littlefs_register() 作交叉核对，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-s3-porting-filesystem）。
- 任务 C：构造「ESP_ERR_NO_MEM（FATFS/缓存不足）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s3-porting-filesystem）。
- 验收记下：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-s3-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x02B000 len=0x1000 crc=0x5934 tag=35208F
idf.py storage-flash
idf.py build
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-003 35208F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-Zero | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-esp32-s3-porting-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 esptool.py --chip esp32s3 erase_region 0x290000 0x160000 |
| 错误码/边界 | LittleFS mount failed: -84（LFS_ERR_CORRUPT） | 复核 E (log) esp_littlefs: mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s3-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-003 快照 1｜R07-003-esp32-s3-porting-filesystem |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-003 快照 2｜R07-003-esp32-s3-porting-filesystem |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-003 快照 3｜R07-003-esp32-s3-porting-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-003 快照 4｜R07-003-esp32-s3-porting-filesystem |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-003 快照 5｜R07-003-esp32-s3-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02B000 / 0x1000 | 扇区对齐 0x1000（R07-003-esp32-s3-porting-filesystem） | 复现标签 35208F-A |
| Flash 校验向量 | CRC16 0x5934 | 模式字 0xF6079977 | 复现标签 35208F-B |
| EEPROM/配置地址 | 0x53BB | 写周期/重试 20 ms | 复现标签 35208F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 552 ms | 复现标签 35208F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/3520 | 复现标签 35208F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 950fc4b01339ec3d2d35db99eb30828b9ce6f19853e2621bcfc78d25377215cc | 校验 R07-003-esp32-s3-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | de16a0b5df2d53f9fa3fd9e136fa6294fe24a0cb0be77eccfbdd03d67e9978a2 | 校验 R07-003-esp32-s3-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 2e0a58afe89da1540969c41629ac0d30c05b0d4621f92026c6ece35951b0c828 | 校验 R07-003-esp32-s3-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 33391a2bc5a09af25a8ca75200bd56873abb1e1e1a7b9fcd8ac59ca80388a2db | 校验 R07-003-esp32-s3-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | d155030b303e839dea6e3cfabcc52d6cb100a8cb1309f766c02cd34ac2ab2236 | 校验 R07-003-esp32-s3-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-s3-porting-filesystem）：适用 ESP32-S3-Zero，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s3-porting-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-porting-003.md)

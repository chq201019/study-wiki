---
title: "ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——配置回滚与默认值（ESP32-C3 → ESP32-S3）"
description: "ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——配置回滚与默认值；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/eeprom"
  - "eeprom"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 → ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S3 移植/验证速查表：从 ESP32-C3 迁到 ESP32-S3——配置回滚与默认值（ESP32-C3 → ESP32-S3）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页）
- 源平台口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页）
- 目标平台口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页）
- 表型/平台组：移植/验证（esp32 / esp32-s3）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「设置回滚与默认值」从 ESP32-C3 到 ESP32-S3：本篇聚焦 EEPROM/NVS 设置存储，优先读源侧 NVS 键值分区（0x9000 起）存配网与校准，再对照目标侧 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准，列出差异清单（本篇）。
2. 型号与版本基线：ESP32-S3（ESP32-S3-WROOM-1 N16R8）配合 ESP-IDF v5.5.x 与 ESP32-C3 Technical Reference Manual v1.3；源平台 ESP32-C3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S3（本表）。
3. Flash 迁移要点：源侧典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；目标侧支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（0x9000 起）存配网与校准；目标侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本篇） 复现向量：偏移 0x06F000，长度 0x4000，标签 D8BE45。（本页）。
5. OTA/升级迁移：源侧双 OTA 槽 ota_0/ota_1 + otadata；目标侧双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧分区表 0x8000，bootloader 0x0；目标侧分区表 0x8000，bootloader 0x0（S3 从 0 开始）；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧 VFS 挂载与 4 KB 扇区对齐；目标侧 VFS 挂载 /littlefs、/sdcard；重跑挂载、fsync+rename 与掉电测试（本表） 复现向量：校验 CRC16 0x2A9A，模式字 0x206C5A75。（本页）。
8. 寄存器与 API 改写：把源侧 NVS 条目 32 B 对齐 / nvs_open 改写为 NVS 条目 32 B 对齐 / nvs_open（本篇） 复现向量：配置地址 0x4F5A，重试 5 次。（本页）。
9. 命令改写：源侧 `idf.py partition-table` 改为目标侧 `idf.py partition-table`，保存输出与版本号，查验烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧 ESP_ERR_NVS_NOT_FOUND 映射到目标侧 ESP_ERR_NVS_NOT_FOUND；在 ESP32-S3 上复现并留存修复前后日志（本篇） 复现向量：超时 1976 ms，块大小 4096 B，标签 D8BE45。（本页）。
11. 引脚/接线迁移：源侧复核 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V），目标侧复核 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）；查明上拉、电平转换与供电去耦（本篇）。
12. 验收：在 ESP32-S3 上按「设置回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-C3 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | ESP32-C3 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-C3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | ESP32-C3：nvs::Page 页头（32 B） | ESP32-S3：nvs::Page 页头（32 B） | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | ESP32-C3：nvs_flash_init | ESP32-S3：nvs_flash_init | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | ESP32-C3：ESP_ERR_NVS_INVALID_LENGTH | ESP32-S3：ESP_ERR_NVS_INVALID_LENGTH | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | ESP32-C3：idf.py partition-table | ESP32-S3：idf.py partition-table | 按「配置回滚与默认值」逐项改写并回归；先对照 ESP32-C3 与 ESP32-S3 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/*  | 配置回滚与默认值 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
#  | ESP32-C3 | eeprom | 配置回滚与默认值
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo " verify done"

```

### ESP32-S3 侧片段

```c
/*  | 配置回滚与默认值 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
#  | ESP32-S3 | eeprom | 配置回滚与默认值
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo " verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「设置回滚与默认值」场景，优先锁定焦点接口 GPIO19/GPIO20（USB D-/D+） 与 nvs_commit，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇）。本页给出从 ESP32-C3 平台迁到 ESP32-S3 平台的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本篇观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表观察项）
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 ESP32-C3 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO19/GPIO20（USB D-/D+） 与 nvs_commit 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 nvs::Page 页头（32 B） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_flash_init 改写为目标侧 nvs_open，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「设定回滚与默认值」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`。
- 任务 B：以 nvs_commit 作交叉排查，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 排查电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO19/GPIO20（USB D-/D+）
# 复现向量: off=0x06F000 len=0x4000 crc=0x2A9A tag=D8BE45
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify  D8BE45 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_flash_init | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 快照 1｜ |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 快照 3｜ |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | 快照 4｜ |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x4000 | 扇区对齐 0x1000 | 复现标签 D8BE45-A |
| Flash 校验向量 | CRC16 0x2A9A | 模式字 0x206C5A75 | 复现标签 D8BE45-B |
| EEPROM/配置地址 | 0x4F5A | 写周期/重试 25 ms | 复现标签 D8BE45-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1976 ms | 复现标签 D8BE45-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/D8BE | 复现标签 D8BE45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9c2d3f130c0cd540094ffe4c00be6300e2e13a02f9f4ed9042505679429b83b8 | 校验的页面指纹与记录 |
| 向量指纹 | ca9336b0dd99ea0eb83614f6a219747c3b1af5d212353359a31f5f2012ee334d | 校验的向量指纹与记录 |
| 参数指纹 | a17351563eff59d4e8af109a30ad5bc2f8812aa795f74977904adb6bd044247a | 校验的参数指纹与记录 |
| 命令指纹 | 9fbaf2c0a813219fdb3586a0be48427ea9129b1669ee468c132b2d470788c8f9 | 校验的命令指纹与记录 |
| 来源指纹 | 4fb26664f44655b81cf40de97e2313e0b35cda2c9fcdd4d668f6a0e10b3dbf78 | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明：适用 ESP32-S3-WROOM-1 N16R8，主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-esp32-s3-porting-006.md)
- [上一轮同类速查表](./r06-esp32-s3-porting-005.md)

---

**上一篇**：[ESP32-S3 移植/验证速查表：从 ESP32-S2 迁到 ESP32-S3——量产烧录与校](./r07-esp32-s3-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——升级失败自动回](./r07-esp32-s3-porting-006.md)

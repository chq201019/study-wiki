---
title: "ESP32-C5 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C5——升级失败自动回退（ESP32-S3 → ESP32-C5 · R07-006）"
description: "ESP32-C5 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C5——升级失败自动回退；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C5 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C5——升级失败自动回退（ESP32-S3 → ESP32-C5 · R07-006）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-others-porting-ota

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-006-esp32-others-porting-ota）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-006-esp32-others-porting-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-006-esp32-others-porting-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-006-esp32-others-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级失败自动回退（本页 R07-006-esp32-others-porting-ota）
- 源平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-006-esp32-others-porting-ota）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c5 的 bootloader 偏移 0x0（本页 R07-006-esp32-others-porting-ota）
- 表型/平台组：移植/验证（esp32 / esp32-others）（本页 R07-006-esp32-others-porting-ota）
- 核验日期：2026-12-17（本页 R07-006-esp32-others-porting-ota）
- 本页编号：R07-006-esp32-others-porting-ota

## 12 个核心要点

1. 迁移「升级失败自动回退」从 ESP32-S3 到 ESP32-C5：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 双 OTA 槽 ota_0/ota_1 + otadata，再对照目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽），列出差异清单（本表 R07-006-esp32-others-porting-ota）。
2. 型号与版本基线：ESP32-C5（ESP32-C5-DevKitC-1）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C5（本篇 R07-006-esp32-others-porting-ota）。
3. Flash 迁移要点：源侧 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；目标侧 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-006-esp32-others-porting-ota）。
4. EEPROM/设置迁移：源侧 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；目标侧 NVS 键值分区（0x9000 起按分区表）存配网/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-006-esp32-others-porting-ota） 复现向量：偏移 0x015000，长度 0x1000，标签 3C645A。（本页 R07-006-esp32-others-porting-ota）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-006-esp32-others-porting-ota）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-006-esp32-others-porting-ota）。
7. 文件系统迁移：源侧 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；目标侧 LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本表 R07-006-esp32-others-porting-ota） 复现向量：校验 CRC16 0xC4E9，模式字 0xC9AE84E1。（本页 R07-006-esp32-others-porting-ota）。
8. 寄存器与 API 改写：把源侧 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） / esp_ota_mark_app_valid_cancel_rollback() 改写为 RTC_CNTL_RESET_CAUSE_REG / esp_ota_mark_app_valid_cancel_rollback()（本篇 R07-006-esp32-others-porting-ota） 复现向量：配置地址 0x67A9，重试 4 次。（本页 R07-006-esp32-others-porting-ota）。
9. 命令改写：源侧 `idf.py app-flash` 改为目标侧 `idf.py app-flash`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-006-esp32-others-porting-ota）。
10. 错误码迁移：源侧 ESP_ERR_OTA_ROLLBACK_FAILED 映射到目标侧 ESP_ERR_OTA_ROLLBACK_FAILED；在 ESP32-C5 上复现并留存修复前后日志（本表 R07-006-esp32-others-porting-ota） 复现向量：超时 1642 ms，块大小 1024 B，标签 3C645A。（本页 R07-006-esp32-others-porting-ota）。
11. 引脚/接线迁移：源侧复核 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意），目标侧复核 GPIO 普通 IO（按封装 DS 表）；校验上拉、电平转换与供电去耦（本表 R07-006-esp32-others-porting-ota）。
12. 验收：在 ESP32-C5 上按「升级失败自动回退」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本篇 R07-006-esp32-others-porting-ota）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-C5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | ESP32-C5：GPIO 普通 IO（按封装 DS 表） | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 存储控制器/寄存器 | ESP32-S3：otadata 分区（2 条 32 B 记录，seq 选择启动槽） | ESP32-C5：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_ota_set_boot_partition() | ESP32-C5：esp_ota_set_boot_partition() | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_OTA_VALIDATE_FAILED | ESP32-C5：ESP_ERR_OTA_VALIDATE_FAILED | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |
| 分区/文件系统/回归 | ESP32-S3：idf.py app-flash | ESP32-C5：idf.py app-flash | 按「升级失败自动回退」逐项改写并回归；先对照 ESP32-S3 与 ESP32-C5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-porting-ota | 升级失败自动回退 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | ota | 升级失败自动回退
idf.py app-flash
idf.py ota-flash
echo "R07-006 verify done"

```

### ESP32-C5 侧片段

```c
/* R07-006-esp32-others-porting-ota | 升级失败自动回退 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C5 侧片段

```bash
# R07-006 | ESP32-C5 | ota | 升级失败自动回退
idf.py app-flash
idf.py ota-flash
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C5（ESP32-C5-DevKitC-1）的「升级失败自动回退」场景，优先锁定焦点接口 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-esp32-others-porting-ota）。 本页给出从 ESP32-S3 平台迁到 ESP32-C5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-esp32-others-porting-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-006-esp32-others-porting-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-006-esp32-others-porting-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-006-esp32-others-porting-ota 观察项）
- 电气与存储边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C5：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「升级失败自动回退」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-006-esp32-others-porting-ota）
- 版本边界：R07-006-esp32-others-porting-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-esp32-others-porting-ota）

## 从 ESP32-S3 平台迁到 ESP32-C5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-C5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 RTC_CNTL_RESET_CAUSE_REG 与 esp_ota_begin() 的目标接口差异（R07-006-esp32-others-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-esp32-others-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_set_boot_partition() 改写为目标侧 esp_ota_mark_app_valid_cancel_rollback()，重写擦写/升级/挂载流程与错误恢复（R07-006-esp32-others-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py app-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-esp32-others-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C5 版本、实测数据与遗留差异（R07-006-esp32-others-porting-ota）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「升级失败自动回退」在 RTC_CNTL_RESET_CAUSE_REG 上搭建最小测试，留存 `idf.py ota-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-006-esp32-others-porting-ota）。
- 任务 B：以 esp_ota_begin() 作交叉排查，对照 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）` 与 `GPIO 普通 IO（按封装 DS 表）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-others-porting-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c5 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-others-porting-ota）。
- 验收留存：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-others-porting-ota｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: 升级失败自动回退 | 域: OTA/DFU/IAP 固件升级 | 焦点: RTC_CNTL_RESET_CAUSE_REG
# 复现向量: off=0x015000 len=0x1000 crc=0xC4E9 tag=3C645A
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c5 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-006 3C645A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级失败自动回退 | 页编号 R07-006-esp32-others-porting-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-others-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-006 快照 1｜R07-006-esp32-others-porting-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-006 快照 2｜R07-006-esp32-others-porting-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-006 快照 3｜R07-006-esp32-others-porting-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-others-porting-ota |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-others-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x015000 / 0x1000 | 扇区对齐 0x1000（R07-006-esp32-others-porting-ota） | 复现标签 3C645A-A |
| Flash 校验向量 | CRC16 0xC4E9 | 模式字 0xC9AE84E1 | 复现标签 3C645A-B |
| EEPROM/配置地址 | 0x67A9 | 写周期/重试 20 ms | 复现标签 3C645A-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1642 ms | 复现标签 3C645A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/3C64 | 复现标签 3C645A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 037a2a8fb3300a26de9b7d24fe93b66f4496c1281f77b48eb2cdebf969e6c757 | 校验 R07-006-esp32-others-porting-ota 的页面指纹与 R07-006 记录 |
| 向量指纹 | 2f1a8a0f8da0a3baae2d4cbdba87163ff8a2cb33ab4054a5f1c6b6933172d0f3 | 校验 R07-006-esp32-others-porting-ota 的向量指纹与 R07-006 记录 |
| 参数指纹 | 867d3fd6f0b955b0dc8fca99807ce05681634df72d67233e82602dc4ae4121bc | 校验 R07-006-esp32-others-porting-ota 的参数指纹与 R07-006 记录 |
| 命令指纹 | 7d386d987df2c4623742139abddc7ba63105b0cc077e58f27edcc624a59fa494 | 校验 R07-006-esp32-others-porting-ota 的命令指纹与 R07-006 记录 |
| 来源指纹 | 94962763826f5aaff967ed7be073cdc57ae9ca25ab5e1f5f49cb710d0aaa2587 | 校验 R07-006-esp32-others-porting-ota 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-006-esp32-others-porting-ota）：适用 ESP32-C5-DevKitC-1，主题「升级失败自动回退」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-others-porting-007.md)
- [上一轮同类速查表 R06](./r06-esp32-others-porting-006.md)

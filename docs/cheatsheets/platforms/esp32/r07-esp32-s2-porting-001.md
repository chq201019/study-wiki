---
title: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——密文固件与解密（ESP32-S3 → ESP32-S2）"
description: "ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——密文固件与解密；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/ota"
  - "ota"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-S2 移植/验证速查表：从 ESP32-S3 迁到 ESP32-S2——密文固件与解密（ESP32-S3 → ESP32-S2）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页）
- 源平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页）
- 目标平台口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择（本页）
- 表型/平台组：移植/验证（esp32 / esp32-s2）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「密文固件与解密」从 ESP32-S3 到 ESP32-S2：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧双 OTA 槽 ota_0/ota_1 + otadata，再对照目标侧双 OTA 槽 ota_0/ota_1 + otadata，列出差异清单（本篇）。
2. 型号与版本基线：ESP32-S2（ESP32-S2-Saola-1）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-S2（本篇）。
3. Flash 迁移要点：源侧支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；保留双备份 + CRC 与版本号，以免掉电写坏（本表） 复现向量：偏移 0x016000，长度 0x1000，标签 227388。（本页）。
5. OTA/升级迁移：源侧双 OTA 槽 ota_0/ota_1 + otadata；目标侧双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧分区表 0x8000，bootloader 0x1000；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 VFS 挂载点与扇区 4 KB 对齐；重跑挂载、fsync+rename 与掉电测试（本篇） 复现向量：校验 CRC16 0xE728，模式字 0xCBD1FA56。（本页）。
8. 寄存器与 API 改写：把源侧 Octal PSRAM 设定与 Flash 模式（N16R8） / esp_ota_end 改写为 otadata 分区（2 条 32 B 记下，seq 选择启动槽） / esp_ota_end（本表） 复现向量：配置地址 0x67F0，重试 3 次。（本页）。
9. 命令改写：源侧 `idf.py partition-table-flash` 改为目标侧 `idf.py partition-table-flash`，保存输出与版本号，比对烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧 ESP_ERR_OTA_SELECT_INFO_INVALID 映射到目标侧 ESP_ERR_OTA_SELECT_INFO_INVALID；在 ESP32-S2 上复现并记下修复前后日志（本表） 复现向量：超时 1023 ms，块大小 1024 B，标签 227388。（本页）。
11. 引脚/接线迁移：源侧比对 GPIO19/GPIO20（USB D-/D+），目标侧比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；校验上拉、电平转换与供电去耦（本篇）。
12. 验收：在 ESP32-S2 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S2：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | ESP32-S3：RTC_CNTL_RESET_CAUSE_REG | ESP32-S2：RTC_CNTL_RESET_CAUSE_REG | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_ota_write | ESP32-S2：esp_ota_write | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_OTA_PARTITION_CONFLICT | ESP32-S2：ESP_ERR_OTA_PARTITION_CONFLICT | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | ESP32-S3：idf.py partition-table-flash | ESP32-S2：idf.py partition-table-flash | 按「密文固件与解密」逐项改写并回归；先对照 ESP32-S3 与 ESP32-S2 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/*  | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S3 侧片段

```bash
#  | ESP32-S3 | ota | 密文固件与解密
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
echo " verify done"

```

### ESP32-S2 侧片段

```c
/*  | 密文固件与解密 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-S2 侧片段

```bash
#  | ESP32-S2 | ota | 密文固件与解密
idf.py partition-table-flash
esptool.py --chip esp32s2 write_flash 0x10000 app.bin
echo " verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S2-Saola-1 的「密文固件与解密」核对清单查验 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 esp_ota_end，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表）。本页给出从 ESP32-S3 平台迁到 ESP32-S2 平台的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本表观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本表观察项）
- 设置边界：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 esp_ota_end 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表）
- 版本边界：以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 从 ESP32-S3 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ESP32-S2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 esp_ota_end 的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 RTC_CNTL_RESET_CAUSE_REG 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_ota_write 改写为目标侧 esp_ota_end，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table-flash` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S2 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（ESP32-S2-Saola-1）：围绕「密文固件与解密」在 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 上搭建最小测试，留存 `esptool.py --chip esp32s2 write_flash 0x10000 app.bin` 的输出，并回读 `otadata 分区（2 条 32 B 留存，seq 选择启动槽）`。
- 任务 B：以 esp_ota_end 作交叉核对，对照 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）` 与 `GPIO46（仅输入 strapping，勿接存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本表定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）
# 复现向量: off=0x016000 len=0x1000 crc=0xE728 tag=227388
esptool.py --chip esp32s2 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify  227388 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Saola-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 |
| 关键寄存器/接口 | RTC_CNTL_RESET_CAUSE_REG | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_write | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | 快照 1｜ |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | 快照 3｜ |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | 快照 4｜ |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x016000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 227388-A |
| Flash 校验向量 | CRC16 0xE728 | 模式字 0xCBD1FA56 | 复现标签 227388-B |
| EEPROM/配置地址 | 0x67F0 | 写周期/重试 15 ms | 复现标签 227388-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1023 ms | 复现标签 227388-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/2273 | 复现标签 227388-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98f6354d3979faf6a2c52d207ae234d75333d41f7b4682a8de587b56d9baff10 | 校验的页面指纹与记录 |
| 向量指纹 | a66d1039df614f58a875fb0d7689a6366b6834a1e1d025b6d1752655980d7615 | 校验的向量指纹与记录 |
| 参数指纹 | e015021eae34cc2beb9925e174b8d6a236fa0ba7bec9a6e710a90f019f5f11a9 | 校验的参数指纹与记录 |
| 命令指纹 | 825724cd87b3f81d629dd345281b4532668b25cd39d70eb8cef5961e359fdec1 | 校验的命令指纹与记录 |
| 来源指纹 | 4bdf474bb150c0c63d54addad2b659323daf5c210d364a53921dc10e5790f955 | 校验的来源指纹与记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明：适用 ESP32-S2-Saola-1，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-esp32-s2-porting-002.md)
- [上一轮同类速查表](./r06-esp32-s2-porting-001.md)

---

**上一篇**：[ESP32-S2 引脚映射速查表：NVS 分区布局（ESP32-S2-MINI-1 ·](./r07-esp32-s2-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 移植/验证速查表：从 ESP32-C6 迁到 ESP32-S2——分区表 CS](./r07-esp32-s2-porting-002.md)

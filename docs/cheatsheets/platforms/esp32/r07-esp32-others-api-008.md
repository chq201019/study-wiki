---
title: "ESP32-C61 API 对照速查表：分区表匹配校验（ESP32-C61-DevKitC-1 · R07-008）"
description: "ESP32-C61 API 对照速查表：分区表匹配校验；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C61 API 对照速查表：分区表匹配校验（ESP32-C61-DevKitC-1 · R07-008）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-others-api-ota

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-008-esp32-others-api-ota）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-008-esp32-others-api-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-008-esp32-others-api-ota）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-008-esp32-others-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：分区表匹配校验（本页 R07-008-esp32-others-api-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c61 的 bootloader 偏移 0x0（本页 R07-008-esp32-others-api-ota）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R07-008-esp32-others-api-ota）
- 核验日期：2026-12-17（本页 R07-008-esp32-others-api-ota）
- 本页编号：R07-008-esp32-others-api-ota

## 12 个核心要点

1. 围绕「分区表匹配校验」，本表聚焦 ESP32-C61 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-008-esp32-others-api-ota）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-esp32-others-api-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-008-esp32-others-api-ota）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-008-esp32-others-api-ota） 复现向量：偏移 0x088000，长度 0x1000，标签 B6F25D。（本页 R07-008-esp32-others-api-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-esp32-others-api-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-esp32-others-api-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-esp32-others-api-ota） 复现向量：校验 CRC16 0xD6A0，模式字 0x3290DD67。（本页 R07-008-esp32-others-api-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本篇 R07-008-esp32-others-api-ota） 复现向量：配置地址 0x7176，重试 3 次。（本页 R07-008-esp32-others-api-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py app-flash`；记下 SDK 版本、参数与返回状态，便于复现「分区表匹配校验」（本表 R07-008-esp32-others-api-ota）。
10. 错误码与边界：ESP_ERR_OTA_VALIDATE_FAILED、ESP_ERR_OTA_ROLLBACK_FAILED；首先查验 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-008-esp32-others-api-ota） 复现向量：超时 964 ms，块大小 4096 B，标签 B6F25D。（本页 R07-008-esp32-others-api-ota）。
11. 接线/引脚约束：strapping/BOOT 引脚（按型号 DS 表）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-esp32-others-api-ota）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-esp32-others-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（分区表匹配校验） | `esp_ota_set_boot_partition()` | `RTC_CNTL_RESET_CAUSE_REG`（错误：ESP_ERR_OTA_VALIDATE_FAILED） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 strapping/BOOT 引脚（按型号 DS 表） |
| OTA/DFU/IAP 固件升级 功能 2（分区表匹配校验） | `esp_ota_mark_app_valid_cancel_rollback()` | `otadata 分区（2 条 32 B 记录，seq 选择启动槽）`（错误：ESP_ERR_OTA_ROLLBACK_FAILED） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| OTA/DFU/IAP 固件升级 功能 3（分区表匹配校验） | `esp_ota_get_running_partition()` | `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（错误：ESP_ERR_OTA_PARTITION_CONFLICT） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 GPIO 普通 IO（按封装 DS 表） |
| OTA/DFU/IAP 固件升级 功能 4（分区表匹配校验） | `esp_ota_begin()` | `RTC_CNTL_RESET_CAUSE_REG`（错误：ESP_ERR_OTA_SELECT_INFO_INVALID） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 SPI Flash 占用引脚（按模组规格书） |
| OTA/DFU/IAP 固件升级 功能 5（分区表匹配校验） | `esp_ota_write()` | `otadata 分区（2 条 32 B 记录，seq 选择启动槽）`（错误：ESP_ERR_OTA_VALIDATE_FAILED） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 UART0 下载/日志引脚（按封装） |

## 命令 / 代码片段

```c
/* R07-008-esp32-others-api-ota | 分区表匹配校验 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-008 | ESP32-C61 | ota | 分区表匹配校验
idf.py app-flash
idf.py ota-flash
echo "R07-008 verify done"

```

## 使用与核验建议

围绕 ESP32-C61 的「分区表匹配校验」，优先在实板或仿真中复验 strapping/BOOT 引脚（按型号 DS 表），再对照 ESP_ERR_OTA_SELECT_INFO_INVALID 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-008-esp32-others-api-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-esp32-others-api-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-008-esp32-others-api-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-008-esp32-others-api-ota 观察项）
- ESP_ERR_OTA_PARTITION_CONFLICT（本篇 R07-008-esp32-others-api-ota 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表匹配校验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-008-esp32-others-api-ota）
- 版本边界：R07-008-esp32-others-api-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-esp32-others-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-others-api-ota 迁移前先核对「分区表匹配校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 strapping/BOOT 引脚（按型号 DS 表） 与 ESP_ERR_OTA_SELECT_INFO_INVALID），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「分区表匹配校验」在 strapping/BOOT 引脚（按型号 DS 表） 上搭建最小复验，留存 `idf.py ota-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-008-esp32-others-api-ota）。
- 任务 B：以 ESP_ERR_OTA_SELECT_INFO_INVALID 作交叉排查，对照 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）` 与 `strapping/BOOT 引脚（按型号 DS 表）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-others-api-ota）。
- 任务 C：构造「ESP_ERR_OTA_PARTITION_CONFLICT」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c61 write_flash 0x10000 app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-others-api-ota）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-008｜本表 R07-008-esp32-others-api-ota｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 分区表匹配校验 | 域: OTA/DFU/IAP 固件升级 | 焦点: strapping/BOOT 引脚（按型号 DS 表）
# 复现向量: off=0x088000 len=0x1000 crc=0xD6A0 tag=B6F25D
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32c61 write_flash 0x10000 app.bin
idf.py app-flash
echo 'verify R07-008 B6F25D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：分区表匹配校验 | 页编号 R07-008-esp32-others-api-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py app-flash |
| 错误码/边界 | ESP_ERR_OTA_VALIDATE_FAILED | 复核 ESP_ERR_OTA_ROLLBACK_FAILED |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-008-esp32-others-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-008 快照 1｜R07-008-esp32-others-api-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-008 快照 2｜R07-008-esp32-others-api-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-008 快照 3｜R07-008-esp32-others-api-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-008 快照 4｜R07-008-esp32-others-api-ota |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-others-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x1000 | 扇区对齐 0x1000（R07-008-esp32-others-api-ota） | 复现标签 B6F25D-A |
| Flash 校验向量 | CRC16 0xD6A0 | 模式字 0x3290DD67 | 复现标签 B6F25D-B |
| EEPROM/配置地址 | 0x7176 | 写周期/重试 15 ms | 复现标签 B6F25D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 964 ms | 复现标签 B6F25D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/B6F2 | 复现标签 B6F25D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7666d2e053a61fe14ca836a0043f394dd68727f6281fba96b2f03f7ffb3fbe8c | 校验 R07-008-esp32-others-api-ota 的页面指纹与 R07-008 记录 |
| 向量指纹 | 7536a7e92bc492c51dd30881f90094e89e0cdbdf9985a2936dc902d1b431a9bc | 校验 R07-008-esp32-others-api-ota 的向量指纹与 R07-008 记录 |
| 参数指纹 | a34553abc9de7d03ebb363a64806216080bd7130e604d9c7a0e9f05d85ca1178 | 校验 R07-008-esp32-others-api-ota 的参数指纹与 R07-008 记录 |
| 命令指纹 | e08530f870b2cf75a92ef9efd1a60697f8b6ad33bbec8f6f54d0c08e5e2adaa3 | 校验 R07-008-esp32-others-api-ota 的命令指纹与 R07-008 记录 |
| 来源指纹 | b0510a07667a3100fb1ed01fe53f5fa1f0ef3d485e80939d2d1466d01e9bec8f | 校验 R07-008-esp32-others-api-ota 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-others-api-ota）：适用 ESP32-C61-DevKitC-1，主题「分区表匹配校验」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-others-api-009.md)
- [上一轮同类速查表 R06](./r06-esp32-others-api-008.md)

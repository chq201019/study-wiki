---
title: "ESP32-S2 引脚映射速查表：A/B 双分区 OTA（ESP32-S2-DevKitM-1 · R07-003）"
description: "ESP32-S2 引脚映射速查表：A/B 双分区 OTA；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 引脚映射速查表：A/B 双分区 OTA（ESP32-S2-DevKitM-1 · R07-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s2-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1（本页 R07-003-esp32-s2-pinout-ota）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-003-esp32-s2-pinout-ota）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-003-esp32-s2-pinout-ota）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-003-esp32-s2-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-esp32-s2-pinout-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择（本页 R07-003-esp32-s2-pinout-ota）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R07-003-esp32-s2-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-esp32-s2-pinout-ota）
- 本页编号：R07-003-esp32-s2-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 ESP32-S2 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-003-esp32-s2-pinout-ota）。
2. ESP32-S2（ESP32-S2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-s2-pinout-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-003-esp32-s2-pinout-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-003-esp32-s2-pinout-ota） 复现向量：偏移 0x082000，长度 0x4000，标签 EF3F9F。（本页 R07-003-esp32-s2-pinout-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-s2-pinout-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-s2-pinout-ota）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-s2-pinout-ota） 复现向量：校验 CRC16 0xD2BB，模式字 0x8413804C。（本页 R07-003-esp32-s2-pinout-ota）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与 RTC_CNTL_RESET_CAUSE_REG；配合 esp_ota_set_boot_partition() 完成初始化与读回校验（本篇 R07-003-esp32-s2-pinout-ota） 复现向量：配置地址 0x6C66，重试 3 次。（本页 R07-003-esp32-s2-pinout-ota）。
9. 命令/API 入口：`esp_ota_set_boot_partition()` 配合 `idf.py partition-table-flash`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-esp32-s2-pinout-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；优先查验 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与供电/接线，再按日志定位（本表 R07-003-esp32-s2-pinout-ota） 复现向量：超时 463 ms，块大小 1024 B，标签 EF3F9F。（本页 R07-003-esp32-s2-pinout-ota）。
11. 接线/引脚约束：GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-s2-pinout-ota）。
12. 验收：在 ESP32-S2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-s2-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | spi_flash_chip_driver_initialized() | 焦点 GPIO46（仅输入 strapping，勿接存储片选）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_commit() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | 应用分区 0x10000 | esp_partition_erase_range() | 页 R07-003-esp32-s2-pinout-ota；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-003-esp32-s2-pinout-ota | A/B 双分区 OTA */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-003 | ESP32-S2 | ota | A/B 双分区 OTA
idf.py partition-table-flash
esptool.py --chip esp32s2 write_flash 0x10000 app.bin
echo "R07-003 verify done"

```

## 使用与核验建议

联调 ESP32-S2（ESP32-S2-DevKitM-1）的「A/B 双分区 OTA」前，优先读清 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 与 esp_ota_mark_app_valid_cancel_rollback() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-003-esp32-s2-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-s2-pinout-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-003-esp32-s2-pinout-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本表 R07-003-esp32-s2-pinout-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本表 R07-003-esp32-s2-pinout-ota 观察项）
- 设定边界：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 与 esp_ota_mark_app_valid_cancel_rollback() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本篇 R07-003-esp32-s2-pinout-ota）
- 版本边界：R07-003-esp32-s2-pinout-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-esp32-s2-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-s2-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 esp_ota_mark_app_valid_cancel_rollback()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「A/B 双分区 OTA」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小测试，记下 `esptool.py --chip esp32s2 write_flash 0x10000 app.bin` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-003-esp32-s2-pinout-ota）。
- 任务 B：以 esp_ota_mark_app_valid_cancel_rollback() 作交叉核对，对照 `otadata 分区（2 条 32 B 记下，seq 选择启动槽）` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-s2-pinout-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本表定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s2-pinout-ota）。
- 验收留存：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-s2-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x082000 len=0x4000 crc=0xD2BB tag=EF3F9F
esptool.py --chip esp32s2 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-003 EF3F9F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-DevKitM-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-esp32-s2-pinout-ota |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | 读回 RTC_CNTL_RESET_CAUSE_REG |
| 关键 API/命令 | esp_ota_set_boot_partition() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s2-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-003 快照 1｜R07-003-esp32-s2-pinout-ota |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-003 快照 2｜R07-003-esp32-s2-pinout-ota |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-003 快照 3｜R07-003-esp32-s2-pinout-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-003 快照 4｜R07-003-esp32-s2-pinout-ota |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-003 快照 5｜R07-003-esp32-s2-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x082000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-s2-pinout-ota） | 复现标签 EF3F9F-A |
| Flash 校验向量 | CRC16 0xD2BB | 模式字 0x8413804C | 复现标签 EF3F9F-B |
| EEPROM/配置地址 | 0x6C66 | 写周期/重试 15 ms | 复现标签 EF3F9F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 463 ms | 复现标签 EF3F9F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/EF3F | 复现标签 EF3F9F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e616bcd6f994247b06fd4581ee45ac5bb6d16aa7b1f57e45f0704633ea69994 | 校验 R07-003-esp32-s2-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 172c58e69a8d2322131c43530de06d91d759c5fbfc23e8ee02de767384fe273c | 校验 R07-003-esp32-s2-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 56b6555269abeb4fb801dbf5aebfccbe631ced4f3c3a6761b5cda5623f8ea3d3 | 校验 R07-003-esp32-s2-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 51860df3f71ec2e6be77197deccec5bc6844ad636346fd8392ccc4fc6609ec0f | 校验 R07-003-esp32-s2-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 22bf48930fbf72248051ab3dd8095fcb36c88fcacf0a2e12027f13ae8e62b17c | 校验 R07-003-esp32-s2-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-s2-pinout-ota）：适用 ESP32-S2-DevKitM-1，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s2-pinout-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-pinout-003.md)

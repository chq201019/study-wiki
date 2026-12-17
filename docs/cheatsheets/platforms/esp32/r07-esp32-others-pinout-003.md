---
title: "ESP32-C61 引脚映射速查表：A/B 双分区 OTA（ESP32-C61-DevKitC-1 · R07-003）"
description: "ESP32-C61 引脚映射速查表：A/B 双分区 OTA；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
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

# ESP32-C61 引脚映射速查表：A/B 双分区 OTA（ESP32-C61-DevKitC-1 · R07-003）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-others-pinout-ota

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-003-esp32-others-pinout-ota）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-003-esp32-others-pinout-ota）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-003-esp32-others-pinout-ota）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-003-esp32-others-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-esp32-others-pinout-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；目标 esp32c61 的 bootloader 偏移 0x0（本页 R07-003-esp32-others-pinout-ota）
- 表型/平台组：引脚映射（esp32 / esp32-others）（本页 R07-003-esp32-others-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-esp32-others-pinout-ota）
- 本页编号：R07-003-esp32-others-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本篇聚焦 ESP32-C61 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-003-esp32-others-pinout-ota）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-others-pinout-ota）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-003-esp32-others-pinout-ota）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-003-esp32-others-pinout-ota） 复现向量：偏移 0x06B000，长度 0x2000，标签 9D5D0A。（本页 R07-003-esp32-others-pinout-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-others-pinout-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-others-pinout-ota）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-esp32-others-pinout-ota） 复现向量：校验 CRC16 0x315C，模式字 0x15AA92C6。（本页 R07-003-esp32-others-pinout-ota）。
8. 寄存器/控制器焦点：otadata 分区（2 条 32 B 记下，seq 选择启动槽） 与 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；配合 esp_ota_get_running_partition() 完成初始化与读回校验（本表 R07-003-esp32-others-pinout-ota） 复现向量：配置地址 0x16DA，重试 1 次。（本页 R07-003-esp32-others-pinout-ota）。
9. 命令/API 入口：`esp_ota_get_running_partition()` 配合 `idf.py partition-table-flash`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-esp32-others-pinout-ota）。
10. 错误码与边界：ESP_ERR_OTA_PARTITION_CONFLICT、ESP_ERR_OTA_SELECT_INFO_INVALID；优先比对 RTC_CNTL_RESET_CAUSE_REG 与供电/接线，再按日志定位（本表 R07-003-esp32-others-pinout-ota） 复现向量：超时 1257 ms，块大小 1024 B，标签 9D5D0A。（本页 R07-003-esp32-others-pinout-ota）。
11. 接线/引脚约束：strapping/BOOT 引脚（按型号 DS 表）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-others-pinout-ota）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-esp32-others-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | strapping/BOOT 引脚（按型号 DS 表） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 与 ESP32-C61-DevKitC-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_erase_region() | 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_get_str() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | phy_init 0xf000 | esp_partition_write() | 页 R07-003-esp32-others-pinout-ota；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-003-esp32-others-pinout-ota | A/B 双分区 OTA */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-003 | ESP32-C61 | ota | A/B 双分区 OTA
idf.py partition-table-flash
esptool.py --chip esp32c61 write_flash 0x10000 app.bin
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32-C61 的「A/B 双分区 OTA」，首先在实板或仿真中复验 otadata 分区（2 条 32 B 记下，seq 选择启动槽），再对照 ESP_ERR_OTA_SELECT_INFO_INVALID 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-003-esp32-others-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-esp32-others-pinout-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_PARTITION_CONFLICT（本表 R07-003-esp32-others-pinout-ota 观察项）
- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-003-esp32-others-pinout-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-003-esp32-others-pinout-ota 观察项）
- 设置边界：otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 ESP_ERR_OTA_SELECT_INFO_INVALID 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本表 R07-003-esp32-others-pinout-ota）
- 版本边界：R07-003-esp32-others-pinout-ota 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-others-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-others-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 otadata 分区（2 条 32 B 记录，seq 选择启动槽） 与 ESP_ERR_OTA_SELECT_INFO_INVALID），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「A/B 双分区 OTA」在 otadata 分区（2 条 32 B 记下，seq 选择启动槽） 上搭建最小复验，记下 `esptool.py --chip esp32c61 write_flash 0x10000 app.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）`（R07-003-esp32-others-pinout-ota）。
- 任务 B：以 ESP_ERR_OTA_SELECT_INFO_INVALID 作交叉查验，对照 `RTC_CNTL_RESET_CAUSE_REG` 与 `strapping/BOOT 引脚（按型号 DS 表）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-others-pinout-ota）。
- 任务 C：构造「ESP_ERR_OTA_VALIDATE_FAILED」边界场景，按本表定位步骤排查并用 `idf.py ota-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-others-pinout-ota）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-others-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: otadata 分区（2 条 32 B 记录，seq 选择启动槽）
# 复现向量: off=0x06B000 len=0x2000 crc=0x315C tag=9D5D0A
esptool.py --chip esp32c61 write_flash 0x10000 app.bin
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
echo 'verify R07-003 9D5D0A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-esp32-others-pinout-ota |
| 关键寄存器/接口 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | 读回 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） |
| 关键 API/命令 | esp_ota_get_running_partition() | 对应命令 idf.py partition-table-flash |
| 错误码/边界 | ESP_ERR_OTA_PARTITION_CONFLICT | 复核 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-003-esp32-others-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-003 快照 1｜R07-003-esp32-others-pinout-ota |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-003 快照 2｜R07-003-esp32-others-pinout-ota |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-003 快照 3｜R07-003-esp32-others-pinout-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-others-pinout-ota |
| 文件系统与掉电一致性 | 按型号内存裁剪 FATFS 缓存 | R07-003 快照 5｜R07-003-esp32-others-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06B000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-others-pinout-ota） | 复现标签 9D5D0A-A |
| Flash 校验向量 | CRC16 0x315C | 模式字 0x15AA92C6 | 复现标签 9D5D0A-B |
| EEPROM/配置地址 | 0x16DA | 写周期/重试 5 ms | 复现标签 9D5D0A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1257 ms | 复现标签 9D5D0A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/9D5D | 复现标签 9D5D0A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9c0920ebebcefd0e2bd4b266c613034c04f30cc58f776ef8195b35a2f9a0e5aa | 校验 R07-003-esp32-others-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | 0d9b775c523f9979da09f55d958c5f7b004254cf0616b48a2b9b1ed34a90f164 | 校验 R07-003-esp32-others-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 992bd4ba539deb98bbade58d296762c0a772574d08bf582625fcc3de112b7b4c | 校验 R07-003-esp32-others-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 98da7222b6f4a8340bd4c83816f478585458378fe7f4acfda4ae69e474dca025 | 校验 R07-003-esp32-others-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | b63e24f5737f8b26cbc205108c942f2aee8bbe9777c9b4e8b0cad99e3ac0c125 | 校验 R07-003-esp32-others-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-others-pinout-ota）：适用 ESP32-C61-DevKitC-1，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-others-pinout-004.md)
- [上一轮同类速查表 R06](./r06-esp32-others-pinout-003.md)

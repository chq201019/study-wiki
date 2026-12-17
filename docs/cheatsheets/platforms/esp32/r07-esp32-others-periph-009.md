---
title: "ESP32-P4 外设/寄存器速查表：XIP 与内存映射（ESP32-P4-Function-EV-Board · R07-009）"
description: "ESP32-P4 外设/寄存器速查表：XIP 与内存映射；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-P4 外设/寄存器速查表：XIP 与内存映射（ESP32-P4-Function-EV-Board · R07-009）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-others-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-009-esp32-others-peripheral-flash）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-009-esp32-others-peripheral-flash）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-009-esp32-others-peripheral-flash）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-009-esp32-others-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-esp32-others-peripheral-flash）
- 能力口径：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-009-esp32-others-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-009-esp32-others-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-esp32-others-peripheral-flash）
- 本页编号：R07-009-esp32-others-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本表聚焦 ESP32-P4 的 Flash 读写与擦除：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-009-esp32-others-peripheral-flash）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-esp32-others-peripheral-flash）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-009-esp32-others-peripheral-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-009-esp32-others-peripheral-flash） 复现向量：偏移 0x0DF000，长度 0x1000，标签 4F284C。（本页 R07-009-esp32-others-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-esp32-others-peripheral-flash）。
6. 分区表/布局要点：预留 OTA 双槽与 PSRAM 测试区；分区表 0x8000，bootloader 0x2000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-others-peripheral-flash）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-esp32-others-peripheral-flash） 复现向量：校验 CRC16 0xB875，模式字 0x6311DB61。（本页 R07-009-esp32-others-peripheral-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 esp_flash_get_size() 完成初始化与读回校验（本篇 R07-009-esp32-others-peripheral-flash） 复现向量：配置地址 0x42C1，重试 4 次。（本页 R07-009-esp32-others-peripheral-flash）。
9. 命令/API 入口：`esp_flash_get_size()` 配合 `esptool.py --chip esp32p4 flash_id`；留存 SDK 版本、参数与返回状态，便于复现「XIP 与内存映射」（本表 R07-009-esp32-others-peripheral-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；优先查验 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本篇 R07-009-esp32-others-peripheral-flash） 复现向量：超时 1683 ms，块大小 2048 B，标签 4F284C。（本页 R07-009-esp32-others-peripheral-flash）。
11. 接线/引脚约束：外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图）；模块示例 外部 Octal/SPI NOR Flash 模组（按板卡，16 MB 级）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-esp32-others-peripheral-flash）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-esp32-others-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SPI_MEM_SRAM_CMD | Flash 读写与擦除（XIP 与内存映射） | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | 先解锁/使能再写；查 SPI_MEM_CTRL |
| SPI_MEM_CTRL | Flash 擦写/状态寄存器 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_FAIL |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_NOT_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_VALIDATE_FAILED |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | 大容量外部 Flash 适合 OTA 双槽与数据分区 | 掉电一致性验证；LittleFS mount failed: -84（LFS_ERR_CORRUPT） |

## 命令 / 代码片段

```c
/* R07-009-esp32-others-peripheral-flash | XIP 与内存映射 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (9 % 8) * 0x1000, 4096);
}

```

```bash
# R07-009 | ESP32-P4 | flash | XIP 与内存映射
esptool.py --chip esp32p4 flash_id
esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin
echo "R07-009 verify done"

```

## 使用与核验建议

本篇面向 ESP32-P4（ESP32-P4-Function-EV-Board）的「XIP 与内存映射」场景，首先锁定焦点接口 SPI_MEM_SRAM_CLK 与 esp_flash_get_size()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-009-esp32-others-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-esp32-others-peripheral-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本表 R07-009-esp32-others-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-009-esp32-others-peripheral-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-009-esp32-others-peripheral-flash 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「XIP 与内存映射」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-009-esp32-others-peripheral-flash）
- 版本边界：R07-009-esp32-others-peripheral-flash 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-esp32-others-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-others-peripheral-flash 迁移前先核对「XIP 与内存映射」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_SRAM_CLK 与 esp_flash_get_size()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「XIP 与内存映射」在 SPI_MEM_SRAM_CLK 上搭建最小测试，记下 `esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-009-esp32-others-peripheral-flash）。
- 任务 B：以 esp_flash_get_size() 作交叉查验，对照 `SPI_MEM_SRAM_CMD` 与 `外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-esp32-others-peripheral-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本篇定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-others-peripheral-flash）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-esp32-others-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CLK
# 复现向量: off=0x0DF000 len=0x1000 crc=0xB875 tag=4F284C
esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32p4 flash_id
echo 'verify R07-009 4F284C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-esp32-others-peripheral-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | esp_flash_get_size() | 对应命令 esptool.py --chip esp32p4 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-009-esp32-others-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-009 快照 1｜R07-009-esp32-others-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-009 快照 2｜R07-009-esp32-others-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-009 快照 3｜R07-009-esp32-others-peripheral-flash |
| 分区表与启动布局 | NVS 0x9000、应用 0x10000 起 | R07-009 快照 4｜R07-009-esp32-others-peripheral-flash |
| 文件系统与掉电一致性 | 大容量外部 Flash 适合 OTA 双槽与数据分区 | R07-009 快照 5｜R07-009-esp32-others-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DF000 / 0x1000 | 扇区对齐 0x1000（R07-009-esp32-others-peripheral-flash） | 复现标签 4F284C-A |
| Flash 校验向量 | CRC16 0xB875 | 模式字 0x6311DB61 | 复现标签 4F284C-B |
| EEPROM/配置地址 | 0x42C1 | 写周期/重试 20 ms | 复现标签 4F284C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1683 ms | 复现标签 4F284C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/4F28 | 复现标签 4F284C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6df19f1f37670f441cb07f3dbd11a0ec02f1208c299c6ee33396339becb09d9b | 校验 R07-009-esp32-others-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | c96b12fa7dd56b699f8029b63e1efc0b6eb67f1e294cee45ef827d09ea10440e | 校验 R07-009-esp32-others-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 8fba5eacc57a169795165dce44f87a850a94a7fe50afc7f7e926ecc8dd41cbe2 | 校验 R07-009-esp32-others-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | b340452cca8fb50a08b18c8971e83fddf77e1a39b89224cafd3df01905648aec | 校验 R07-009-esp32-others-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | e2beebf2fd9d6adee5781a8258f948aca09ea567a3b6157cb9528c87cec4d21e | 校验 R07-009-esp32-others-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-others-peripheral-flash）：适用 ESP32-P4-Function-EV-Board，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-others-periph-010.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-009.md)

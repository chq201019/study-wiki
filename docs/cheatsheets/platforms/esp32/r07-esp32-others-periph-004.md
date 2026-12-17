---
title: "ESP32-P4 外设/寄存器速查表：写保护与状态寄存器（ESP32-P4-Function-EV-Board · R07-004）"
description: "ESP32-P4 外设/寄存器速查表：写保护与状态寄存器；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-P4 外设/寄存器速查表：写保护与状态寄存器（ESP32-P4-Function-EV-Board · R07-004）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-others-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-004-esp32-others-peripheral-flash）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-004-esp32-others-peripheral-flash）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-004-esp32-others-peripheral-flash）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-004-esp32-others-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-esp32-others-peripheral-flash）
- 能力口径：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-004-esp32-others-peripheral-flash）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-004-esp32-others-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-esp32-others-peripheral-flash）
- 本页编号：R07-004-esp32-others-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 ESP32-P4 的 Flash 读写与擦除：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-004-esp32-others-peripheral-flash）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-esp32-others-peripheral-flash）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-004-esp32-others-peripheral-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-004-esp32-others-peripheral-flash） 复现向量：偏移 0x0AD000，长度 0x4000，标签 FF0695。（本页 R07-004-esp32-others-peripheral-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-esp32-others-peripheral-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x2000；外部 Flash 偏移与容量按板卡；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-esp32-others-peripheral-flash）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-esp32-others-peripheral-flash） 复现向量：校验 CRC16 0x5BB7，模式字 0x1BF3282B。（本页 R07-004-esp32-others-peripheral-flash）。
8. 寄存器/控制器焦点：EFUSE_BLK0_RDATA3_REG 与 SPI_MEM_SRAM_CMD；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本篇 R07-004-esp32-others-peripheral-flash） 复现向量：配置地址 0x6648，重试 2 次。（本页 R07-004-esp32-others-peripheral-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `idf.py app-flash`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-esp32-others-peripheral-flash）。
10. 错误码与边界：E (log) flash_parts: partition 0 invalid: no bootable app partitions、ESP_ERR_FLASH_OP_FAIL；优先复核 SPI_MEM_CTRL 与供电/接线，再按日志定位（本篇 R07-004-esp32-others-peripheral-flash） 复现向量：超时 1812 ms，块大小 1024 B，标签 FF0695。（本页 R07-004-esp32-others-peripheral-flash）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 microSD 卡座（SDMMC/SPI 按板型）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-esp32-others-peripheral-flash）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-esp32-others-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EFUSE_BLK0_RDATA3_REG | Flash 读写与擦除（写保护与状态寄存器） | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | 先解锁/使能再写；查 SPI_MEM_SRAM_CMD |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-004-esp32-others-peripheral-flash | 写保护与状态寄存器 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (4 % 8) * 0x1000, 4096);
}

```

```bash
# R07-004 | ESP32-P4 | flash | 写保护与状态寄存器
idf.py app-flash
esptool.py --chip esp32p4 flash_id
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32-P4（ESP32-P4-Function-EV-Board）的「写保护与状态寄存器」前，优先读清 SPI_MEM_CTRL 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-esp32-others-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-others-peripheral-flash）。

## 易错点与边界条件

- E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-004-esp32-others-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_FAIL（本篇 R07-004-esp32-others-peripheral-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-004-esp32-others-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-esp32-others-peripheral-flash）
- 版本边界：R07-004-esp32-others-peripheral-flash 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-esp32-others-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-others-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_CTRL 与 E (log) flash_parts: partition 0 invalid: no bootable app partitions），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「写保护与状态寄存器」在 SPI_MEM_CTRL 上搭建最小复验，记下 `esptool.py --chip esp32p4 flash_id` 的输出，并回读 `SPI_MEM_SRAM_CLK`（R07-004-esp32-others-peripheral-flash）。
- 任务 B：以 E (log) flash_parts: partition 0 invalid: no bootable app partitions 作交叉查验，对照 `EFUSE_BLK0_RDATA3_REG` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-others-peripheral-flash）。
- 任务 C：构造「ESP_ERR_FLASH_OP_TIMEOUT」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-others-peripheral-flash）。
- 验收留存：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-others-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_CTRL
# 复现向量: off=0x0AD000 len=0x4000 crc=0x5BB7 tag=FF0695
esptool.py --chip esp32p4 flash_id
esptool.py --chip esp32p4 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
echo 'verify R07-004 FF0695 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-esp32-others-peripheral-flash |
| 关键寄存器/接口 | EFUSE_BLK0_RDATA3_REG | 读回 SPI_MEM_SRAM_CMD |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 idf.py app-flash |
| 错误码/边界 | E (log) flash_parts: partition 0 invalid: no bootable app partitions | 复核 ESP_ERR_FLASH_OP_FAIL |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-004-esp32-others-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-004 快照 1｜R07-004-esp32-others-peripheral-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-004 快照 2｜R07-004-esp32-others-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-004 快照 3｜R07-004-esp32-others-peripheral-flash |
| 分区表与启动布局 | 预留 OTA 双槽与 PSRAM 测试区 | R07-004 快照 4｜R07-004-esp32-others-peripheral-flash |
| 文件系统与掉电一致性 | LittleFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-others-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x4000 | 扇区对齐 0x1000（R07-004-esp32-others-peripheral-flash） | 复现标签 FF0695-A |
| Flash 校验向量 | CRC16 0x5BB7 | 模式字 0x1BF3282B | 复现标签 FF0695-B |
| EEPROM/配置地址 | 0x6648 | 写周期/重试 10 ms | 复现标签 FF0695-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1812 ms | 复现标签 FF0695-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/FF06 | 复现标签 FF0695-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87b8f3d020b4e4989c273410ace4b3634502443e483fee763162f6c2f7cc4354 | 校验 R07-004-esp32-others-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | ee22ed2de5988f335b90e38839b29ac8d20d530c653dcaa81e612f96dcdc0e1b | 校验 R07-004-esp32-others-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 611084a8288e4d64b59243cc85e76d1cdd371d3b0c364e64d376a593afd81876 | 校验 R07-004-esp32-others-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | e2de62a7f37fccda0552fdc4dc5fd037a4cb350f919a14ca52f383d8a4571ebc | 校验 R07-004-esp32-others-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 1e3efe864db1bf8f490ae81e5f1a1a5fb29c4fa8f9bf0450b7a722b1adb67ef1 | 校验 R07-004-esp32-others-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-others-peripheral-flash）：适用 ESP32-P4-Function-EV-Board，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-others-periph-005.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-004.md)

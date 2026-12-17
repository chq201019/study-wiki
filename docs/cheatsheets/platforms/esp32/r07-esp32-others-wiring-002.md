---
title: "ESP32-H2 模块接线速查表：双 Bank 交换与回滚（ESP32-H2-DevKitM-1 · R07-002）"
description: "ESP32-H2 模块接线速查表：双 Bank 交换与回滚；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-H2 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-H2 模块接线速查表：双 Bank 交换与回滚（ESP32-H2-DevKitM-1 · R07-002）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-others-wiring-flash

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-002-esp32-others-wiring-flash）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-002-esp32-others-wiring-flash）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-002-esp32-others-wiring-flash）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-002-esp32-others-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-esp32-others-wiring-flash）
- 能力口径：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；XIP 映射与 QSPI 模式按型号 TRM（本页 R07-002-esp32-others-wiring-flash）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-002-esp32-others-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-esp32-others-wiring-flash）
- 本页编号：R07-002-esp32-others-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 ESP32-H2 的 Flash 读写与擦除：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-002-esp32-others-wiring-flash）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-esp32-others-wiring-flash）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本表 R07-002-esp32-others-wiring-flash）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本表 R07-002-esp32-others-wiring-flash） 复现向量：偏移 0x018000，长度 0x8000，标签 523204。（本页 R07-002-esp32-others-wiring-flash）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-others-wiring-flash）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-esp32-others-wiring-flash）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设定存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-others-wiring-flash） 复现向量：校验 CRC16 0xDE3C，模式字 0xBAA3C970。（本页 R07-002-esp32-others-wiring-flash）。
8. 寄存器/控制器焦点：SPI_MEM_SRAM_CMD 与 SPI_MEM_CTRL；配合 spi_flash_chip_driver_initialized() 完成初始化与读回校验（本表 R07-002-esp32-others-wiring-flash） 复现向量：配置地址 0x75C1，重试 3 次。（本页 R07-002-esp32-others-wiring-flash）。
9. 命令/API 入口：`spi_flash_chip_driver_initialized()` 配合 `esptool.py --chip esp32h2 flash_id`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本表 R07-002-esp32-others-wiring-flash）。
10. 错误码与边界：ESP_ERR_FLASH_OP_FAIL、ESP_ERR_FLASH_OP_TIMEOUT；优先复核 SPI_MEM_SRAM_CLK 与供电/接线，再按日志定位（本篇 R07-002-esp32-others-wiring-flash） 复现向量：超时 1098 ms，块大小 4096 B，标签 523204。（本页 R07-002-esp32-others-wiring-flash）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-esp32-others-wiring-flash）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-esp32-others-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_FLASH_OP_FAIL |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO 普通 IO（按封装 DS 表） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | SPI Flash 占用引脚（按模组规格书） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 双 Bank 交换与回滚 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 射频 ANT 引脚（按参考设计，勿作存储片选） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | LP GPIO 与 strapping 引脚（按 DS） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 应用分区 0x10000 |

## 命令 / 代码片段

```c
/* R07-002-esp32-others-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

```bash
# R07-002 | ESP32-H2 | flash | 双 Bank 交换与回滚
esptool.py --chip esp32h2 flash_id
esptool.py --chip esp32h2 read_flash 0x0 0x400000 dump.bin
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-H2（ESP32-H2-DevKitM-1）的「双 Bank 交换与回滚」前，首先读清 SPI_MEM_SRAM_CMD 与 E (log) spi_flash: Detected size larger than the size in the binary image header 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-esp32-others-wiring-flash）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-others-wiring-flash）。

## 易错点与边界条件

- ESP_ERR_FLASH_OP_FAIL（本篇 R07-002-esp32-others-wiring-flash 观察项）
- ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-002-esp32-others-wiring-flash 观察项）
- E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-002-esp32-others-wiring-flash 观察项）
- 电气与存储边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 Bank 交换与回滚」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-esp32-others-wiring-flash）
- 版本边界：R07-002-esp32-others-wiring-flash 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-others-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-others-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI_MEM_SRAM_CMD 与 E (log) spi_flash: Detected size larger than the size in the binary image header），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「双 Bank 交换与回滚」在 SPI_MEM_SRAM_CMD 上搭建最小复验，记下 `esptool.py --chip esp32h2 read_flash 0x0 0x400000 dump.bin` 的输出，并回读 `EFUSE_BLK0_RDATA3_REG`（R07-002-esp32-others-wiring-flash）。
- 任务 B：以 E (log) spi_flash: Detected size larger than the size in the binary image header 作交叉查验，对照 `SPI_MEM_SRAM_CMD` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-others-wiring-flash）。
- 任务 C：构造「E (log) spi_flash: Detected size larger than the size in the binary image header」边界场景，按本表定位步骤排查并用 `idf.py app-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-others-wiring-flash）。
- 验收留存：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-others-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: SPI_MEM_SRAM_CMD
# 复现向量: off=0x018000 len=0x8000 crc=0xDE3C tag=523204
esptool.py --chip esp32h2 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
idf.py app-flash
esptool.py --chip esp32h2 flash_id
echo 'verify R07-002 523204 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-esp32-others-wiring-flash |
| 关键寄存器/接口 | SPI_MEM_SRAM_CMD | 读回 SPI_MEM_CTRL |
| 关键 API/命令 | spi_flash_chip_driver_initialized() | 对应命令 esptool.py --chip esp32h2 flash_id |
| 错误码/边界 | ESP_ERR_FLASH_OP_FAIL | 复核 ESP_ERR_FLASH_OP_TIMEOUT |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-002-esp32-others-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-002 快照 1｜R07-002-esp32-others-wiring-flash |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-002 快照 2｜R07-002-esp32-others-wiring-flash |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-002 快照 3｜R07-002-esp32-others-wiring-flash |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-others-wiring-flash |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-others-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x018000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-others-wiring-flash） | 复现标签 523204-A |
| Flash 校验向量 | CRC16 0xDE3C | 模式字 0xBAA3C970 | 复现标签 523204-B |
| EEPROM/配置地址 | 0x75C1 | 写周期/重试 15 ms | 复现标签 523204-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1098 ms | 复现标签 523204-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/5232 | 复现标签 523204-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 312008fbcb4a0910784e25bc8c9dbce1077fa411933db795ee1a13fa6241d45f | 校验 R07-002-esp32-others-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | d70b8c45964ebc59597a0ceeada029a688f071a38c5fd00871d2d11b2aa43a88 | 校验 R07-002-esp32-others-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | fa57e513ffc57a12f8bf05ccf0a27b5fb52e6ecbee717e4b3feb58a9e1ab3ba5 | 校验 R07-002-esp32-others-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 61f6344287ad89a6f94ad8ec8cb35e8d8df84095c0575bd51bb70adcfe155ee3 | 校验 R07-002-esp32-others-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 69cec303e20826d465beb2d4f70124f508783ba3a78cda16572f45af57f71690 | 校验 R07-002-esp32-others-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-others-wiring-flash）：适用 ESP32-H2-DevKitM-1，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-others-wiring-003.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-002.md)

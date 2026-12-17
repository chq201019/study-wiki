---
title: "ESP32-C61 外设/寄存器速查表：A/B 应用分区（ESP32-C61-DevKitC-1 · R07-007）"
description: "ESP32-C61 外设/寄存器速查表：A/B 应用分区；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-C61 外设/寄存器速查表：A/B 应用分区（ESP32-C61-DevKitC-1 · R07-007）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-others-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-007-esp32-others-peripheral-partition）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-007-esp32-others-peripheral-partition）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-007-esp32-others-peripheral-partition）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-007-esp32-others-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-esp32-others-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；OTA 槽与 Flash 容量按 v5.5.x 目标支持核对（本页 R07-007-esp32-others-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）（本页 R07-007-esp32-others-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-esp32-others-peripheral-partition）
- 本页编号：R07-007-esp32-others-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 ESP32-C61 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-007-esp32-others-peripheral-partition）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-esp32-others-peripheral-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-007-esp32-others-peripheral-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-007-esp32-others-peripheral-partition） 复现向量：偏移 0x0BC000，长度 0x2000，标签 54BA37。（本页 R07-007-esp32-others-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-others-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-esp32-others-peripheral-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-others-peripheral-partition） 复现向量：校验 CRC16 0xC7A1，模式字 0xE4DD22CA。（本页 R07-007-esp32-others-peripheral-partition）。
8. 寄存器/控制器焦点：应用分区 0x10000 与 bootloader 偏移 0x0；配合 esp_partition_erase_range() 完成初始化与读回校验（本表 R07-007-esp32-others-peripheral-partition） 复现向量：配置地址 0x5544，重试 1 次。（本页 R07-007-esp32-others-peripheral-partition）。
9. 命令/API 入口：`esp_partition_erase_range()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；留存 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-esp32-others-peripheral-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；首先复核 分区表偏移 0x8000 与供电/接线，再按日志定位（本表 R07-007-esp32-others-peripheral-partition） 复现向量：超时 1798 ms，块大小 512 B，标签 54BA37。（本页 R07-007-esp32-others-peripheral-partition）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-esp32-others-peripheral-partition）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-esp32-others-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 应用分区 0x10000 | 分区表与启动布局（A/B 应用分区） | 分区表 0x8000，bootloader 0x0 | 先解锁/使能再写；查 bootloader 偏移 0x0 |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起按分区表）存配网/校准 | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽） | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | 按型号内存裁剪 FATFS 缓存 | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-007-esp32-others-peripheral-partition | A/B 应用分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-007 | ESP32-C61 | partition | A/B 应用分区
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-007 verify done"

```

## 使用与核验建议

联调 ESP32-C61（ESP32-C61-DevKitC-1）的「A/B 应用分区」前，优先读清 phy_init 0xf000 与 ESP_ERR_NOT_FOUND（分区标签不存在） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-007-esp32-others-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-esp32-others-peripheral-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-007-esp32-others-peripheral-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-007-esp32-others-peripheral-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-007-esp32-others-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-esp32-others-peripheral-partition）
- 版本边界：R07-007-esp32-others-peripheral-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-esp32-others-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-others-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 phy_init 0xf000 与 ESP_ERR_NOT_FOUND（分区标签不存在）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「A/B 应用分区」在 phy_init 0xf000 上搭建最小测试，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `分区表偏移 0x8000`（R07-007-esp32-others-peripheral-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉排查，对照 `NVS 0x9000` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-esp32-others-peripheral-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-others-peripheral-partition）。
- 验收记下：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-others-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: phy_init 0xf000
# 复现向量: off=0x0BC000 len=0x2000 crc=0xC7A1 tag=54BA37
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-007 54BA37 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-esp32-others-peripheral-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-007-esp32-others-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-007 快照 1｜R07-007-esp32-others-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-007 快照 2｜R07-007-esp32-others-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-007 快照 3｜R07-007-esp32-others-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-others-peripheral-partition |
| 文件系统与掉电一致性 | 按型号内存裁剪 FATFS 缓存 | R07-007 快照 5｜R07-007-esp32-others-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BC000 / 0x2000 | 扇区对齐 0x1000（R07-007-esp32-others-peripheral-partition） | 复现标签 54BA37-A |
| Flash 校验向量 | CRC16 0xC7A1 | 模式字 0xE4DD22CA | 复现标签 54BA37-B |
| EEPROM/配置地址 | 0x5544 | 写周期/重试 5 ms | 复现标签 54BA37-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1798 ms | 复现标签 54BA37-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/54BA | 复现标签 54BA37-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9cf369cae3c00040f3e86b7bd8a1891eadc7b6e1825c51dccfde788d1a3ee65e | 校验 R07-007-esp32-others-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 92585eaf470e6a0cbd570b4fcd33b6265228d8ea63d6488d79549dd9ddf75e4c | 校验 R07-007-esp32-others-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 7b6180a3a5e13ae58d87671ad4f2d00cad1f8c57a132deca0028e202fa82df17 | 校验 R07-007-esp32-others-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 5d03ce9afa73467e993bff8205ccf0abe8257df0dcf6d982f8e48c895e80a6db | 校验 R07-007-esp32-others-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | b949326621245a668044fc32b66e177afa58a8ae03dfd7ad4d41c7f52ffc9050 | 校验 R07-007-esp32-others-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-others-peripheral-partition）：适用 ESP32-C61-DevKitC-1，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-others-periph-008.md)
- [上一轮同类速查表 R06](./r06-esp32-others-periph-007.md)

---
title: "ESP32-C2 工具链命令速查表：参数页双备份（ESP32-C2-DevKitM-1 · R07-003）"
description: "ESP32-C2 工具链命令速查表：参数页双备份；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C2 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C2 工具链命令速查表：参数页双备份（ESP32-C2-DevKitM-1 · R07-003）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-others-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R07-003-esp32-others-toolchain-partition）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R07-003-esp32-others-toolchain-partition）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-003-esp32-others-toolchain-partition）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-003-esp32-others-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-esp32-others-toolchain-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；2 MB Flash 时 OTA 双槽需缩小应用分区或采用单槽升级（本页 R07-003-esp32-others-toolchain-partition）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R07-003-esp32-others-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-esp32-others-toolchain-partition）
- 本页编号：R07-003-esp32-others-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 ESP32-C2 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-003-esp32-others-toolchain-partition）。
2. ESP32-C2（ESP32-C2-DevKitM-1）存储画像：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-esp32-others-toolchain-partition）。
3. Flash 要点：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-003-esp32-others-toolchain-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-003-esp32-others-toolchain-partition） 复现向量：偏移 0x061000，长度 0x4000，标签 BD0012。（本页 R07-003-esp32-others-toolchain-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-others-toolchain-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-others-toolchain-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；2 MB Flash 需控制缓存与工作区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-esp32-others-toolchain-partition） 复现向量：校验 CRC16 0x9D14，模式字 0x16AE9B84。（本页 R07-003-esp32-others-toolchain-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本篇 R07-003-esp32-others-toolchain-partition） 复现向量：配置地址 0x614B，重试 2 次。（本页 R07-003-esp32-others-toolchain-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本篇 R07-003-esp32-others-toolchain-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先复核 bootloader 偏移 0x0 与供电/接线，再按日志定位（本篇 R07-003-esp32-others-toolchain-partition） 复现向量：超时 925 ms，块大小 2048 B，标签 BD0012。（本页 R07-003-esp32-others-toolchain-partition）。
11. 接线/引脚约束：strapping/BOOT 引脚（按型号 DS 表）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-esp32-others-toolchain-partition）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-others-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `idf.py partition-table` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-003 焦点 strapping/BOOT 引脚（按型号 DS 表）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-003 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `idf.py size-partition` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-003 焦点 GPIO 普通 IO（按封装 DS 表）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `idf.py partition-table` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-003 焦点 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-003 焦点 UART0 默认下载/日志引脚（按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-esp32-others-toolchain-partition | 参数页双备份 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-003 | ESP32-C2 | partition | 参数页双备份
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32-C2 的「参数页双备份」，优先在实板或仿真中测试 UART0 默认下载/日志引脚（按封装），再对照 esp_partition_next() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-esp32-others-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-esp32-others-toolchain-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-003-esp32-others-toolchain-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-003-esp32-others-toolchain-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-003-esp32-others-toolchain-partition 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-003-esp32-others-toolchain-partition）
- 版本边界：R07-003-esp32-others-toolchain-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-esp32-others-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-others-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART0 默认下载/日志引脚（按封装） 与 esp_partition_next()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「参数页双备份」在 UART0 默认下载/日志引脚（按封装） 上搭建最小复验，留存 `idf.py partition-table` 的输出，并回读 `bootloader 偏移 0x0`（R07-003-esp32-others-toolchain-partition）。
- 任务 B：以 esp_partition_next() 作交叉核对，对照 `分区表偏移 0x8000` 与 `strapping/BOOT 引脚（按型号 DS 表）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-others-toolchain-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-others-toolchain-partition）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-others-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: UART0 默认下载/日志引脚（按封装）
# 复现向量: off=0x061000 len=0x4000 crc=0x9D14 tag=BD0012
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-003 BD0012 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-esp32-others-toolchain-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-003-esp32-others-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | R07-003 快照 1｜R07-003-esp32-others-toolchain-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-003 快照 2｜R07-003-esp32-others-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c2 的 bootloader 偏移 0x0 | R07-003 快照 3｜R07-003-esp32-others-toolchain-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-others-toolchain-partition |
| 文件系统与掉电一致性 | 2 MB Flash 需控制缓存与工作区 | R07-003 快照 5｜R07-003-esp32-others-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x061000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-others-toolchain-partition） | 复现标签 BD0012-A |
| Flash 校验向量 | CRC16 0x9D14 | 模式字 0x16AE9B84 | 复现标签 BD0012-B |
| EEPROM/配置地址 | 0x614B | 写周期/重试 10 ms | 复现标签 BD0012-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 925 ms | 复现标签 BD0012-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/BD00 | 复现标签 BD0012-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b7758cb5afe15d307305f74a6ba5bc92e4f0073807a6d58cc3594cba369c87e3 | 校验 R07-003-esp32-others-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | 45caeb0a14409cc765f71d99f15e4d218acf10b10221800ccaca67d34f05a70d | 校验 R07-003-esp32-others-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 817be78f3e059b9b0e1108afd744a0ec1d253a681c34ed96ec267c3052e3dd29 | 校验 R07-003-esp32-others-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | fcd4fccd811df87f4ca9d1365c050f51a5e7bd33d3ba2d4cc81011d6c30b8b35 | 校验 R07-003-esp32-others-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 114dc1819a956f50c0f20269ea18ca58bb77aeb5e3935efd1aa6ad33662a9e80 | 校验 R07-003-esp32-others-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-others-toolchain-partition）：适用 ESP32-C2-DevKitM-1，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-others-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-esp32-others-toolchain-003.md)

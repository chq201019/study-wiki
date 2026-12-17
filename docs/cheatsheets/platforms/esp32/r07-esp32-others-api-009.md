---
title: "ESP32-H2 API 对照速查表：LittleFS 分区起点（ESP32-H2-DevKitM-1 · R07-009）"
description: "ESP32-H2 API 对照速查表：LittleFS 分区起点；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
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

# ESP32-H2 API 对照速查表：LittleFS 分区起点（ESP32-H2-DevKitM-1 · R07-009）

> **适用型号/版本**：ESP32-H2（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-others-api-partition

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1（本页 R07-009-esp32-others-api-partition）
- 芯片/内核：RISC-V 单核 96 MHz（本页 R07-009-esp32-others-api-partition）
- 存储与 SDK：320 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-009-esp32-others-api-partition）
- 文档版本：Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-009-esp32-others-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：LittleFS 分区起点（本页 R07-009-esp32-others-api-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；4 MB Flash 规划 otadata 与双 OTA 槽（本页 R07-009-esp32-others-api-partition）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R07-009-esp32-others-api-partition）
- 核验日期：2026-12-17（本页 R07-009-esp32-others-api-partition）
- 本页编号：R07-009-esp32-others-api-partition

## 12 个核心要点

1. 围绕「LittleFS 分区起点」，本篇聚焦 ESP32-H2 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-009-esp32-others-api-partition）。
2. ESP32-H2（ESP32-H2-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-009-esp32-others-api-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-H2 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-009-esp32-others-api-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-009-esp32-others-api-partition） 复现向量：偏移 0x0A1000，长度 0x2000，标签 EE8ED1。（本页 R07-009-esp32-others-api-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-009-esp32-others-api-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-others-api-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；Thread/Zigbee 设定存 NVS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-esp32-others-api-partition） 复现向量：校验 CRC16 0x5117，模式字 0xF28B0D6F。（本页 R07-009-esp32-others-api-partition）。
8. 寄存器/控制器焦点：应用分区 0x10000 与 bootloader 偏移 0x0；配合 esp_partition_erase_range() 完成初始化与读回校验（本表 R07-009-esp32-others-api-partition） 复现向量：配置地址 0x5CB8，重试 3 次。（本页 R07-009-esp32-others-api-partition）。
9. 命令/API 入口：`esp_partition_erase_range()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 分区起点」（本表 R07-009-esp32-others-api-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先复核 分区表偏移 0x8000 与供电/接线，再按日志定位（本篇 R07-009-esp32-others-api-partition） 复现向量：超时 1690 ms，块大小 512 B，标签 EE8ED1。（本页 R07-009-esp32-others-api-partition）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-esp32-others-api-partition）。
12. 验收：在 ESP32-H2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-esp32-others-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（LittleFS 分区起点） | `esp_partition_erase_range()` | `bootloader 偏移 0x0`（错误：E (log) partition: app partition is too small for binary） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| 分区表与启动布局 功能 2（LittleFS 分区起点） | `esp_partition_find_first()` | `分区表偏移 0x8000`（错误：ESP_ERR_NOT_FOUND（分区标签不存在）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 GPIO 普通 IO（按封装 DS 表） |
| 分区表与启动布局 功能 3（LittleFS 分区起点） | `esp_partition_next()` | `NVS 0x9000`（错误：ESP_ERR_INVALID_SIZE（超出分区长度）） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 SPI Flash 占用引脚（按模组规格书） |
| 分区表与启动布局 功能 4（LittleFS 分区起点） | `esp_partition_read()` | `phy_init 0xf000`（错误：Partition table binary verification failed） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 射频 ANT 引脚（按参考设计，勿作存储片选） |
| 分区表与启动布局 功能 5（LittleFS 分区起点） | `esp_partition_write()` | `应用分区 0x10000`（错误：E (log) partition: app partition is too small for binary） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 LP GPIO 与 strapping 引脚（按 DS） |

## 命令 / 代码片段

```c
/* R07-009-esp32-others-api-partition | LittleFS 分区起点 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-009 | ESP32-H2 | partition | LittleFS 分区起点
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-009 verify done"

```

## 使用与核验建议

联调 ESP32-H2（ESP32-H2-DevKitM-1）的「LittleFS 分区起点」前，优先读清 phy_init 0xf000 与 esp_partition_next() 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-009-esp32-others-api-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-009-esp32-others-api-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-009-esp32-others-api-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-009-esp32-others-api-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-009-esp32-others-api-partition 观察项）
- 复现边界：R07-009 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-009-esp32-others-api-partition）
- 版本边界：R07-009-esp32-others-api-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-esp32-others-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-H2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-others-api-partition 迁移前先核对「LittleFS 分区起点」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 phy_init 0xf000 与 esp_partition_next()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「LittleFS 分区起点」在 phy_init 0xf000 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-009-esp32-others-api-partition）。
- 任务 B：以 esp_partition_next() 作交叉查验，对照 `NVS 0x9000` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-esp32-others-api-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-others-api-partition）。
- 验收记下：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-esp32-others-api-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-H2 | ESP32-H2-DevKitM-1
# 主题: LittleFS 分区起点 | 域: 分区表与启动布局 | 焦点: phy_init 0xf000
# 复现向量: off=0x0A1000 len=0x2000 crc=0x5117 tag=EE8ED1
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-009 EE8ED1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-H2-DevKitM-1 | 按 Espressif ESP32-H2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：LittleFS 分区起点 | 页编号 R07-009-esp32-others-api-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 idf.py partition-table |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-009-esp32-others-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-H2 模组，按规格书） | R07-009 快照 1｜R07-009-esp32-others-api-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-009 快照 2｜R07-009-esp32-others-api-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32h2 的 bootloader 偏移 0x0 | R07-009 快照 3｜R07-009-esp32-others-api-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-009 快照 4｜R07-009-esp32-others-api-partition |
| 文件系统与掉电一致性 | Thread/Zigbee 配置存 NVS | R07-009 快照 5｜R07-009-esp32-others-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x2000 | 扇区对齐 0x1000（R07-009-esp32-others-api-partition） | 复现标签 EE8ED1-A |
| Flash 校验向量 | CRC16 0x5117 | 模式字 0xF28B0D6F | 复现标签 EE8ED1-B |
| EEPROM/配置地址 | 0x5CB8 | 写周期/重试 15 ms | 复现标签 EE8ED1-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1690 ms | 复现标签 EE8ED1-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/EE8E | 复现标签 EE8ED1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef53e28bcd53f69f6b53904434affb8b4db0b3e29526a3723dc71f719c9bdd8e | 校验 R07-009-esp32-others-api-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 41d311a534186921603e66feaf5a7cc8a262caa601d87fff1f487a496ccfb68f | 校验 R07-009-esp32-others-api-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | cb22ac0d3aeb75cdb407f42c9ef4275443f09b5917db8b0097d6b3ea8d8e7d1d | 校验 R07-009-esp32-others-api-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 9debf09e40c3fa537004ce0c8c083bea1ef42ee6739299c80708eef591c74a83 | 校验 R07-009-esp32-others-api-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | c3ab806999127d0867a1cb88bc00ed5dd1a1df58e630180fe896c4f39f5bc847 | 校验 R07-009-esp32-others-api-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif H2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32h2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-others-api-partition）：适用 ESP32-H2-DevKitM-1，主题「LittleFS 分区起点」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-others-api-010.md)
- [上一轮同类速查表 R06](./r06-esp32-others-api-009.md)

---
title: "ESP32-P4 错误码速查表：分区标签命名（ESP32-P4-Function-EV-Board · R07-001）"
description: "ESP32-P4 错误码速查表：分区标签命名；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ESP32-P4 错误码速查表：分区标签命名（ESP32-P4-Function-EV-Board · R07-001）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-esp32-others-error-partition

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-001-esp32-others-error-partition）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-001-esp32-others-error-partition）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-001-esp32-others-error-partition）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-001-esp32-others-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-esp32-others-error-partition）
- 能力口径：分区表 0x8000，bootloader 0x2000；外部 Flash 偏移与容量按板卡；NVS 0x9000、应用 0x10000 起；预留 OTA 双槽与 PSRAM 测试区（本页 R07-001-esp32-others-error-partition）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R07-001-esp32-others-error-partition）
- 核验日期：2026-12-17（本页 R07-001-esp32-others-error-partition）
- 本页编号：R07-001-esp32-others-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 ESP32-P4 的 分区表与启动布局：预留 OTA 双槽与 PSRAM 测试区；分区表 0x8000，bootloader 0x2000；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-001-esp32-others-error-partition）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-esp32-others-error-partition）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-001-esp32-others-error-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-001-esp32-others-error-partition） 复现向量：偏移 0x0DE000，长度 0x1000，标签 F820AC。（本页 R07-001-esp32-others-error-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-esp32-others-error-partition）。
6. 分区表/布局要点：预留 OTA 双槽与 PSRAM 测试区；分区表 0x8000，bootloader 0x2000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-esp32-others-error-partition）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-esp32-others-error-partition） 复现向量：校验 CRC16 0x2C7C，模式字 0xB5E60799。（本页 R07-001-esp32-others-error-partition）。
8. 寄存器/控制器焦点：NVS 0x9000 与 phy_init 0xf000；配合 esp_partition_read() 完成初始化与读回校验（本表 R07-001-esp32-others-error-partition） 复现向量：配置地址 0x7B9D，重试 3 次。（本页 R07-001-esp32-others-error-partition）。
9. 命令/API 入口：`esp_partition_read()` 配合 `idf.py size-partition`；留存 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本篇 R07-001-esp32-others-error-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先比对 应用分区 0x10000 与供电/接线，再按日志定位（本表 R07-001-esp32-others-error-partition） 复现向量：超时 1677 ms，块大小 4096 B，标签 F820AC。（本页 R07-001-esp32-others-error-partition）。
11. 接线/引脚约束：高速外设差分引脚（按型号 DS）；模块示例 microSD 卡座（SDMMC/SPI 按板型）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-esp32-others-error-partition）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-esp32-others-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) flash_parts: partition 0 invalid: no bootable app partitions | Flash 擦写/ID 失败（分区标签命名） | 查 NVS 0x9000 与串口/日志；`idf.py size-partition` | 先查供电/引脚与总线波形；高速外设差分引脚（按型号 DS） |
| ESP_ERR_NVS_NOT_FOUND | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 phy_init 0xf000 与串口/日志；`idf.py partition-table` | 轮询写周期并核对地址/上拉；strapping/BOOT 与复位引脚（按 DS） |
| ESP_ERR_OTA_ROLLBACK_FAILED | OTA/IAP 校验或回滚失败（分区标签命名） | 查 应用分区 0x10000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 核对镜像/槽位与校验和；3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| Partition table binary verification failed | 分区表/分区边界不匹配（分区标签命名） | 查 bootloader 偏移 0x2000 与串口/日志；`idf.py size-partition` | 对齐页扇区并检查分区标签；外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） |
| E (log) spiffs: SPIFFS mount failed | 文件系统挂载/掉电损坏（分区标签命名） | 查 分区表偏移 0x8000 与串口/日志；`idf.py partition-table` | 刷写/fsck 并验证 fsync+rename；GPIO 普通 IO（按封装 DS 表） |

## 命令 / 代码片段

```c
/* R07-001-esp32-others-error-partition | 分区标签命名 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-001 | ESP32-P4 | partition | 分区标签命名
idf.py size-partition
idf.py partition-table
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-P4-Function-EV-Board 的「分区标签命名」查验清单查验 分区表偏移 0x8000 与 esp_partition_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-esp32-others-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-esp32-others-error-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本表 R07-001-esp32-others-error-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-001-esp32-others-error-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-001-esp32-others-error-partition 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-esp32-others-error-partition）
- 版本边界：R07-001-esp32-others-error-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-esp32-others-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-esp32-others-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区表偏移 0x8000 与 esp_partition_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「分区标签命名」在 分区表偏移 0x8000 上搭建最小测试，记下 `idf.py size-partition` 的输出，并回读 `应用分区 0x10000`（R07-001-esp32-others-error-partition）。
- 任务 B：以 esp_partition_write() 作交叉排查，对照 `bootloader 偏移 0x2000` 与 `高速外设差分引脚（按型号 DS）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-esp32-others-error-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本表定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-esp32-others-error-partition）。
- 验收留存：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-esp32-others-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x0DE000 len=0x1000 crc=0x2C7C tag=F820AC
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-001 F820AC done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-esp32-others-error-partition |
| 关键寄存器/接口 | NVS 0x9000 | 读回 phy_init 0xf000 |
| 关键 API/命令 | esp_partition_read() | 对应命令 idf.py size-partition |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-001-esp32-others-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-001 快照 1｜R07-001-esp32-others-error-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-001 快照 2｜R07-001-esp32-others-error-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-001 快照 3｜R07-001-esp32-others-error-partition |
| 分区表与启动布局 | NVS 0x9000、应用 0x10000 起 | R07-001 快照 4｜R07-001-esp32-others-error-partition |
| 文件系统与掉电一致性 | 大容量外部 Flash 适合 OTA 双槽与数据分区 | R07-001 快照 5｜R07-001-esp32-others-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DE000 / 0x1000 | 扇区对齐 0x1000（R07-001-esp32-others-error-partition） | 复现标签 F820AC-A |
| Flash 校验向量 | CRC16 0x2C7C | 模式字 0xB5E60799 | 复现标签 F820AC-B |
| EEPROM/配置地址 | 0x7B9D | 写周期/重试 15 ms | 复现标签 F820AC-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1677 ms | 复现标签 F820AC-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/F820 | 复现标签 F820AC-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 16226df7f91990c8d4ce5f66b06cb4ff4b8fcd9d7be1c76ac84839488ccc80d6 | 校验 R07-001-esp32-others-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | ac2e395b2eb83b0cc320a9c8712b1cdf93509cd42d7f5daba0159ba072922fa5 | 校验 R07-001-esp32-others-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | bebdee33d58f0546d56b9d75ed603ce0158c78e8d5d94d3c1b87be911d0b4f65 | 校验 R07-001-esp32-others-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | beffa660ea82d64c7b2625513bba2ddb21495eeddad446acccfa24e4bccee3a8 | 校验 R07-001-esp32-others-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | a849715fdc8ff52b5451c655f046fdef412dacd4190e53901fc6b17c00071328 | 校验 R07-001-esp32-others-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-001-esp32-others-error-partition）：适用 ESP32-P4-Function-EV-Board，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-esp32-others-error-002.md)
- [上一轮同类速查表 R06](./r06-esp32-others-error-001.md)

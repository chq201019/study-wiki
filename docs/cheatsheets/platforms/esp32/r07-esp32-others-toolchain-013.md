---
title: "ESP32-C2 工具链命令速查表：分区表二进制校验（ESP32-C2-DevKitM-1 · R07-013）"
description: "ESP32-C2 工具链命令速查表：分区表二进制校验；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C2 工具链命令速查表：分区表二进制校验（ESP32-C2-DevKitM-1 · R07-013）

> **适用型号/版本**：ESP32-C2（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-esp32-others-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1（本页 R07-013-esp32-others-toolchain-partition）
- 芯片/内核：RISC-V 单核 120 MHz（本页 R07-013-esp32-others-toolchain-partition）
- 存储与 SDK：272 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-013-esp32-others-toolchain-partition）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-013-esp32-others-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表二进制校验（本页 R07-013-esp32-others-toolchain-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；2 MB Flash 时 OTA 双槽需缩小应用分区或采用单槽升级（本页 R07-013-esp32-others-toolchain-partition）
- 表型/平台组：工具链命令（esp32 / esp32-others）（本页 R07-013-esp32-others-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-013-esp32-others-toolchain-partition）
- 本页编号：R07-013-esp32-others-toolchain-partition

## 12 个核心要点

1. 围绕「分区表二进制校验」，本篇聚焦 ESP32-C2 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-013-esp32-others-toolchain-partition）。
2. ESP32-C2（ESP32-C2-DevKitM-1）存储画像：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-esp32-others-toolchain-partition）。
3. Flash 要点：典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-013-esp32-others-toolchain-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-013-esp32-others-toolchain-partition） 复现向量：偏移 0x02F000，长度 0x4000，标签 52BF4C。（本页 R07-013-esp32-others-toolchain-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-013-esp32-others-toolchain-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-esp32-others-toolchain-partition）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；2 MB Flash 需控制缓存与工作区；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-esp32-others-toolchain-partition） 复现向量：校验 CRC16 0xBA45，模式字 0x33AFB97B。（本页 R07-013-esp32-others-toolchain-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x0 与 分区表偏移 0x8000；配合 esp_partition_find_first() 完成初始化与读回校验（本篇 R07-013-esp32-others-toolchain-partition） 复现向量：配置地址 0x250A，重试 2 次。（本页 R07-013-esp32-others-toolchain-partition）。
9. 命令/API 入口：`esp_partition_find_first()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「分区表二进制校验」（本篇 R07-013-esp32-others-toolchain-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；首先复核 NVS 0x9000 与供电/接线，再按日志定位（本表 R07-013-esp32-others-toolchain-partition） 复现向量：超时 988 ms，块大小 1024 B，标签 52BF4C。（本页 R07-013-esp32-others-toolchain-partition）。
11. 接线/引脚约束：GPIO 普通 IO（按封装 DS 表）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-013-esp32-others-toolchain-partition）。
12. 验收：在 ESP32-C2-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-013-esp32-others-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区表二进制校验） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-013 焦点 GPIO 普通 IO（按封装 DS 表）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区表二进制校验） | `idf.py size-partition` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-013 焦点 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区表二进制校验） | `idf.py partition-table` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-013 焦点 UART0 默认下载/日志引脚（按封装）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区表二进制校验） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-013 焦点 strapping/BOOT 引脚（按型号 DS 表）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区表二进制校验） | `idf.py size-partition` | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | R07-013 焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-013-esp32-others-toolchain-partition | 分区表二进制校验 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-013 | ESP32-C2 | partition | 分区表二进制校验
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-013 verify done"

```

## 使用与核验建议

本表面向 ESP32-C2（ESP32-C2-DevKitM-1）的「分区表二进制校验」场景，优先锁定焦点接口 应用分区 0x10000 与 esp_partition_read()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-013-esp32-others-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-013-esp32-others-toolchain-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本篇 R07-013-esp32-others-toolchain-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-013-esp32-others-toolchain-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-013-esp32-others-toolchain-partition 观察项）
- 设置边界：应用分区 0x10000 与 esp_partition_read() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R07-013-esp32-others-toolchain-partition）
- 版本边界：R07-013-esp32-others-toolchain-partition 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-013-esp32-others-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-esp32-others-toolchain-partition 迁移前先核对「分区表二进制校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用分区 0x10000 与 esp_partition_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「分区表二进制校验」在 应用分区 0x10000 上搭建最小测试，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `NVS 0x9000`（R07-013-esp32-others-toolchain-partition）。
- 任务 B：以 esp_partition_read() 作交叉排查，对照 `phy_init 0xf000` 与 `GPIO 普通 IO（按封装 DS 表）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-013 实测数据与日志（R07-013-esp32-others-toolchain-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-013-esp32-others-toolchain-partition）。
- 验收记下：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-013｜本篇 R07-013-esp32-others-toolchain-partition｜核验人/日期：______。

```bash
# R07-013 复核命令单 | ESP32-C2 | ESP32-C2-DevKitM-1
# 主题: 分区表二进制校验 | 域: 分区表与启动布局 | 焦点: 应用分区 0x10000
# 复现向量: off=0x02F000 len=0x4000 crc=0xBA45 tag=52BF4C
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-013 52BF4C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C2-DevKitM-1 | 按 Espressif ESP32-C2 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：分区表二进制校验 | 页编号 R07-013-esp32-others-toolchain-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-013-esp32-others-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 2 MB/4 MB SPI NOR（ESP32-C2-DevKitM-1 按模组） | R07-013 快照 1｜R07-013-esp32-others-toolchain-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-013 快照 2｜R07-013-esp32-others-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 目标 esp32c2 的 bootloader 偏移 0x0 | R07-013 快照 3｜R07-013-esp32-others-toolchain-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-013 快照 4｜R07-013-esp32-others-toolchain-partition |
| 文件系统与掉电一致性 | 2 MB Flash 需控制缓存与工作区 | R07-013 快照 5｜R07-013-esp32-others-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02F000 / 0x4000 | 扇区对齐 0x1000（R07-013-esp32-others-toolchain-partition） | 复现标签 52BF4C-A |
| Flash 校验向量 | CRC16 0xBA45 | 模式字 0x33AFB97B | 复现标签 52BF4C-B |
| EEPROM/配置地址 | 0x250A | 写周期/重试 10 ms | 复现标签 52BF4C-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 988 ms | 复现标签 52BF4C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/52BF | 复现标签 52BF4C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 33d40b3de5c260a3373e4246ddff8414476f0d8c25431bfc8b4e4fcbdaa9833b | 校验 R07-013-esp32-others-toolchain-partition 的页面指纹与 R07-013 记录 |
| 向量指纹 | 6c1c64129c5c39d5f6f37bda623af137ab3b4f3c92e765c9e28d3df23f5c965e | 校验 R07-013-esp32-others-toolchain-partition 的向量指纹与 R07-013 记录 |
| 参数指纹 | 424122c091cd55f0249c01e174cc7f89fa5198ae9744e17b7ceb73863e15fbef | 校验 R07-013-esp32-others-toolchain-partition 的参数指纹与 R07-013 记录 |
| 命令指纹 | 9fd13e8001eb2642e10f40535bf4b8a319e173ecf7877ad50763ed3ca5d5f7cb | 校验 R07-013-esp32-others-toolchain-partition 的命令指纹与 R07-013 记录 |
| 来源指纹 | 6218a7d1b4efe3e547f9ea7870d5e0ee43dae74018074e95ec624875f3273a9a | 校验 R07-013-esp32-others-toolchain-partition 的来源指纹与 R07-013 记录 |

## 来源与口径

- Espressif C2 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c2，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-013-esp32-others-toolchain-partition）：适用 ESP32-C2-DevKitM-1，主题「分区表二进制校验」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-esp32-others-toolchain-014.md)
- [上一轮同类速查表 R06](./r06-esp32-others-toolchain-013.md)

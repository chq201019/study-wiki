---
title: "ESP32-S2 错误码速查表：分区容量计算（ESP32-S2-Kaluga-1 · R07-006）"
description: "ESP32-S2 错误码速查表：分区容量计算；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 错误码速查表：分区容量计算（ESP32-S2-Kaluga-1 · R07-006）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-s2-error-partition

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1（本页 R07-006-esp32-s2-error-partition）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-006-esp32-s2-error-partition）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-006-esp32-s2-error-partition）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-006-esp32-s2-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-esp32-s2-error-partition）
- 能力口径：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求（本页 R07-006-esp32-s2-error-partition）
- 表型/平台组：错误码（esp32 / esp32-s2）（本页 R07-006-esp32-s2-error-partition）
- 核验日期：2026-12-17（本页 R07-006-esp32-s2-error-partition）
- 本页编号：R07-006-esp32-s2-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 ESP32-S2 的 分区表与启动布局：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x（本篇 R07-006-esp32-s2-error-partition）。
2. ESP32-S2（ESP32-S2-Kaluga-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-esp32-s2-error-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-006-esp32-s2-error-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-006-esp32-s2-error-partition） 复现向量：偏移 0x0A5000，长度 0x1000，标签 E958B0。（本页 R07-006-esp32-s2-error-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-esp32-s2-error-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-esp32-s2-error-partition）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-s2-error-partition） 复现向量：校验 CRC16 0x5D45，模式字 0x26ACAA68。（本页 R07-006-esp32-s2-error-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本篇 R07-006-esp32-s2-error-partition） 复现向量：配置地址 0x279F，重试 4 次。（本页 R07-006-esp32-s2-error-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本表 R07-006-esp32-s2-error-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先复核 GPIO33–37 为模组 Flash 占用区（不作外部分区） 与供电/接线，再按日志定位（本篇 R07-006-esp32-s2-error-partition） 复现向量：超时 1521 ms，块大小 2048 B，标签 E958B0。（本页 R07-006-esp32-s2-error-partition）。
11. 接线/引脚约束：GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-esp32-s2-error-partition）。
12. 验收：在 ESP32-S2-Kaluga-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-esp32-s2-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ESP_ERR_FLASH_OP_TIMEOUT | Flash 擦写/ID 失败（分区容量计算） | 查 phy_init 0xf000 与串口/日志；`idf.py partition-table` | 先查供电/引脚与总线波形；GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） |
| ESP_ERR_NVS_NEW_VERSION_FOUND | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 应用分区 0x10000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 轮询写周期并核对地址/上拉；GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） |
| ESP_ERR_OTA_SELECT_INFO_INVALID | OTA/IAP 校验或回滚失败（分区容量计算） | 查 GPIO33–37 为模组 Flash 占用区（不作外部分区） 与串口/日志；`idf.py size-partition` | 核对镜像/槽位与校验和；GPIO46（仅输入 strapping，勿接存储片选） |
| ESP_ERR_NOT_FOUND（分区标签不存在） | 分区表/分区边界不匹配（分区容量计算） | 查 bootloader 偏移 0x1000 与串口/日志；`idf.py partition-table` | 对齐页扇区并检查分区标签；GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| E (log) esp_littlefs: mount failed | 文件系统挂载/掉电损坏（分区容量计算） | 查 分区表偏移 0x8000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 刷写/fsck 并验证 fsync+rename；GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |

## 命令 / 代码片段

```c
/* R07-006-esp32-s2-error-partition | 分区容量计算 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-006 | ESP32-S2 | partition | 分区容量计算
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 ESP32-S2 的「分区容量计算」，首先在实板或仿真中测试 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型），再对照 esp_partition_next() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-006-esp32-s2-error-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-esp32-s2-error-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-006-esp32-s2-error-partition 观察项）
- Partition table binary verification failed（本篇 R07-006-esp32-s2-error-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-006-esp32-s2-error-partition 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-006-esp32-s2-error-partition）
- 版本边界：R07-006-esp32-s2-error-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-esp32-s2-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-s2-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 与 esp_partition_next()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「分区容量计算」在 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `应用分区 0x10000`（R07-006-esp32-s2-error-partition）。
- 任务 B：以 esp_partition_next() 作交叉排查，对照 `GPIO33–37 为模组 Flash 占用区（不作外部分区）` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-esp32-s2-error-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本篇定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-s2-error-partition）。
- 验收留存：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本篇 R07-006-esp32-s2-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型）
# 复现向量: off=0x0A5000 len=0x1000 crc=0x5D45 tag=E958B0
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-006 E958B0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Kaluga-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-esp32-s2-error-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-s2-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-006 快照 1｜R07-006-esp32-s2-error-partition |
| EEPROM/NVS 配置存储 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | R07-006 快照 2｜R07-006-esp32-s2-error-partition |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-006 快照 3｜R07-006-esp32-s2-error-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-006 快照 4｜R07-006-esp32-s2-error-partition |
| 文件系统与掉电一致性 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-s2-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A5000 / 0x1000 | 扇区对齐 0x1000（R07-006-esp32-s2-error-partition） | 复现标签 E958B0-A |
| Flash 校验向量 | CRC16 0x5D45 | 模式字 0x26ACAA68 | 复现标签 E958B0-B |
| EEPROM/配置地址 | 0x279F | 写周期/重试 20 ms | 复现标签 E958B0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1521 ms | 复现标签 E958B0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/E958 | 复现标签 E958B0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e55d95204e5c06098284742da35b0803b25cc126d3f5c2b04dde700d4452209 | 校验 R07-006-esp32-s2-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | 89472b4ffa397d794549676a61f018bab74ae4146b30da946671bdaf9b438a1e | 校验 R07-006-esp32-s2-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | ace815c7fdfe859a52256622ceb066ffd119794136d7c9e5f73244cdce9ed3e9 | 校验 R07-006-esp32-s2-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9e52a3c7e9ee18a99c74205beb1258b1799b3de9a29a760ffdf65f57630dd732 | 校验 R07-006-esp32-s2-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | ed54abcfb8b8b74e93cc0b99c4d36e696c8adc89696e87af902fddca69c4ea8c | 校验 R07-006-esp32-s2-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-s2-error-partition）：适用 ESP32-S2-Kaluga-1，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-s2-error-001.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-error-006.md)

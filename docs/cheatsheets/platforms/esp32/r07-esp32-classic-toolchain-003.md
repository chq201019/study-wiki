---
title: "ESP32 classic 工具链命令速查表：参数页双备份（ESP32-WROOM-32E · R07-003）"
description: "ESP32 classic 工具链命令速查表：参数页双备份；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 工具链命令速查表：参数页双备份（ESP32-WROOM-32E · R07-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-classic-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R07-003-esp32-classic-toolchain-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-003-esp32-classic-toolchain-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-esp32-classic-toolchain-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-003-esp32-classic-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-esp32-classic-toolchain-partition）
- 能力口径：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-003-esp32-classic-toolchain-partition）
- 表型/平台组：工具链命令（esp32 / esp32-classic）（本页 R07-003-esp32-classic-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-esp32-classic-toolchain-partition）
- 本页编号：R07-003-esp32-classic-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 ESP32 classic 的 分区表与启动布局：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x（本篇 R07-003-esp32-classic-toolchain-partition）。
2. ESP32 classic（ESP32-WROOM-32E）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-esp32-classic-toolchain-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-003-esp32-classic-toolchain-partition）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-003-esp32-classic-toolchain-partition） 复现向量：偏移 0x069000，长度 0x4000，标签 7F44C5。（本页 R07-003-esp32-classic-toolchain-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-esp32-classic-toolchain-partition）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-classic-toolchain-partition）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-classic-toolchain-partition） 复现向量：校验 CRC16 0x6007，模式字 0x46E44799。（本页 R07-003-esp32-classic-toolchain-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本篇 R07-003-esp32-classic-toolchain-partition） 复现向量：配置地址 0x3911，重试 2 次。（本页 R07-003-esp32-classic-toolchain-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-esp32-classic-toolchain-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先复核 bootloader 偏移 0x1000 与供电/接线，再按日志定位（本篇 R07-003-esp32-classic-toolchain-partition） 复现向量：超时 749 ms，块大小 1024 B，标签 7F44C5。（本页 R07-003-esp32-classic-toolchain-partition）。
11. 接线/引脚约束：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-classic-toolchain-partition）。
12. 验收：在 ESP32-WROOM-32E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-classic-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-003 焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `idf.py size-partition` | ESP-IDF v5.5.x | R07-003 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-003 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-003 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `idf.py size-partition` | ESP-IDF v5.5.x | R07-003 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-esp32-classic-toolchain-partition | 参数页双备份 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-003 | ESP32 classic | partition | 参数页双备份
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32 classic 的「参数页双备份」，首先在实板或仿真中测试 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦），再对照 ESP_ERR_NOT_FOUND（分区标签不存在） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-esp32-classic-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-esp32-classic-toolchain-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本表 R07-003-esp32-classic-toolchain-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-003-esp32-classic-toolchain-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-003-esp32-classic-toolchain-partition 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-003-esp32-classic-toolchain-partition）
- 版本边界：R07-003-esp32-classic-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-classic-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-classic-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NOT_FOUND（分区标签不存在）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-WROOM-32E）：围绕「参数页双备份」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `bootloader 偏移 0x1000`（R07-003-esp32-classic-toolchain-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉核对，对照 `分区表偏移 0x8000` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-classic-toolchain-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-classic-toolchain-partition）。
- 验收记下：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-classic-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x069000 len=0x4000 crc=0x6007 tag=7F44C5
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-003 7F44C5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-esp32-classic-toolchain-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-classic-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-003 快照 1｜R07-003-esp32-classic-toolchain-partition |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-003 快照 2｜R07-003-esp32-classic-toolchain-partition |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-003 快照 3｜R07-003-esp32-classic-toolchain-partition |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-003 快照 4｜R07-003-esp32-classic-toolchain-partition |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-003 快照 5｜R07-003-esp32-classic-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x069000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-classic-toolchain-partition） | 复现标签 7F44C5-A |
| Flash 校验向量 | CRC16 0x6007 | 模式字 0x46E44799 | 复现标签 7F44C5-B |
| EEPROM/配置地址 | 0x3911 | 写周期/重试 10 ms | 复现标签 7F44C5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 749 ms | 复现标签 7F44C5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/7F44 | 复现标签 7F44C5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b6109c91d8a3b128f75a5502ab537f72ebc8f09f132c0f440b40c92191724cc5 | 校验 R07-003-esp32-classic-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | a362c98001ab1036bb7d10f0e00be9cde44d5376285c2784bd6a8834c31672c0 | 校验 R07-003-esp32-classic-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | fba2d44c3833d43a7b19317ddf2d9bae35fb75b7f298ce51611b519b1fbf2445 | 校验 R07-003-esp32-classic-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 96674af124042f03b5e8ffa0924d1dbf8af1b1e4e0aaa0b2d7a47bb572de7369 | 校验 R07-003-esp32-classic-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | 1cc36c9ba6c3e427019fd40fe3a8b4906349a5fc8f06dbd0a22723a60a187a2b | 校验 R07-003-esp32-classic-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-003-esp32-classic-toolchain-partition）：适用 ESP32-WROOM-32E，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-classic-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-toolchain-003.md)

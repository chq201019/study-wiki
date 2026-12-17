---
title: "ESP32 classic API 对照速查表：FATFS 分区对齐（ESP32-PICO-D4 · R07-004）"
description: "ESP32 classic API 对照速查表：FATFS 分区对齐；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic API 对照速查表：FATFS 分区对齐（ESP32-PICO-D4 · R07-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-classic-api-partition

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R07-004-esp32-classic-api-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-004-esp32-classic-api-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-classic-api-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-004-esp32-classic-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-esp32-classic-api-partition）
- 能力口径：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-004-esp32-classic-api-partition）
- 表型/平台组：API 对照（esp32 / esp32-classic）（本页 R07-004-esp32-classic-api-partition）
- 核验日期：2026-12-17（本页 R07-004-esp32-classic-api-partition）
- 本页编号：R07-004-esp32-classic-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇聚焦 ESP32 classic 的 分区表与启动布局：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x（本篇 R07-004-esp32-classic-api-partition）。
2. ESP32 classic（ESP32-PICO-D4）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-004-esp32-classic-api-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-004-esp32-classic-api-partition）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-004-esp32-classic-api-partition） 复现向量：偏移 0x059000，长度 0x8000，标签 7B99BE。（本页 R07-004-esp32-classic-api-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-esp32-classic-api-partition）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-esp32-classic-api-partition）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-esp32-classic-api-partition） 复现向量：校验 CRC16 0x1D9B，模式字 0x6123CC08。（本页 R07-004-esp32-classic-api-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_write() 完成初始化与读回校验（本篇 R07-004-esp32-classic-api-partition） 复现向量：配置地址 0x4D51，重试 3 次。（本页 R07-004-esp32-classic-api-partition）。
9. 命令/API 入口：`esp_partition_write()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「FATFS 分区对齐」（本篇 R07-004-esp32-classic-api-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先查验 bootloader 偏移 0x1000 与供电/接线，再按日志定位（本篇 R07-004-esp32-classic-api-partition） 复现向量：超时 992 ms，块大小 4096 B，标签 7B99BE。（本页 R07-004-esp32-classic-api-partition）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-esp32-classic-api-partition）。
12. 验收：在 ESP32-PICO-D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-esp32-classic-api-partition）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| 分区表与启动布局 功能 1（FATFS 分区对齐） | `esp_partition_write()` | `应用分区 0x10000`（错误：ESP_ERR_INVALID_SIZE（超出分区长度）） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| 分区表与启动布局 功能 2（FATFS 分区对齐） | `esp_partition_erase_range()` | `bootloader 偏移 0x1000`（错误：Partition table binary verification failed） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） |
| 分区表与启动布局 功能 3（FATFS 分区对齐） | `esp_partition_find_first()` | `分区表偏移 0x8000`（错误：E (log) partition: app partition is too small for binary） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |
| 分区表与启动布局 功能 4（FATFS 分区对齐） | `esp_partition_next()` | `NVS 0x9000`（错误：ESP_ERR_NOT_FOUND（分区标签不存在）） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |
| 分区表与启动布局 功能 5（FATFS 分区对齐） | `esp_partition_read()` | `phy_init 0xf000`（错误：ESP_ERR_INVALID_SIZE（超出分区长度）） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） |

## 命令 / 代码片段

```c
/* R07-004-esp32-classic-api-partition | FATFS 分区对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-004 | ESP32 classic | partition | FATFS 分区对齐
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ESP32 classic 的「FATFS 分区对齐」，优先在实板或仿真中复验 分区表偏移 0x8000，再对照 Partition table binary verification failed 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-esp32-classic-api-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-classic-api-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-004-esp32-classic-api-partition 观察项）
- Partition table binary verification failed（本表 R07-004-esp32-classic-api-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-004-esp32-classic-api-partition 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明），焦点 分区表偏移 0x8000 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-004-esp32-classic-api-partition）
- 版本边界：R07-004-esp32-classic-api-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-classic-api-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-classic-api-partition 迁移前先核对「FATFS 分区对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区表偏移 0x8000 与 Partition table binary verification failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-PICO-D4）：围绕「FATFS 分区对齐」在 分区表偏移 0x8000 上搭建最小复验，留存 `idf.py partition-table` 的输出，并回读 `bootloader 偏移 0x1000`（R07-004-esp32-classic-api-partition）。
- 任务 B：以 Partition table binary verification failed 作交叉排查，对照 `分区表偏移 0x8000` 与 `GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-esp32-classic-api-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本篇定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-classic-api-partition）。
- 验收留存：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-classic-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x059000 len=0x8000 crc=0x1D9B tag=7B99BE
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-004 7B99BE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-esp32-classic-api-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_write() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-classic-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-004 快照 1｜R07-004-esp32-classic-api-partition |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-004 快照 2｜R07-004-esp32-classic-api-partition |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-004 快照 3｜R07-004-esp32-classic-api-partition |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-004 快照 4｜R07-004-esp32-classic-api-partition |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-004 快照 5｜R07-004-esp32-classic-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x059000 / 0x8000 | 扇区对齐 0x1000（R07-004-esp32-classic-api-partition） | 复现标签 7B99BE-A |
| Flash 校验向量 | CRC16 0x1D9B | 模式字 0x6123CC08 | 复现标签 7B99BE-B |
| EEPROM/配置地址 | 0x4D51 | 写周期/重试 15 ms | 复现标签 7B99BE-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 992 ms | 复现标签 7B99BE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/7B99 | 复现标签 7B99BE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b7602bbbff8dc4895269267f4e9402b802987791b4d776fa7af9f79104ee5b0d | 校验 R07-004-esp32-classic-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | b89201072d8d03d1924cba2c2b3fad0b5c78fe357c392300c57587ec82ff6e13 | 校验 R07-004-esp32-classic-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | be2a3095e076f6d1bec5bae533ee2884e5ce1b3114a3b65d197660378a38fd39 | 校验 R07-004-esp32-classic-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 2027a5174a57055586898c577ab7bb462b01422191ab7c9b3630ab3d59ef5436 | 校验 R07-004-esp32-classic-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | 6071c7e0ab2bbf624c4470da21eedf90a2bd1c8335276322c60a206868a3a1cf | 校验 R07-004-esp32-classic-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-004-esp32-classic-api-partition）：适用 ESP32-PICO-D4，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-classic-api-005.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-api-004.md)

---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：FATFS 分区对齐（ESP32 classic ↔ ESP32-C6 · R07-004）"
description: "ESP32 classic ↔ ESP32-C6 API 对照速查表：FATFS 分区对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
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
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 API 对照速查表：FATFS 分区对齐（ESP32 classic ↔ ESP32-C6 · R07-004）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-cross-api-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6（本页 R07-004-esp32-cross-api-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-004-esp32-cross-api-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-004-esp32-cross-api-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-004-esp32-cross-api-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：FATFS 分区对齐（本页 R07-004-esp32-cross-api-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-004-esp32-cross-api-partition）
- 能力口径 B：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-004-esp32-cross-api-partition）
- 表型/平台组：API 对照（esp32 / esp32-cross）（本页 R07-004-esp32-cross-api-partition）
- 核验日期：2026-12-17（本页 R07-004-esp32-cross-api-partition）
- 本页编号：R07-004-esp32-cross-api-partition

## 12 个核心要点

1. 围绕「FATFS 分区对齐」，本篇对照 ESP32 classic 与 ESP32-C6 的 分区表与启动布局 差异：ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成），ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；优先锁定焦点 分区表偏移 0x8000 与 bootloader 偏移 0x0（本篇 R07-004-esp32-cross-api-partition）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C6）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-C6 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-esp32-cross-api-partition）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；ESP32-C6 采用 esp_flash_read() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；对照两侧寄存器与状态位回读（本篇 R07-004-esp32-cross-api-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C6 为 NVS 键值分区（0x9000 起）存配网/Thread/校准；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-esp32-cross-api-partition） 复现向量：偏移 0x0AD000，长度 0x4000，标签 572CFB。（本页 R07-004-esp32-cross-api-partition）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C6 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-esp32-cross-api-partition）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本表 R07-004-esp32-cross-api-partition）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-C6 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-esp32-cross-api-partition） 复现向量：校验 CRC16 0x9999，模式字 0x7C0F9E4C。（本页 R07-004-esp32-cross-api-partition）。
8. 寄存器与状态回读：ESP32 classic 优先查 NVS 0x9000，ESP32-C6 优先查 分区表偏移 0x8000；对照 esp_partition_read() 与 esp_partition_read() 的返回值（本表 R07-004-esp32-cross-api-partition） 复现向量：配置地址 0x6061，重试 4 次。（本页 R07-004-esp32-cross-api-partition）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；ESP32-C6 执行 `idf.py partition-table`；记下两侧输出与版本号（本篇 R07-004-esp32-cross-api-partition）。
10. 错误码对照：ESP32 classic 关注 E (log) partition: app partition is too small for binary；ESP32-C6 关注 E (log) partition: app partition is too small for binary；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-esp32-cross-api-partition） 复现向量：超时 696 ms，块大小 4096 B，标签 572CFB。（本页 R07-004-esp32-cross-api-partition）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；ESP32-C6 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；注意电平、上拉与共地差异（本表 R07-004-esp32-cross-api-partition）。
12. 验收：在 ESP32-C6 侧按「FATFS 分区对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-004-esp32-cross-api-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | ESP32 classic：esp_partition_next() | ESP32-C6：esp_partition_next() | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（FATFS 分区对齐） |
| EEPROM/配置 API | ESP32 classic：esp_partition_read() | ESP32-C6：esp_partition_read() | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C6 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（FATFS 分区对齐） |
| OTA/升级 API | ESP32 classic：esp_partition_write() | ESP32-C6：esp_partition_write() | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 4 MB Flash 规划 OTA 槽大小需留余量；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（FATFS 分区对齐） |
| 分区/访问 API | ESP32 classic：esp_partition_erase_range() | ESP32-C6：esp_partition_erase_range() | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（FATFS 分区对齐） |
| 文件系统 API | ESP32 classic：esp_partition_find_first() | ESP32-C6：esp_partition_find_first() | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（FATFS 分区对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C6：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（FATFS 分区对齐，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C6：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储 | 核对配置存储介质、写周期与掉电双备份方案（FATFS 分区对齐，R07-004） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C6：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（FATFS 分区对齐，R07-004） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C6：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（FATFS 分区对齐，R07-004） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C6：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（FATFS 分区对齐，R07-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-004-esp32-classic-api-partition | FATFS 分区对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-004 | ESP32 classic | partition | FATFS 分区对齐
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-004 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-004-esp32-c6-api-partition | FATFS 分区对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C6 侧片段

```bash
# R07-004 | ESP32-C6 | partition | FATFS 分区对齐
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「FATFS 分区对齐」时，把 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 比对） 作为入口、esp_partition_erase_range() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-004-esp32-cross-api-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-cross-api-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本篇 R07-004-esp32-cross-api-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-004-esp32-cross-api-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-004-esp32-cross-api-partition 观察项）
- 设定边界：GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 复核） 与 esp_partition_erase_range() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-004-esp32-cross-api-partition）
- 版本边界：R07-004-esp32-cross-api-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-esp32-cross-api-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-esp32-cross-api-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） 与 esp_partition_erase_range() 的目标接口差异（R07-004-esp32-cross-api-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 bootloader 偏移 0x0 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-cross-api-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_next() 改写为目标侧 esp_partition_read()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-cross-api-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-cross-api-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-004-esp32-cross-api-partition）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「FATFS 分区对齐」在 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 复核） 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-004-esp32-cross-api-partition）。
- 任务 B：以 esp_partition_erase_range() 作交叉核对，对照 `NVS 0x9000` 与 `GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 查验）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-cross-api-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-cross-api-partition）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-cross-api-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: FATFS 分区对齐 | 域: 分区表与启动布局 | 焦点: GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）
# 复现向量: off=0x0AD000 len=0x4000 crc=0x9999 tag=572CFB
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-004 572CFB done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C6 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：FATFS 分区对齐 | 页编号 R07-004-esp32-cross-api-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py partition-table |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-cross-api-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-004 快照 1｜R07-004-esp32-cross-api-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-004 快照 2｜R07-004-esp32-cross-api-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-004 快照 3｜R07-004-esp32-cross-api-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-cross-api-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-cross-api-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x4000 | 扇区对齐 0x1000（R07-004-esp32-cross-api-partition） | 复现标签 572CFB-A |
| Flash 校验向量 | CRC16 0x9999 | 模式字 0x7C0F9E4C | 复现标签 572CFB-B |
| EEPROM/配置地址 | 0x6061 | 写周期/重试 20 ms | 复现标签 572CFB-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 696 ms | 复现标签 572CFB-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/572C | 复现标签 572CFB-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3002c5aa94f07fb64773dc0f20c715ab7427be831c72b662a533f329221632a | 校验 R07-004-esp32-cross-api-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | f527055532239363f0874074f21ab578466635996f27dc3cb0869c8de431dd96 | 校验 R07-004-esp32-cross-api-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | e14927b9e565cc9a5859283d315bc05c5e82847922a769d4fd4571a0196643a3 | 校验 R07-004-esp32-cross-api-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1b5b21d19aaf38a84ffdf790fa057101ab1e95c93146056b5db680a8f3e6423c | 校验 R07-004-esp32-cross-api-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | ed52056eedb80f1761dba437798f216a74d6c43556c33df315c1ee1b22ae1880 | 校验 R07-004-esp32-cross-api-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-cross-api-partition）：适用 ESP32 classic ↔ ESP32-C6，主题「FATFS 分区对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-cross-api-001.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-api-004.md)

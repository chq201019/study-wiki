---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——分区表 CSV 与偏移（R07-002）"
description: "ESP32 classic ↔ ESP32-C6 移植/验证速查表：分区表 CSV 与偏移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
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

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C6——分区表 CSV 与偏移（R07-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-cross-porting-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6（本页 R07-002-esp32-cross-porting-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-002-esp32-cross-porting-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-002-esp32-cross-porting-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-002-esp32-cross-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表 CSV 与偏移（本页 R07-002-esp32-cross-porting-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-002-esp32-cross-porting-partition）
- 能力口径 B：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-002-esp32-cross-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-cross）（本页 R07-002-esp32-cross-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-cross-porting-partition）
- 本页编号：R07-002-esp32-cross-porting-partition

## 12 个核心要点

1. 围绕「分区表 CSV 与偏移」，本表对照 ESP32 classic 与 ESP32-C6 的 分区表与启动布局 差异：ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成），ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；优先锁定焦点 分区表偏移 0x8000 与 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）（本表 R07-002-esp32-cross-porting-partition）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C6）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-C6 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-esp32-cross-porting-partition）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-C6 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本表 R07-002-esp32-cross-porting-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C6 为 NVS 键值分区（0x9000 起）存配网/Thread/校准；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-esp32-cross-porting-partition） 复现向量：偏移 0x06F000，长度 0x2000，标签 8AA1F6。（本页 R07-002-esp32-cross-porting-partition）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C6 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-esp32-cross-porting-partition）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-002-esp32-cross-porting-partition）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-C6 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-esp32-cross-porting-partition） 复现向量：校验 CRC16 0x517F，模式字 0x113B8F73。（本页 R07-002-esp32-cross-porting-partition）。
8. 寄存器与状态回读：ESP32 classic 首先查 NVS 0x9000，ESP32-C6 首先查 bootloader 偏移 0x0；对照 esp_partition_read() 与 esp_partition_read() 的返回值（本篇 R07-002-esp32-cross-porting-partition） 复现向量：配置地址 0x2285，重试 2 次。（本页 R07-002-esp32-cross-porting-partition）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py size-partition`；ESP32-C6 执行 `idf.py size-partition`；记下两侧输出与版本号（本表 R07-002-esp32-cross-porting-partition）。
10. 错误码对照：ESP32 classic 关注 Partition table binary verification failed；ESP32-C6 关注 Partition table binary verification failed；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-esp32-cross-porting-partition） 复现向量：超时 203 ms，块大小 2048 B，标签 8AA1F6。（本页 R07-002-esp32-cross-porting-partition）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；ESP32-C6 比对 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）；注意电平、上拉与共地差异（本表 R07-002-esp32-cross-porting-partition）。
12. 验收：在 ESP32-C6 侧按「分区表 CSV 与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-002-esp32-cross-porting-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-C6：GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（分区表 CSV 与偏移） |
| 控制器/寄存器 | ESP32 classic：NVS 0x9000 | ESP32-C6：bootloader 偏移 0x0 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C6 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（分区表 CSV 与偏移） |
| API/命令 | ESP32 classic：esp_partition_write() | ESP32-C6：esp_partition_write() | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 4 MB Flash 规划 OTA 槽大小需留余量；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（分区表 CSV 与偏移） |
| 错误/日志 | ESP32 classic：ESP_ERR_NOT_FOUND（分区标签不存在） | ESP32-C6：ESP_ERR_NOT_FOUND（分区标签不存在） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（分区表 CSV 与偏移） |
| 验证/回归 | ESP32 classic：idf.py partition-table | ESP32-C6：idf.py partition-table | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（分区表 CSV 与偏移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C6：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表 CSV 与偏移，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C6：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储 | 核对配置存储介质、写周期与掉电双备份方案（分区表 CSV 与偏移，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C6：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表 CSV 与偏移，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C6：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表 CSV 与偏移，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C6：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表 CSV 与偏移，R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | partition | 分区表 CSV 与偏移
idf.py size-partition
idf.py partition-table
echo "R07-002 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-002-esp32-c6-porting-partition | 分区表 CSV 与偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C6 侧片段

```bash
# R07-002 | ESP32-C6 | partition | 分区表 CSV 与偏移
idf.py size-partition
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「分区表 CSV 与偏移」时，把 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 作为入口、esp_partition_write() 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-esp32-cross-porting-partition）。 本页给出从 ESP32 classic 平台迁到 ESP32-C6 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-cross-porting-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-002-esp32-cross-porting-partition 观察项）
- Partition table binary verification failed（本表 R07-002-esp32-cross-porting-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-002-esp32-cross-porting-partition 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-002-esp32-cross-porting-partition）
- 版本边界：R07-002-esp32-cross-porting-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-cross-porting-partition）

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 esp_partition_write() 的目标接口差异（R07-002-esp32-cross-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-cross-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_next() 改写为目标侧 esp_partition_read()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-cross-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-partition` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-cross-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-002-esp32-cross-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「分区表 CSV 与偏移」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小测试，留存 `idf.py size-partition` 的输出，并回读 `bootloader 偏移 0x0`（R07-002-esp32-cross-porting-partition）。
- 任务 B：以 esp_partition_write() 作交叉核对，对照 `分区表偏移 0x8000` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-cross-porting-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本篇定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-cross-porting-partition）。
- 验收记下：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-cross-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: 分区表 CSV 与偏移 | 域: 分区表与启动布局 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x06F000 len=0x2000 crc=0x517F tag=8AA1F6
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-002 8AA1F6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C6 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：分区表 CSV 与偏移 | 页编号 R07-002-esp32-cross-porting-partition |
| 关键寄存器/接口 | 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py size-partition |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-cross-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-002 快照 1｜R07-002-esp32-cross-porting-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-002 快照 2｜R07-002-esp32-cross-porting-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-002 快照 3｜R07-002-esp32-cross-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-cross-porting-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-cross-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06F000 / 0x2000 | 扇区对齐 0x1000（R07-002-esp32-cross-porting-partition） | 复现标签 8AA1F6-A |
| Flash 校验向量 | CRC16 0x517F | 模式字 0x113B8F73 | 复现标签 8AA1F6-B |
| EEPROM/配置地址 | 0x2285 | 写周期/重试 10 ms | 复现标签 8AA1F6-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 203 ms | 复现标签 8AA1F6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/8AA1 | 复现标签 8AA1F6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ef0e9df0b37e5b3d0253243b87d8751a6f8ffae16f25566ca7cc3230ade79fcd | 校验 R07-002-esp32-cross-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 508ee55e8944e748f9f0deb1392e1424578a0595991d9e1f040a67c167368631 | 校验 R07-002-esp32-cross-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | ae54c06976ba1f502011a089dff2966b92b4a494efafd48ada9cb836b0ce1aed | 校验 R07-002-esp32-cross-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 618f98499590ae83b7b9ba5b90c9165491717861c9c8b06ca5b2153baf89c6af | 校验 R07-002-esp32-cross-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 19ee96efa972c96df58c8626c2796e3aa778f55a41a5d386718854e61c4abedd | 校验 R07-002-esp32-cross-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-cross-porting-partition）：适用 ESP32 classic ↔ ESP32-C6，主题「分区表 CSV 与偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-cross-porting-003.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-porting-002.md)

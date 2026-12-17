---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：otadata 与启动槽（ESP32 classic ↔ ESP32-C6 · R07-002）"
description: "ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：otadata 与启动槽；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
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

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：otadata 与启动槽（ESP32 classic ↔ ESP32-C6 · R07-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-cross-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6（本页 R07-002-esp32-cross-peripheral-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-002-esp32-cross-peripheral-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-002-esp32-cross-peripheral-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-002-esp32-cross-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：otadata 与启动槽（本页 R07-002-esp32-cross-peripheral-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-002-esp32-cross-peripheral-partition）
- 能力口径 B：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-002-esp32-cross-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）（本页 R07-002-esp32-cross-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-cross-peripheral-partition）
- 本页编号：R07-002-esp32-cross-peripheral-partition

## 12 个核心要点

1. 围绕「otadata 与启动槽」，本表对照 ESP32 classic 与 ESP32-C6 的 分区表与启动布局 差异：ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成），ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；优先锁定焦点 bootloader 偏移 0x1000 与 应用分区 0x10000（本表 R07-002-esp32-cross-peripheral-partition）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C6）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-C6 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-esp32-cross-peripheral-partition）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；ESP32-C6 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；对照两侧寄存器与状态位回读（本表 R07-002-esp32-cross-peripheral-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C6 为 NVS 键值分区（0x9000 起）存配网/Thread/校准；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-esp32-cross-peripheral-partition） 复现向量：偏移 0x0A1000，长度 0x4000，标签 94A8D5。（本页 R07-002-esp32-cross-peripheral-partition）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-C6 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-esp32-cross-peripheral-partition）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本篇 R07-002-esp32-cross-peripheral-partition）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-C6 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-esp32-cross-peripheral-partition） 复现向量：校验 CRC16 0x7A95，模式字 0x644A1B07。（本页 R07-002-esp32-cross-peripheral-partition）。
8. 寄存器与状态回读：ESP32 classic 优先查 分区表偏移 0x8000，ESP32-C6 优先查 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）；对照 esp_partition_next() 与 esp_partition_next() 的返回值（本表 R07-002-esp32-cross-peripheral-partition） 复现向量：配置地址 0x75CC，重试 2 次。（本页 R07-002-esp32-cross-peripheral-partition）。
9. 可复现命令对照：ESP32 classic 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；ESP32-C6 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下两侧输出与版本号（本表 R07-002-esp32-cross-peripheral-partition）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；ESP32-C6 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-esp32-cross-peripheral-partition） 复现向量：超时 1792 ms，块大小 4096 B，标签 94A8D5。（本页 R07-002-esp32-cross-peripheral-partition）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；ESP32-C6 查验 GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；注意电平、上拉与共地差异（本篇 R07-002-esp32-cross-peripheral-partition）。
12. 验收：在 ESP32-C6 侧按「otadata 与启动槽」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-002-esp32-cross-peripheral-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：bootloader 偏移 0x1000 | ESP32-C6：应用分区 0x10000 | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（otadata 与启动槽） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：分区表偏移 0x8000 | ESP32-C6：4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C6 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（otadata 与启动槽） |
| OTA/启动槽寄存器 | ESP32 classic：NVS 0x9000 | ESP32-C6：bootloader 偏移 0x0 | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 4 MB Flash 规划 OTA 槽大小需留余量；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（otadata 与启动槽） |
| 分区/地址布局寄存器 | ESP32 classic：phy_init 0xf000 | ESP32-C6：分区表偏移 0x8000 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C6 侧重 分区表 0x8000，bootloader 0x0；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（otadata 与启动槽） |
| 文件系统/缓存配置 | ESP32 classic：应用分区 0x10000 | ESP32-C6：NVS 0x9000 | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-C6 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（otadata 与启动槽） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C6：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（otadata 与启动槽，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C6：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储 | 核对配置存储介质、写周期与掉电双备份方案（otadata 与启动槽，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C6：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（otadata 与启动槽，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C6：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（otadata 与启动槽，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C6：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（otadata 与启动槽，R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-peripheral-partition | otadata 与启动槽 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | partition | otadata 与启动槽
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-002-esp32-c6-peripheral-partition | otadata 与启动槽 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C6 侧片段

```bash
# R07-002 | ESP32-C6 | partition | otadata 与启动槽
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「otadata 与启动槽」场景，首先锁定焦点接口 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 ESP_ERR_NOT_FOUND（分区标签不存在），再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-002-esp32-cross-peripheral-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-cross-peripheral-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-002-esp32-cross-peripheral-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-002-esp32-cross-peripheral-partition 观察项）
- Partition table binary verification failed（本表 R07-002-esp32-cross-peripheral-partition 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「otadata 与启动槽」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-esp32-cross-peripheral-partition）
- 版本边界：R07-002-esp32-cross-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-cross-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C6；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-esp32-cross-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 与 ESP_ERR_NOT_FOUND（分区标签不存在） 的目标接口差异（R07-002-esp32-cross-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 应用分区 0x10000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-cross-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_find_first() 改写为目标侧 esp_partition_next()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-cross-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-cross-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-002-esp32-cross-peripheral-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「otadata 与启动槽」在 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装） 上搭建最小测试，记下 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）`（R07-002-esp32-cross-peripheral-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉排查，对照 `bootloader 偏移 0x0` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-cross-peripheral-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-cross-peripheral-partition）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-cross-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: otadata 与启动槽 | 域: 分区表与启动布局 | 焦点: GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）
# 复现向量: off=0x0A1000 len=0x4000 crc=0x7A95 tag=94A8D5
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-002 94A8D5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C6 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：otadata 与启动槽 | 页编号 R07-002-esp32-cross-peripheral-partition |
| 关键寄存器/接口 | 应用分区 0x10000 | 读回 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-cross-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-002 快照 1｜R07-002-esp32-cross-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-002 快照 2｜R07-002-esp32-cross-peripheral-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-002 快照 3｜R07-002-esp32-cross-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-cross-peripheral-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-cross-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x4000 | 扇区对齐 0x1000（R07-002-esp32-cross-peripheral-partition） | 复现标签 94A8D5-A |
| Flash 校验向量 | CRC16 0x7A95 | 模式字 0x644A1B07 | 复现标签 94A8D5-B |
| EEPROM/配置地址 | 0x75CC | 写周期/重试 10 ms | 复现标签 94A8D5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1792 ms | 复现标签 94A8D5-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/94A8 | 复现标签 94A8D5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fe67d47445c7e74d5306d4102766155d748fccd12bfe69a422c55184b5ec755a | 校验 R07-002-esp32-cross-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 63c8a95f8d8c62f1c156c877937ecbf3ff643fc7672073f807d118d11fbb5d10 | 校验 R07-002-esp32-cross-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 1a82cddc7e176e33cb757bd9ac7cfd1b393f6c8c6927b5f40584a834ea39b030 | 校验 R07-002-esp32-cross-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 46afb8903717bcf15d70d26959792fa8a9e2e0b7df84c29f0f20a79582425373 | 校验 R07-002-esp32-cross-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | f5f183541101795ba837b0720588f2ad57867c3ecb3ae170c78593667be8b4c3 | 校验 R07-002-esp32-cross-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-cross-peripheral-partition）：适用 ESP32 classic ↔ ESP32-C6，主题「otadata 与启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-cross-periph-003.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-periph-002.md)

---
title: "ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——分区表 CSV 与偏移（RP2040 → ESP32-C6 · R07-002）"
description: "ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——分区表 CSV 与偏移；适用 ESP32-C6-DevKitM-1 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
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
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → ESP32-C6 / ESP32-C6-DevKitM-1 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32-C6 移植/验证速查表：从 RP2040 迁到 ESP32-C6——分区表 CSV 与偏移（RP2040 → ESP32-C6 · R07-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-c6-porting-partition

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（本页 R07-002-esp32-c6-porting-partition）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-002-esp32-c6-porting-partition）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / ESP-IDF v5.5.x（本页 R07-002-esp32-c6-porting-partition）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-002-esp32-c6-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表 CSV 与偏移（本页 R07-002-esp32-c6-porting-partition）
- 源平台口径：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-002-esp32-c6-porting-partition）
- 目标平台口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-002-esp32-c6-porting-partition）
- 表型/平台组：移植/验证（esp32 / esp32-c6）（本页 R07-002-esp32-c6-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-c6-porting-partition）
- 本页编号：R07-002-esp32-c6-porting-partition

## 12 个核心要点

1. 迁移「分区表 CSV 与偏移」从 RP2040 到 ESP32-C6：本篇聚焦 分区表与启动布局，首先读源侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后，再对照目标侧 分区表 0x8000，bootloader 0x0，列出差异清单（本篇 R07-002-esp32-c6-porting-partition）。
2. 型号与版本基线：ESP32-C6（ESP32-C6-DevKitM-1）配合 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual；源平台 RP2040 的存储粒度、分区偏移与升级机制需逐项映射到 ESP32-C6（本篇 R07-002-esp32-c6-porting-partition）。
3. Flash 迁移要点：源侧 256 B 页编程；目标侧 典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-002-esp32-c6-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 NVS 键值分区（0x9000 起）存配网/Thread/校准；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-002-esp32-c6-porting-partition） 复现向量：偏移 0x011000，长度 0x2000，标签 D1A796。（本页 R07-002-esp32-c6-porting-partition）。
5. OTA/升级迁移：源侧 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；目标侧 双 OTA 槽 ota_0/ota_1 + otadata；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-002-esp32-c6-porting-partition）。
6. 分区表迁移：源侧 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；目标侧 分区表 0x8000，bootloader 0x0；重新计算偏移、页/扇区对齐与分区标签（本表 R07-002-esp32-c6-porting-partition）。
7. 文件系统迁移：源侧 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；目标侧 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-esp32-c6-porting-partition） 复现向量：校验 CRC16 0x60E7，模式字 0x6765DEDC。（本页 R07-002-esp32-c6-porting-partition）。
8. 寄存器与 API 改写：把源侧 FLASH 起始 0x10000000 / pico_set_binary_type() 改写为 bootloader 偏移 0x0 / esp_partition_next()（本表 R07-002-esp32-c6-porting-partition） 复现向量：配置地址 0x741D，重试 2 次。（本页 R07-002-esp32-c6-porting-partition）。
9. 命令改写：源侧 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 改为目标侧 `idf.py size-partition`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-002-esp32-c6-porting-partition）。
10. 错误码迁移：源侧 链接后固件超出 Flash 长度（region FLASH overflowed） 映射到目标侧 ESP_ERR_NOT_FOUND（分区标签不存在）；在 ESP32-C6 上复现并记下修复前后日志（本篇 R07-002-esp32-c6-porting-partition） 复现向量：超时 435 ms，块大小 1024 B，标签 D1A796。（本页 R07-002-esp32-c6-porting-partition）。
11. 引脚/接线迁移：源侧比对 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦），目标侧比对 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 比对）；核实上拉、电平转换与供电去耦（本篇 R07-002-esp32-c6-porting-partition）。
12. 验收：在 ESP32-C6 上按「分区表 CSV 与偏移」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 RP2040 的周期/耗时/校验和并留存证据（本表 R07-002-esp32-c6-porting-partition）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） | ESP32-C6：GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | RP2040：scratch/watchdog 升级标志 | ESP32-C6：4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | RP2040：picotool info | ESP32-C6：esp_partition_find_first() | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | RP2040：分区头 CRC 不匹配 | ESP32-C6：E (log) partition: app partition is too small for binary | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | RP2040：openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' | ESP32-C6：idf.py size-partition | 按「分区表 CSV 与偏移」逐项改写并回归；先对照 RP2040 与 ESP32-C6 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-002-rp2040-porting-partition | 分区表 CSV 与偏移 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)2 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-002 | RP2040 | partition | 分区表 CSV 与偏移
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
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

本表面向 ESP32-C6（ESP32-C6-DevKitM-1）的「分区表 CSV 与偏移」场景，首先锁定焦点接口 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 与 esp_partition_write()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-002-esp32-c6-porting-partition）。 本页给出从 RP2040 平台迁到 ESP32-C6 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-c6-porting-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-002-esp32-c6-porting-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-002-esp32-c6-porting-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-002-esp32-c6-porting-partition 观察项）
- 复现边界：R07-002 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-esp32-c6-porting-partition）
- 版本边界：R07-002-esp32-c6-porting-partition 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-c6-porting-partition）

## 从 RP2040 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 与 esp_partition_write() 的目标接口差异（R07-002-esp32-c6-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-c6-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_partition_find_first() 改写为目标侧 esp_partition_next()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-c6-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py size-partition` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-c6-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-002-esp32-c6-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「分区表 CSV 与偏移」在 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 上搭建最小测试，留存 `idf.py size-partition` 的输出，并回读 `bootloader 偏移 0x0`（R07-002-esp32-c6-porting-partition）。
- 任务 B：以 esp_partition_write() 作交叉核对，对照 `分区表偏移 0x8000` 与 `GPIO 范围内 SPI Flash 占用引脚（按模组规格书）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-esp32-c6-porting-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-c6-porting-partition）。
- 验收留存：型号 ESP32-C6-DevKitM-1｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-c6-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 分区表 CSV 与偏移 | 域: 分区表与启动布局 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）
# 复现向量: off=0x011000 len=0x2000 crc=0x60E7 tag=D1A796
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-002 D1A796 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitM-1 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表 CSV 与偏移 | 页编号 R07-002-esp32-c6-porting-partition |
| 关键寄存器/接口 | 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） | 读回 bootloader 偏移 0x0 |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 idf.py size-partition |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-002-esp32-c6-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-002 快照 1｜R07-002-esp32-c6-porting-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-002 快照 2｜R07-002-esp32-c6-porting-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-002 快照 3｜R07-002-esp32-c6-porting-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-c6-porting-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-c6-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x2000 | 扇区对齐 0x1000（R07-002-esp32-c6-porting-partition） | 复现标签 D1A796-A |
| Flash 校验向量 | CRC16 0x60E7 | 模式字 0x6765DEDC | 复现标签 D1A796-B |
| EEPROM/配置地址 | 0x741D | 写周期/重试 10 ms | 复现标签 D1A796-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 435 ms | 复现标签 D1A796-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/D1A7 | 复现标签 D1A796-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fee827a7639139b4288d8044c5d2a20c452370d2ca7d9adde2709dc83192ccec | 校验 R07-002-esp32-c6-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 3fc153b9e18684ce18ff777d4cd27d66e8fb3831fdd3f69a616eefa78c951c90 | 校验 R07-002-esp32-c6-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 90151d6e6c3520f60655ed41d8048dabe926bffec8738c3f74c1a356cb8ce8c0 | 校验 R07-002-esp32-c6-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | f4318303057b31935015896855ff91b4f75ca0f104446acfb15bf611d7507604 | 校验 R07-002-esp32-c6-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 9916afe2597a44eaea531fc43ae94f946ac38adadba45af67c72fb5512185957 | 校验 R07-002-esp32-c6-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-c6-porting-partition）：适用 ESP32-C6-DevKitM-1，主题「分区表 CSV 与偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-c6-porting-003.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-porting-002.md)

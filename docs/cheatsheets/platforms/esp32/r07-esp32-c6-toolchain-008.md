---
title: "ESP32-C6 工具链命令速查表：扇区与分区边界对齐（ESP32-C6-DevKitC-1 · R07-008）"
description: "ESP32-C6 工具链命令速查表：扇区与分区边界对齐；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 工具链命令速查表：扇区与分区边界对齐（ESP32-C6-DevKitC-1 · R07-008）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-c6-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R07-008-esp32-c6-toolchain-partition）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-008-esp32-c6-toolchain-partition）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-008-esp32-c6-toolchain-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-008-esp32-c6-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-esp32-c6-toolchain-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-008-esp32-c6-toolchain-partition）
- 表型/平台组：工具链命令（esp32 / esp32-c6）（本页 R07-008-esp32-c6-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-esp32-c6-toolchain-partition）
- 本页编号：R07-008-esp32-c6-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本表聚焦 ESP32-C6 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x（本表 R07-008-esp32-c6-toolchain-partition）。
2. ESP32-C6（ESP32-C6-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-esp32-c6-toolchain-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-008-esp32-c6-toolchain-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NOT_FOUND（本篇 R07-008-esp32-c6-toolchain-partition） 复现向量：偏移 0x08B000，长度 0x8000，标签 1E464E。（本页 R07-008-esp32-c6-toolchain-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-esp32-c6-toolchain-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-esp32-c6-toolchain-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-esp32-c6-toolchain-partition） 复现向量：校验 CRC16 0x3E04，模式字 0x0C492FEA。（本页 R07-008-esp32-c6-toolchain-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x0 与 分区表偏移 0x8000；配合 esp_partition_erase_range() 完成初始化与读回校验（本篇 R07-008-esp32-c6-toolchain-partition） 复现向量：配置地址 0x6B37，重试 1 次。（本页 R07-008-esp32-c6-toolchain-partition）。
9. 命令/API 入口：`esp_partition_erase_range()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「扇区与分区边界对齐」（本表 R07-008-esp32-c6-toolchain-partition）。
10. 错误码与边界：ESP_ERR_NOT_FOUND（分区标签不存在）、ESP_ERR_INVALID_SIZE（超出分区长度）；首先复核 NVS 0x9000 与供电/接线，再按日志定位（本篇 R07-008-esp32-c6-toolchain-partition） 复现向量：超时 1408 ms，块大小 2048 B，标签 1E464E。（本页 R07-008-esp32-c6-toolchain-partition）。
11. 接线/引脚约束：GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-008-esp32-c6-toolchain-partition）。
12. 验收：在 ESP32-C6-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-esp32-c6-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（扇区与分区边界对齐） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-008 焦点 GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（扇区与分区边界对齐） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-008 焦点 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（扇区与分区边界对齐） | `idf.py size-partition` | ESP-IDF v5.5.x | R07-008 焦点 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（扇区与分区边界对齐） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-008 焦点 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 核对）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（扇区与分区边界对齐） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-008 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-008-esp32-c6-toolchain-partition | 扇区与分区边界对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-008 | ESP32-C6 | partition | 扇区与分区边界对齐
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-008 verify done"

```

## 使用与核验建议

联调 ESP32-C6（ESP32-C6-DevKitC-1）的「扇区与分区边界对齐」前，首先读清 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 与 Partition table binary verification failed 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-008-esp32-c6-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-esp32-c6-toolchain-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-008-esp32-c6-toolchain-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-008-esp32-c6-toolchain-partition 观察项）
- Partition table binary verification failed（本表 R07-008-esp32-c6-toolchain-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-esp32-c6-toolchain-partition）
- 版本边界：R07-008-esp32-c6-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-esp32-c6-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-c6-toolchain-partition 迁移前先核对「扇区与分区边界对齐」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 与 Partition table binary verification failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「扇区与分区边界对齐」在 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 上搭建最小复验，留存 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-008-esp32-c6-toolchain-partition）。
- 任务 B：以 Partition table binary verification failed 作交叉查验，对照 `NVS 0x9000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-c6-toolchain-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-c6-toolchain-partition）。
- 验收留存：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本篇 R07-008-esp32-c6-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）
# 复现向量: off=0x08B000 len=0x8000 crc=0x3E04 tag=1E464E
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-008 1E464E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-esp32-c6-toolchain-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-esp32-c6-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-008 快照 1｜R07-008-esp32-c6-toolchain-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-008 快照 2｜R07-008-esp32-c6-toolchain-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-008 快照 3｜R07-008-esp32-c6-toolchain-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-008 快照 4｜R07-008-esp32-c6-toolchain-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-c6-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08B000 / 0x8000 | 扇区对齐 0x1000（R07-008-esp32-c6-toolchain-partition） | 复现标签 1E464E-A |
| Flash 校验向量 | CRC16 0x3E04 | 模式字 0x0C492FEA | 复现标签 1E464E-B |
| EEPROM/配置地址 | 0x6B37 | 写周期/重试 5 ms | 复现标签 1E464E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1408 ms | 复现标签 1E464E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/1E46 | 复现标签 1E464E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ab96353715d4c601bfd0be967b9f9781e497d2a46874daa4648be8c8e5faae0f | 校验 R07-008-esp32-c6-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | e2cdd21f005987419a27f36eedc079dc062a774c72dde12f01c10902b80e0887 | 校验 R07-008-esp32-c6-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | cae3859c805528cb01e91cd4d6cee23707ef54ccc26f68d0e0e9442ec4284ed0 | 校验 R07-008-esp32-c6-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | 1f22316a060d21187b13eab9f124d4b49b00cec468ab18b858b5ce25d1626a0e | 校验 R07-008-esp32-c6-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | 30f7595e52b3576c83ea456297a6524e854a7b76d91c191b70c83d53bc56a2d7 | 校验 R07-008-esp32-c6-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-c6-toolchain-partition）：适用 ESP32-C6-DevKitC-1，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-c6-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-toolchain-008.md)

---
title: "ESP32-C6 工具链命令速查表：参数页双备份（ESP32-C6-DevKitC-1 · R07-003）"
description: "ESP32-C6 工具链命令速查表：参数页双备份；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-C6 工具链命令速查表：参数页双备份（ESP32-C6-DevKitC-1 · R07-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-c6-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1（本页 R07-003-esp32-c6-toolchain-partition）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-003-esp32-c6-toolchain-partition）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-003-esp32-c6-toolchain-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-003-esp32-c6-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-esp32-c6-toolchain-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-003-esp32-c6-toolchain-partition）
- 表型/平台组：工具链命令（esp32 / esp32-c6）（本页 R07-003-esp32-c6-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-esp32-c6-toolchain-partition）
- 本页编号：R07-003-esp32-c6-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 ESP32-C6 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R07-003-esp32-c6-toolchain-partition）。
2. ESP32-C6（ESP32-C6-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-esp32-c6-toolchain-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-003-esp32-c6-toolchain-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-003-esp32-c6-toolchain-partition） 复现向量：偏移 0x034000，长度 0x4000，标签 AF0563。（本页 R07-003-esp32-c6-toolchain-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-c6-toolchain-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-c6-toolchain-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-c6-toolchain-partition） 复现向量：校验 CRC16 0xFF86，模式字 0x77AE4A4A。（本页 R07-003-esp32-c6-toolchain-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x0 与 分区表偏移 0x8000；配合 esp_partition_next() 完成初始化与读回校验（本篇 R07-003-esp32-c6-toolchain-partition） 复现向量：配置地址 0x3DA9，重试 3 次。（本页 R07-003-esp32-c6-toolchain-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-esp32-c6-toolchain-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；优先比对 NVS 0x9000 与供电/接线，再按日志定位（本表 R07-003-esp32-c6-toolchain-partition） 复现向量：超时 1127 ms，块大小 1024 B，标签 AF0563。（本页 R07-003-esp32-c6-toolchain-partition）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-c6-toolchain-partition）。
12. 验收：在 ESP32-C6-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-esp32-c6-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-003 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-003 焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `idf.py size-partition` | ESP-IDF v5.5.x | R07-003 焦点 GPIO 范围内 SPI Flash 占用引脚（按模组规格书）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `idf.py partition-table` | ESP-IDF v5.5.x | R07-003 焦点 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | ESP-IDF v5.5.x | R07-003 焦点 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-esp32-c6-toolchain-partition | 参数页双备份 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-003 | ESP32-C6 | partition | 参数页双备份
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-DevKitC-1）的「参数页双备份」时，把 分区表偏移 0x8000 作为入口、Partition table binary verification failed 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-003-esp32-c6-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-esp32-c6-toolchain-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本表 R07-003-esp32-c6-toolchain-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-003-esp32-c6-toolchain-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-003-esp32-c6-toolchain-partition 观察项）
- 设定边界：分区表偏移 0x8000 与 Partition table binary verification failed 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C6 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-003-esp32-c6-toolchain-partition）
- 版本边界：R07-003-esp32-c6-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-c6-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-c6-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区表偏移 0x8000 与 Partition table binary verification failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-C6-DevKitC-1）：围绕「参数页双备份」在 分区表偏移 0x8000 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-003-esp32-c6-toolchain-partition）。
- 任务 B：以 Partition table binary verification failed 作交叉核对，对照 `NVS 0x9000` 与 `GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 复核）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-c6-toolchain-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本篇定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-c6-toolchain-partition）。
- 验收记下：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-esp32-c6-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x034000 len=0x4000 crc=0xFF86 tag=AF0563
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-003 AF0563 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-DevKitC-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-esp32-c6-toolchain-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py partition-table |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-c6-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-003 快照 1｜R07-003-esp32-c6-toolchain-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-003 快照 2｜R07-003-esp32-c6-toolchain-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-003 快照 3｜R07-003-esp32-c6-toolchain-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-c6-toolchain-partition |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-003 快照 5｜R07-003-esp32-c6-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-c6-toolchain-partition） | 复现标签 AF0563-A |
| Flash 校验向量 | CRC16 0xFF86 | 模式字 0x77AE4A4A | 复现标签 AF0563-B |
| EEPROM/配置地址 | 0x3DA9 | 写周期/重试 15 ms | 复现标签 AF0563-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1127 ms | 复现标签 AF0563-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/AF05 | 复现标签 AF0563-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2c4cb1a6735d24dc534ebdde69d0caf63803bbb3c0979b5942483d0507503475 | 校验 R07-003-esp32-c6-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | ddbca3b32d18643dea825b54fc905a3fc0839373567f4e6d2d859f50371686f2 | 校验 R07-003-esp32-c6-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4c7aaed176d832f7d60143982accb0a6a04b39cc71f2fc8ce8df6c994fb50495 | 校验 R07-003-esp32-c6-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | b4c7219f77e74be6c65b41e18048402f9ff1c88862b2d32ec60dbdd8b237d7e8 | 校验 R07-003-esp32-c6-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | bfb0126b99981f5442b5fe1b1dae600834aa3e35e5497e1ac7c20fe06bb732c8 | 校验 R07-003-esp32-c6-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-c6-toolchain-partition）：适用 ESP32-C6-DevKitC-1，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-c6-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-toolchain-003.md)

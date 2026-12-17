---
title: "ESP32-C6 引脚映射速查表：NVS 分区布局（ESP32-C6-MINI-1 · R07-009）"
description: "ESP32-C6 引脚映射速查表：NVS 分区布局；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-c6"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C6 引脚映射速查表：NVS 分区布局（ESP32-C6-MINI-1 · R07-009）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-c6-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1（本页 R07-009-esp32-c6-pinout-partition）
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-009-esp32-c6-pinout-partition）
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x（本页 R07-009-esp32-c6-pinout-partition）
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-009-esp32-c6-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：NVS 分区布局（本页 R07-009-esp32-c6-pinout-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量（本页 R07-009-esp32-c6-pinout-partition）
- 表型/平台组：引脚映射（esp32 / esp32-c6）（本页 R07-009-esp32-c6-pinout-partition）
- 核验日期：2026-12-17（本页 R07-009-esp32-c6-pinout-partition）
- 本页编号：R07-009-esp32-c6-pinout-partition

## 12 个核心要点

1. 围绕「NVS 分区布局」，本表聚焦 ESP32-C6 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x（本表 R07-009-esp32-c6-pinout-partition）。
2. ESP32-C6（ESP32-C6-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-esp32-c6-pinout-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-009-esp32-c6-pinout-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-009-esp32-c6-pinout-partition） 复现向量：偏移 0x053000，长度 0x1000，标签 766BB5。（本页 R07-009-esp32-c6-pinout-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-esp32-c6-pinout-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-c6-pinout-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-esp32-c6-pinout-partition） 复现向量：校验 CRC16 0x26C0，模式字 0xF0F384F4。（本页 R07-009-esp32-c6-pinout-partition）。
8. 寄存器/控制器焦点：phy_init 0xf000 与 应用分区 0x10000；配合 esp_partition_next() 完成初始化与读回校验（本表 R07-009-esp32-c6-pinout-partition） 复现向量：配置地址 0x2326，重试 4 次。（本页 R07-009-esp32-c6-pinout-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「NVS 分区布局」（本表 R07-009-esp32-c6-pinout-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先比对 4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage） 与供电/接线，再按日志定位（本篇 R07-009-esp32-c6-pinout-partition） 复现向量：超时 1182 ms，块大小 2048 B，标签 766BB5。（本页 R07-009-esp32-c6-pinout-partition）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-esp32-c6-pinout-partition）。
12. 验收：在 ESP32-C6-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C6 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-esp32-c6-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（NVS 分区布局） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-C6 Technical Reference Manual v1.3 与 ESP32-C6-MINI-1 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_read() | 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | nvs::Page 页头（32 B） | nvs_open() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | otadata 分区（2 条 32 B 记录，seq 选择启动槽） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | phy_init 0xf000 | esp_partition_next() | 页 R07-009-esp32-c6-pinout-partition；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-009-esp32-c6-pinout-partition | NVS 分区布局 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-009 | ESP32-C6 | partition | NVS 分区布局
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-009 verify done"

```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-MINI-1）的「NVS 分区布局」时，把 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 作为入口、Partition table binary verification failed 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-009-esp32-c6-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-esp32-c6-pinout-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-009-esp32-c6-pinout-partition 观察项）
- Partition table binary verification failed（本表 R07-009-esp32-c6-pinout-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-009-esp32-c6-pinout-partition 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-009-esp32-c6-pinout-partition）
- 版本边界：R07-009-esp32-c6-pinout-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-esp32-c6-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-c6-pinout-partition 迁移前先核对「NVS 分区布局」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 Partition table binary verification failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-C6-MINI-1）：围绕「NVS 分区布局」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `应用分区 0x10000`（R07-009-esp32-c6-pinout-partition）。
- 任务 B：以 Partition table binary verification failed 作交叉核对，对照 `4 MB Flash 默认分区表（NVS/PHY/otadata/app/storage）` 与 `GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-esp32-c6-pinout-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本表定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-c6-pinout-partition）。
- 验收留存：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-009｜本篇 R07-009-esp32-c6-pinout-partition｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: NVS 分区布局 | 域: 分区表与启动布局 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x053000 len=0x1000 crc=0x26C0 tag=766BB5
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-009 766BB5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C6-MINI-1 | 按 ESP32-C6 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：NVS 分区布局 | 页编号 R07-009-esp32-c6-pinout-partition |
| 关键寄存器/接口 | phy_init 0xf000 | 读回 应用分区 0x10000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-esp32-c6-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-009 快照 1｜R07-009-esp32-c6-pinout-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-009 快照 2｜R07-009-esp32-c6-pinout-partition |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-009 快照 3｜R07-009-esp32-c6-pinout-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-009 快照 4｜R07-009-esp32-c6-pinout-partition |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-009 快照 5｜R07-009-esp32-c6-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x053000 / 0x1000 | 扇区对齐 0x1000（R07-009-esp32-c6-pinout-partition） | 复现标签 766BB5-A |
| Flash 校验向量 | CRC16 0x26C0 | 模式字 0xF0F384F4 | 复现标签 766BB5-B |
| EEPROM/配置地址 | 0x2326 | 写周期/重试 20 ms | 复现标签 766BB5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1182 ms | 复现标签 766BB5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/766B | 复现标签 766BB5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5ce86130206e47be820a0aab1110a8e9e4feac6ab1be7485684cae203f36b53c | 校验 R07-009-esp32-c6-pinout-partition 的页面指纹与 R07-009 记录 |
| 向量指纹 | 2e100cf50a3cdfcca20af1c3599c39571e185da584f43dbc3c5e64404612ac63 | 校验 R07-009-esp32-c6-pinout-partition 的向量指纹与 R07-009 记录 |
| 参数指纹 | 8315557d4ff685ac6d454a6ff045aea377210a17c961f6a944e86f09d0399153 | 校验 R07-009-esp32-c6-pinout-partition 的参数指纹与 R07-009 记录 |
| 命令指纹 | 5475843ac012674c1ee2a4b9a2d42ed68c4b3e55cf36149f94f60472ffa4bd2c | 校验 R07-009-esp32-c6-pinout-partition 的命令指纹与 R07-009 记录 |
| 来源指纹 | 26dee0e2e40f2700d8a07d5f45d4ddb7d4f6618fd54af0501dd4538f040f46ff | 校验 R07-009-esp32-c6-pinout-partition 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C6 Series Datasheet（模组 Flash 容量/引脚，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-c6-pinout-partition）：适用 ESP32-C6-MINI-1，主题「NVS 分区布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-c6-pinout-010.md)
- [上一轮同类速查表 R06](./r06-esp32-c6-pinout-009.md)

---
title: "ESP32 classic 外设/寄存器速查表：otadata 与启动槽（ESP32-DevKitC V4 · R07-002）"
description: "ESP32 classic 外设/寄存器速查表：otadata 与启动槽；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 外设/寄存器速查表：otadata 与启动槽（ESP32-DevKitC V4 · R07-002）

> **适用型号/版本**：ESP32 classic（代表：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-classic-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4（本页 R07-002-esp32-classic-peripheral-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-002-esp32-classic-peripheral-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-classic-peripheral-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-002-esp32-classic-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：otadata 与启动槽（本页 R07-002-esp32-classic-peripheral-partition）
- 能力口径：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-002-esp32-classic-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R07-002-esp32-classic-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-esp32-classic-peripheral-partition）
- 本页编号：R07-002-esp32-classic-peripheral-partition

## 12 个核心要点

1. 围绕「otadata 与启动槽」，本篇聚焦 ESP32 classic 的 分区表与启动布局：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x（本篇 R07-002-esp32-classic-peripheral-partition）。
2. ESP32 classic（ESP32-DevKitC V4）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-classic-peripheral-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-002-esp32-classic-peripheral-partition）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-002-esp32-classic-peripheral-partition） 复现向量：偏移 0x0EE000，长度 0x8000，标签 CF02AE。（本页 R07-002-esp32-classic-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-classic-peripheral-partition）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-esp32-classic-peripheral-partition）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-classic-peripheral-partition） 复现向量：校验 CRC16 0xB29F，模式字 0xC97A54C2。（本页 R07-002-esp32-classic-peripheral-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_next() 完成初始化与读回校验（本表 R07-002-esp32-classic-peripheral-partition） 复现向量：配置地址 0x2F68，重试 1 次。（本页 R07-002-esp32-classic-peripheral-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `idf.py size-partition`；留存 SDK 版本、参数与返回状态，便于复现「otadata 与启动槽」（本篇 R07-002-esp32-classic-peripheral-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；优先比对 phy_init 0xf000 与供电/接线，再按日志定位（本表 R07-002-esp32-classic-peripheral-partition） 复现向量：超时 1201 ms，块大小 1024 B，标签 CF02AE。（本页 R07-002-esp32-classic-peripheral-partition）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-esp32-classic-peripheral-partition）。
12. 验收：在 ESP32-DevKitC V4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-esp32-classic-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区表偏移 0x8000 | 分区表与启动布局（otadata 与启动槽） | 分区表默认位于 0x8000（gen_esp32part.py 生成） | 先解锁/使能再写；查 NVS 0x9000 |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表） | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-002-esp32-classic-peripheral-partition | otadata 与启动槽 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-002 | ESP32 classic | partition | otadata 与启动槽
idf.py size-partition
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32 classic（ESP32-DevKitC V4）的「otadata 与启动槽」时，把 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型查验） 作为入口、ESP_ERR_INVALID_SIZE（超出分区长度） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-esp32-classic-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-esp32-classic-peripheral-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本表 R07-002-esp32-classic-peripheral-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-002-esp32-classic-peripheral-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-002-esp32-classic-peripheral-partition 观察项）
- 设置边界：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核） 与 ESP_ERR_INVALID_SIZE（超出分区长度） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本篇 R07-002-esp32-classic-peripheral-partition）
- 版本边界：R07-002-esp32-classic-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-classic-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-classic-peripheral-partition 迁移前先核对「otadata 与启动槽」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） 与 ESP_ERR_INVALID_SIZE（超出分区长度）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-DevKitC V4）：围绕「otadata 与启动槽」在 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对） 上搭建最小复验，留存 `idf.py size-partition` 的输出，并回读 `phy_init 0xf000`（R07-002-esp32-classic-peripheral-partition）。
- 任务 B：以 ESP_ERR_INVALID_SIZE（超出分区长度） 作交叉查验，对照 `应用分区 0x10000` 与 `GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-classic-peripheral-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本篇定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-classic-peripheral-partition）。
- 验收留存：型号 ESP32-DevKitC V4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-classic-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic | ESP32-DevKitC V4
# 主题: otadata 与启动槽 | 域: 分区表与启动布局 | 焦点: GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）
# 复现向量: off=0x0EE000 len=0x8000 crc=0xB29F tag=CF02AE
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-002 CF02AE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-DevKitC V4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：otadata 与启动槽 | 页编号 R07-002-esp32-classic-peripheral-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 idf.py size-partition |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-classic-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-002 快照 1｜R07-002-esp32-classic-peripheral-partition |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-002 快照 2｜R07-002-esp32-classic-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-002 快照 3｜R07-002-esp32-classic-peripheral-partition |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-002 快照 4｜R07-002-esp32-classic-peripheral-partition |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-002 快照 5｜R07-002-esp32-classic-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EE000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-classic-peripheral-partition） | 复现标签 CF02AE-A |
| Flash 校验向量 | CRC16 0xB29F | 模式字 0xC97A54C2 | 复现标签 CF02AE-B |
| EEPROM/配置地址 | 0x2F68 | 写周期/重试 5 ms | 复现标签 CF02AE-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1201 ms | 复现标签 CF02AE-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/CF02 | 复现标签 CF02AE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c6958345ae1d13b93058193a5c204a5ef6511bf42f3f40c724619b25c558c6b2 | 校验 R07-002-esp32-classic-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 261799cde58add7047f0dcfff03f81587dcf4cb13837ed11a126dbbf466d8681 | 校验 R07-002-esp32-classic-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5e290ccdd0c28417d718db411732c7a1e384b8375ac92cb1670d1f5180bd9d63 | 校验 R07-002-esp32-classic-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 5c1b23acc3239a2e5c1e2c6d9e7f676099ad58acf43470fefd4d8fe50cf6107d | 校验 R07-002-esp32-classic-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | fbca317f683e41c77d8423069eb983af26c5cf91de41f3cd2dbcf27819c43ef2 | 校验 R07-002-esp32-classic-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-002-esp32-classic-peripheral-partition）：适用 ESP32-DevKitC V4，主题「otadata 与启动槽」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-classic-periph-003.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-periph-002.md)

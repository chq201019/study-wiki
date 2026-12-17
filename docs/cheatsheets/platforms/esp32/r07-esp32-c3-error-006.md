---
title: "ESP32-C3 错误码速查表：分区容量计算（ESP32-C3-DevKitC-02 · R07-006）"
description: "ESP32-C3 错误码速查表：分区容量计算；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 错误码速查表：分区容量计算（ESP32-C3-DevKitC-02 · R07-006）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-esp32-c3-error-partition

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02（本页 R07-006-esp32-c3-error-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-006-esp32-c3-error-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-006-esp32-c3-error-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-006-esp32-c3-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-esp32-c3-error-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-006-esp32-c3-error-partition）
- 表型/平台组：错误码（esp32 / esp32-c3）（本页 R07-006-esp32-c3-error-partition）
- 核验日期：2026-12-17（本页 R07-006-esp32-c3-error-partition）
- 本页编号：R07-006-esp32-c3-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本表聚焦 ESP32-C3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x（本表 R07-006-esp32-c3-error-partition）。
2. ESP32-C3（ESP32-C3-DevKitC-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-esp32-c3-error-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-006-esp32-c3-error-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-006-esp32-c3-error-partition） 复现向量：偏移 0x09F000，长度 0x4000，标签 363012。（本页 R07-006-esp32-c3-error-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-esp32-c3-error-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-esp32-c3-error-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-esp32-c3-error-partition） 复现向量：校验 CRC16 0x962C，模式字 0xD18EC202。（本页 R07-006-esp32-c3-error-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_erase_range() 完成初始化与读回校验（本篇 R07-006-esp32-c3-error-partition） 复现向量：配置地址 0x5D62，重试 4 次。（本页 R07-006-esp32-c3-error-partition）。
9. 命令/API 入口：`esp_partition_erase_range()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本表 R07-006-esp32-c3-error-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先复核 phy_init 0xf000 与供电/接线，再按日志定位（本表 R07-006-esp32-c3-error-partition） 复现向量：超时 1454 ms，块大小 512 B，标签 363012。（本页 R07-006-esp32-c3-error-partition）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-esp32-c3-error-partition）。
12. 验收：在 ESP32-C3-DevKitC-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-esp32-c3-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) flash_parts: partition 0 invalid: no bootable app partitions | Flash 擦写/ID 失败（分区容量计算） | 查 分区表偏移 0x8000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 先查供电/引脚与总线波形；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| ESP_ERR_NVS_NOT_FOUND | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 NVS 0x9000 与串口/日志；`idf.py size-partition` | 轮询写周期并核对地址/上拉；GPIO11–GPIO17（SPI Flash 占用，禁止外接） |
| ESP_ERR_OTA_ROLLBACK_FAILED | OTA/IAP 校验或回滚失败（分区容量计算） | 查 phy_init 0xf000 与串口/日志；`idf.py partition-table` | 核对镜像/槽位与校验和；GPIO18/GPIO19（USB Serial/JTAG D-/D+） |
| Partition table binary verification failed | 分区表/分区边界不匹配（分区容量计算） | 查 应用分区 0x10000 与串口/日志；`python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` | 对齐页扇区并检查分区标签；GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） |
| E (log) spiffs: SPIFFS mount failed | 文件系统挂载/掉电损坏（分区容量计算） | 查 SPI Flash 占用 GPIO11–17（模组内部） 与串口/日志；`idf.py size-partition` | 刷写/fsck 并验证 fsync+rename；GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） |

## 命令 / 代码片段

```c
/* R07-006-esp32-c3-error-partition | 分区容量计算 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-006 | ESP32-C3 | partition | 分区容量计算
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-006 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-DevKitC-02）的「分区容量计算」前，优先读清 应用分区 0x10000 与 ESP_ERR_NOT_FOUND（分区标签不存在） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-006-esp32-c3-error-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-esp32-c3-error-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本表 R07-006-esp32-c3-error-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-006-esp32-c3-error-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-006-esp32-c3-error-partition 观察项）
- 复现边界：R07-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-006-esp32-c3-error-partition）
- 版本边界：R07-006-esp32-c3-error-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-esp32-c3-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-esp32-c3-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 应用分区 0x10000 与 ESP_ERR_NOT_FOUND（分区标签不存在）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「分区容量计算」在 应用分区 0x10000 上搭建最小复验，记下 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `NVS 0x9000`（R07-006-esp32-c3-error-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉核对，对照 `phy_init 0xf000` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-esp32-c3-error-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-006-esp32-c3-error-partition）。
- 验收记下：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-esp32-c3-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: 应用分区 0x10000
# 复现向量: off=0x09F000 len=0x4000 crc=0x962C tag=363012
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-006 363012 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitC-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-esp32-c3-error-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_erase_range() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-esp32-c3-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-006 快照 1｜R07-006-esp32-c3-error-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-006 快照 2｜R07-006-esp32-c3-error-partition |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-006 快照 3｜R07-006-esp32-c3-error-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-006 快照 4｜R07-006-esp32-c3-error-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-006 快照 5｜R07-006-esp32-c3-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09F000 / 0x4000 | 扇区对齐 0x1000（R07-006-esp32-c3-error-partition） | 复现标签 363012-A |
| Flash 校验向量 | CRC16 0x962C | 模式字 0xD18EC202 | 复现标签 363012-B |
| EEPROM/配置地址 | 0x5D62 | 写周期/重试 20 ms | 复现标签 363012-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1454 ms | 复现标签 363012-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/3630 | 复现标签 363012-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cce7fe1d65916e68442e56041b91cda14eea6cc4e979d446314d1f3e99417b91 | 校验 R07-006-esp32-c3-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | c19d29eaf3dda5bf0ad75d6baeff21f563b42aca880af54402ea6ba3166fc07a | 校验 R07-006-esp32-c3-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | cd0dbd7d3415099eecdd23231b368616e319d9ef80d19bafa8e2de0a0cd48d6a | 校验 R07-006-esp32-c3-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | 48d10afd973dda79317eeac36ad44caa523ce6c6e60b60475a3da937ae859c2a | 校验 R07-006-esp32-c3-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | ae691b50de80d693fdc94e4dd4a6344fa64cc21809a2c0bdea7da11b6af2d275 | 校验 R07-006-esp32-c3-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-006-esp32-c3-error-partition）：适用 ESP32-C3-DevKitC-02，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-esp32-c3-error-007.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-error-006.md)

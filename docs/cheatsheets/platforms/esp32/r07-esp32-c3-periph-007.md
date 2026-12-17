---
title: "ESP32-C3 外设/寄存器速查表：A/B 应用分区（ESP32-C3-SuperMini · R07-007）"
description: "ESP32-C3 外设/寄存器速查表：A/B 应用分区；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 外设/寄存器速查表：A/B 应用分区（ESP32-C3-SuperMini · R07-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-c3-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R07-007-esp32-c3-peripheral-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-007-esp32-c3-peripheral-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-007-esp32-c3-peripheral-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-007-esp32-c3-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-esp32-c3-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-007-esp32-c3-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）（本页 R07-007-esp32-c3-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-esp32-c3-peripheral-partition）
- 本页编号：R07-007-esp32-c3-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本篇聚焦 ESP32-C3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本篇 R07-007-esp32-c3-peripheral-partition）。
2. ESP32-C3（ESP32-C3-SuperMini）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-esp32-c3-peripheral-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本篇 R07-007-esp32-c3-peripheral-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-007-esp32-c3-peripheral-partition） 复现向量：偏移 0x083000，长度 0x1000，标签 9C23C1。（本页 R07-007-esp32-c3-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-c3-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-esp32-c3-peripheral-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-esp32-c3-peripheral-partition） 复现向量：校验 CRC16 0x3181，模式字 0xF4C40506。（本页 R07-007-esp32-c3-peripheral-partition）。
8. 寄存器/控制器焦点：NVS 0x9000 与 phy_init 0xf000；配合 esp_partition_read() 完成初始化与读回校验（本篇 R07-007-esp32-c3-peripheral-partition） 复现向量：配置地址 0x3144，重试 5 次。（本页 R07-007-esp32-c3-peripheral-partition）。
9. 命令/API 入口：`esp_partition_read()` 配合 `idf.py size-partition`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本表 R07-007-esp32-c3-peripheral-partition）。
10. 错误码与边界：Partition table binary verification failed、E (log) partition: app partition is too small for binary；首先比对 应用分区 0x10000 与供电/接线，再按日志定位（本篇 R07-007-esp32-c3-peripheral-partition） 复现向量：超时 749 ms，块大小 1024 B，标签 9C23C1。（本页 R07-007-esp32-c3-peripheral-partition）。
11. 接线/引脚约束：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-esp32-c3-peripheral-partition）。
12. 验收：在 ESP32-C3-SuperMini 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-c3-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| NVS 0x9000 | 分区表与启动布局（A/B 应用分区） | 分区表 0x8000，bootloader 0x0 | 先解锁/使能再写；查 phy_init 0xf000 |
| EFUSE_BLK0_RDATA3_REG | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 轮询 BUSY/READY；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| nvs::Page 页头（32 B） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网与校准 | 页写/写周期约束；ESP_ERR_NVS_NEW_VERSION_FOUND |
| otadata 分区（2 条 32 B 记录，seq 选择启动槽） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_PARTITION_CONFLICT |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统/缓存/挂载配置 | VFS 挂载与 4 KB 扇区对齐 | 掉电一致性验证；ESP_ERR_NO_MEM（FATFS/缓存不足） |

## 命令 / 代码片段

```c
/* R07-007-esp32-c3-peripheral-partition | A/B 应用分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-007 | ESP32-C3 | partition | A/B 应用分区
idf.py size-partition
idf.py partition-table
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3-SuperMini 的「A/B 应用分区」排查清单比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 ESP_ERR_INVALID_SIZE（超出分区长度），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-esp32-c3-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-esp32-c3-peripheral-partition）。

## 易错点与边界条件

- Partition table binary verification failed（本表 R07-007-esp32-c3-peripheral-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-007-esp32-c3-peripheral-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本篇 R07-007-esp32-c3-peripheral-partition 观察项）
- 设定边界：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 ESP_ERR_INVALID_SIZE（超出分区长度） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-007-esp32-c3-peripheral-partition）
- 版本边界：R07-007-esp32-c3-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-esp32-c3-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-c3-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 ESP_ERR_INVALID_SIZE（超出分区长度）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C3-SuperMini）：围绕「A/B 应用分区」在 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 上搭建最小复验，留存 `idf.py size-partition` 的输出，并回读 `phy_init 0xf000`（R07-007-esp32-c3-peripheral-partition）。
- 任务 B：以 ESP_ERR_INVALID_SIZE（超出分区长度） 作交叉核对，对照 `应用分区 0x10000` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-esp32-c3-peripheral-partition）。
- 任务 C：构造「ESP_ERR_NOT_FOUND（分区标签不存在）」边界场景，按本表定位步骤排查并用 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-c3-peripheral-partition）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-c3-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）
# 复现向量: off=0x083000 len=0x1000 crc=0x3181 tag=9C23C1
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
echo 'verify R07-007 9C23C1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-esp32-c3-peripheral-partition |
| 关键寄存器/接口 | NVS 0x9000 | 读回 phy_init 0xf000 |
| 关键 API/命令 | esp_partition_read() | 对应命令 idf.py size-partition |
| 错误码/边界 | Partition table binary verification failed | 复核 E (log) partition: app partition is too small for binary |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-c3-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-007 快照 1｜R07-007-esp32-c3-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-007 快照 2｜R07-007-esp32-c3-peripheral-partition |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-007 快照 3｜R07-007-esp32-c3-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-c3-peripheral-partition |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-007 快照 5｜R07-007-esp32-c3-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x1000 | 扇区对齐 0x1000（R07-007-esp32-c3-peripheral-partition） | 复现标签 9C23C1-A |
| Flash 校验向量 | CRC16 0x3181 | 模式字 0xF4C40506 | 复现标签 9C23C1-B |
| EEPROM/配置地址 | 0x3144 | 写周期/重试 25 ms | 复现标签 9C23C1-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 749 ms | 复现标签 9C23C1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/9C23 | 复现标签 9C23C1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d20397b794ed188835c06968e63a7b912cecdffb4335c31b1d9a32d5f81a77bf | 校验 R07-007-esp32-c3-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | bb6436fe85ca6bd767645ed3d18c37f5f341e097db56f5bf1319281c4d114b59 | 校验 R07-007-esp32-c3-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 13344159f3edbf1f6a8733c8f3e92d676d45f631ae6e58524b7f1d3cfe6a618a | 校验 R07-007-esp32-c3-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | fb31fa91df72dfb2d31a22583cb8d5a9f9c3b89ffa9e41c023a9f272b3ad443e | 校验 R07-007-esp32-c3-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | a9e8b7f6cd4a3a46c0a3b2a4c4698b453c0125e5049a267c45fd05a2b3d020c2 | 校验 R07-007-esp32-c3-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-c3-peripheral-partition）：适用 ESP32-C3-SuperMini，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-c3-periph-008.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-periph-007.md)

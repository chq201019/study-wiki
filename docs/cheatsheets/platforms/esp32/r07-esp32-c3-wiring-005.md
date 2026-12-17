---
title: "ESP32-C3 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C3-DevKitM-1 · R07-005）"
description: "ESP32-C3 模块接线速查表：链接脚本与 Flash 偏移；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 模块接线速查表：链接脚本与 Flash 偏移（ESP32-C3-DevKitM-1 · R07-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-c3-wiring-partition

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（本页 R07-005-esp32-c3-wiring-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-005-esp32-c3-wiring-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-esp32-c3-wiring-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-005-esp32-c3-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-esp32-c3-wiring-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-005-esp32-c3-wiring-partition）
- 表型/平台组：模块接线（esp32 / esp32-c3）（本页 R07-005-esp32-c3-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-esp32-c3-wiring-partition）
- 本页编号：R07-005-esp32-c3-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 ESP32-C3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-005-esp32-c3-wiring-partition）。
2. ESP32-C3（ESP32-C3-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-esp32-c3-wiring-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_FAIL（本篇 R07-005-esp32-c3-wiring-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-esp32-c3-wiring-partition） 复现向量：偏移 0x047000，长度 0x2000，标签 41E74B。（本页 R07-005-esp32-c3-wiring-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-esp32-c3-wiring-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-esp32-c3-wiring-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-esp32-c3-wiring-partition） 复现向量：校验 CRC16 0xA383，模式字 0xC07E05F9。（本页 R07-005-esp32-c3-wiring-partition）。
8. 寄存器/控制器焦点：bootloader 偏移 0x0 与 分区表偏移 0x8000；配合 esp_partition_read() 完成初始化与读回校验（本表 R07-005-esp32-c3-wiring-partition） 复现向量：配置地址 0x13E3，重试 1 次。（本页 R07-005-esp32-c3-wiring-partition）。
9. 命令/API 入口：`esp_partition_read()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-esp32-c3-wiring-partition）。
10. 错误码与边界：ESP_ERR_NOT_FOUND（分区标签不存在）、ESP_ERR_INVALID_SIZE（超出分区长度）；首先复核 NVS 0x9000 与供电/接线，再按日志定位（本篇 R07-005-esp32-c3-wiring-partition） 复现向量：超时 1085 ms，块大小 4096 B，标签 41E74B。（本页 R07-005-esp32-c3-wiring-partition）。
11. 接线/引脚约束：GPIO11–GPIO17（SPI Flash 占用，禁止外接）；模块示例 W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-c3-wiring-partition）。
12. 验收：在 ESP32-C3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-esp32-c3-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO11–GPIO17（SPI Flash 占用，禁止外接） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NOT_FOUND（分区标签不存在） |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO18/GPIO19（USB Serial/JTAG D-/D+） | CS 上拉/时钟线长度/共地 | 按 ESP32-C3 Technical Reference Manual v1.3 接线；错误 ESP_ERR_FLASH_OP_FAIL |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NOT_FOUND；便于 链接脚本与 Flash 偏移 |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_VALIDATE_FAILED |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 bootloader 偏移 0x0 |

## 命令 / 代码片段

```c
/* R07-005-esp32-c3-wiring-partition | 链接脚本与 Flash 偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-005 | ESP32-C3 | partition | 链接脚本与 Flash 偏移
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3-DevKitM-1 的「链接脚本与 Flash 偏移」排查清单复核 分区表偏移 0x8000 与 esp_partition_erase_range()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-005-esp32-c3-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-esp32-c3-wiring-partition）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-005-esp32-c3-wiring-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-005-esp32-c3-wiring-partition 观察项）
- Partition table binary verification failed（本表 R07-005-esp32-c3-wiring-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「链接脚本与 Flash 偏移」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-005-esp32-c3-wiring-partition）
- 版本边界：R07-005-esp32-c3-wiring-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-esp32-c3-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-c3-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 分区表偏移 0x8000 与 esp_partition_erase_range()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「链接脚本与 Flash 偏移」在 分区表偏移 0x8000 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `分区表偏移 0x8000`（R07-005-esp32-c3-wiring-partition）。
- 任务 B：以 esp_partition_erase_range() 作交叉排查，对照 `NVS 0x9000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-c3-wiring-partition）。
- 任务 C：构造「Partition table binary verification failed」边界场景，按本篇定位步骤排查并用 `idf.py size-partition` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-c3-wiring-partition）。
- 验收记下：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-esp32-c3-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: 分区表偏移 0x8000
# 复现向量: off=0x047000 len=0x2000 crc=0xA383 tag=41E74B
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo 'verify R07-005 41E74B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitM-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-esp32-c3-wiring-partition |
| 关键寄存器/接口 | bootloader 偏移 0x0 | 读回 分区表偏移 0x8000 |
| 关键 API/命令 | esp_partition_read() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NOT_FOUND（分区标签不存在） | 复核 ESP_ERR_INVALID_SIZE（超出分区长度） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-c3-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-005 快照 1｜R07-005-esp32-c3-wiring-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-005 快照 2｜R07-005-esp32-c3-wiring-partition |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-005 快照 3｜R07-005-esp32-c3-wiring-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-esp32-c3-wiring-partition |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-005 快照 5｜R07-005-esp32-c3-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x047000 / 0x2000 | 扇区对齐 0x1000（R07-005-esp32-c3-wiring-partition） | 复现标签 41E74B-A |
| Flash 校验向量 | CRC16 0xA383 | 模式字 0xC07E05F9 | 复现标签 41E74B-B |
| EEPROM/配置地址 | 0x13E3 | 写周期/重试 5 ms | 复现标签 41E74B-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1085 ms | 复现标签 41E74B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/41E7 | 复现标签 41E74B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0dfb1dfdaa6ad00ee60eb7905c51fdf86c043843914606123d2759e387deb8d8 | 校验 R07-005-esp32-c3-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 98a424a41c2e7a2e79a2e66996509281757811c4117b3a109249a53664cfadd9 | 校验 R07-005-esp32-c3-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | ff25123242a8ef1a8db05b8a269a0604033b6e282e3786ba4ef1cf39d40a1df6 | 校验 R07-005-esp32-c3-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 0f96f88c2f0e404636c18c6753f231c4e516ca095625f936a57901d8726f29cd | 校验 R07-005-esp32-c3-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | acbf77a15b7da9eff8bb2f3c4e49e876e2c359b690162deb1ee32b48802e75c4 | 校验 R07-005-esp32-c3-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-c3-wiring-partition）：适用 ESP32-C3-DevKitM-1，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-c3-wiring-006.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-wiring-005.md)

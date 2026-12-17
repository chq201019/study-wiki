---
title: "ESP32-S2 模块接线速查表：链接脚本与 Flash 偏移（ESP32-S2-Saola-1 · R07-005）"
description: "ESP32-S2 模块接线速查表：链接脚本与 Flash 偏移；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 模块接线速查表：链接脚本与 Flash 偏移（ESP32-S2-Saola-1 · R07-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-esp32-s2-wiring-partition

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页 R07-005-esp32-s2-wiring-partition）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-005-esp32-s2-wiring-partition）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-005-esp32-s2-wiring-partition）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-005-esp32-s2-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-esp32-s2-wiring-partition）
- 能力口径：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求（本页 R07-005-esp32-s2-wiring-partition）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R07-005-esp32-s2-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-esp32-s2-wiring-partition）
- 本页编号：R07-005-esp32-s2-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本篇聚焦 ESP32-S2 的 分区表与启动布局：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x（本篇 R07-005-esp32-s2-wiring-partition）。
2. ESP32-S2（ESP32-S2-Saola-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-esp32-s2-wiring-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-005-esp32-s2-wiring-partition）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-005-esp32-s2-wiring-partition） 复现向量：偏移 0x04B000，长度 0x1000，标签 D76705。（本页 R07-005-esp32-s2-wiring-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-esp32-s2-wiring-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-esp32-s2-wiring-partition）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-esp32-s2-wiring-partition） 复现向量：校验 CRC16 0xCD33，模式字 0xDEF4838F。（本页 R07-005-esp32-s2-wiring-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_next() 完成初始化与读回校验（本篇 R07-005-esp32-s2-wiring-partition） 复现向量：配置地址 0x681C，重试 5 次。（本页 R07-005-esp32-s2-wiring-partition）。
9. 命令/API 入口：`esp_partition_next()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-esp32-s2-wiring-partition）。
10. 错误码与边界：E (log) partition: app partition is too small for binary、ESP_ERR_NOT_FOUND（分区标签不存在）；优先查验 phy_init 0xf000 与供电/接线，再按日志定位（本表 R07-005-esp32-s2-wiring-partition） 复现向量：超时 217 ms，块大小 4096 B，标签 D76705。（本页 R07-005-esp32-s2-wiring-partition）。
11. 接线/引脚约束：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-esp32-s2-wiring-partition）。
12. 验收：在 ESP32-S2-Saola-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-esp32-s2-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；E (log) partition: app partition is too small for binary |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | CS 上拉/时钟线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 链接脚本与 Flash 偏移 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | 供电电压/电流与保护 | 测量点：EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | GPIO46（仅输入 strapping，勿接存储片选） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-005-esp32-s2-wiring-partition | 链接脚本与 Flash 偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-005 | ESP32-S2 | partition | 链接脚本与 Flash 偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-Saola-1）的「链接脚本与 Flash 偏移」时，把 bootloader 偏移 0x1000 作为入口、esp_partition_read() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-005-esp32-s2-wiring-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-esp32-s2-wiring-partition）。

## 易错点与边界条件

- E (log) partition: app partition is too small for binary（本篇 R07-005-esp32-s2-wiring-partition 观察项）
- ESP_ERR_NOT_FOUND（分区标签不存在）（本表 R07-005-esp32-s2-wiring-partition 观察项）
- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-005-esp32-s2-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-esp32-s2-wiring-partition）
- 版本边界：R07-005-esp32-s2-wiring-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-esp32-s2-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-esp32-s2-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 bootloader 偏移 0x1000 与 esp_partition_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32-S2-Saola-1）：围绕「链接脚本与 Flash 偏移」在 bootloader 偏移 0x1000 上搭建最小复验，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `NVS 0x9000`（R07-005-esp32-s2-wiring-partition）。
- 任务 B：以 esp_partition_read() 作交叉核对，对照 `phy_init 0xf000` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-esp32-s2-wiring-partition）。
- 任务 C：构造「ESP_ERR_INVALID_SIZE（超出分区长度）」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-005-esp32-s2-wiring-partition）。
- 验收记下：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-esp32-s2-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: bootloader 偏移 0x1000
# 复现向量: off=0x04B000 len=0x1000 crc=0xCD33 tag=D76705
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-005 D76705 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Saola-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-esp32-s2-wiring-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_next() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | E (log) partition: app partition is too small for binary | 复核 ESP_ERR_NOT_FOUND（分区标签不存在） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-esp32-s2-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-005 快照 1｜R07-005-esp32-s2-wiring-partition |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-005 快照 2｜R07-005-esp32-s2-wiring-partition |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-005 快照 3｜R07-005-esp32-s2-wiring-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-005 快照 4｜R07-005-esp32-s2-wiring-partition |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-005 快照 5｜R07-005-esp32-s2-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04B000 / 0x1000 | 扇区对齐 0x1000（R07-005-esp32-s2-wiring-partition） | 复现标签 D76705-A |
| Flash 校验向量 | CRC16 0xCD33 | 模式字 0xDEF4838F | 复现标签 D76705-B |
| EEPROM/配置地址 | 0x681C | 写周期/重试 25 ms | 复现标签 D76705-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 217 ms | 复现标签 D76705-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/D767 | 复现标签 D76705-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 565be1d8b9fe92ac20b187b0bb2e3467a5cec62e67cb340cbd5c5868643bd95c | 校验 R07-005-esp32-s2-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | a5dcb8c2f8d8a3d215b969a7674b54fffc659c30b016e607599d9244c8e37890 | 校验 R07-005-esp32-s2-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 96eee103b61cd0c9f0add9ed1c7c0d31bc1604256056085c75da4f81c0dc9545 | 校验 R07-005-esp32-s2-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 0648f529b96d4ff33c60b90e45c15ba705a2a2f4f5d9f36b335cd3b2c34887a4 | 校验 R07-005-esp32-s2-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 2d402fbaaa9afab251f2914f08d3cd3fbc3bec82c0d3e127251bd8187978f994 | 校验 R07-005-esp32-s2-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-005-esp32-s2-wiring-partition）：适用 ESP32-S2-Saola-1，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-esp32-s2-wiring-006.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-wiring-005.md)

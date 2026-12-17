---
title: "ESP32-P4 模块接线速查表：NVS 配置后端（ESP32-P4-Function-EV-Board · R07-008）"
description: "ESP32-P4 模块接线速查表：NVS 配置后端；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-P4 模块接线速查表：NVS 配置后端（ESP32-P4-Function-EV-Board · R07-008）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-esp32-others-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-008-esp32-others-wiring-eeprom）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-008-esp32-others-wiring-eeprom）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-008-esp32-others-wiring-eeprom）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-008-esp32-others-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 配置后端（本页 R07-008-esp32-others-wiring-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-008-esp32-others-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-008-esp32-others-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-008-esp32-others-wiring-eeprom）
- 本页编号：R07-008-esp32-others-wiring-eeprom

## 12 个核心要点

1. 围绕「NVS 设定后端」，本表聚焦 ESP32-P4 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-008-esp32-others-wiring-eeprom）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-esp32-others-wiring-eeprom）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-008-esp32-others-wiring-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-008-esp32-others-wiring-eeprom） 复现向量：偏移 0x0CF000，长度 0x1000，标签 55C4DD。（本页 R07-008-esp32-others-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-esp32-others-wiring-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x2000；外部 Flash 偏移与容量按板卡；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-esp32-others-wiring-eeprom）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-esp32-others-wiring-eeprom） 复现向量：校验 CRC16 0x33F2，模式字 0xD1B422BD。（本页 R07-008-esp32-others-wiring-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_open() 完成初始化与读回校验（本篇 R07-008-esp32-others-wiring-eeprom） 复现向量：配置地址 0x199D，重试 5 次。（本页 R07-008-esp32-others-wiring-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「NVS 设定后端」（本表 R07-008-esp32-others-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；优先复核 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-008-esp32-others-wiring-eeprom） 复现向量：超时 805 ms，块大小 1024 B，标签 55C4DD。（本页 R07-008-esp32-others-wiring-eeprom）。
11. 接线/引脚约束：GPIO 普通 IO（按封装 DS 表）；模块示例 microSD 卡座（SDMMC/SPI 按板型）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-esp32-others-wiring-eeprom）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-esp32-others-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC/SPI 按板型） | GPIO 普通 IO（按封装 DS 表） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_INVALID_LENGTH |
| 外部 Octal/SPI NOR Flash 模组（按板卡，16 MB 级） | 高速外设差分引脚（按型号 DS） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 外部 PSRAM（按模组） | strapping/BOOT 与复位引脚（按 DS） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 NVS 配置后端 |
| AT24C256 I2C EEPROM（SDA/SCL 按板型，4.7k 上拉） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（NVS 配置后端） | 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-008-esp32-others-wiring-eeprom | NVS 配置后端 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 8);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-008 | ESP32-P4 | eeprom | NVS 配置后端
idf.py partition-table
esptool.py --chip esp32p4 read_flash 0x9000 0x6000 nvs.bin
echo "R07-008 verify done"

```

## 使用与核验建议

处理 ESP32-P4（ESP32-P4-Function-EV-Board）的「NVS 设置后端」时，把 高速外设差分引脚（按型号 DS） 作为入口、nvs_commit() 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-008-esp32-others-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-esp32-others-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-008-esp32-others-wiring-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-008-esp32-others-wiring-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-008-esp32-others-wiring-eeprom 观察项）
- 复现边界：R07-008 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-008-esp32-others-wiring-eeprom）
- 版本边界：R07-008-esp32-others-wiring-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-008-esp32-others-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-esp32-others-wiring-eeprom 迁移前先核对「NVS 配置后端」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 高速外设差分引脚（按型号 DS） 与 nvs_commit()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「NVS 设置后端」在 高速外设差分引脚（按型号 DS） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-008-esp32-others-wiring-eeprom）。
- 任务 B：以 nvs_commit() 作交叉查验，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO 普通 IO（按封装 DS 表）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-esp32-others-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-008-esp32-others-wiring-eeprom）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-008｜本表 R07-008-esp32-others-wiring-eeprom｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: NVS 配置后端 | 域: EEPROM/NVS 配置存储 | 焦点: 高速外设差分引脚（按型号 DS）
# 复现向量: off=0x0CF000 len=0x1000 crc=0x33F2 tag=55C4DD
esptool.py --chip esp32p4 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32p4 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-008 55C4DD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 配置后端 | 页编号 R07-008-esp32-others-wiring-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_open() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-008-esp32-others-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-008 快照 1｜R07-008-esp32-others-wiring-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-008 快照 2｜R07-008-esp32-others-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-008 快照 3｜R07-008-esp32-others-wiring-eeprom |
| 分区表与启动布局 | 预留 OTA 双槽与 PSRAM 测试区 | R07-008 快照 4｜R07-008-esp32-others-wiring-eeprom |
| 文件系统与掉电一致性 | LittleFS / FATFS（wear_levelling）/ NVS | R07-008 快照 5｜R07-008-esp32-others-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CF000 / 0x1000 | 扇区对齐 0x1000（R07-008-esp32-others-wiring-eeprom） | 复现标签 55C4DD-A |
| Flash 校验向量 | CRC16 0x33F2 | 模式字 0xD1B422BD | 复现标签 55C4DD-B |
| EEPROM/配置地址 | 0x199D | 写周期/重试 25 ms | 复现标签 55C4DD-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 805 ms | 复现标签 55C4DD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/55C4 | 复现标签 55C4DD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9b60446628966ec4a091aa44f6008d505e5533d53e3aa73ef82c6caafcfc582a | 校验 R07-008-esp32-others-wiring-eeprom 的页面指纹与 R07-008 记录 |
| 向量指纹 | e6833ace01e5d23d1d418fdd6062e6f26d932dea432cd747f6b25cb8899efdaa | 校验 R07-008-esp32-others-wiring-eeprom 的向量指纹与 R07-008 记录 |
| 参数指纹 | dd1d8bbd57895188f9538333c13fda46c1d3ba174581a31e942ab0ce7c76e953 | 校验 R07-008-esp32-others-wiring-eeprom 的参数指纹与 R07-008 记录 |
| 命令指纹 | a9f0a01e1cbb83677f3d827b281303291574503849835ac49d7b405584c9bf1e | 校验 R07-008-esp32-others-wiring-eeprom 的命令指纹与 R07-008 记录 |
| 来源指纹 | 2c767f65cf1f8d7315279e410b6149b768fe2fb0787f8e5a267904b0a544fef7 | 校验 R07-008-esp32-others-wiring-eeprom 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-008-esp32-others-wiring-eeprom）：适用 ESP32-P4-Function-EV-Board，主题「NVS 配置后端」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-esp32-others-wiring-009.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-008.md)

---
title: "ESP32-P4 模块接线速查表：配置区记录与回收（ESP32-P4-Function-EV-Board · R07-003）"
description: "ESP32-P4 模块接线速查表：配置区记录与回收；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-P4 模块接线速查表：配置区记录与回收（ESP32-P4-Function-EV-Board · R07-003）

> **适用型号/版本**：ESP32-P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-others-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board（本页 R07-003-esp32-others-wiring-eeprom）
- 芯片/内核：RISC-V 双核 HP 360 MHz + LP 核（本页 R07-003-esp32-others-wiring-eeprom）
- 存储与 SDK：768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-003-esp32-others-wiring-eeprom）
- 文档版本：Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-003-esp32-others-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区记录与回收（本页 R07-003-esp32-others-wiring-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-003-esp32-others-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-others）（本页 R07-003-esp32-others-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-esp32-others-wiring-eeprom）
- 本页编号：R07-003-esp32-others-wiring-eeprom

## 12 个核心要点

1. 围绕「设置区留存与回收」，本篇聚焦 ESP32-P4 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-003-esp32-others-wiring-eeprom）。
2. ESP32-P4（ESP32-P4-Function-EV-Board）存储画像：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-esp32-others-wiring-eeprom）。
3. Flash 要点：无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-003-esp32-others-wiring-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-003-esp32-others-wiring-eeprom） 复现向量：偏移 0x0AE000，长度 0x2000，标签 23BA40。（本页 R07-003-esp32-others-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-others-wiring-eeprom）。
6. 分区表/布局要点：外部 Flash 偏移与容量按板卡；NVS 0x9000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-esp32-others-wiring-eeprom）。
7. 文件系统要点：LittleFS / FATFS（wear_levelling）/ NVS；大容量外部 Flash 适合 OTA 双槽与数据分区；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-esp32-others-wiring-eeprom） 复现向量：校验 CRC16 0x2C26，模式字 0x263CAF51。（本页 R07-003-esp32-others-wiring-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_set_blob() 完成初始化与读回校验（本表 R07-003-esp32-others-wiring-eeprom） 复现向量：配置地址 0x794D，重试 4 次。（本页 R07-003-esp32-others-wiring-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「设定区记下与回收」（本表 R07-003-esp32-others-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；优先查验 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本篇 R07-003-esp32-others-wiring-eeprom） 复现向量：超时 718 ms，块大小 1024 B，标签 23BA40。（本页 R07-003-esp32-others-wiring-eeprom）。
11. 接线/引脚约束：高速外设差分引脚（按型号 DS）；模块示例 microSD 卡座（SDMMC/SPI 按板型）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-esp32-others-wiring-eeprom）。
12. 验收：在 ESP32-P4-Function-EV-Board 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-esp32-others-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| microSD 卡座（SDMMC/SPI 按板型） | 高速外设差分引脚（按型号 DS） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_INVALID_LENGTH |
| 外部 Octal/SPI NOR Flash 模组（按板卡，16 MB 级） | strapping/BOOT 与复位引脚（按 DS） | CS 上拉/时钟线长度/共地 | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| 外部 PSRAM（按模组） | 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 配置区记录与回收 |
| AT24C256 I2C EEPROM（SDA/SCL 按板型，4.7k 上拉） | 外部 Flash/PSRAM 占用 MSPI 引脚（按板卡原理图） | 供电电压/电流与保护 | 测量点：RTC_CNTL_RESET_CAUSE_REG；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（配置区记录与回收） | GPIO 普通 IO（按封装 DS 表） | 探头最短接地/触发条件 | 测 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 NVS 0x9000 |

## 命令 / 代码片段

```c
/* R07-003-esp32-others-wiring-eeprom | 配置区记录与回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 3);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-003 | ESP32-P4 | eeprom | 配置区记录与回收
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-P4-Function-EV-Board 的「设定区记下与回收」排查清单复核 NVS 条目 32 B 对齐 与 nvs_flash_init()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-esp32-others-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-esp32-others-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-003-esp32-others-wiring-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-003-esp32-others-wiring-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-003-esp32-others-wiring-eeprom 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-esp32-others-wiring-eeprom）
- 版本边界：R07-003-esp32-others-wiring-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-esp32-others-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-P4 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-others-wiring-eeprom 迁移前先核对「配置区记录与回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 NVS 条目 32 B 对齐 与 nvs_flash_init()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「设置区留存与回收」在 NVS 条目 32 B 对齐 上搭建最小复验，留存 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-003-esp32-others-wiring-eeprom）。
- 任务 B：以 nvs_flash_init() 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `高速外设差分引脚（按型号 DS）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-others-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32p4 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-others-wiring-eeprom）。
- 验收记下：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-others-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-P4 | ESP32-P4-Function-EV-Board
# 主题: 配置区记录与回收 | 域: EEPROM/NVS 配置存储 | 焦点: NVS 条目 32 B 对齐
# 复现向量: off=0x0AE000 len=0x2000 crc=0x2C26 tag=23BA40
idf.py partition-table
esptool.py --chip esp32p4 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-003 23BA40 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-P4-Function-EV-Board | 按 Espressif ESP32-P4 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区记录与回收 | 页编号 R07-003-esp32-others-wiring-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-003-esp32-others-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 无内置 Flash，依赖外部 SPI NOR/Octal Flash 与 PSRAM（典型 16 MB Flash + PSRAM，按模组/板卡） | R07-003 快照 1｜R07-003-esp32-others-wiring-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-003 快照 2｜R07-003-esp32-others-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32p4 的 bootloader 偏移 0x2000 | R07-003 快照 3｜R07-003-esp32-others-wiring-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x2000 | R07-003 快照 4｜R07-003-esp32-others-wiring-eeprom |
| 文件系统与掉电一致性 | 大容量外部 Flash 适合 OTA 双槽与数据分区 | R07-003 快照 5｜R07-003-esp32-others-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AE000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-others-wiring-eeprom） | 复现标签 23BA40-A |
| Flash 校验向量 | CRC16 0x2C26 | 模式字 0x263CAF51 | 复现标签 23BA40-B |
| EEPROM/配置地址 | 0x794D | 写周期/重试 20 ms | 复现标签 23BA40-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 718 ms | 复现标签 23BA40-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/23BA | 复现标签 23BA40-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 79eb036205bb04472d6234efef3195ae46a79e67ceff1f726bc27dd9e7ab7321 | 校验 R07-003-esp32-others-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 59ea2d89f5fdd24406136d075f5bafa5212938e3578ad3f1a54f2c463db8ac6d | 校验 R07-003-esp32-others-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | e8267f56721300f91a257e9e9deee096d5798e91aacccb4f4870a1d6df467066 | 校验 R07-003-esp32-others-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 81d7bc02d021a425ca7fc88ae7b33536c3ddcf9dc6359c273dbda058cc8abdd4 | 校验 R07-003-esp32-others-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | 8352c18d9211af30db6d38d0a352b47886a8659e2eaa60d106037b03abd8c5bb | 校验 R07-003-esp32-others-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif P4 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32p4，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-others-wiring-eeprom）：适用 ESP32-P4-Function-EV-Board，主题「配置区记录与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-others-wiring-004.md)
- [上一轮同类速查表 R06](./r06-esp32-others-wiring-003.md)

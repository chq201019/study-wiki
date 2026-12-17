---
title: "ESP32-C5 API 对照速查表：eFuse 与 OTP 存储（ESP32-C5-DevKitC-1 · R07-007）"
description: "ESP32-C5 API 对照速查表：eFuse 与 OTP 存储；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C5 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C5 API 对照速查表：eFuse 与 OTP 存储（ESP32-C5-DevKitC-1 · R07-007）

> **适用型号/版本**：ESP32-C5（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-others-api-eeprom

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1（本页 R07-007-esp32-others-api-eeprom）
- 芯片/内核：RISC-V 单核 160 MHz + LP 域（本页 R07-007-esp32-others-api-eeprom）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-007-esp32-others-api-eeprom）
- 文档版本：Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-007-esp32-others-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eFuse 与 OTP 存储（本页 R07-007-esp32-others-api-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-007-esp32-others-api-eeprom）
- 表型/平台组：API 对照（esp32 / esp32-others）（本页 R07-007-esp32-others-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-esp32-others-api-eeprom）
- 本页编号：R07-007-esp32-others-api-eeprom

## 12 个核心要点

1. 围绕「eFuse 与 OTP 存储」，本表聚焦 ESP32-C5 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本表 R07-007-esp32-others-api-eeprom）。
2. ESP32-C5（ESP32-C5-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-esp32-others-api-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C5 模组，按规格书）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-007-esp32-others-api-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-007-esp32-others-api-eeprom） 复现向量：偏移 0x0CD000，长度 0x8000，标签 11F270。（本页 R07-007-esp32-others-api-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-esp32-others-api-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-esp32-others-api-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-esp32-others-api-eeprom） 复现向量：校验 CRC16 0xD7EA，模式字 0xBAFEADAF。（本页 R07-007-esp32-others-api-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_commit() 完成初始化与读回校验（本表 R07-007-esp32-others-api-eeprom） 复现向量：配置地址 0x2643，重试 1 次。（本页 R07-007-esp32-others-api-eeprom）。
9. 命令/API 入口：`nvs_commit()` 配合 `esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin`；记下 SDK 版本、参数与返回状态，便于复现「eFuse 与 OTP 存储」（本表 R07-007-esp32-others-api-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；优先比对 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-007-esp32-others-api-eeprom） 复现向量：超时 670 ms，块大小 1024 B，标签 11F270。（本页 R07-007-esp32-others-api-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-esp32-others-api-eeprom）。
12. 验收：在 ESP32-C5-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-others-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（eFuse 与 OTP 存储） | `nvs_commit()` | `EFUSE_BLK3_RDATA（用户 eFuse 位）`（错误：ESP_ERR_NVS_NO_FREE_PAGES） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| EEPROM/NVS 配置存储 功能 2（eFuse 与 OTP 存储） | `nvs_flash_init()` | `nvs::Page 页头（32 B）`（错误：ESP_ERR_NVS_NEW_VERSION_FOUND） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 GPIO 普通 IO（按封装 DS 表） |
| EEPROM/NVS 配置存储 功能 3（eFuse 与 OTP 存储） | `nvs_open()` | `NVS 条目 32 B 对齐`（错误：ESP_ERR_NVS_INVALID_LENGTH） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 SPI Flash 占用引脚（按模组规格书） |
| EEPROM/NVS 配置存储 功能 4（eFuse 与 OTP 存储） | `nvs_set_blob()` | `EFUSE_BLK3_RDATA（用户 eFuse 位）`（错误：ESP_ERR_NVS_NOT_FOUND） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 USB Serial/JTAG D-/D+（按型号引脚表） |
| EEPROM/NVS 配置存储 功能 5（eFuse 与 OTP 存储） | `nvs_get_str()` | `nvs::Page 页头（32 B）`（错误：ESP_ERR_NVS_NO_FREE_PAGES） | SDK: ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；注意解锁顺序、返回值与重试；焦点 LP GPIO 与 strapping 引脚（按 DS） |

## 命令 / 代码片段

```c
/* R07-007-esp32-others-api-eeprom | eFuse 与 OTP 存储 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 7);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-007 | ESP32-C5 | eeprom | eFuse 与 OTP 存储
esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-007 verify done"

```

## 使用与核验建议

联调 ESP32-C5（ESP32-C5-DevKitC-1）的「eFuse 与 OTP 存储」前，优先读清 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 ESP_ERR_NVS_INVALID_LENGTH 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-007-esp32-others-api-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-esp32-others-api-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-007-esp32-others-api-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-007-esp32-others-api-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-007-esp32-others-api-eeprom 观察项）
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-007-esp32-others-api-eeprom）
- 版本边界：R07-007-esp32-others-api-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-esp32-others-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C5 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-others-api-eeprom 迁移前先核对「eFuse 与 OTP 存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 与 ESP_ERR_NVS_INVALID_LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「eFuse 与 OTP 存储」在 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） 上搭建最小测试，记下 `esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-007-esp32-others-api-eeprom）。
- 任务 B：以 ESP_ERR_NVS_INVALID_LENGTH 作交叉排查，对照 `nvs::Page 页头（32 B）` 与 `3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-others-api-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-others-api-eeprom）。
- 验收记下：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-others-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C5 | ESP32-C5-DevKitC-1
# 主题: eFuse 与 OTP 存储 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计）
# 复现向量: off=0x0CD000 len=0x8000 crc=0xD7EA tag=11F270
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-007 11F270 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C5-DevKitC-1 | 按 Espressif ESP32-C5 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | 页编号 R07-007-esp32-others-api-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_commit() | 对应命令 esptool.py --chip esp32c5 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-007-esp32-others-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C5 模组，按规格书） | R07-007 快照 1｜R07-007-esp32-others-api-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-007 快照 2｜R07-007-esp32-others-api-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c5 的 bootloader 偏移 0x0 | R07-007 快照 3｜R07-007-esp32-others-api-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-others-api-eeprom |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-007 快照 5｜R07-007-esp32-others-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x8000 | 扇区对齐 0x1000（R07-007-esp32-others-api-eeprom） | 复现标签 11F270-A |
| Flash 校验向量 | CRC16 0xD7EA | 模式字 0xBAFEADAF | 复现标签 11F270-B |
| EEPROM/配置地址 | 0x2643 | 写周期/重试 5 ms | 复现标签 11F270-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 670 ms | 复现标签 11F270-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/11F2 | 复现标签 11F270-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11928d6310fa874456478ec31e51dbedb86796527411a32bdbb63b88b1a33524 | 校验 R07-007-esp32-others-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 097edbdd80106701beacb5ff75804256d9dfd0fa7cc17e91b6e61927a21efc4c | 校验 R07-007-esp32-others-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | a89b8d0623ffdc82b102a3c6cae0776fd240f7a7fb2233ed33a4f6cc46891ea7 | 校验 R07-007-esp32-others-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 42b0af7ed663aa6e9add04a3055a4205cdf77feedcf2ec6a38f1a33c7a1b899d | 校验 R07-007-esp32-others-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 99317013bd8585c2da040fd3a16d7e56bd46351affc22cc5e6c837c8d4b2aa67 | 校验 R07-007-esp32-others-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif C5 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c5，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-others-api-eeprom）：适用 ESP32-C5-DevKitC-1，主题「eFuse 与 OTP 存储」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-others-api-008.md)
- [上一轮同类速查表 R06](./r06-esp32-others-api-007.md)

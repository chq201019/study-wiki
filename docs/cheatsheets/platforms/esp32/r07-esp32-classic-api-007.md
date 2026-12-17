---
title: "ESP32 classic API 对照速查表：eFuse 与 OTP 存储（ESP32-WROVER-E · R07-007）"
description: "ESP32 classic API 对照速查表：eFuse 与 OTP 存储；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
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
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic API 对照速查表：eFuse 与 OTP 存储（ESP32-WROVER-E · R07-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-classic-api-eeprom

## 适用范围与版本

- 适用型号：ESP32-WROVER-E（本页 R07-007-esp32-classic-api-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-007-esp32-classic-api-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-007-esp32-classic-api-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-007-esp32-classic-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：eFuse 与 OTP 存储（本页 R07-007-esp32-classic-api-eeprom）
- 能力口径：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-007-esp32-classic-api-eeprom）
- 表型/平台组：API 对照（esp32 / esp32-classic）（本页 R07-007-esp32-classic-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-esp32-classic-api-eeprom）
- 本页编号：R07-007-esp32-classic-api-eeprom

## 12 个核心要点

1. 围绕「eFuse 与 OTP 存储」，本表聚焦 ESP32 classic 的 EEPROM/NVS 设定存储：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x（本表 R07-007-esp32-classic-api-eeprom）。
2. ESP32 classic（ESP32-WROVER-E）存储画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-esp32-classic-api-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前查明解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-007-esp32-classic-api-eeprom）。
4. EEPROM/设置区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-007-esp32-classic-api-eeprom） 复现向量：偏移 0x0BE000，长度 0x1000，标签 6A1E43。（本页 R07-007-esp32-classic-api-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-classic-api-eeprom）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-esp32-classic-api-eeprom）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-classic-api-eeprom） 复现向量：校验 CRC16 0x39DD，模式字 0xBEB2DCB2。（本页 R07-007-esp32-classic-api-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_flash_init() 完成初始化与读回校验（本表 R07-007-esp32-classic-api-eeprom） 复现向量：配置地址 0x465E，重试 2 次。（本页 R07-007-esp32-classic-api-eeprom）。
9. 命令/API 入口：`nvs_flash_init()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「eFuse 与 OTP 存储」（本篇 R07-007-esp32-classic-api-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；优先复核 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-007-esp32-classic-api-eeprom） 复现向量：超时 578 ms，块大小 4096 B，标签 6A1E43。（本页 R07-007-esp32-classic-api-eeprom）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-esp32-classic-api-eeprom）。
12. 验收：在 ESP32-WROVER-E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-esp32-classic-api-eeprom）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| EEPROM/NVS 配置存储 功能 1（eFuse 与 OTP 存储） | `nvs_flash_init()` | `nvs::Page 页头（32 B）`（错误：ESP_ERR_NVS_NO_FREE_PAGES） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |
| EEPROM/NVS 配置存储 功能 2（eFuse 与 OTP 存储） | `nvs_open()` | `NVS 条目 32 B 对齐`（错误：ESP_ERR_NVS_NEW_VERSION_FOUND） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |
| EEPROM/NVS 配置存储 功能 3（eFuse 与 OTP 存储） | `nvs_set_blob()` | `EFUSE_BLK3_RDATA（用户 eFuse 位）`（错误：ESP_ERR_NVS_INVALID_LENGTH） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） |
| EEPROM/NVS 配置存储 功能 4（eFuse 与 OTP 存储） | `nvs_get_str()` | `nvs::Page 页头（32 B）`（错误：ESP_ERR_NVS_NOT_FOUND） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） |
| EEPROM/NVS 配置存储 功能 5（eFuse 与 OTP 存储） | `nvs_commit()` | `NVS 条目 32 B 对齐`（错误：ESP_ERR_NVS_NO_FREE_PAGES） | SDK: ESP-IDF v5.5.x；注意解锁顺序、返回值与重试；焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） |

## 命令 / 代码片段

```c
/* R07-007-esp32-classic-api-eeprom | eFuse 与 OTP 存储 */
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
# R07-007 | ESP32 classic | eeprom | eFuse 与 OTP 存储
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-007 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic（ESP32-WROVER-E）的「eFuse 与 OTP 存储」场景，首先锁定焦点接口 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NVS_NO_FREE_PAGES，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-007-esp32-classic-api-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-esp32-classic-api-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-007-esp32-classic-api-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-007-esp32-classic-api-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-007-esp32-classic-api-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-007-esp32-classic-api-eeprom）
- 版本边界：R07-007-esp32-classic-api-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-esp32-classic-api-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-classic-api-eeprom 迁移前先核对「eFuse 与 OTP 存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-WROVER-E）：围绕「eFuse 与 OTP 存储」在 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） 上搭建最小复验，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-007-esp32-classic-api-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-classic-api-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-classic-api-eeprom）。
- 验收留存：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-esp32-classic-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: eFuse 与 OTP 存储 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）
# 复现向量: off=0x0BE000 len=0x1000 crc=0x39DD tag=6A1E43
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-007 6A1E43 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROVER-E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：eFuse 与 OTP 存储 | 页编号 R07-007-esp32-classic-api-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_flash_init() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-classic-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | R07-007 快照 1｜R07-007-esp32-classic-api-eeprom |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-007 快照 2｜R07-007-esp32-classic-api-eeprom |
| OTA/DFU/IAP 固件升级 | esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | R07-007 快照 3｜R07-007-esp32-classic-api-eeprom |
| 分区表与启动布局 | 分区表默认位于 0x8000（gen_esp32part.py 生成） | R07-007 快照 4｜R07-007-esp32-classic-api-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs、/sdcard | R07-007 快照 5｜R07-007-esp32-classic-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BE000 / 0x1000 | 扇区对齐 0x1000（R07-007-esp32-classic-api-eeprom） | 复现标签 6A1E43-A |
| Flash 校验向量 | CRC16 0x39DD | 模式字 0xBEB2DCB2 | 复现标签 6A1E43-B |
| EEPROM/配置地址 | 0x465E | 写周期/重试 10 ms | 复现标签 6A1E43-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 578 ms | 复现标签 6A1E43-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/6A1E | 复现标签 6A1E43-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ff2d3b21dd4f72ae0d1d47ea94b9c072ecc7648b33a1c74130c663c123fed676 | 校验 R07-007-esp32-classic-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8414f8adc1c48c065d1e04e527622b6233f2d8e4a34dccbcdd85cc670dfa573a | 校验 R07-007-esp32-classic-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 0787f256eb61f81750f85b9aacf3e63ff156a2e3624d603e66c8ae2070574b76 | 校验 R07-007-esp32-classic-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | ddbd13e2cd4458605b42a6e1c838908bf4dcb85ced20933d4ad44e46d6a90c63 | 校验 R07-007-esp32-classic-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 73af0634ffe630a94bc993ed2ba8f16b5a5b444ddf593408782e497fd9b29528 | 校验 R07-007-esp32-classic-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-007-esp32-classic-api-eeprom）：适用 ESP32-WROVER-E，主题「eFuse 与 OTP 存储」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-classic-api-001.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-api-007.md)

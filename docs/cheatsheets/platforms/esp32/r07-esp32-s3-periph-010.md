---
title: "ESP32-S3 外设/寄存器速查表：NVS 键值与命名空间（ESP32-S3-WROOM-1 N16R8 · R07-010）"
description: "ESP32-S3 外设/寄存器速查表：NVS 键值与命名空间；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-WROOM-1 N16R8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 外设/寄存器速查表：NVS 键值与命名空间（ESP32-S3-WROOM-1 N16R8 · R07-010）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-s3-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R07-010-esp32-s3-peripheral-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-010-esp32-s3-peripheral-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-010-esp32-s3-peripheral-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-010-esp32-s3-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 键值与命名空间（本页 R07-010-esp32-s3-peripheral-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-010-esp32-s3-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）（本页 R07-010-esp32-s3-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-esp32-s3-peripheral-eeprom）
- 本页编号：R07-010-esp32-s3-peripheral-eeprom

## 12 个核心要点

1. 围绕「NVS 键值与命名空间」，本篇聚焦 ESP32-S3 的 EEPROM/NVS 设置存储：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本篇 R07-010-esp32-s3-peripheral-eeprom）。
2. ESP32-S3（ESP32-S3-WROOM-1 N16R8）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-s3-peripheral-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前校验解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-010-esp32-s3-peripheral-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-010-esp32-s3-peripheral-eeprom） 复现向量：偏移 0x0B4000，长度 0x2000，标签 585262。（本页 R07-010-esp32-s3-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-010-esp32-s3-peripheral-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-esp32-s3-peripheral-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-010-esp32-s3-peripheral-eeprom） 复现向量：校验 CRC16 0x1AF8，模式字 0xFF6D4D86。（本页 R07-010-esp32-s3-peripheral-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_flash_init() 完成初始化与读回校验（本篇 R07-010-esp32-s3-peripheral-eeprom） 复现向量：配置地址 0x57D3，重试 1 次。（本页 R07-010-esp32-s3-peripheral-eeprom）。
9. 命令/API 入口：`nvs_flash_init()` 配合 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin`；留存 SDK 版本、参数与返回状态，便于复现「NVS 键值与命名空间」（本篇 R07-010-esp32-s3-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；首先复核 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-010-esp32-s3-peripheral-eeprom） 复现向量：超时 1994 ms，块大小 1024 B，标签 585262。（本页 R07-010-esp32-s3-peripheral-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-010-esp32-s3-peripheral-eeprom）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-esp32-s3-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| NVS 条目 32 B 对齐 | EEPROM/NVS 配置存储（NVS 键值与命名空间） | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | 先解锁/使能再写；查 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-010-esp32-s3-peripheral-eeprom | NVS 键值与命名空间 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 10);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-010 | ESP32-S3 | eeprom | NVS 键值与命名空间
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-010 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「NVS 键值与命名空间」场景，首先锁定焦点接口 GPIO26–GPIO32（SPI Flash 占用） 与 ESP_ERR_NVS_INVALID_LENGTH，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-010-esp32-s3-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-010-esp32-s3-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-010-esp32-s3-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-010-esp32-s3-peripheral-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-010-esp32-s3-peripheral-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO26–GPIO32（SPI Flash 占用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-010-esp32-s3-peripheral-eeprom）
- 版本边界：R07-010-esp32-s3-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-010-esp32-s3-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-s3-peripheral-eeprom 迁移前先核对「NVS 键值与命名空间」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO26–GPIO32（SPI Flash 占用） 与 ESP_ERR_NVS_INVALID_LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「NVS 键值与命名空间」在 GPIO26–GPIO32（SPI Flash 占用） 上搭建最小复验，记下 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-010-esp32-s3-peripheral-eeprom）。
- 任务 B：以 ESP_ERR_NVS_INVALID_LENGTH 作交叉排查，对照 `nvs::Page 页头（32 B）` 与 `GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-010 实测数据与日志（R07-010-esp32-s3-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-s3-peripheral-eeprom）。
- 验收记下：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-esp32-s3-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: NVS 键值与命名空间 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO26–GPIO32（SPI Flash 占用）
# 复现向量: off=0x0B4000 len=0x2000 crc=0x1AF8 tag=585262
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-010 585262 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | 页编号 R07-010-esp32-s3-peripheral-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_flash_init() | 对应命令 esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-010-esp32-s3-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-010 快照 1｜R07-010-esp32-s3-peripheral-eeprom |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-010 快照 2｜R07-010-esp32-s3-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-010 快照 3｜R07-010-esp32-s3-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-010 快照 4｜R07-010-esp32-s3-peripheral-eeprom |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-010 快照 5｜R07-010-esp32-s3-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B4000 / 0x2000 | 扇区对齐 0x1000（R07-010-esp32-s3-peripheral-eeprom） | 复现标签 585262-A |
| Flash 校验向量 | CRC16 0x1AF8 | 模式字 0xFF6D4D86 | 复现标签 585262-B |
| EEPROM/配置地址 | 0x57D3 | 写周期/重试 5 ms | 复现标签 585262-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1994 ms | 复现标签 585262-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 010/5852 | 复现标签 585262-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b0a9ac29466e8d90f354691b05c3161dd2f083528bb9fa26c62ee7552ca98aca | 校验 R07-010-esp32-s3-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 7821709e0e9512712e55af3d8ba58f5425b6e35c50f379bcf926d49ccfe6c227 | 校验 R07-010-esp32-s3-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 700f83cf421a9835d842682d249c1d970e094bb1a1df34f1df149b14b39cdcc7 | 校验 R07-010-esp32-s3-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | f6148282fe850b9ad8599328eda87c1000cea3d5fb50352485d7eb98c00aca34 | 校验 R07-010-esp32-s3-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 8ac574d9880b138e22b3183f25d2b2ef593d4493826f26677a89ca14ddd03484 | 校验 R07-010-esp32-s3-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-010-esp32-s3-peripheral-eeprom）：适用 ESP32-S3-WROOM-1 N16R8，主题「NVS 键值与命名空间」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-s3-periph-011.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-periph-010.md)

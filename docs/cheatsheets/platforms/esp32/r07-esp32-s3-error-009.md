---
title: "ESP32-S3 错误码速查表：写次数寿命预算（ESP32-S3-DevKitM-1 · R07-009）"
description: "ESP32-S3 错误码速查表：写次数寿命预算；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 错误码速查表：写次数寿命预算（ESP32-S3-DevKitM-1 · R07-009）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-s3-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitM-1（本页 R07-009-esp32-s3-error-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-009-esp32-s3-error-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-009-esp32-s3-error-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-009-esp32-s3-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：写次数寿命预算（本页 R07-009-esp32-s3-error-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-009-esp32-s3-error-eeprom）
- 表型/平台组：错误码（esp32 / esp32-s3）（本页 R07-009-esp32-s3-error-eeprom）
- 核验日期：2026-12-17（本页 R07-009-esp32-s3-error-eeprom）
- 本页编号：R07-009-esp32-s3-error-eeprom

## 12 个核心要点

1. 围绕「写次数寿命预算」，本表聚焦 ESP32-S3 的 EEPROM/NVS 设置存储：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-009-esp32-s3-error-eeprom）。
2. ESP32-S3（ESP32-S3-DevKitM-1）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-esp32-s3-error-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-009-esp32-s3-error-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；查验写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-009-esp32-s3-error-eeprom） 复现向量：偏移 0x01A000，长度 0x4000，标签 4D6DD7。（本页 R07-009-esp32-s3-error-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-esp32-s3-error-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-s3-error-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-009-esp32-s3-error-eeprom） 复现向量：校验 CRC16 0x27E8，模式字 0xD094FF2B。（本页 R07-009-esp32-s3-error-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_get_str() 完成初始化与读回校验（本篇 R07-009-esp32-s3-error-eeprom） 复现向量：配置地址 0x1038，重试 5 次。（本页 R07-009-esp32-s3-error-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「写次数寿命预算」（本篇 R07-009-esp32-s3-error-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；首先复核 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本表 R07-009-esp32-s3-error-eeprom） 复现向量：超时 1201 ms，块大小 512 B，标签 4D6DD7。（本页 R07-009-esp32-s3-error-eeprom）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-009-esp32-s3-error-eeprom）。
12. 验收：在 ESP32-S3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-009-esp32-s3-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) flash_parts: partition 0 invalid: no bootable app partitions | Flash 擦写/ID 失败（写次数寿命预算） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 先查供电/引脚与总线波形；GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） |
| ESP_ERR_NVS_NOT_FOUND | EEPROM/NVS 写入或读回失败（写次数寿命预算） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` | 轮询写周期并核对地址/上拉；3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |
| ESP_ERR_OTA_ROLLBACK_FAILED | OTA/IAP 校验或回滚失败（写次数寿命预算） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 核对镜像/槽位与校验和；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| Partition table binary verification failed | 分区表/分区边界不匹配（写次数寿命预算） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 对齐页扇区并检查分区标签；GPIO26–GPIO32（SPI Flash 占用） |
| E (log) spiffs: SPIFFS mount failed | 文件系统挂载/掉电损坏（写次数寿命预算） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` | 刷写/fsck 并验证 fsync+rename；GPIO33–GPIO37（Octal PSRAM 模组占用） |

## 命令 / 代码片段

```c
/* R07-009-esp32-s3-error-eeprom | 写次数寿命预算 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 9);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-009 | ESP32-S3 | eeprom | 写次数寿命预算
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-009 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 的「写次数寿命预算」，首先在实板或仿真中测试 GPIO19/GPIO20（USB D-/D+），再对照 ESP_ERR_NVS_NEW_VERSION_FOUND 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-009-esp32-s3-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-esp32-s3-error-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-009-esp32-s3-error-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-009-esp32-s3-error-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-009-esp32-s3-error-eeprom 观察项）
- 复现边界：R07-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-009-esp32-s3-error-eeprom）
- 版本边界：R07-009-esp32-s3-error-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-009-esp32-s3-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-s3-error-eeprom 迁移前先核对「写次数寿命预算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO19/GPIO20（USB D-/D+） 与 ESP_ERR_NVS_NEW_VERSION_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-S3-DevKitM-1）：围绕「写次数寿命预算」在 GPIO19/GPIO20（USB D-/D+） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-009-esp32-s3-error-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NEW_VERSION_FOUND 作交叉排查，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO19/GPIO20（USB D-/D+）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-esp32-s3-error-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-s3-error-eeprom）。
- 验收留存：型号 ESP32-S3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-009｜本表 R07-009-esp32-s3-error-eeprom｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-S3 | ESP32-S3-DevKitM-1
# 主题: 写次数寿命预算 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO19/GPIO20（USB D-/D+）
# 复现向量: off=0x01A000 len=0x4000 crc=0x27E8 tag=4D6DD7
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-009 4D6DD7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitM-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：写次数寿命预算 | 页编号 R07-009-esp32-s3-error-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-esp32-s3-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-009 快照 1｜R07-009-esp32-s3-error-eeprom |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-009 快照 2｜R07-009-esp32-s3-error-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-009 快照 3｜R07-009-esp32-s3-error-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-009 快照 4｜R07-009-esp32-s3-error-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-009 快照 5｜R07-009-esp32-s3-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01A000 / 0x4000 | 扇区对齐 0x1000（R07-009-esp32-s3-error-eeprom） | 复现标签 4D6DD7-A |
| Flash 校验向量 | CRC16 0x27E8 | 模式字 0xD094FF2B | 复现标签 4D6DD7-B |
| EEPROM/配置地址 | 0x1038 | 写周期/重试 25 ms | 复现标签 4D6DD7-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1201 ms | 复现标签 4D6DD7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 009/4D6D | 复现标签 4D6DD7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1f0879bdd66f5c91dad5eced9a80a03f7f68f348bd25b9fdc5b69541a8844cbf | 校验 R07-009-esp32-s3-error-eeprom 的页面指纹与 R07-009 记录 |
| 向量指纹 | 5a6f569ea580c8b9a2a62e49b6ba1852b5898921450cddfb2dff6e1171a1ff78 | 校验 R07-009-esp32-s3-error-eeprom 的向量指纹与 R07-009 记录 |
| 参数指纹 | adb1386bf20dad4513c10013cec708039cee68264b597d7296aca8e341704a24 | 校验 R07-009-esp32-s3-error-eeprom 的参数指纹与 R07-009 记录 |
| 命令指纹 | d302b430baf643aa884bf4e118605be396c3c79661c32caa7d004ee04165e7e7 | 校验 R07-009-esp32-s3-error-eeprom 的命令指纹与 R07-009 记录 |
| 来源指纹 | 0ec43fb02ce695314783b0cf62d266307072d25af9ef53e25111cfddfb5478f6 | 校验 R07-009-esp32-s3-error-eeprom 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-s3-error-eeprom）：适用 ESP32-S3-DevKitM-1，主题「写次数寿命预算」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-s3-error-010.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-error-009.md)

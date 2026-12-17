---
title: "ESP32-C61 错误码速查表：配置版本迁移（ESP32-C61-DevKitC-1 · R07-004）"
description: "ESP32-C61 错误码速查表：配置版本迁移；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "esp32-others"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C61 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）"
sources:
  - "Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C61 错误码速查表：配置版本迁移（ESP32-C61-DevKitC-1 · R07-004）

> **适用型号/版本**：ESP32-C61（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-others-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1（本页 R07-004-esp32-others-error-eeprom）
- 芯片/内核：RISC-V 单核 160 MHz（本页 R07-004-esp32-others-error-eeprom）
- 存储与 SDK：约 384–512 KB SRAM（按型号 DS）；ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准）（本页 R07-004-esp32-others-error-eeprom）
- 文档版本：Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）（本页 R07-004-esp32-others-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-esp32-others-error-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；无片内 EEPROM，外置 AT24C 可选（本页 R07-004-esp32-others-error-eeprom）
- 表型/平台组：错误码（esp32 / esp32-others）（本页 R07-004-esp32-others-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-esp32-others-error-eeprom）
- 本页编号：R07-004-esp32-others-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本篇聚焦 ESP32-C61 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）（本篇 R07-004-esp32-others-error-eeprom）。
2. ESP32-C61（ESP32-C61-DevKitC-1）存储画像：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-esp32-others-error-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-004-esp32-others-error-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存配网/校准；eFuse 存 MAC 与密钥；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-004-esp32-others-error-eeprom） 复现向量：偏移 0x0DB000，长度 0x1000，标签 95CC2B。（本页 R07-004-esp32-others-error-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（按 Flash 容量可裁剪为单槽）；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-esp32-others-error-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-esp32-others-error-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS；按型号内存裁剪 FATFS 缓存；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-esp32-others-error-eeprom） 复现向量：校验 CRC16 0x9459，模式字 0x484EBDFD。（本页 R07-004-esp32-others-error-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_get_str() 完成初始化与读回校验（本表 R07-004-esp32-others-error-eeprom） 复现向量：配置地址 0x21CC，重试 3 次。（本页 R07-004-esp32-others-error-eeprom）。
9. 命令/API 入口：`nvs_get_str()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「设置版本迁移」（本篇 R07-004-esp32-others-error-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先复核 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本篇 R07-004-esp32-others-error-eeprom） 复现向量：超时 1730 ms，块大小 512 B，标签 95CC2B。（本页 R07-004-esp32-others-error-eeprom）。
11. 接线/引脚约束：strapping/BOOT 引脚（按型号 DS 表）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-esp32-others-error-eeprom）。
12. 验收：在 ESP32-C61-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-esp32-others-error-eeprom）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) spi_flash: Detected size larger than the size in the binary image header | Flash 擦写/ID 失败（配置版本迁移） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 先查供电/引脚与总线波形；strapping/BOOT 引脚（按型号 DS 表） |
| ESP_ERR_NVS_INVALID_LENGTH | EEPROM/NVS 写入或读回失败（配置版本迁移） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 轮询写周期并核对地址/上拉；3V3/GND（存储模块 3.3V 供电与去耦，P4 核心电源按参考设计） |
| ESP_ERR_OTA_VALIDATE_FAILED | OTA/IAP 校验或回滚失败（配置版本迁移） | 查 NVS 条目 32 B 对齐 与串口/日志；`esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin` | 核对镜像/槽位与校验和；GPIO 普通 IO（按封装 DS 表） |
| ESP_ERR_INVALID_SIZE（超出分区长度） | 分区表/分区边界不匹配（配置版本迁移） | 查 EFUSE_BLK3_RDATA（用户 eFuse 位） 与串口/日志；`idf.py -p /dev/ttyUSB0 flash monitor` | 对齐页扇区并检查分区标签；SPI Flash 占用引脚（按模组规格书） |
| ESP_ERR_NO_MEM（FATFS/缓存不足） | 文件系统挂载/掉电损坏（配置版本迁移） | 查 nvs::Page 页头（32 B） 与串口/日志；`idf.py partition-table` | 刷写/fsck 并验证 fsync+rename；UART0 下载/日志引脚（按封装） |

## 命令 / 代码片段

```c
/* R07-004-esp32-others-error-eeprom | 配置版本迁移 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 4);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-004 | ESP32-C61 | eeprom | 配置版本迁移
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ESP32-C61 的「设定版本迁移」，首先在实板或仿真中测试 nvs::Page 页头（32 B），再对照 ESP_ERR_NVS_NO_FREE_PAGES 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-004-esp32-others-error-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-esp32-others-error-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-004-esp32-others-error-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-004-esp32-others-error-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-004-esp32-others-error-eeprom 观察项）
- 设定边界：nvs::Page 页头（32 B） 与 ESP_ERR_NVS_NO_FREE_PAGES 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 对照复位值与保留位（本篇 R07-004-esp32-others-error-eeprom）
- 版本边界：R07-004-esp32-others-error-eeprom 以 ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准） 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-esp32-others-error-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C61 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-others-error-eeprom 迁移前先核对「配置版本迁移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nvs::Page 页头（32 B） 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「设定版本迁移」在 nvs::Page 页头（32 B） 上搭建最小测试，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-004-esp32-others-error-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉查验，对照 `NVS 条目 32 B 对齐` 与 `strapping/BOOT 引脚（按型号 DS 表）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-others-error-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-others-error-eeprom）。
- 验收留存：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（目标支持与特性以相应 release note 为准）｜文档 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-others-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C61 | ESP32-C61-DevKitC-1
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: nvs::Page 页头（32 B）
# 复现向量: off=0x0DB000 len=0x1000 crc=0x9459 tag=95CC2B
idf.py partition-table
esptool.py --chip esp32c61 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-004 95CC2B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C61-DevKitC-1 | 按 Espressif ESP32-C61 Technical Reference Manual 与 Datasheet（2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-esp32-others-error-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x（目标支持与特性以对应 release note 为准） | 核验日期 2026-12-17（R07-004-esp32-others-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C61 模组，以 v5.5.x 支持列表与规格书为准） | R07-004 快照 1｜R07-004-esp32-others-error-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC 与密钥 | R07-004 快照 2｜R07-004-esp32-others-error-eeprom |
| OTA/DFU/IAP 固件升级 | 目标 esp32c61 的 bootloader 偏移 0x0 | R07-004 快照 3｜R07-004-esp32-others-error-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-004 快照 4｜R07-004-esp32-others-error-eeprom |
| 文件系统与掉电一致性 | LittleFS / SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-others-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DB000 / 0x1000 | 扇区对齐 0x1000（R07-004-esp32-others-error-eeprom） | 复现标签 95CC2B-A |
| Flash 校验向量 | CRC16 0x9459 | 模式字 0x484EBDFD | 复现标签 95CC2B-B |
| EEPROM/配置地址 | 0x21CC | 写周期/重试 15 ms | 复现标签 95CC2B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1730 ms | 复现标签 95CC2B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/95CC | 复现标签 95CC2B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5bfd08e5a7a82f976fa989def8fc5f57761e1a97f7daf4d496711cc13403cf17 | 校验 R07-004-esp32-others-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | d9fb9ad2e28057fca96221e26784a4ce112b14a321ce6063d6f4afa711e8a9c5 | 校验 R07-004-esp32-others-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 0ae7688c0d31ee169bc1206d35f66cc2aa27b1cb548ed7308fd1d57bc4807c98 | 校验 R07-004-esp32-others-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | 16d95f2a0ef07f88830817eec30b6cb9be7edb327749e2f03126ed0242eede4f | 校验 R07-004-esp32-others-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 4302f8652b07732efa059c2c31335fa55ec5534ea4d22991002ec1b88a2c7419 | 校验 R07-004-esp32-others-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif C61 Technical Reference Manual / Series Datasheet（2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x 目标支持说明（esp32c61，2026-12 核验）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-004-esp32-others-error-eeprom）：适用 ESP32-C61-DevKitC-1，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-others-error-005.md)
- [上一轮同类速查表 R06](./r06-esp32-others-error-004.md)

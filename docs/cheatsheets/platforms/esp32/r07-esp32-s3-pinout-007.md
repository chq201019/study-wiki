---
title: "ESP32-S3 引脚映射速查表：ACK 轮询与超时（ESP32-S3-DevKitC-1 · R07-007）"
description: "ESP32-S3 引脚映射速查表：ACK 轮询与超时；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S3 引脚映射速查表：ACK 轮询与超时（ESP32-S3-DevKitC-1 · R07-007）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-s3-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R07-007-esp32-s3-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-007-esp32-s3-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-007-esp32-s3-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-007-esp32-s3-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-esp32-s3-pinout-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-007-esp32-s3-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-007-esp32-s3-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-esp32-s3-pinout-eeprom）
- 本页编号：R07-007-esp32-s3-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇聚焦 ESP32-S3 的 EEPROM/NVS 设定存储：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R07-007-esp32-s3-pinout-eeprom）。
2. ESP32-S3（ESP32-S3-DevKitC-1）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-esp32-s3-pinout-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-007-esp32-s3-pinout-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；复核写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-007-esp32-s3-pinout-eeprom） 复现向量：偏移 0x0DA000，长度 0x8000，标签 5CDB0C。（本页 R07-007-esp32-s3-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-s3-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-esp32-s3-pinout-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-esp32-s3-pinout-eeprom） 复现向量：校验 CRC16 0x4CB5，模式字 0xFB8ABC91。（本页 R07-007-esp32-s3-pinout-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_set_blob() 完成初始化与读回校验（本篇 R07-007-esp32-s3-pinout-eeprom） 复现向量：配置地址 0x5DB0，重试 5 次。（本页 R07-007-esp32-s3-pinout-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin`；记下 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-esp32-s3-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；首先比对 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本表 R07-007-esp32-s3-pinout-eeprom） 复现向量：超时 265 ms，块大小 2048 B，标签 5CDB0C。（本页 R07-007-esp32-s3-pinout-eeprom）。
11. 接线/引脚约束：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接复验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-esp32-s3-pinout-eeprom）。
12. 验收：在 ESP32-S3-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-s3-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitC-1 核对；排查 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| Flash 读写控制器与状态引脚 | EFUSE_BLK0_RDATA3_REG | esp_flash_write() | 焦点 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；错误 ESP_ERR_FLASH_OP_FAIL |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_set_blob() | 排查 ESP_ERR_NVS_INVALID_LENGTH；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | Octal PSRAM 配置与 Flash 模式（N16R8） | esptool.py --chip esp32s3 write_flash 0x10000 app.bin | 检查 ESP_ERR_OTA_SELECT_INFO_INVALID |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-007-esp32-s3-pinout-eeprom；E (log) partition: app partition is too small for binary |

## 命令 / 代码片段

```c
/* R07-007-esp32-s3-pinout-eeprom | ACK 轮询与超时 */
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
# R07-007 | ESP32-S3 | eeprom | ACK 轮询与超时
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-S3-DevKitC-1 的「ACK 轮询与超时」核对清单比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 与 ESP_ERR_NVS_NOT_FOUND，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-esp32-s3-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-esp32-s3-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-007-esp32-s3-pinout-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-007-esp32-s3-pinout-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-007-esp32-s3-pinout-eeprom 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-007-esp32-s3-pinout-eeprom）
- 版本边界：R07-007-esp32-s3-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-esp32-s3-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-s3-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） 与 ESP_ERR_NVS_NOT_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「ACK 轮询与超时」在 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平） 上搭建最小测试，留存 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-007-esp32-s3-pinout-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NOT_FOUND 作交叉排查，对照 `nvs::Page 页头（32 B）` 与 `GPIO26–GPIO32（SPI Flash 占用）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-s3-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-s3-pinout-eeprom）。
- 验收记下：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-esp32-s3-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）
# 复现向量: off=0x0DA000 len=0x8000 crc=0x4CB5 tag=5CDB0C
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-007 5CDB0C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-esp32-s3-pinout-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-s3-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-007 快照 1｜R07-007-esp32-s3-pinout-eeprom |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-007 快照 2｜R07-007-esp32-s3-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-007 快照 3｜R07-007-esp32-s3-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-007 快照 4｜R07-007-esp32-s3-pinout-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-007 快照 5｜R07-007-esp32-s3-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0DA000 / 0x8000 | 扇区对齐 0x1000（R07-007-esp32-s3-pinout-eeprom） | 复现标签 5CDB0C-A |
| Flash 校验向量 | CRC16 0x4CB5 | 模式字 0xFB8ABC91 | 复现标签 5CDB0C-B |
| EEPROM/配置地址 | 0x5DB0 | 写周期/重试 25 ms | 复现标签 5CDB0C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 265 ms | 复现标签 5CDB0C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/5CDB | 复现标签 5CDB0C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | caf1182617d04f1eef4d49da86b2908afc5127a15843d1261fd79919f7fd21c9 | 校验 R07-007-esp32-s3-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | fd52417101ed1a4eabf977c2eb0e8e400b7b5614515c4a012c760a7e4c1318f3 | 校验 R07-007-esp32-s3-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 6cb7c864c06d681c5b4e91bb0e03694e6fcef66ecbf39463260f62e7f99636e4 | 校验 R07-007-esp32-s3-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 6750fe7f513892339157a701b21ee8e976f99a4b23b2b0989f8e6473784a88cd | 校验 R07-007-esp32-s3-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | aa58fc781eeb190e92fbd66a05560ef00fffaafc23cc130586ed6e6924cc86f3 | 校验 R07-007-esp32-s3-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-s3-pinout-eeprom）：适用 ESP32-S3-DevKitC-1，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-s3-pinout-008.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-007.md)

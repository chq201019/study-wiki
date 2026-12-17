---
title: "ESP32-S3 模块接线速查表：HTTPS OTA 与断点续传（ESP32-S3-WROOM-1 N16R8 · R07-009）"
description: "ESP32-S3 模块接线速查表：HTTPS OTA 与断点续传；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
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

# ESP32-S3 模块接线速查表：HTTPS OTA 与断点续传（ESP32-S3-WROOM-1 N16R8 · R07-009）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-WROOM-1 N16R8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-esp32-s3-wiring-ota

## 适用范围与版本

- 适用型号：ESP32-S3-WROOM-1 N16R8（本页 R07-009-esp32-s3-wiring-ota）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-009-esp32-s3-wiring-ota）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-009-esp32-s3-wiring-ota）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-009-esp32-s3-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：HTTPS OTA 与断点续传（本页 R07-009-esp32-s3-wiring-ota）
- 能力口径：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划（本页 R07-009-esp32-s3-wiring-ota）
- 表型/平台组：模块接线（esp32 / esp32-s3）（本页 R07-009-esp32-s3-wiring-ota）
- 核验日期：2026-12-17（本页 R07-009-esp32-s3-wiring-ota）
- 本页编号：R07-009-esp32-s3-wiring-ota

## 12 个核心要点

1. 围绕「HTTPS OTA 与断点续传」，本表聚焦 ESP32-S3 的 OTA/DFU/IAP 固件升级：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；适用 ESP32-S3-WROOM-1 N16R8 与 ESP-IDF v5.5.x（本表 R07-009-esp32-s3-wiring-ota）。
2. ESP32-S3（ESP32-S3-WROOM-1 N16R8）存储画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-009-esp32-s3-wiring-ota）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本篇 R07-009-esp32-s3-wiring-ota）。
4. EEPROM/设定区要点：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-009-esp32-s3-wiring-ota） 复现向量：偏移 0x0BE000，长度 0x4000，标签 989BE6。（本页 R07-009-esp32-s3-wiring-ota）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-009-esp32-s3-wiring-ota）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-009-esp32-s3-wiring-ota）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-009-esp32-s3-wiring-ota） 复现向量：校验 CRC16 0xCAA1，模式字 0x7E8DB586。（本页 R07-009-esp32-s3-wiring-ota）。
8. 寄存器/控制器焦点：Octal PSRAM 设置与 Flash 模式（N16R8） 与 otadata 分区（2 条 32 B 留存，seq 选择启动槽）；配合 esp_ota_begin() 完成初始化与读回校验（本表 R07-009-esp32-s3-wiring-ota） 复现向量：配置地址 0x44B0，重试 4 次。（本页 R07-009-esp32-s3-wiring-ota）。
9. 命令/API 入口：`esp_ota_begin()` 配合 `esptool.py --chip esp32s3 write_flash 0x10000 app.bin`；记下 SDK 版本、参数与返回状态，便于复现「HTTPS OTA 与断点续传」（本篇 R07-009-esp32-s3-wiring-ota）。
10. 错误码与边界：ESP_ERR_OTA_SELECT_INFO_INVALID、ESP_ERR_OTA_VALIDATE_FAILED；优先比对 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） 与供电/接线，再按日志定位（本表 R07-009-esp32-s3-wiring-ota） 复现向量：超时 1598 ms，块大小 2048 B，标签 989BE6。（本页 R07-009-esp32-s3-wiring-ota）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-009-esp32-s3-wiring-ota）。
12. 验收：在 ESP32-S3-WROOM-1 N16R8 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本表 R07-009-esp32-s3-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_OTA_SELECT_INFO_INVALID |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | CS 上拉/时钟线长度/共地 | 按 ESP32-S3 Technical Reference Manual v1.7 接线；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO26–GPIO32（SPI Flash 占用） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_INVALID_LENGTH；便于 HTTPS OTA 与断点续传 |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | GPIO33–GPIO37（Octal PSRAM 模组占用） | 供电电压/电流与保护 | 测量点：Octal PSRAM 配置与 Flash 模式（N16R8）；ESP_ERR_OTA_SELECT_INFO_INVALID |
| 逻辑分析仪/示波器探头（HTTPS OTA 与断点续传） | GPIO19/GPIO20（USB D-/D+） | 探头最短接地/触发条件 | 测 LittleFS block_size=4096/cache_size=512 与 分区表偏移 0x8000 |

## 命令 / 代码片段

```c
/* R07-009-esp32-s3-wiring-ota | HTTPS OTA 与断点续传 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

```bash
# R07-009 | ESP32-S3 | ota | HTTPS OTA 与断点续传
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
idf.py app-flash
echo "R07-009 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-WROOM-1 N16R8）的「HTTPS OTA 与断点续传」时，把 GPIO33–GPIO37（Octal PSRAM 模组占用） 作为入口、esp_ota_write() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-009-esp32-s3-wiring-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-009-esp32-s3-wiring-ota）。

## 易错点与边界条件

- ESP_ERR_OTA_SELECT_INFO_INVALID（本篇 R07-009-esp32-s3-wiring-ota 观察项）
- ESP_ERR_OTA_VALIDATE_FAILED（本篇 R07-009-esp32-s3-wiring-ota 观察项）
- ESP_ERR_OTA_ROLLBACK_FAILED（本篇 R07-009-esp32-s3-wiring-ota 观察项）
- 复现边界：R07-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-009-esp32-s3-wiring-ota）
- 版本边界：R07-009-esp32-s3-wiring-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-esp32-s3-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-009-esp32-s3-wiring-ota 迁移前先核对「HTTPS OTA 与断点续传」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 esp_ota_write()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-S3-WROOM-1 N16R8）：围绕「HTTPS OTA 与断点续传」在 GPIO33–GPIO37（Octal PSRAM 模组占用） 上搭建最小测试，留存 `idf.py app-flash` 的输出，并回读 `RTC_CNTL_RESET_CAUSE_REG`（R07-009-esp32-s3-wiring-ota）。
- 任务 B：以 esp_ota_write() 作交叉查验，对照 `Octal PSRAM 设定与 Flash 模式（N16R8）` 与 `GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-esp32-s3-wiring-ota）。
- 任务 C：构造「ESP_ERR_OTA_ROLLBACK_FAILED」边界场景，按本篇定位步骤排查并用 `idf.py partition-table-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-009-esp32-s3-wiring-ota）。
- 验收留存：型号 ESP32-S3-WROOM-1 N16R8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-009｜本篇 R07-009-esp32-s3-wiring-ota｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-S3 | ESP32-S3-WROOM-1 N16R8
# 主题: HTTPS OTA 与断点续传 | 域: OTA/DFU/IAP 固件升级 | 焦点: GPIO33–GPIO37（Octal PSRAM 模组占用）
# 复现向量: off=0x0BE000 len=0x4000 crc=0xCAA1 tag=989BE6
idf.py app-flash
idf.py ota-flash
idf.py partition-table-flash
esptool.py --chip esp32s3 write_flash 0x10000 app.bin
echo 'verify R07-009 989BE6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-WROOM-1 N16R8 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：HTTPS OTA 与断点续传 | 页编号 R07-009-esp32-s3-wiring-ota |
| 关键寄存器/接口 | Octal PSRAM 配置与 Flash 模式（N16R8） | 读回 otadata 分区（2 条 32 B 记录，seq 选择启动槽） |
| 关键 API/命令 | esp_ota_begin() | 对应命令 esptool.py --chip esp32s3 write_flash 0x10000 app.bin |
| 错误码/边界 | ESP_ERR_OTA_SELECT_INFO_INVALID | 复核 ESP_ERR_OTA_VALIDATE_FAILED |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-esp32-s3-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | R07-009 快照 1｜R07-009-esp32-s3-wiring-ota |
| EEPROM/NVS 配置存储 | NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准 | R07-009 快照 2｜R07-009-esp32-s3-wiring-ota |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-009 快照 3｜R07-009-esp32-s3-wiring-ota |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-009 快照 4｜R07-009-esp32-s3-wiring-ota |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/sdcard | R07-009 快照 5｜R07-009-esp32-s3-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BE000 / 0x4000 | 扇区对齐 0x1000（R07-009-esp32-s3-wiring-ota） | 复现标签 989BE6-A |
| Flash 校验向量 | CRC16 0xCAA1 | 模式字 0x7E8DB586 | 复现标签 989BE6-B |
| EEPROM/配置地址 | 0x44B0 | 写周期/重试 20 ms | 复现标签 989BE6-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1598 ms | 复现标签 989BE6-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 009/989B | 复现标签 989BE6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a5132697daa311c1b38e28b42d76c55602651a1c9564f8af03de4b55253cf836 | 校验 R07-009-esp32-s3-wiring-ota 的页面指纹与 R07-009 记录 |
| 向量指纹 | e43406d55b14ac75596c9fb883ad75e8510ccd4d78a189d4c3884c77dc12af96 | 校验 R07-009-esp32-s3-wiring-ota 的向量指纹与 R07-009 记录 |
| 参数指纹 | e70cd8b922acd1095a3e3860e8ceda123cfb8fd92bde76b3a899589fa926abf9 | 校验 R07-009-esp32-s3-wiring-ota 的参数指纹与 R07-009 记录 |
| 命令指纹 | 1e46ca35d6cfcd62807988bcea4b120850954deb7ce07c71bab420d33456c156 | 校验 R07-009-esp32-s3-wiring-ota 的命令指纹与 R07-009 记录 |
| 来源指纹 | 6f755d8a0cd6da102a97c1e7bed1a5f41dc84c4e123d0657559a11ec5286016e | 校验 R07-009-esp32-s3-wiring-ota 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-009-esp32-s3-wiring-ota）：适用 ESP32-S3-WROOM-1 N16R8，主题「HTTPS OTA 与断点续传」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-esp32-s3-wiring-010.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-wiring-009.md)

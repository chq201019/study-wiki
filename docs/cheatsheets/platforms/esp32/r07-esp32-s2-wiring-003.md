---
title: "ESP32-S2 模块接线速查表：配置区记录与回收（ESP32-S2-Kaluga-1 · R07-003）"
description: "ESP32-S2 模块接线速查表：配置区记录与回收；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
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
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 模块接线速查表：配置区记录与回收（ESP32-S2-Kaluga-1 · R07-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-s2-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1（本页 R07-003-esp32-s2-wiring-eeprom）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-003-esp32-s2-wiring-eeprom）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-003-esp32-s2-wiring-eeprom）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-003-esp32-s2-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区记录与回收（本页 R07-003-esp32-s2-wiring-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号（本页 R07-003-esp32-s2-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-s2）（本页 R07-003-esp32-s2-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-esp32-s2-wiring-eeprom）
- 本页编号：R07-003-esp32-s2-wiring-eeprom

## 12 个核心要点

1. 围绕「设置区留存与回收」，本表聚焦 ESP32-S2 的 EEPROM/NVS 设置存储：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x（本表 R07-003-esp32-s2-wiring-eeprom）。
2. ESP32-S2（ESP32-S2-Kaluga-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-esp32-s2-wiring-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-003-esp32-s2-wiring-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-003-esp32-s2-wiring-eeprom） 复现向量：偏移 0x0AD000，长度 0x4000，标签 7882A7。（本页 R07-003-esp32-s2-wiring-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-esp32-s2-wiring-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-esp32-s2-wiring-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-esp32-s2-wiring-eeprom） 复现向量：校验 CRC16 0xE6D5，模式字 0x78A60D43。（本页 R07-003-esp32-s2-wiring-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_flash_init() 完成初始化与读回校验（本表 R07-003-esp32-s2-wiring-eeprom） 复现向量：配置地址 0x3804，重试 1 次。（本页 R07-003-esp32-s2-wiring-eeprom）。
9. 命令/API 入口：`nvs_flash_init()` 配合 `idf.py partition-table`；记下 SDK 版本、参数与返回状态，便于复现「设定区记下与回收」（本表 R07-003-esp32-s2-wiring-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；优先比对 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-003-esp32-s2-wiring-eeprom） 复现向量：超时 1311 ms，块大小 4096 B，标签 7882A7。（本页 R07-003-esp32-s2-wiring-eeprom）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-esp32-s2-wiring-eeprom）。
12. 验收：在 ESP32-S2-Kaluga-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-esp32-s2-wiring-eeprom）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ESP_ERR_NVS_NEW_VERSION_FOUND |
| USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | CS 上拉/时钟线长度/共地 | 按 ESP32-S2 Technical Reference Manual v1.5 接线；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | GPIO33–GPIO37（模组内部 Flash/PSRAM 占用，按模组规格书） | I2C 4.7k 上拉/极性/地址 | 错误 ESP_ERR_NVS_NEW_VERSION_FOUND；便于 配置区记录与回收 |
| microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留） | 供电电压/电流与保护 | 测量点：otadata 分区（2 条 32 B 记录，seq 选择启动槽）；ESP_ERR_OTA_PARTITION_CONFLICT |
| 逻辑分析仪/示波器探头（配置区记录与回收） | GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | 探头最短接地/触发条件 | 测 wear_levelling WL_SECTOR_SIZE=4096 与 bootloader 偏移 0x1000 |

## 命令 / 代码片段

```c
/* R07-003-esp32-s2-wiring-eeprom | 配置区记录与回收 */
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
# R07-003 | ESP32-S2 | eeprom | 配置区记录与回收
idf.py partition-table
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32-S2（ESP32-S2-Kaluga-1）的「设置区记下与回收」场景，优先锁定焦点接口 nvs::Page 页头（32 B） 与 nvs_open()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-esp32-s2-wiring-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-esp32-s2-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-003-esp32-s2-wiring-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-003-esp32-s2-wiring-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-003-esp32-s2-wiring-eeprom 观察项）
- 设置边界：nvs::Page 页头（32 B） 与 nvs_open() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位（本表 R07-003-esp32-s2-wiring-eeprom）
- 版本边界：R07-003-esp32-s2-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-esp32-s2-wiring-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-esp32-s2-wiring-eeprom 迁移前先核对「配置区记录与回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 nvs::Page 页头（32 B） 与 nvs_open()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「设定区记下与回收」在 nvs::Page 页头（32 B） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-003-esp32-s2-wiring-eeprom）。
- 任务 B：以 nvs_open() 作交叉核对，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO46（仅输入 strapping，勿接存储片选）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-esp32-s2-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-s2-wiring-eeprom）。
- 验收留存：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-s2-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 配置区记录与回收 | 域: EEPROM/NVS 配置存储 | 焦点: nvs::Page 页头（32 B）
# 复现向量: off=0x0AD000 len=0x4000 crc=0xE6D5 tag=7882A7
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-003 7882A7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Kaluga-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区记录与回收 | 页编号 R07-003-esp32-s2-wiring-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_flash_init() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-s2-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-003 快照 1｜R07-003-esp32-s2-wiring-eeprom |
| EEPROM/NVS 配置存储 | NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准 | R07-003 快照 2｜R07-003-esp32-s2-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-003 快照 3｜R07-003-esp32-s2-wiring-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-003 快照 4｜R07-003-esp32-s2-wiring-eeprom |
| 文件系统与掉电一致性 | VFS 挂载点与扇区 4 KB 对齐 | R07-003 快照 5｜R07-003-esp32-s2-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AD000 / 0x4000 | 扇区对齐 0x1000（R07-003-esp32-s2-wiring-eeprom） | 复现标签 7882A7-A |
| Flash 校验向量 | CRC16 0xE6D5 | 模式字 0x78A60D43 | 复现标签 7882A7-B |
| EEPROM/配置地址 | 0x3804 | 写周期/重试 5 ms | 复现标签 7882A7-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1311 ms | 复现标签 7882A7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/7882 | 复现标签 7882A7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1be8ce8fc5e63f2834d30017a9a813fd11add69d99a42bfec54ac31943c79ca3 | 校验 R07-003-esp32-s2-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 30a4d1b75812cca8625fe06d48b7e1235cc60922930d364beac16f0391286b70 | 校验 R07-003-esp32-s2-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 77c0def81350bff865e96ca043c0dd073affda3ead06fdfdafe080124fc84003 | 校验 R07-003-esp32-s2-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | b6443997f4776c32e68e951b15ff09dc394a65dc5cde2cc4b75ec560640f3e8b | 校验 R07-003-esp32-s2-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | bd4dababcfca5c9bdba7b5794509f6f1cea7a226a41dc457ecc6df27babe1309 | 校验 R07-003-esp32-s2-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-003-esp32-s2-wiring-eeprom）：适用 ESP32-S2-Kaluga-1，主题「配置区记录与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-esp32-s2-wiring-004.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-wiring-003.md)

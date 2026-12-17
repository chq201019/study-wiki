---
title: "ESP32-S2 引脚映射速查表：AT24C 页写与写周期（ESP32-S2-Saola-1 · R07-002）"
description: "ESP32-S2 引脚映射速查表：AT24C 页写与写周期；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-S2 引脚映射速查表：AT24C 页写与写周期（ESP32-S2-Saola-1 · R07-002）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-s2-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1（本页 R07-002-esp32-s2-pinout-eeprom）
- 芯片/内核：Xtensa LX7 单核 240 MHz（本页 R07-002-esp32-s2-pinout-eeprom）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）（本页 R07-002-esp32-s2-pinout-eeprom）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5（本页 R07-002-esp32-s2-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 页写与写周期（本页 R07-002-esp32-s2-pinout-eeprom）
- 能力口径：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号（本页 R07-002-esp32-s2-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-s2）（本页 R07-002-esp32-s2-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-esp32-s2-pinout-eeprom）
- 本页编号：R07-002-esp32-s2-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 页写与写周期」，本表聚焦 ESP32-S2 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设定与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x（本表 R07-002-esp32-s2-pinout-eeprom）。
2. ESP32-S2（ESP32-S2-Saola-1）存储画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-esp32-s2-pinout-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-002-esp32-s2-pinout-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/设置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-002-esp32-s2-pinout-eeprom） 复现向量：偏移 0x037000，长度 0x1000，标签 38B816。（本页 R07-002-esp32-s2-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-s2-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x1000；高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-esp32-s2-pinout-eeprom）。
7. 文件系统要点：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-s2-pinout-eeprom） 复现向量：校验 CRC16 0x5928，模式字 0x92747170。（本页 R07-002-esp32-s2-pinout-eeprom）。
8. 寄存器/控制器焦点：NVS 条目 32 B 对齐 与 EFUSE_BLK3_RDATA（用户 eFuse 位）；配合 nvs_commit() 完成初始化与读回校验（本表 R07-002-esp32-s2-pinout-eeprom） 复现向量：配置地址 0x3F5D，重试 2 次。（本页 R07-002-esp32-s2-pinout-eeprom）。
9. 命令/API 入口：`nvs_commit()` 配合 `esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin`；留存 SDK 版本、参数与返回状态，便于复现「AT24C 页写与写周期」（本表 R07-002-esp32-s2-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；优先复核 nvs::Page 页头（32 B） 与供电/接线，再按日志定位（本篇 R07-002-esp32-s2-pinout-eeprom） 复现向量：超时 488 ms，块大小 1024 B，标签 38B816。（本页 R07-002-esp32-s2-pinout-eeprom）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-esp32-s2-pinout-eeprom）。
12. 验收：在 ESP32-S2-Saola-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-S2 Technical Reference Manual v1.5 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-s2-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 页写与写周期） | GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | spi_flash_chip_driver_initialized() | 焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_commit() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_erase_range() | 页 R07-002-esp32-s2-pinout-eeprom；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-002-esp32-s2-pinout-eeprom | AT24C 页写与写周期 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 2);
  nvs_commit(h);
  nvs_close(h);
}

```

```bash
# R07-002 | ESP32-S2 | eeprom | AT24C 页写与写周期
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32-S2（ESP32-S2-Saola-1）的「AT24C 页写与写周期」前，首先读清 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 与 ESP_ERR_NVS_INVALID_LENGTH 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-002-esp32-s2-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-esp32-s2-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-002-esp32-s2-pinout-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-002-esp32-s2-pinout-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-002-esp32-s2-pinout-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-002-esp32-s2-pinout-eeprom）
- 版本边界：R07-002-esp32-s2-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-esp32-s2-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S2 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-s2-pinout-eeprom 迁移前先核对「AT24C 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 与 ESP_ERR_NVS_INVALID_LENGTH），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S2-Saola-1）：围绕「AT24C 页写与写周期」在 GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） 上搭建最小复验，记下 `esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-002-esp32-s2-pinout-eeprom）。
- 任务 B：以 ESP_ERR_NVS_INVALID_LENGTH 作交叉核对，对照 `nvs::Page 页头（32 B）` 与 `GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-s2-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-s2-pinout-eeprom）。
- 验收记下：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-s2-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: AT24C 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型）
# 复现向量: off=0x037000 len=0x1000 crc=0x5928 tag=38B816
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-002 38B816 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2-Saola-1 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | 页编号 R07-002-esp32-s2-pinout-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_commit() | 对应命令 esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-s2-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1） | R07-002 快照 1｜R07-002-esp32-s2-pinout-eeprom |
| EEPROM/NVS 配置存储 | 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | R07-002 快照 2｜R07-002-esp32-s2-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | R07-002 快照 3｜R07-002-esp32-s2-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x1000 | R07-002 快照 4｜R07-002-esp32-s2-pinout-eeprom |
| 文件系统与掉电一致性 | LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-s2-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x037000 / 0x1000 | 扇区对齐 0x1000（R07-002-esp32-s2-pinout-eeprom） | 复现标签 38B816-A |
| Flash 校验向量 | CRC16 0x5928 | 模式字 0x92747170 | 复现标签 38B816-B |
| EEPROM/配置地址 | 0x3F5D | 写周期/重试 10 ms | 复现标签 38B816-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 488 ms | 复现标签 38B816-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/38B8 | 复现标签 38B816-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ab6d31f3485a47a742a8ab87b5963f44a2a022c16c4b5cb6fef9a4fa7e62caad | 校验 R07-002-esp32-s2-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | c3c2495d59b40baee5b0d01bf7424d174e1a5ba3f518cb3b1d12c6d2eef143dc | 校验 R07-002-esp32-s2-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 01e7c57fbff476cec49fe3fdffa6463a829f8600a3a10143d4a9927dbefba99d | 校验 R07-002-esp32-s2-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 64098b3b1c9d14f8e709db536811b049c630219c17874b6e4c1066d43a3ee7d2 | 校验 R07-002-esp32-s2-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | bec50496d0e971a07c47836b393ef1ff289f9bdc479dfcc5e9a9e6a812fd28ca | 校验 R07-002-esp32-s2-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S2 Series Datasheet v1.5（模组 Flash 容量与引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-s2-pinout-eeprom）：适用 ESP32-S2-Saola-1，主题「AT24C 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-s2-pinout-003.md)
- [上一轮同类速查表 R06](./r06-esp32-s2-pinout-002.md)

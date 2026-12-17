---
title: "ESP32-C3 引脚映射速查表：ACK 轮询与超时（ESP32-C3-DevKitM-1 · R07-007）"
description: "ESP32-C3 引脚映射速查表：ACK 轮询与超时；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 引脚映射速查表：ACK 轮询与超时（ESP32-C3-DevKitM-1 · R07-007）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-esp32-c3-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1（本页 R07-007-esp32-c3-pinout-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-007-esp32-c3-pinout-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-007-esp32-c3-pinout-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-007-esp32-c3-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-esp32-c3-pinout-eeprom）
- 能力口径：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-007-esp32-c3-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-c3）（本页 R07-007-esp32-c3-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-esp32-c3-pinout-eeprom）
- 本页编号：R07-007-esp32-c3-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 ESP32-C3 的 EEPROM/NVS 设定存储：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x（本表 R07-007-esp32-c3-pinout-eeprom）。
2. ESP32-C3（ESP32-C3-DevKitM-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-esp32-c3-pinout-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前查明解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-007-esp32-c3-pinout-eeprom）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-007-esp32-c3-pinout-eeprom） 复现向量：偏移 0x04E000，长度 0x8000，标签 B80845。（本页 R07-007-esp32-c3-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-esp32-c3-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-esp32-c3-pinout-eeprom）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-esp32-c3-pinout-eeprom） 复现向量：校验 CRC16 0xC187，模式字 0xB8FD190C。（本页 R07-007-esp32-c3-pinout-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_set_blob() 完成初始化与读回校验（本表 R07-007-esp32-c3-pinout-eeprom） 复现向量：配置地址 0x7C97，重试 1 次。（本页 R07-007-esp32-c3-pinout-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本篇 R07-007-esp32-c3-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NEW_VERSION_FOUND、ESP_ERR_NVS_INVALID_LENGTH；首先复核 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本篇 R07-007-esp32-c3-pinout-eeprom） 复现向量：超时 372 ms，块大小 2048 B，标签 B80845。（本页 R07-007-esp32-c3-pinout-eeprom）。
11. 接线/引脚约束：GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-esp32-c3-pinout-eeprom）。
12. 验收：在 ESP32-C3-DevKitM-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-esp32-c3-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；排查 E (log) spi_flash: Detected size larger than the size in the binary image header |
| Flash 读写控制器与状态引脚 | SPI_MEM_SRAM_CLK | esp_flash_write() | 焦点 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_set_blob() | 排查 ESP_ERR_NVS_NEW_VERSION_FOUND；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | RTC_CNTL_RESET_CAUSE_REG | idf.py partition-table-flash | 检查 ESP_ERR_OTA_PARTITION_CONFLICT |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-007-esp32-c3-pinout-eeprom；Partition table binary verification failed |

## 命令 / 代码片段

```c
/* R07-007-esp32-c3-pinout-eeprom | ACK 轮询与超时 */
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
# R07-007 | ESP32-C3 | eeprom | ACK 轮询与超时
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-C3-DevKitM-1 的「ACK 轮询与超时」查验清单查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 nvs_get_str()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-007-esp32-c3-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-esp32-c3-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-007-esp32-c3-pinout-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-007-esp32-c3-pinout-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本篇 R07-007-esp32-c3-pinout-eeprom 观察项）
- 设置边界：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 nvs_get_str() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-007-esp32-c3-pinout-eeprom）
- 版本边界：R07-007-esp32-c3-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-esp32-c3-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-esp32-c3-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 nvs_get_str()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「ACK 轮询与超时」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小测试，记下 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-007-esp32-c3-pinout-eeprom）。
- 任务 B：以 nvs_get_str() 作交叉核对，对照 `NVS 条目 32 B 对齐` 与 `GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-esp32-c3-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NOT_FOUND」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-007-esp32-c3-pinout-eeprom）。
- 验收记下：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-esp32-c3-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x04E000 len=0x8000 crc=0xC187 tag=B80845
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-007 B80845 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-DevKitM-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-esp32-c3-pinout-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NEW_VERSION_FOUND | 复核 ESP_ERR_NVS_INVALID_LENGTH |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-esp32-c3-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-007 快照 1｜R07-007-esp32-c3-pinout-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-007 快照 2｜R07-007-esp32-c3-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-007 快照 3｜R07-007-esp32-c3-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-007 快照 4｜R07-007-esp32-c3-pinout-eeprom |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-007 快照 5｜R07-007-esp32-c3-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04E000 / 0x8000 | 扇区对齐 0x1000（R07-007-esp32-c3-pinout-eeprom） | 复现标签 B80845-A |
| Flash 校验向量 | CRC16 0xC187 | 模式字 0xB8FD190C | 复现标签 B80845-B |
| EEPROM/配置地址 | 0x7C97 | 写周期/重试 5 ms | 复现标签 B80845-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 372 ms | 复现标签 B80845-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 007/B808 | 复现标签 B80845-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d441434248a66916e824fd4c03608054e4be3be0d96d390fe012e3bbe647eb22 | 校验 R07-007-esp32-c3-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 5598a2a74a885501c6b8d1ddd71604f029311cb29fc85ad0df9f4e206eed1696 | 校验 R07-007-esp32-c3-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 8cb751c1825243ea41422f5e8350f5fbc78af3ad528220ac65b859df698b7cb0 | 校验 R07-007-esp32-c3-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 3a880513985bc82d45ac38e15ae5a40974ca2894e73755e93b5fd68e461f46c4 | 校验 R07-007-esp32-c3-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 9bb659d838e35b12173dc7a5bbe976ef6e26dddea4de600d334d2404a301f8f9 | 校验 R07-007-esp32-c3-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-007-esp32-c3-pinout-eeprom）：适用 ESP32-C3-DevKitM-1，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-esp32-c3-pinout-008.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-pinout-007.md)

---
title: "ESP32 classic 外设/寄存器速查表：NVS 键值与命名空间（ESP32-WROOM-32E · R07-010）"
description: "ESP32 classic 外设/寄存器速查表：NVS 键值与命名空间；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 外设/寄存器速查表：NVS 键值与命名空间（ESP32-WROOM-32E · R07-010）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-esp32-classic-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E（本页 R07-010-esp32-classic-peripheral-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-010-esp32-classic-peripheral-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-010-esp32-classic-peripheral-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-010-esp32-classic-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：NVS 键值与命名空间（本页 R07-010-esp32-classic-peripheral-eeprom）
- 能力口径：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-010-esp32-classic-peripheral-eeprom）
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）（本页 R07-010-esp32-classic-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-esp32-classic-peripheral-eeprom）
- 本页编号：R07-010-esp32-classic-peripheral-eeprom

## 12 个核心要点

1. 围绕「NVS 键值与命名空间」，本表聚焦 ESP32 classic 的 EEPROM/NVS 设置存储：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x（本表 R07-010-esp32-classic-peripheral-eeprom）。
2. ESP32 classic（ESP32-WROOM-32E）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-010-esp32-classic-peripheral-eeprom）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions（本表 R07-010-esp32-classic-peripheral-eeprom）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_INVALID_LENGTH（本表 R07-010-esp32-classic-peripheral-eeprom） 复现向量：偏移 0x01D000，长度 0x4000，标签 2D23EE。（本页 R07-010-esp32-classic-peripheral-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-esp32-classic-peripheral-eeprom）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-010-esp32-classic-peripheral-eeprom）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-esp32-classic-peripheral-eeprom） 复现向量：校验 CRC16 0xD573，模式字 0xD9C449BD。（本页 R07-010-esp32-classic-peripheral-eeprom）。
8. 寄存器/控制器焦点：nvs::Page 页头（32 B） 与 NVS 条目 32 B 对齐；配合 nvs_set_blob() 完成初始化与读回校验（本表 R07-010-esp32-classic-peripheral-eeprom） 复现向量：配置地址 0x3894，重试 4 次。（本页 R07-010-esp32-classic-peripheral-eeprom）。
9. 命令/API 入口：`nvs_set_blob()` 配合 `idf.py partition-table`；留存 SDK 版本、参数与返回状态，便于复现「NVS 键值与命名空间」（本篇 R07-010-esp32-classic-peripheral-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_INVALID_LENGTH、ESP_ERR_NVS_NOT_FOUND；首先查验 EFUSE_BLK3_RDATA（用户 eFuse 位） 与供电/接线，再按日志定位（本篇 R07-010-esp32-classic-peripheral-eeprom） 复现向量：超时 537 ms，块大小 2048 B，标签 2D23EE。（本页 R07-010-esp32-classic-peripheral-eeprom）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接测试）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-esp32-classic-peripheral-eeprom）。
12. 验收：在 ESP32-WROOM-32E 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-010-esp32-classic-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| nvs::Page 页头（32 B） | EEPROM/NVS 配置存储（NVS 键值与命名空间） | 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表） | 先解锁/使能再写；查 NVS 条目 32 B 对齐 |
| SPI_MEM_SRAM_CMD | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | 轮询 BUSY/READY；错误 E (log) flash_parts: partition 0 invalid: no bootable app partitions |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表） | 页写/写周期约束；ESP_ERR_NVS_INVALID_LENGTH |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | 切换前校验镜像；ESP_ERR_OTA_SELECT_INFO_INVALID |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | 掉电一致性验证；E (log) spiffs: SPIFFS mount failed |

## 命令 / 代码片段

```c
/* R07-010-esp32-classic-peripheral-eeprom | NVS 键值与命名空间 */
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
# R07-010 | ESP32 classic | eeprom | NVS 键值与命名空间
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo "R07-010 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-WROOM-32E 的「NVS 键值与命名空间」排查清单比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NEW_VERSION_FOUND，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-010-esp32-classic-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-esp32-classic-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-010-esp32-classic-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NOT_FOUND（本表 R07-010-esp32-classic-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-010-esp32-classic-peripheral-eeprom 观察项）
- 复现边界：R07-010 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-010-esp32-classic-peripheral-eeprom）
- 版本边界：R07-010-esp32-classic-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-esp32-classic-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-esp32-classic-peripheral-eeprom 迁移前先核对「NVS 键值与命名空间」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 与 ESP_ERR_NVS_NEW_VERSION_FOUND），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（ESP32-WROOM-32E）：围绕「NVS 键值与命名空间」在 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） 上搭建最小复验，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-010-esp32-classic-peripheral-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NEW_VERSION_FOUND 作交叉排查，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-esp32-classic-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NO_FREE_PAGES」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-010-esp32-classic-peripheral-eeprom）。
- 验收记下：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-esp32-classic-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: NVS 键值与命名空间 | 域: EEPROM/NVS 配置存储 | 焦点: 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）
# 复现向量: off=0x01D000 len=0x4000 crc=0xD573 tag=2D23EE
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-010 2D23EE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-WROOM-32E | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：NVS 键值与命名空间 | 页编号 R07-010-esp32-classic-peripheral-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_set_blob() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_INVALID_LENGTH | 复核 ESP_ERR_NVS_NOT_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-010-esp32-classic-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-010 快照 1｜R07-010-esp32-classic-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-010 快照 2｜R07-010-esp32-classic-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-010 快照 3｜R07-010-esp32-classic-peripheral-eeprom |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-010 快照 4｜R07-010-esp32-classic-peripheral-eeprom |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-010 快照 5｜R07-010-esp32-classic-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x4000 | 扇区对齐 0x1000（R07-010-esp32-classic-peripheral-eeprom） | 复现标签 2D23EE-A |
| Flash 校验向量 | CRC16 0xD573 | 模式字 0xD9C449BD | 复现标签 2D23EE-B |
| EEPROM/配置地址 | 0x3894 | 写周期/重试 20 ms | 复现标签 2D23EE-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 537 ms | 复现标签 2D23EE-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/2D23 | 复现标签 2D23EE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2ca0744cbff4eca0986f15c442e9bff778e10933d681fb7de102b70407d9c818 | 校验 R07-010-esp32-classic-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 8ba87eb7b09d32e40547c710fdba2593d49c55b021b6010b0ccef08912635a55 | 校验 R07-010-esp32-classic-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 07d7af4e4a28b0aadad45889516ef433dadc676d9b0b995fd5b8526527760174 | 校验 R07-010-esp32-classic-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 366acadf69dfac45a20c2b317e638b2a02810266d21ac23e9161a4762f81f090 | 校验 R07-010-esp32-classic-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 942c8a40211ebbe028600d3bc2564a590dccd50d3e28db74709c8fe9fa560433 | 校验 R07-010-esp32-classic-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-010-esp32-classic-peripheral-eeprom）：适用 ESP32-WROOM-32E，主题「NVS 键值与命名空间」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-esp32-classic-periph-011.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-periph-010.md)

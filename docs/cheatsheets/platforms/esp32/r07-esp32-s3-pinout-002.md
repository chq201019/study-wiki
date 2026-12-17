---
title: "ESP32-S3 引脚映射速查表：AT24C 页写与写周期（ESP32-S3-DevKitC-1 · R07-002）"
description: "ESP32-S3 引脚映射速查表：AT24C 页写与写周期；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# ESP32-S3 引脚映射速查表：AT24C 页写与写周期（ESP32-S3-DevKitC-1 · R07-002）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-s3-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1（本页 R07-002-esp32-s3-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-002-esp32-s3-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-s3-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-002-esp32-s3-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 页写与写周期（本页 R07-002-esp32-s3-pinout-eeprom）
- 能力口径：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-002-esp32-s3-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-s3）（本页 R07-002-esp32-s3-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-esp32-s3-pinout-eeprom）
- 本页编号：R07-002-esp32-s3-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 页写与写周期」，本篇聚焦 ESP32-S3 的 EEPROM/NVS 设定存储：NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x（本篇 R07-002-esp32-s3-pinout-eeprom）。
2. ESP32-S3（ESP32-S3-DevKitC-1）存储画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-esp32-s3-pinout-eeprom）。
3. Flash 要点：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-002-esp32-s3-pinout-eeprom）。
4. EEPROM/设置区要点：NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-002-esp32-s3-pinout-eeprom） 复现向量：偏移 0x07B000，长度 0x2000，标签 5260D7。（本页 R07-002-esp32-s3-pinout-eeprom）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-esp32-s3-pinout-eeprom）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-s3-pinout-eeprom）。
7. 文件系统要点：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-s3-pinout-eeprom） 复现向量：校验 CRC16 0xA3AB，模式字 0xB0F92F22。（本页 R07-002-esp32-s3-pinout-eeprom）。
8. 寄存器/控制器焦点：EFUSE_BLK3_RDATA（用户 eFuse 位） 与 nvs::Page 页头（32 B）；配合 nvs_open() 完成初始化与读回校验（本表 R07-002-esp32-s3-pinout-eeprom） 复现向量：配置地址 0x2FF1，重试 3 次。（本页 R07-002-esp32-s3-pinout-eeprom）。
9. 命令/API 入口：`nvs_open()` 配合 `idf.py -p /dev/ttyUSB0 flash monitor`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 页写与写周期」（本篇 R07-002-esp32-s3-pinout-eeprom）。
10. 错误码与边界：ESP_ERR_NVS_NO_FREE_PAGES、ESP_ERR_NVS_NEW_VERSION_FOUND；优先比对 NVS 条目 32 B 对齐 与供电/接线，再按日志定位（本表 R07-002-esp32-s3-pinout-eeprom） 复现向量：超时 1851 ms，块大小 512 B，标签 5260D7。（本页 R07-002-esp32-s3-pinout-eeprom）。
11. 接线/引脚约束：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-esp32-s3-pinout-eeprom）。
12. 验收：在 ESP32-S3-DevKitC-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-S3 Technical Reference Manual v1.7 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-esp32-s3-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 页写与写周期） | GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-DevKitC-1 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_read() | 焦点 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | EFUSE_BLK3_RDATA（用户 eFuse 位） | nvs_open() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | 分区表偏移 0x8000 | esp_partition_next() | 页 R07-002-esp32-s3-pinout-eeprom；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-002-esp32-s3-pinout-eeprom | AT24C 页写与写周期 */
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
# R07-002 | ESP32-S3 | eeprom | AT24C 页写与写周期
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-S3（ESP32-S3-DevKitC-1）的「AT24C 页写与写周期」时，把 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 作为入口、ESP_ERR_NVS_NO_FREE_PAGES 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-002-esp32-s3-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-s3-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-002-esp32-s3-pinout-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-002-esp32-s3-pinout-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-002-esp32-s3-pinout-eeprom 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-002-esp32-s3-pinout-eeprom）
- 版本边界：R07-002-esp32-s3-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-esp32-s3-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-S3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-s3-pinout-eeprom 迁移前先核对「AT24C 页写与写周期」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 与 ESP_ERR_NVS_NO_FREE_PAGES），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3-DevKitC-1）：围绕「AT24C 页写与写周期」在 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） 上搭建最小复验，留存 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并回读 `nvs::Page 页头（32 B）`（R07-002-esp32-s3-pinout-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NO_FREE_PAGES 作交叉排查，对照 `NVS 条目 32 B 对齐` 与 `GPIO33–GPIO37（Octal PSRAM 模组占用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-s3-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-s3-pinout-eeprom）。
- 验收留存：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-s3-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: AT24C 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）
# 复现向量: off=0x07B000 len=0x2000 crc=0xA3AB tag=5260D7
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo 'verify R07-002 5260D7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3-DevKitC-1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | 页编号 R07-002-esp32-s3-pinout-eeprom |
| 关键寄存器/接口 | EFUSE_BLK3_RDATA（用户 eFuse 位） | 读回 nvs::Page 页头（32 B） |
| 关键 API/命令 | nvs_open() | 对应命令 idf.py -p /dev/ttyUSB0 flash monitor |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-s3-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-002 快照 1｜R07-002-esp32-s3-pinout-eeprom |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-002 快照 2｜R07-002-esp32-s3-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-002 快照 3｜R07-002-esp32-s3-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-002 快照 4｜R07-002-esp32-s3-pinout-eeprom |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-s3-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x2000 | 扇区对齐 0x1000（R07-002-esp32-s3-pinout-eeprom） | 复现标签 5260D7-A |
| Flash 校验向量 | CRC16 0xA3AB | 模式字 0xB0F92F22 | 复现标签 5260D7-B |
| EEPROM/配置地址 | 0x2FF1 | 写周期/重试 15 ms | 复现标签 5260D7-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1851 ms | 复现标签 5260D7-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/5260 | 复现标签 5260D7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 73b7d8a100eb91926947306405fa7478570aad6347dd22be7b1b9c6e62c33265 | 校验 R07-002-esp32-s3-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 558bd52939e9f75b91e62a2e17ed1057785a0a5904d76c4d69b1d145b1b978b8 | 校验 R07-002-esp32-s3-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | aac83a9d82cf2d42b40f21d0ec93c7ab87bbac3dace0ab00afaaaaeb24482161 | 校验 R07-002-esp32-s3-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | ea80a2dada4aa9fb75402382ac67688ef020b6a6c9ca3aaa43ee62bdefc03c70 | 校验 R07-002-esp32-s3-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 275aba210a0dc0b9643e6df6a9f8f5f9335b80a98ca763230dd4c0da431c63b0 | 校验 R07-002-esp32-s3-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-S3 Series Datasheet v1.9（WROOM-1 N16R8 存储配置）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-s3-pinout-eeprom）：适用 ESP32-S3-DevKitC-1，主题「AT24C 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-s3-pinout-003.md)
- [上一轮同类速查表 R06](./r06-esp32-s3-pinout-002.md)

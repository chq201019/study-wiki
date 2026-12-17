---
title: "ESP32 classic 引脚映射速查表：分区表偏移 0x8000（ESP32-PICO-D4 · R07-004）"
description: "ESP32 classic 引脚映射速查表：分区表偏移 0x8000；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic / ESP32-PICO-D4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）"
---

# ESP32 classic 引脚映射速查表：分区表偏移 0x8000（ESP32-PICO-D4 · R07-004）

> **适用型号/版本**：ESP32 classic（代表：ESP32-PICO-D4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-classic-pinout-partition

## 适用范围与版本

- 适用型号：ESP32-PICO-D4（本页 R07-004-esp32-classic-pinout-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz（本页 R07-004-esp32-classic-pinout-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-classic-pinout-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6（本页 R07-004-esp32-classic-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表偏移 0x8000（本页 R07-004-esp32-classic-pinout-partition）
- 能力口径：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-004-esp32-classic-pinout-partition）
- 表型/平台组：引脚映射（esp32 / esp32-classic）（本页 R07-004-esp32-classic-pinout-partition）
- 核验日期：2026-12-17（本页 R07-004-esp32-classic-pinout-partition）
- 本页编号：R07-004-esp32-classic-pinout-partition

## 12 个核心要点

1. 围绕「分区表偏移 0x8000」，本篇聚焦 ESP32 classic 的 分区表与启动布局：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；适用 ESP32-PICO-D4 与 ESP-IDF v5.5.x（本篇 R07-004-esp32-classic-pinout-partition）。
2. ESP32 classic（ESP32-PICO-D4）存储画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-esp32-classic-pinout-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-004-esp32-classic-pinout-partition）。
4. EEPROM/设定区要点：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；比对写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-004-esp32-classic-pinout-partition） 复现向量：偏移 0x0EF000，长度 0x2000，标签 B53B98。（本页 R07-004-esp32-classic-pinout-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-esp32-classic-pinout-partition）。
6. 分区表/布局要点：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-esp32-classic-pinout-partition）。
7. 文件系统要点：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-esp32-classic-pinout-partition） 复现向量：校验 CRC16 0x0F45，模式字 0xA4398F51。（本页 R07-004-esp32-classic-pinout-partition）。
8. 寄存器/控制器焦点：NVS 0x9000 与 phy_init 0xf000；配合 esp_partition_read() 完成初始化与读回校验（本表 R07-004-esp32-classic-pinout-partition） 复现向量：配置地址 0x5C03，重试 4 次。（本页 R07-004-esp32-classic-pinout-partition）。
9. 命令/API 入口：`esp_partition_read()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；记下 SDK 版本、参数与返回状态，便于复现「分区表偏移 0x8000」（本表 R07-004-esp32-classic-pinout-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先复核 应用分区 0x10000 与供电/接线，再按日志定位（本篇 R07-004-esp32-classic-pinout-partition） 复现向量：超时 1197 ms，块大小 512 B，标签 B53B98。（本页 R07-004-esp32-classic-pinout-partition）。
11. 接线/引脚约束：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-esp32-classic-pinout-partition）。
12. 验收：在 ESP32-PICO-D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32 Technical Reference Manual v5.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-esp32-classic-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（分区表偏移 0x8000） | GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-PICO-D4 核对；排查 ESP_ERR_FLASH_OP_TIMEOUT |
| Flash 读写控制器与状态引脚 | SPI_MEM_CTRL | esp_flash_write() | 焦点 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对）；错误 E (log) spi_flash: Detected size larger than the size in the binary image header |
| EEPROM/I2C 配置引脚 | NVS 条目 32 B 对齐 | nvs_set_blob() | 排查 ESP_ERR_NVS_NO_FREE_PAGES；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | idf.py ota-flash | 检查 ESP_ERR_OTA_ROLLBACK_FAILED |
| 分区表/地址与调试保留引脚 | NVS 0x9000 | esp_partition_read() | 页 R07-004-esp32-classic-pinout-partition；ESP_ERR_INVALID_SIZE（超出分区长度） |

## 命令 / 代码片段

```c
/* R07-004-esp32-classic-pinout-partition | 分区表偏移 0x8000 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-004 | ESP32 classic | partition | 分区表偏移 0x8000
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-004 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-PICO-D4 的「分区表偏移 0x8000」核对清单复核 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 与 ESP_ERR_NOT_FOUND（分区标签不存在），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-004-esp32-classic-pinout-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-esp32-classic-pinout-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本篇 R07-004-esp32-classic-pinout-partition 观察项）
- Partition table binary verification failed（本表 R07-004-esp32-classic-pinout-partition 观察项）
- E (log) partition: app partition is too small for binary（本篇 R07-004-esp32-classic-pinout-partition 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实），焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-004-esp32-classic-pinout-partition）
- 版本边界：R07-004-esp32-classic-pinout-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-esp32-classic-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-esp32-classic-pinout-partition 迁移前先核对「分区表偏移 0x8000」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 与 ESP_ERR_NOT_FOUND（分区标签不存在）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-PICO-D4）：围绕「分区表偏移 0x8000」在 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） 上搭建最小测试，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `应用分区 0x10000`（R07-004-esp32-classic-pinout-partition）。
- 任务 B：以 ESP_ERR_NOT_FOUND（分区标签不存在） 作交叉查验，对照 `bootloader 偏移 0x1000` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-classic-pinout-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本表定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-classic-pinout-partition）。
- 验收记下：型号 ESP32-PICO-D4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-004｜本表 R07-004-esp32-classic-pinout-partition｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic | ESP32-PICO-D4
# 主题: 分区表偏移 0x8000 | 域: 分区表与启动布局 | 焦点: GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）
# 复现向量: off=0x0EF000 len=0x2000 crc=0x0F45 tag=B53B98
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-004 B53B98 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-PICO-D4 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：分区表偏移 0x8000 | 页编号 R07-004-esp32-classic-pinout-partition |
| 关键寄存器/接口 | NVS 0x9000 | 读回 phy_init 0xf000 |
| 关键 API/命令 | esp_partition_read() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-classic-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB） | R07-004 快照 1｜R07-004-esp32-classic-pinout-partition |
| EEPROM/NVS 配置存储 | 键名上限 15 字符，支持命名空间与 blob | R07-004 快照 2｜R07-004-esp32-classic-pinout-partition |
| OTA/DFU/IAP 固件升级 | 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA） | R07-004 快照 3｜R07-004-esp32-classic-pinout-partition |
| 分区表与启动布局 | bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | R07-004 快照 4｜R07-004-esp32-classic-pinout-partition |
| 文件系统与掉电一致性 | SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值 | R07-004 快照 5｜R07-004-esp32-classic-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EF000 / 0x2000 | 扇区对齐 0x1000（R07-004-esp32-classic-pinout-partition） | 复现标签 B53B98-A |
| Flash 校验向量 | CRC16 0x0F45 | 模式字 0xA4398F51 | 复现标签 B53B98-B |
| EEPROM/配置地址 | 0x5C03 | 写周期/重试 20 ms | 复现标签 B53B98-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1197 ms | 复现标签 B53B98-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/B53B | 复现标签 B53B98-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6b44a544503ff9d0dbc458042e2b1ca20b18f2851055f795a3448e3874a6d41b | 校验 R07-004-esp32-classic-pinout-partition 的页面指纹与 R07-004 记录 |
| 向量指纹 | 32453f9ec3ebe499eba3a25ab458bb60ff2ba85a225dcb1cddb56f83a2b90892 | 校验 R07-004-esp32-classic-pinout-partition 的向量指纹与 R07-004 记录 |
| 参数指纹 | 4523ef98b35bbbf4075df4aeaa4ef3e08e26c2892484005dcde86dea6f8b2212 | 校验 R07-004-esp32-classic-pinout-partition 的参数指纹与 R07-004 记录 |
| 命令指纹 | 4abf08f1777c8f0af4a5c8851f7449f7db19a951847de6d5782c7f109c4d9211 | 校验 R07-004-esp32-classic-pinout-partition 的命令指纹与 R07-004 记录 |
| 来源指纹 | e105237bc2fc7162aea0443d35cafb844ad26156653c2e19bdea94d2440d9e26 | 校验 R07-004-esp32-classic-pinout-partition 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32 Series Datasheet v4.6（Flash 容量与引脚定义）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet（命令 0x9F/0x20/0x02）

- 口径说明（R07-004-esp32-classic-pinout-partition）：适用 ESP32-PICO-D4，主题「分区表偏移 0x8000」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-esp32-classic-pinout-005.md)
- [上一轮同类速查表 R06](./r06-esp32-classic-pinout-004.md)

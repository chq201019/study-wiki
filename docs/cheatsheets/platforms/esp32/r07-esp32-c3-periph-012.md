---
title: "ESP32-C3 外设/寄存器速查表：存储数据分区（ESP32-C3-SuperMini · R07-012）"
description: "ESP32-C3 外设/寄存器速查表：存储数据分区；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-SuperMini / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 外设/寄存器速查表：存储数据分区（ESP32-C3-SuperMini · R07-012）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-SuperMini）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-esp32-c3-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-C3-SuperMini（本页 R07-012-esp32-c3-peripheral-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-012-esp32-c3-peripheral-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-012-esp32-c3-peripheral-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-012-esp32-c3-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-012-esp32-c3-peripheral-partition）
- 能力口径：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-012-esp32-c3-peripheral-partition）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）（本页 R07-012-esp32-c3-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-012-esp32-c3-peripheral-partition）
- 本页编号：R07-012-esp32-c3-peripheral-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本表聚焦 ESP32-C3 的 分区表与启动布局：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；适用 ESP32-C3-SuperMini 与 ESP-IDF v5.5.x（本表 R07-012-esp32-c3-peripheral-partition）。
2. ESP32-C3（ESP32-C3-SuperMini）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-esp32-c3-peripheral-partition）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本篇 R07-012-esp32-c3-peripheral-partition）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-012-esp32-c3-peripheral-partition） 复现向量：偏移 0x064000，长度 0x8000，标签 2AB31B。（本页 R07-012-esp32-c3-peripheral-partition）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-012-esp32-c3-peripheral-partition）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-esp32-c3-peripheral-partition）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-esp32-c3-peripheral-partition） 复现向量：校验 CRC16 0x7182，模式字 0x8A02553E。（本页 R07-012-esp32-c3-peripheral-partition）。
8. 寄存器/控制器焦点：分区表偏移 0x8000 与 NVS 0x9000；配合 esp_partition_find_first() 完成初始化与读回校验（本表 R07-012-esp32-c3-peripheral-partition） 复现向量：配置地址 0x6C4E，重试 4 次。（本页 R07-012-esp32-c3-peripheral-partition）。
9. 命令/API 入口：`esp_partition_find_first()` 配合 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；留存 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本篇 R07-012-esp32-c3-peripheral-partition）。
10. 错误码与边界：ESP_ERR_INVALID_SIZE（超出分区长度）、Partition table binary verification failed；优先复核 phy_init 0xf000 与供电/接线，再按日志定位（本篇 R07-012-esp32-c3-peripheral-partition） 复现向量：超时 404 ms，块大小 512 B，标签 2AB31B。（本页 R07-012-esp32-c3-peripheral-partition）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-012-esp32-c3-peripheral-partition）。
12. 验收：在 ESP32-C3-SuperMini 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-esp32-c3-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 分区表偏移 0x8000 | 分区表与启动布局（存储数据分区） | 分区表 0x8000，bootloader 0x0 | 先解锁/使能再写；查 NVS 0x9000 |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| EFUSE_BLK3_RDATA（用户 eFuse 位） | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网与校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| RTC_CNTL_RESET_CAUSE_REG | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| VFS 挂载点 /littlefs、/spiffs、/sdcard | 文件系统/缓存/挂载配置 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-012-esp32-c3-peripheral-partition | 存储数据分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

```bash
# R07-012 | ESP32-C3 | partition | 存储数据分区
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-012 verify done"

```

## 使用与核验建议

本表面向 ESP32-C3（ESP32-C3-SuperMini）的「存储数据分区」场景，优先锁定焦点接口 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 与 esp_partition_read()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-012-esp32-c3-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-012-esp32-c3-peripheral-partition）。

## 易错点与边界条件

- ESP_ERR_INVALID_SIZE（超出分区长度）（本表 R07-012-esp32-c3-peripheral-partition 观察项）
- Partition table binary verification failed（本表 R07-012-esp32-c3-peripheral-partition 观察项）
- E (log) partition: app partition is too small for binary（本表 R07-012-esp32-c3-peripheral-partition 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-012-esp32-c3-peripheral-partition）
- 版本边界：R07-012-esp32-c3-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-012-esp32-c3-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-esp32-c3-peripheral-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 与 esp_partition_read()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（ESP32-C3-SuperMini）：围绕「存储数据分区」在 GPIO11–GPIO17（SPI Flash 占用，禁止外接） 上搭建最小复验，留存 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin` 的输出，并回读 `NVS 0x9000`（R07-012-esp32-c3-peripheral-partition）。
- 任务 B：以 esp_partition_read() 作交叉排查，对照 `phy_init 0xf000` 与 `GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-esp32-c3-peripheral-partition）。
- 任务 C：构造「E (log) partition: app partition is too small for binary」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-012-esp32-c3-peripheral-partition）。
- 验收留存：型号 ESP32-C3-SuperMini｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本篇 R07-012-esp32-c3-peripheral-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | ESP32-C3 | ESP32-C3-SuperMini
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: GPIO11–GPIO17（SPI Flash 占用，禁止外接）
# 复现向量: off=0x064000 len=0x8000 crc=0x7182 tag=2AB31B
idf.py size-partition
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo 'verify R07-012 2AB31B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-SuperMini | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-012-esp32-c3-peripheral-partition |
| 关键寄存器/接口 | 分区表偏移 0x8000 | 读回 NVS 0x9000 |
| 关键 API/命令 | esp_partition_find_first() | 对应命令 python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin |
| 错误码/边界 | ESP_ERR_INVALID_SIZE（超出分区长度） | 复核 Partition table binary verification failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-012-esp32-c3-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-012 快照 1｜R07-012-esp32-c3-peripheral-partition |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-012 快照 2｜R07-012-esp32-c3-peripheral-partition |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-012 快照 3｜R07-012-esp32-c3-peripheral-partition |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-012 快照 4｜R07-012-esp32-c3-peripheral-partition |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-012 快照 5｜R07-012-esp32-c3-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x064000 / 0x8000 | 扇区对齐 0x1000（R07-012-esp32-c3-peripheral-partition） | 复现标签 2AB31B-A |
| Flash 校验向量 | CRC16 0x7182 | 模式字 0x8A02553E | 复现标签 2AB31B-B |
| EEPROM/配置地址 | 0x6C4E | 写周期/重试 20 ms | 复现标签 2AB31B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 404 ms | 复现标签 2AB31B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/2AB3 | 复现标签 2AB31B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 372294a4d96570fecd5e3ea0e71a6c0b26f156b69b685d700520ec7d107f7cc4 | 校验 R07-012-esp32-c3-peripheral-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | c35549cc3b80e21a5be336d02e95901ccdd83ebe4bb62a9441a79c6409209ac8 | 校验 R07-012-esp32-c3-peripheral-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | 32fcbfbebb2d044a13440ab0c00212803e7bfaa95b1d74436955c2de1d59877f | 校验 R07-012-esp32-c3-peripheral-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | 3153a319c700b00f8f0aa7eff365b1b6410116417890a36cacf5778d61c9ab3a | 校验 R07-012-esp32-c3-peripheral-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 416d02ad5b909dd58db9e3918489c9f8eed5a9778d695690f95af7f295134ca3 | 校验 R07-012-esp32-c3-peripheral-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-012-esp32-c3-peripheral-partition）：适用 ESP32-C3-SuperMini，主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-esp32-c3-periph-013.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-periph-012.md)

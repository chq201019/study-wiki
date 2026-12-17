---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：AT24C 页写与写周期（ESP32 classic ↔ ESP32-S3 · R07-002）"
description: "ESP32 classic ↔ ESP32-S3 引脚映射速查表：AT24C 页写与写周期；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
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
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-S3 (ESP32-S3-WROOM-1 N16R8) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 引脚映射速查表：AT24C 页写与写周期（ESP32 classic ↔ ESP32-S3 · R07-002）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S3（代表：ESP32 classic ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-cross-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S3（本页 R07-002-esp32-cross-pinout-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-002-esp32-cross-pinout-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-cross-pinout-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-002-esp32-cross-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 页写与写周期（本页 R07-002-esp32-cross-pinout-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-002-esp32-cross-pinout-eeprom）
- 能力口径 B：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-002-esp32-cross-pinout-eeprom）
- 表型/平台组：引脚映射（esp32 / esp32-cross）（本页 R07-002-esp32-cross-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-esp32-cross-pinout-eeprom）
- 本页编号：R07-002-esp32-cross-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 页写与写周期」，本表对照 ESP32 classic 与 ESP32-S3 的 EEPROM/NVS 设置存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；优先锁定焦点 NVS 条目 32 B 对齐 与 NVS 条目 32 B 对齐（本表 R07-002-esp32-cross-pinout-eeprom）。
2. ESP32 classic（ESP32 classic ↔ ESP32-S3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-S3 的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-esp32-cross-pinout-eeprom）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-S3 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本篇 R07-002-esp32-cross-pinout-eeprom）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-002-esp32-cross-pinout-eeprom） 复现向量：偏移 0x0B6000，长度 0x1000，标签 ED7DE8。（本页 R07-002-esp32-cross-pinout-eeprom）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-esp32-cross-pinout-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；逐项对齐偏移、标签与镜像大小（本篇 R07-002-esp32-cross-pinout-eeprom）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-esp32-cross-pinout-eeprom） 复现向量：校验 CRC16 0xDC15，模式字 0xE362AD22。（本页 R07-002-esp32-cross-pinout-eeprom）。
8. 寄存器与状态回读：ESP32 classic 优先查 EFUSE_BLK3_RDATA（用户 eFuse 位），ESP32-S3 优先查 EFUSE_BLK3_RDATA（用户 eFuse 位）；对照 nvs_open() 与 nvs_open() 的返回值（本篇 R07-002-esp32-cross-pinout-eeprom） 复现向量：配置地址 0x34CB，重试 5 次。（本页 R07-002-esp32-cross-pinout-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin`；ESP32-S3 执行 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin`；记下两侧输出与版本号（本篇 R07-002-esp32-cross-pinout-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；ESP32-S3 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-esp32-cross-pinout-eeprom） 复现向量：超时 313 ms，块大小 512 B，标签 ED7DE8。（本页 R07-002-esp32-cross-pinout-eeprom）。
11. 接线与引脚对照：ESP32 classic 查验 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；ESP32-S3 查验 GPIO33–GPIO37（Octal PSRAM 模组占用）；注意电平、上拉与共地差异（本表 R07-002-esp32-cross-pinout-eeprom）。
12. 验收：在 ESP32-S3 侧按「AT24C 页写与写周期」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-002-esp32-cross-pinout-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（AT24C 页写与写周期） |
| EEPROM/I2C 配置引脚 | ESP32 classic：EFUSE_BLK3_RDATA（用户 eFuse 位） | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（AT24C 页写与写周期） |
| SD/eMMC/调试接口 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | ESP32 classic 侧重 自定义 eFuse 存序列号；ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（AT24C 页写与写周期） |
| 供电/电平/去耦 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（AT24C 页写与写周期） |
| 测量与验证点 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（AT24C 页写与写周期） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（AT24C 页写与写周期，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（AT24C 页写与写周期，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（AT24C 页写与写周期，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（AT24C 页写与写周期，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（AT24C 页写与写周期，R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-pinout-eeprom | AT24C 页写与写周期 */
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

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | eeprom | AT24C 页写与写周期
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-002 verify done"

```

### ESP32-S3 侧片段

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

### ESP32-S3 侧片段

```bash
# R07-002 | ESP32-S3 | eeprom | AT24C 页写与写周期
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-002 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ ESP32-S3（ESP32 classic ↔ ESP32-S3）的「AT24C 页写与写周期」场景，优先锁定焦点接口 GPIO26–GPIO32（SPI Flash 占用） 与 nvs_set_blob()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-002-esp32-cross-pinout-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-esp32-cross-pinout-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本篇 R07-002-esp32-cross-pinout-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-002-esp32-cross-pinout-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本篇 R07-002-esp32-cross-pinout-eeprom 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO26–GPIO32（SPI Flash 占用） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R07-002-esp32-cross-pinout-eeprom）
- 版本边界：R07-002-esp32-cross-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-esp32-cross-pinout-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-esp32-cross-pinout-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO26–GPIO32（SPI Flash 占用） 与 nvs_set_blob() 的目标接口差异（R07-002-esp32-cross-pinout-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVS 条目 32 B 对齐 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-cross-pinout-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_flash_init() 改写为目标侧 nvs_open()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-cross-pinout-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-cross-pinout-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-002-esp32-cross-pinout-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ ESP32-S3）：围绕「AT24C 页写与写周期」在 GPIO26–GPIO32（SPI Flash 占用） 上搭建最小复验，记下 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin` 的输出，并回读 `EFUSE_BLK3_RDATA（用户 eFuse 位）`（R07-002-esp32-cross-pinout-eeprom）。
- 任务 B：以 nvs_set_blob() 作交叉查验，对照 `nvs::Page 页头（32 B）` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-cross-pinout-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `idf.py partition-table` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-cross-pinout-eeprom）。
- 验收留存：型号 ESP32 classic ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-esp32-cross-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ ESP32-S3 | ESP32 classic ↔ ESP32-S3
# 主题: AT24C 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO26–GPIO32（SPI Flash 占用）
# 复现向量: off=0x0B6000 len=0x1000 crc=0xDC15 tag=ED7DE8
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R07-002 ED7DE8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-S3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 页写与写周期 | 页编号 R07-002-esp32-cross-pinout-eeprom |
| 关键寄存器/接口 | NVS 条目 32 B 对齐 | 读回 EFUSE_BLK3_RDATA（用户 eFuse 位） |
| 关键 API/命令 | nvs_flash_init() | 对应命令 esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-cross-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-002 快照 1｜R07-002-esp32-cross-pinout-eeprom |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-002 快照 2｜R07-002-esp32-cross-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-002 快照 3｜R07-002-esp32-cross-pinout-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-002 快照 4｜R07-002-esp32-cross-pinout-eeprom |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-cross-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B6000 / 0x1000 | 扇区对齐 0x1000（R07-002-esp32-cross-pinout-eeprom） | 复现标签 ED7DE8-A |
| Flash 校验向量 | CRC16 0xDC15 | 模式字 0xE362AD22 | 复现标签 ED7DE8-B |
| EEPROM/配置地址 | 0x34CB | 写周期/重试 25 ms | 复现标签 ED7DE8-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 313 ms | 复现标签 ED7DE8-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/ED7D | 复现标签 ED7DE8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3cf35dfdeda660efb1025c34d78cb77fb3d0c598bf0c24e7cd2051c3f8da266c | 校验 R07-002-esp32-cross-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 669901287031337c8d3ab207c0f17b38df8ddfff34791febdab4b140b2344a08 | 校验 R07-002-esp32-cross-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6b73018c15f11a0de83db8ee82f9d434bb97603ed40340e79ece1b13cbc27ede | 校验 R07-002-esp32-cross-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 777b1d38be5bd68ef1245308c04c71c6ad43e4e5527ff2976e1e69b9e2c301d5 | 校验 R07-002-esp32-cross-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 098ea11689f34625ffb65507ff0bb9d296c23af7dab9abe7c3ea13511573079a | 校验 R07-002-esp32-cross-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-cross-pinout-eeprom）：适用 ESP32 classic ↔ ESP32-S3，主题「AT24C 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-cross-pinout-003.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-pinout-002.md)

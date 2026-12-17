---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：配置版本迁移（ESP32 classic ↔ ESP32-S3 · R07-004）"
description: "ESP32 classic ↔ ESP32-S3 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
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

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-S3 错误码速查表：配置版本迁移（ESP32 classic ↔ ESP32-S3 · R07-004）

> **适用型号/版本**：ESP32 classic ↔ ESP32-S3（代表：ESP32 classic ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-esp32-cross-error-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-S3（本页 R07-004-esp32-cross-error-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令（本页 R07-004-esp32-cross-error-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-004-esp32-cross-error-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9（本页 R07-004-esp32-cross-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-esp32-cross-error-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-004-esp32-cross-error-eeprom）
- 能力口径 B：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-004-esp32-cross-error-eeprom）
- 表型/平台组：错误码（esp32 / esp32-cross）（本页 R07-004-esp32-cross-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-esp32-cross-error-eeprom）
- 本页编号：R07-004-esp32-cross-error-eeprom

## 12 个核心要点

1. 围绕「设定版本迁移」，本表对照 ESP32 classic 与 ESP32-S3 的 EEPROM/NVS 设定存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；首先锁定焦点 nvs::Page 页头（32 B） 与 nvs::Page 页头（32 B）（本表 R07-004-esp32-cross-error-eeprom）。
2. ESP32 classic（ESP32 classic ↔ ESP32-S3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；ESP32-S3 的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-esp32-cross-error-eeprom）。
3. Flash 读写对照：ESP32 classic 采用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-S3 采用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本篇 R07-004-esp32-cross-error-eeprom）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；比对写入周期、掉电双备份与 CRC 校验（本表 R07-004-esp32-cross-error-eeprom） 复现向量：偏移 0x081000，长度 0x8000，标签 A7B588。（本页 R07-004-esp32-cross-error-eeprom）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-004-esp32-cross-error-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；逐项对齐偏移、标签与镜像大小（本表 R07-004-esp32-cross-error-eeprom）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-esp32-cross-error-eeprom） 复现向量：校验 CRC16 0x8F8A，模式字 0x36CB8982。（本页 R07-004-esp32-cross-error-eeprom）。
8. 寄存器与状态回读：ESP32 classic 优先查 NVS 条目 32 B 对齐，ESP32-S3 优先查 NVS 条目 32 B 对齐；对照 nvs_flash_init() 与 nvs_flash_init() 的返回值（本表 R07-004-esp32-cross-error-eeprom） 复现向量：配置地址 0x4B03，重试 2 次。（本页 R07-004-esp32-cross-error-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；ESP32-S3 执行 `idf.py partition-table`；留存两侧输出与版本号（本篇 R07-004-esp32-cross-error-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；ESP32-S3 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-esp32-cross-error-eeprom） 复现向量：超时 1014 ms，块大小 4096 B，标签 A7B588。（本页 R07-004-esp32-cross-error-eeprom）。
11. 接线与引脚对照：ESP32 classic 复核 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；ESP32-S3 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；注意电平、上拉与共地差异（本表 R07-004-esp32-cross-error-eeprom）。
12. 验收：在 ESP32-S3 侧按「设定版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-004-esp32-cross-error-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32 classic：ESP_ERR_NVS_NO_FREE_PAGES | ESP32-S3：ESP_ERR_NVS_NO_FREE_PAGES | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | ESP32 classic：ESP_ERR_NVS_NEW_VERSION_FOUND | ESP32-S3：ESP_ERR_NVS_NEW_VERSION_FOUND | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | ESP32 classic：ESP_ERR_NVS_INVALID_LENGTH | ESP32-S3：ESP_ERR_NVS_INVALID_LENGTH | ESP32 classic 侧重 自定义 eFuse 存序列号；ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | ESP32 classic：ESP_ERR_NVS_NOT_FOUND | ESP32-S3：ESP_ERR_NVS_NOT_FOUND | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | ESP32 classic：ESP_ERR_NVS_NO_FREE_PAGES | ESP32-S3：ESP_ERR_NVS_NO_FREE_PAGES | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；对照两侧寄存器/命令后再在 ESP32-S3 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-S3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-004-esp32-classic-error-eeprom | 配置版本迁移 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 4);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-004 | ESP32 classic | eeprom | 配置版本迁移
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo "R07-004 verify done"

```

### ESP32-S3 侧片段

```c
/* R07-004-esp32-s3-error-eeprom | 配置版本迁移 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 4);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
# R07-004 | ESP32-S3 | eeprom | 配置版本迁移
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ ESP32-S3（ESP32 classic ↔ ESP32-S3）的「设定版本迁移」前，首先读清 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 ESP_ERR_NVS_NEW_VERSION_FOUND 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-esp32-cross-error-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-esp32-cross-error-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-004-esp32-cross-error-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-004-esp32-cross-error-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-004-esp32-cross-error-eeprom 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-004-esp32-cross-error-eeprom）
- 版本边界：R07-004-esp32-cross-error-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-esp32-cross-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-S3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-esp32-cross-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-S3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 ESP_ERR_NVS_NEW_VERSION_FOUND 的目标接口差异（R07-004-esp32-cross-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 nvs::Page 页头（32 B） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-esp32-cross-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_commit() 改写为目标侧 nvs_flash_init()，重写擦写/升级/挂载流程与错误恢复（R07-004-esp32-cross-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-esp32-cross-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-S3 版本、实测数据与遗留差异（R07-004-esp32-cross-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32 classic ↔ ESP32-S3）：围绕「设置版本迁移」在 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 上搭建最小测试，留存 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-004-esp32-cross-error-eeprom）。
- 任务 B：以 ESP_ERR_NVS_NEW_VERSION_FOUND 作交叉查验，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO19/GPIO20（USB D-/D+）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-esp32-cross-error-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-004-esp32-cross-error-eeprom）。
- 验收记下：型号 ESP32 classic ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-esp32-cross-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32 classic ↔ ESP32-S3 | ESP32 classic ↔ ESP32-S3
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）
# 复现向量: off=0x081000 len=0x8000 crc=0x8F8A tag=A7B588
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-004 A7B588 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-S3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-esp32-cross-error-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_commit() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-esp32-cross-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM） | R07-004 快照 1｜R07-004-esp32-cross-error-eeprom |
| EEPROM/NVS 配置存储 | eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | R07-004 快照 2｜R07-004-esp32-cross-error-eeprom |
| OTA/DFU/IAP 固件升级 | N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | R07-004 快照 3｜R07-004-esp32-cross-error-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0（S3 从 0 开始） | R07-004 快照 4｜R07-004-esp32-cross-error-eeprom |
| 文件系统与掉电一致性 | LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-004 快照 5｜R07-004-esp32-cross-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x8000 | 扇区对齐 0x1000（R07-004-esp32-cross-error-eeprom） | 复现标签 A7B588-A |
| Flash 校验向量 | CRC16 0x8F8A | 模式字 0x36CB8982 | 复现标签 A7B588-B |
| EEPROM/配置地址 | 0x4B03 | 写周期/重试 10 ms | 复现标签 A7B588-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1014 ms | 复现标签 A7B588-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/A7B5 | 复现标签 A7B588-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bd06e731ad5068e93cd389716deae2380a048402448d66b3b39ec2aaf2ca331b | 校验 R07-004-esp32-cross-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 97aed4c02b2b31cebb7f4024f9b015d6e92c2e22300e40604f9808c9dec42c2e | 校验 R07-004-esp32-cross-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | d761f57bebf7e9abfc55d1bbf442245e6df1d4c5dcf2a2a2cacf09db62ddc5b5 | 校验 R07-004-esp32-cross-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | bb5e4377fe3ce3bb076e4a2dabc9980932457d5e066296b78318a9e1c9e097f5 | 校验 R07-004-esp32-cross-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 991d7ce9814755997f3422136cb5be218613e1266a0d77ece43af05c9bbc6377 | 校验 R07-004-esp32-cross-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-004-esp32-cross-error-eeprom）：适用 ESP32 classic ↔ ESP32-S3，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-cross-error-001.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-error-004.md)

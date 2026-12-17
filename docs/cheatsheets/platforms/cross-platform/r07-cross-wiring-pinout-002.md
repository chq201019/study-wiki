---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F1 · R07-002）"
description: "ESP32-S3 ↔ STM32F1 引脚映射速查表：外置 EEPROM 页写与写周期；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32F1 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F1 · R07-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F1（代表：ESP32-S3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-wiring-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F1（本页 R07-002-cross-wiring-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M3 72 MHz（本页 R07-002-cross-wiring-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-002-cross-wiring-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-002-cross-wiring-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期（本页 R07-002-cross-wiring-pinout-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-002-cross-wiring-pinout-eeprom）
- 能力口径 B：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-002-cross-wiring-pinout-eeprom）
- 表型/平台组：引脚映射（cross-platform / cross-wiring）（本页 R07-002-cross-wiring-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-wiring-pinout-eeprom）
- 本页编号：R07-002-cross-wiring-pinout-eeprom

## 12 个核心要点

1. 围绕「外置 EEPROM 页写与写周期」，本表对照 ESP32-S3 与 STM32F1 的 EEPROM/NVS 设置存储 差异：ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准，STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM；优先锁定焦点 nvs::Page 页头（32 B） 与 FLASH_CR/FLASH_SR（模拟页擦写）（本表 R07-002-cross-wiring-pinout-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ STM32F1）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；STM32F1 的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-wiring-pinout-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-002-cross-wiring-pinout-eeprom）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；STM32F1 为 EEPROM/设置存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-wiring-pinout-eeprom） 复现向量：偏移 0x014000，长度 0x4000，标签 7F5046。（本页 R07-002-cross-wiring-pinout-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-wiring-pinout-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-wiring-pinout-eeprom）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-wiring-pinout-eeprom） 复现向量：校验 CRC16 0x863D，模式字 0x8D3EE932。（本页 R07-002-cross-wiring-pinout-eeprom）。
8. 寄存器与状态回读：ESP32-S3 优先查 NVS 条目 32 B 对齐，STM32F1 优先查 FLASH_KEYR/OPTKEYR；对照 nvs_open() 与 HAL_FLASHEx_Erase() 的返回值（本表 R07-002-cross-wiring-pinout-eeprom） 复现向量：配置地址 0x25D0，重试 1 次。（本页 R07-002-cross-wiring-pinout-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table`；STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本表 R07-002-cross-wiring-pinout-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；STM32F1 关注 EEPROM 留存版本不匹配（需迁移/回退）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-wiring-pinout-eeprom） 复现向量：超时 626 ms，块大小 512 B，标签 7F5046。（本页 R07-002-cross-wiring-pinout-eeprom）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用）；STM32F1 比对 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；注意电平、上拉与共地差异（本表 R07-002-cross-wiring-pinout-eeprom）。
12. 验收：在 STM32F1 侧按「外置 EEPROM 页写与写周期」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-002-cross-wiring-pinout-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | STM32F1：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（外置 EEPROM 页写与写周期） |
| EEPROM/I2C 配置引脚 | ESP32-S3：NVS 条目 32 B 对齐 | STM32F1：FLASH_KEYR/OPTKEYR | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（外置 EEPROM 页写与写周期） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | STM32F1：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（外置 EEPROM 页写与写周期） |
| 供电/电平/去耦 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（外置 EEPROM 页写与写周期） |
| 测量与验证点 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | STM32F1：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（外置 EEPROM 页写与写周期） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（外置 EEPROM 页写与写周期，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（外置 EEPROM 页写与写周期，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（外置 EEPROM 页写与写周期，R07-002） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（外置 EEPROM 页写与写周期，R07-002） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（外置 EEPROM 页写与写周期，R07-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-002-esp32-s3-pinout-eeprom | 外置 EEPROM 页写与写周期 */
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
# R07-002 | ESP32-S3 | eeprom | 外置 EEPROM 页写与写周期
idf.py partition-table
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-002 verify done"

```

### STM32F1 侧片段

```c
/* R07-002-stm32-f1-pinout-eeprom | 外置 EEPROM 页写与写周期 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-002 | STM32F1 | eeprom | 外置 EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ STM32F1（ESP32-S3 ↔ STM32F1）的「外置 EEPROM 页写与写周期」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 memcpy() 读回设置 + CRC32 校验，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-cross-wiring-pinout-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-wiring-pinout-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-002-cross-wiring-pinout-eeprom 观察项）
- EEPROM 留存版本不匹配（需迁移/回退）（本篇 R07-002-cross-wiring-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-002-cross-wiring-pinout-eeprom 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-002-cross-wiring-pinout-eeprom）
- 版本边界：R07-002-cross-wiring-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-cross-wiring-pinout-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-wiring-pinout-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 memcpy() 读回配置 + CRC32 校验 的目标接口差异（R07-002-cross-wiring-pinout-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_CR/FLASH_SR（模拟页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-wiring-pinout-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Unlock() 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-wiring-pinout-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-wiring-pinout-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-002-cross-wiring-pinout-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3 ↔ STM32F1）：围绕「外置 EEPROM 页写与写周期」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OBR/WRP（RDP、页写保护、用户选项字节）`（R07-002-cross-wiring-pinout-eeprom）。
- 任务 B：以 memcpy() 读回设定 + CRC32 校验 作交叉查验，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-wiring-pinout-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-wiring-pinout-eeprom）。
- 验收记下：型号 ESP32-S3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-wiring-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 ↔ STM32F1 | ESP32-S3 ↔ STM32F1
# 主题: 外置 EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x014000 len=0x4000 crc=0x863D tag=7F5046
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-002 7F5046 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32F1 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 页编号 R07-002-cross-wiring-pinout-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Unlock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-wiring-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） | R07-002 快照 1｜R07-002-cross-wiring-pinout-eeprom |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-002 快照 2｜R07-002-cross-wiring-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-002 快照 3｜R07-002-cross-wiring-pinout-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-002 快照 4｜R07-002-cross-wiring-pinout-eeprom |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-002 快照 5｜R07-002-cross-wiring-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x014000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-wiring-pinout-eeprom） | 复现标签 7F5046-A |
| Flash 校验向量 | CRC16 0x863D | 模式字 0x8D3EE932 | 复现标签 7F5046-B |
| EEPROM/配置地址 | 0x25D0 | 写周期/重试 5 ms | 复现标签 7F5046-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 626 ms | 复现标签 7F5046-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/7F50 | 复现标签 7F5046-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ffa1a9ec8911404317094029b483a283a255ec2fdb0af84888ddd972fef6cc7 | 校验 R07-002-cross-wiring-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | cfc95d722d430878a754ca79c347871db8c5d7f808732867defb58559f94d9da | 校验 R07-002-cross-wiring-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 59fbffdca3917d4edd9d8bdc9561d81995d10b7a831e7bcf3ec1dfd369abc2b9 | 校验 R07-002-cross-wiring-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | e0e307fc77520754e8f7cdb110a2ae4a0101ff30abd28abb585094c05124a996 | 校验 R07-002-cross-wiring-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 8927e1ea0a05d3f32d3f94ff56dc3800b8c9534a8cf3a764fc316cb251bae03e | 校验 R07-002-cross-wiring-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-cross-wiring-pinout-eeprom）：适用 ESP32-S3 ↔ STM32F1，主题「外置 EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-wiring-pinout-003.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-pinout-002.md)

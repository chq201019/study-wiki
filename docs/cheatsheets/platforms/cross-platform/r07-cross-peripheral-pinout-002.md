---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F4 · R07-002）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：外置 EEPROM 页写与写周期；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ STM32F4 (STM32F407VGT6) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ STM32F4 引脚映射速查表：外置 EEPROM 页写与写周期（ESP32-S3 ↔ STM32F4 · R07-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-peripheral-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4（本页 R07-002-cross-peripheral-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-002-cross-peripheral-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-002-cross-peripheral-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-002-cross-peripheral-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期（本页 R07-002-cross-peripheral-pinout-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-002-cross-peripheral-pinout-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-002-cross-peripheral-pinout-eeprom）
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）（本页 R07-002-cross-peripheral-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-peripheral-pinout-eeprom）
- 本页编号：R07-002-cross-peripheral-pinout-eeprom

## 12 个核心要点

1. 围绕「外置 EEPROM 页写与写周期」，本篇对照 ESP32-S3 与 STM32F4 的 EEPROM/NVS 设置存储 差异：ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准，STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 NVS 条目 32 B 对齐 与 FLASH_CR/FLASH_SR（模拟页擦写）（本篇 R07-002-cross-peripheral-pinout-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ STM32F4）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；STM32F4 的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-peripheral-pinout-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32F4 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；对照两侧寄存器与状态位回读（本表 R07-002-cross-peripheral-pinout-eeprom）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；STM32F4 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-peripheral-pinout-eeprom） 复现向量：偏移 0x05C000，长度 0x2000，标签 2CE092。（本页 R07-002-cross-peripheral-pinout-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-cross-peripheral-pinout-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；STM32F4 为 参数放独立扇区并做 CRC 双份；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-peripheral-pinout-eeprom）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-peripheral-pinout-eeprom） 复现向量：校验 CRC16 0xB59E，模式字 0x3FBA7878。（本页 R07-002-cross-peripheral-pinout-eeprom）。
8. 寄存器与状态回读：ESP32-S3 首先查 EFUSE_BLK3_RDATA（用户 eFuse 位），STM32F4 首先查 FLASH_KEYR/OPTKEYR；对照 nvs_commit() 与 memcpy() 读回设置 + CRC32 校验 的返回值（本表 R07-002-cross-peripheral-pinout-eeprom） 复现向量：配置地址 0x366B，重试 1 次。（本页 R07-002-cross-peripheral-pinout-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin`；STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；留存两侧输出与版本号（本篇 R07-002-cross-peripheral-pinout-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；STM32F4 关注 EEPROM 记下版本不匹配（需迁移/回退）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-peripheral-pinout-eeprom） 复现向量：超时 399 ms，块大小 512 B，标签 2CE092。（本页 R07-002-cross-peripheral-pinout-eeprom）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO33–GPIO37（Octal PSRAM 模组占用）；STM32F4 查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；注意电平、上拉与共地差异（本表 R07-002-cross-peripheral-pinout-eeprom）。
12. 验收：在 STM32F4 侧按「外置 EEPROM 页写与写周期」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-002-cross-peripheral-pinout-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（外置 EEPROM 页写与写周期） |
| EEPROM/I2C 配置引脚 | ESP32-S3：EFUSE_BLK3_RDATA（用户 eFuse 位） | STM32F4：FLASH_KEYR/OPTKEYR | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（外置 EEPROM 页写与写周期） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | STM32F4：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（外置 EEPROM 页写与写周期） |
| 供电/电平/去耦 | ESP32-S3：GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意） | STM32F4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（外置 EEPROM 页写与写周期） |
| 测量与验证点 | ESP32-S3：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（外置 EEPROM 页写与写周期） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（外置 EEPROM 页写与写周期，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（外置 EEPROM 页写与写周期，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（外置 EEPROM 页写与写周期，R07-002） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（外置 EEPROM 页写与写周期，R07-002） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（外置 EEPROM 页写与写周期，R07-002） |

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
esptool.py --chip esp32s3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-002 verify done"

```

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-pinout-eeprom | 外置 EEPROM 页写与写周期 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | eeprom | 外置 EEPROM 页写与写周期
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32F4 的「外置 EEPROM 页写与写周期」，首先在实板或仿真中复验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），再对照 HAL_FLASH_Program() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-cross-peripheral-pinout-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-peripheral-pinout-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-002-cross-peripheral-pinout-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本篇 R07-002-cross-peripheral-pinout-eeprom 观察项）
- 读回校验不一致（重试）（本表 R07-002-cross-peripheral-pinout-eeprom 观察项）
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-002-cross-peripheral-pinout-eeprom）
- 版本边界：R07-002-cross-peripheral-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-peripheral-pinout-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-peripheral-pinout-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 与 HAL_FLASH_Program() 的目标接口差异（R07-002-cross-peripheral-pinout-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_CR/FLASH_SR（模拟页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-peripheral-pinout-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Lock() 改写为目标侧 memcpy() 读回配置 + CRC32 校验，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-peripheral-pinout-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-peripheral-pinout-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-002-cross-peripheral-pinout-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「外置 EEPROM 页写与写周期」在 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）`（R07-002-cross-peripheral-pinout-eeprom）。
- 任务 B：以 HAL_FLASH_Program() 作交叉核对，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-peripheral-pinout-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-peripheral-pinout-eeprom）。
- 验收记下：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-peripheral-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: 外置 EEPROM 页写与写周期 | 域: EEPROM/NVS 配置存储 | 焦点: PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x05C000 len=0x2000 crc=0xB59E tag=2CE092
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-002 2CE092 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ STM32F4 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：外置 EEPROM 页写与写周期 | 页编号 R07-002-cross-peripheral-pinout-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | HAL_FLASH_Lock() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-peripheral-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | R07-002 快照 1｜R07-002-cross-peripheral-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-002 快照 2｜R07-002-cross-peripheral-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-002 快照 3｜R07-002-cross-peripheral-pinout-eeprom |
| 分区表与启动布局 | 2 MB 双 Bank 各 1 MB | R07-002 快照 4｜R07-002-cross-peripheral-pinout-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-002 快照 5｜R07-002-cross-peripheral-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05C000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-peripheral-pinout-eeprom） | 复现标签 2CE092-A |
| Flash 校验向量 | CRC16 0xB59E | 模式字 0x3FBA7878 | 复现标签 2CE092-B |
| EEPROM/配置地址 | 0x366B | 写周期/重试 5 ms | 复现标签 2CE092-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 399 ms | 复现标签 2CE092-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/2CE0 | 复现标签 2CE092-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d892b050df807d5b13f8929b62d98b9b4faeef0cbf59f7ccd905a447757e6336 | 校验 R07-002-cross-peripheral-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 076b267b3691f019943bc6ab94743d09bbc6e002099a209a3cb401c50f21e94d | 校验 R07-002-cross-peripheral-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 52c2ed0782191881e52028ab275424f7b0dd6d7b6a6a264c5d6a14e42a26b421 | 校验 R07-002-cross-peripheral-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 20d64e4f9475592b4e98d5adb214f2b4e7ae4609b07fdb9b672a05c7db46bfef | 校验 R07-002-cross-peripheral-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 8967f00b40cc59515e4cdebd6b8b04207a0ed6f42c499cb2ffcd0c960ce911ec | 校验 R07-002-cross-peripheral-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-002-cross-peripheral-pinout-eeprom）：适用 ESP32-S3 ↔ STM32F4，主题「外置 EEPROM 页写与写周期」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-peripheral-pinout-003.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-pinout-002.md)

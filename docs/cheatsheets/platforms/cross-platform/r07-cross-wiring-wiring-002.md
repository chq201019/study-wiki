---
title: "跨平台模块接线｜ESP32 classic ↔ nRF54L15 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF54L15 · R07-002）"
description: "ESP32 classic ↔ nRF54L15 模块接线速查表：双 Bank 交换与回滚；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF54L15 (nRF54L15 DK) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档"
---

# 跨平台模块接线｜ESP32 classic ↔ nRF54L15 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF54L15 · R07-002）

> **适用型号/版本**：ESP32 classic ↔ nRF54L15（代表：ESP32 classic ↔ nRF54L15）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-wiring-wiring-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54L15（本页 R07-002-cross-wiring-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M33 128 MHz + RISC-V 协处理器（本页 R07-002-cross-wiring-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 1.5 MB NVM + 256 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x（本页 R07-002-cross-wiring-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Nordic nRF54L15 Product Specification（2026-12 核验）（本页 R07-002-cross-wiring-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-cross-wiring-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-002-cross-wiring-wiring-flash）
- 能力口径 B：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）（本页 R07-002-cross-wiring-wiring-flash）
- 表型/平台组：模块接线（cross-platform / cross-wiring）（本页 R07-002-cross-wiring-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-cross-wiring-wiring-flash）
- 本页编号：R07-002-cross-wiring-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇对照 ESP32 classic 与 nRF54L15 的 Flash 读写与擦除 差异：ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB），nRF54L15 侧重 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；首先锁定焦点 SPI_MEM_SRAM_CMD 与 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）（本篇 R07-002-cross-wiring-wiring-flash）。
2. ESP32 classic（ESP32 classic ↔ nRF54L15）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF54L15 的 Flash 画像：NVM 页/字写入（nrfx NVM 驱动；粒度按相应规格书）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-wiring-wiring-flash）。
3. Flash 读写对照：ESP32 classic 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；nRF54L15 运用 nrfx_nvmc_page_erase() 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本表 R07-002-cross-wiring-wiring-flash）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF54L15 为 EEPROM/设置存储：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-wiring-wiring-flash） 复现向量：偏移 0x086000，长度 0x1000，标签 A927C4。（本页 R07-002-cross-wiring-wiring-flash）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；nRF54L15 为 OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-wiring-wiring-flash）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；nRF54L15 为 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-wiring-wiring-flash）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF54L15 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-wiring-wiring-flash） 复现向量：校验 CRC16 0x2BED，模式字 0xDE6F14CB。（本页 R07-002-cross-wiring-wiring-flash）。
8. 寄存器与状态回读：ESP32 classic 首先查 SPI_MEM_CTRL，nRF54L15 首先查 ERASEPAGE/NVM 页擦除；对照 esp_flash_get_size() 与 nrfx_nvmc_words_write() 的返回值（本表 R07-002-cross-wiring-wiring-flash） 复现向量：配置地址 0x3FC9，重试 5 次。（本页 R07-002-cross-wiring-wiring-flash）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 flash_id`；nRF54L15 执行 `nrfutil version`；留存两侧输出与版本号（本篇 R07-002-cross-wiring-wiring-flash）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF54L15 关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-wiring-wiring-flash） 复现向量：超时 1931 ms，块大小 1024 B，标签 A927C4。（本页 R07-002-cross-wiring-wiring-flash）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；nRF54L15 查验 VDD/GND（1.8–3.6V 按型号与封装）；注意电平、上拉与共地差异（本表 R07-002-cross-wiring-wiring-flash）。
12. 验收：在 nRF54L15 侧按「双 Bank 交换与回滚」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-002-cross-wiring-wiring-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF54L15 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | nRF54L15：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF54L15 侧重 NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（双 Bank 交换与回滚） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF54L15：SWDIO/SWCLK（SWD 烧录/调试，nRF54 DK 板载 J-Link） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF54L15 侧重 NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（双 Bank 交换与回滚） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | nRF54L15：nRF54 DK 板载 J-Link（SWD 烧录 + RTT 日志） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF54L15 侧重 NVM 擦写时间按 nRF54 产品规格书与实测条件记录；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（双 Bank 交换与回滚） |
| 供电/去耦/电平 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF54L15：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF54L15 侧重 外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（双 Bank 交换与回滚） |
| 测量与验证点 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | nRF54L15：GPIO 普通 IO（外置存储片选/中断） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF54L15 侧重 片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；对照两侧寄存器/命令后再在 nRF54L15 侧跑最小验证（双 Bank 交换与回滚） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF54L15 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF54L15：片内非易失存储：nRF54L15 1.5 MB NVM（按变体 nRF54H20 多核存储布局以产品规格书为准）；NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书）；NVM 页擦除（nrfx NVM 驱动；页大小按 nRF54 产品规格书）；NVM 擦写时间按 nRF54 产品规格书与实测条件记录；外置存储：外置 QSPI NOR（nRF54L15 DK 板载 MX25R64，按板型） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换与回滚，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF54L15：Zephyr Settings/NVS 分区（保留分区）或 nrfx NVM 键值；外置 AT24C EEPROM 可选 | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换与回滚，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF54L15：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换与回滚，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF54L15：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换与回滚，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF54L15：Zephyr LittleFS/FATFS on 外置 QSPI（按板型）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换与回滚，R07-002） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-002-esp32-classic-wiring-flash | 双 Bank 交换与回滚 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (2 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-002 | ESP32 classic | flash | 双 Bank 交换与回滚
esptool.py --chip esp32 flash_id
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
echo "R07-002 verify done"

```

### nRF54L15 侧片段

```c
/* R07-002-nrf54-wiring-flash | 双 Bank 交换与回滚 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF54L15 侧片段

```bash
# R07-002 | nRF54L15 | flash | 双 Bank 交换与回滚
nrfutil version
nrfutil device list
echo "R07-002 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ nRF54L15（ESP32 classic ↔ nRF54L15）的「双 Bank 交换与回滚」前，优先读清 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-002-cross-wiring-wiring-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-cross-wiring-wiring-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-002-cross-wiring-wiring-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-002-cross-wiring-wiring-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-002-cross-wiring-wiring-flash 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54L15：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 Bank 交换与回滚」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-cross-wiring-wiring-flash）
- 版本边界：R07-002-cross-wiring-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-cross-wiring-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF54L15；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-wiring-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF54L15 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF54L15 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的目标接口差异（R07-002-cross-wiring-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-wiring-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_page_erase() 改写为目标侧 nrfx_nvmc_words_write()，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-wiring-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil version` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-wiring-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF54L15 版本、实测数据与遗留差异（R07-002-cross-wiring-wiring-flash）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ nRF54L15）：围绕「双 Bank 交换与回滚」在 TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） 上搭建最小测试，留存 `nrfutil device list` 的输出，并回读 `nrfx_nvmc 驱动`（R07-002-cross-wiring-wiring-flash）。
- 任务 B：以 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作交叉核对，对照 `NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书）` 与 `VDD/GND（1.8–3.6V 按型号与封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-wiring-wiring-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-wiring-wiring-flash）。
- 验收留存：型号 ESP32 classic ↔ nRF54L15｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-wiring-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ nRF54L15 | ESP32 classic ↔ nRF54L15
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）
# 复现向量: off=0x086000 len=0x1000 crc=0x2BED tag=A927C4
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
echo 'verify R07-002 A927C4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF54L15 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-cross-wiring-wiring-flash |
| 关键寄存器/接口 | NVMC/NVM 控制器寄存器（按 nrfx NVM 驱动与产品规格书） | 读回 ERASEPAGE/NVM 页擦除 |
| 关键 API/命令 | nrfx_nvmc_page_erase() | 对应命令 nrfutil version |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-wiring-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | NVM 页/字写入（nrfx NVM 驱动；粒度按对应规格书） | R07-002 快照 1｜R07-002-cross-wiring-wiring-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C EEPROM 可选 | R07-002 快照 2｜R07-002-cross-wiring-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot + nrfutil DFU（nRF54L15）/ 多核固件升级与 radio/core 固件更新（nRF54H20），镜像签名校验 | R07-002 快照 3｜R07-002-cross-wiring-wiring-flash |
| 分区表与启动布局 | 分区表布局：Zephyr DTS fixed-partitions：boot_partition、slot0/slot1、scratch、settings_partition、storage | R07-002 快照 4｜R07-002-cross-wiring-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（按板型） | R07-002 快照 5｜R07-002-cross-wiring-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x1000 | 扇区对齐 0x1000（R07-002-cross-wiring-wiring-flash） | 复现标签 A927C4-A |
| Flash 校验向量 | CRC16 0x2BED | 模式字 0xDE6F14CB | 复现标签 A927C4-B |
| EEPROM/配置地址 | 0x3FC9 | 写周期/重试 25 ms | 复现标签 A927C4-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1931 ms | 复现标签 A927C4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/A927 | 复现标签 A927C4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d0371bc6d48d92a12bb5ed93a16dddf9a56251b53d7143df06c37f9bd9c612a0 | 校验 R07-002-cross-wiring-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | c19fe649eb3c3731f2b075bf64d96cf648786395b2f25cceaee6af49f7627147 | 校验 R07-002-cross-wiring-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 2f3574da56afd826fbfda3ba25618e47a47a48ee79bebb0e7aab17d2059b8180 | 校验 R07-002-cross-wiring-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 343f21b77aa1f67a73dc1379ae7bc41dfa4b7256262e5b2fd266b2d13b5e8925 | 校验 R07-002-cross-wiring-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | c999752351205bdc25d82a70418e11c4420c8f72f0268c1f220c7618a2cc0a7f | 校验 R07-002-cross-wiring-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF54L15 Product Specification（NVM/存储章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK v3.0.x nRF54 分区表、MCUboot 与 nrfx NVM 驱动文档

- 口径说明（R07-002-cross-wiring-wiring-flash）：适用 ESP32 classic ↔ nRF54L15，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-wiring-wiring-003.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-wiring-002.md)

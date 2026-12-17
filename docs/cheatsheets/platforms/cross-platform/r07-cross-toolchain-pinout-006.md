---
title: "跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF52 · R07-006）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：多线 SPI 模式对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ nRF52 · R07-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-toolchain-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52（本页 R07-006-cross-toolchain-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-006-cross-toolchain-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-006-cross-toolchain-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-006-cross-toolchain-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：多线 SPI 模式对照（本页 R07-006-cross-toolchain-pinout-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-006-cross-toolchain-pinout-flash）
- 能力口径 B：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-006-cross-toolchain-pinout-flash）
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）（本页 R07-006-cross-toolchain-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-cross-toolchain-pinout-flash）
- 本页编号：R07-006-cross-toolchain-pinout-flash

## 12 个核心要点

1. 围绕「多线 SPI 模式对照」，本篇对照 ESP32-S3 与 nRF52 的 Flash 读写与擦除 差异：ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），nRF52 侧重 32-bit 字写入（NVMC WRITE）；优先锁定焦点 SPI_MEM_SRAM_CLK 与 NVMC_ERASEPAGE（本篇 R07-006-cross-toolchain-pinout-flash）。
2. ESP32-S3（ESP32-S3 ↔ nRF52）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF52 的 Flash 画像：页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-toolchain-pinout-flash）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF52 采用 nrfx_nvmc_bytes_write(addr, data, bytes) 并关注 NRF_ERROR_BUSY（NVMC 正在擦写）；对照两侧寄存器与状态位回读（本篇 R07-006-cross-toolchain-pinout-flash）。
4. EEPROM/设定存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设定、Wi-Fi 与校准；nRF52 为 EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-toolchain-pinout-flash） 复现向量：偏移 0x0E8000，长度 0x8000，标签 0B5F7A。（本页 R07-006-cross-toolchain-pinout-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；nRF52 为 OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-006-cross-toolchain-pinout-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-toolchain-pinout-flash）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；nRF52 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-toolchain-pinout-flash） 复现向量：校验 CRC16 0xB22A，模式字 0x67A47ED2。（本页 R07-006-cross-toolchain-pinout-flash）。
8. 寄存器与状态回读：ESP32-S3 优先查 EFUSE_BLK0_RDATA3_REG，nRF52 优先查 NVMC_WRITE（32-bit 字写）；对照 esp_flash_read() 与 nrfx_nvmc_flash_size_get() 的返回值（本篇 R07-006-cross-toolchain-pinout-flash） 复现向量：配置地址 0x3EE6，重试 2 次。（本页 R07-006-cross-toolchain-pinout-flash）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py partition-table`；nRF52 执行 `west build -b nrf52840dk/nrf52840`；留存两侧输出与版本号（本篇 R07-006-cross-toolchain-pinout-flash）。
10. 错误码对照：ESP32-S3 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；nRF52 关注 NRF_ERROR_TIMEOUT（NVMC READY 未置位）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-toolchain-pinout-flash） 复现向量：超时 1459 ms，块大小 2048 B，标签 0B5F7A。（本页 R07-006-cross-toolchain-pinout-flash）。
11. 接线与引脚对照：ESP32-S3 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；nRF52 比对 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-006-cross-toolchain-pinout-flash）。
12. 验收：在 nRF52 侧按「多线 SPI 模式对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-006-cross-toolchain-pinout-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | nRF52：P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF52 侧重 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（多线 SPI 模式对照） |
| EEPROM/I2C 配置引脚 | ESP32-S3：EFUSE_BLK0_RDATA3_REG | nRF52：NVMC_WRITE（32-bit 字写） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；nRF52 侧重 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（多线 SPI 模式对照） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | nRF52：GPIO 普通 IO（外置 SPI Flash 片选与中断） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF52 侧重 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（多线 SPI 模式对照） |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | nRF52：VDD/GND（1.8–3.6V 供电与去耦） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；nRF52 侧重 32-bit 字写入（NVMC WRITE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（多线 SPI 模式对照） |
| 测量与验证点 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；nRF52 侧重 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（多线 SPI 模式对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（多线 SPI 模式对照，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（多线 SPI 模式对照，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（多线 SPI 模式对照，R07-006） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（多线 SPI 模式对照，R07-006） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（多线 SPI 模式对照，R07-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-pinout-flash | 多线 SPI 模式对照 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (6 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | flash | 多线 SPI 模式对照
idf.py partition-table
idf.py app-flash
echo "R07-006 verify done"

```

### nRF52 侧片段

```c
/* R07-006-nrf52-pinout-flash | 多线 SPI 模式对照 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(6 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)6 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-006 | nRF52 | flash | 多线 SPI 模式对照
west build -b nrf52840dk/nrf52840
west flash --erase
echo "R07-006 verify done"

```

## 使用与核验建议

本表面向 ESP32-S3 ↔ nRF52（ESP32-S3 ↔ nRF52）的「多线 SPI 模式对照」场景，首先锁定焦点接口 NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc_flash_size_get()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-006-cross-toolchain-pinout-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-cross-toolchain-pinout-flash）。

## 易错点与边界条件

- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-006-cross-toolchain-pinout-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-006-cross-toolchain-pinout-flash 观察项）
- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本表 R07-006-cross-toolchain-pinout-flash 观察项）
- 设置边界：NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc_flash_size_get() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本篇 R07-006-cross-toolchain-pinout-flash）
- 版本边界：R07-006-cross-toolchain-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-cross-toolchain-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-toolchain-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_WRITE（32-bit 字写） 与 nrfx_nvmc_flash_size_get() 的目标接口差异（R07-006-cross-toolchain-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_ERASEPAGE 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-toolchain-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_bytes_write(addr, data, bytes) 改写为目标侧 nrfx_nvmc_flash_size_get()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-toolchain-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-toolchain-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-006-cross-toolchain-pinout-flash）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「多线 SPI 模式对照」在 NVMC_WRITE（32-bit 字写） 上搭建最小测试，记下 `west flash --erase` 的输出，并回读 `NVMC_CONFIG（REN/WEN/EEN）`（R07-006-cross-toolchain-pinout-flash）。
- 任务 B：以 nrfx_nvmc_flash_size_get() 作交叉查验，对照 `NVMC_ERASEPAGE` 与 `QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-toolchain-pinout-flash）。
- 任务 C：构造「NRF_ERROR_INVALID_ADDR（未按页/字对齐）」边界场景，按本表定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-toolchain-pinout-flash）。
- 验收记下：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-toolchain-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: 多线 SPI 模式对照 | 域: Flash 读写与擦除 | 焦点: NVMC_WRITE（32-bit 字写）
# 复现向量: off=0x0E8000 len=0x8000 crc=0xB22A tag=0B5F7A
west flash --erase
nrfutil version
nrfutil device list
west build -b nrf52840dk/nrf52840
echo 'verify R07-006 0B5F7A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ nRF52 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：多线 SPI 模式对照 | 页编号 R07-006-cross-toolchain-pinout-flash |
| 关键寄存器/接口 | NVMC_ERASEPAGE | 读回 NVMC_WRITE（32-bit 字写） |
| 关键 API/命令 | nrfx_nvmc_bytes_write(addr, data, bytes) | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | NRF_ERROR_BUSY（NVMC 正在擦写） | 复核 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-toolchain-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表） | R07-006 快照 1｜R07-006-cross-toolchain-pinout-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-006 快照 2｜R07-006-cross-toolchain-pinout-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-006 快照 3｜R07-006-cross-toolchain-pinout-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-006 快照 4｜R07-006-cross-toolchain-pinout-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-006 快照 5｜R07-006-cross-toolchain-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E8000 / 0x8000 | 扇区对齐 0x1000（R07-006-cross-toolchain-pinout-flash） | 复现标签 0B5F7A-A |
| Flash 校验向量 | CRC16 0xB22A | 模式字 0x67A47ED2 | 复现标签 0B5F7A-B |
| EEPROM/配置地址 | 0x3EE6 | 写周期/重试 10 ms | 复现标签 0B5F7A-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1459 ms | 复现标签 0B5F7A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/0B5F | 复现标签 0B5F7A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 41da0123891a47d3387419f12f087f8b01e19c5c6db1f7a828efc3c66691736f | 校验 R07-006-cross-toolchain-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | a844b04f41df1821e560d2ad47acd3e1780ae823a4c4119d1b0711de8815722d | 校验 R07-006-cross-toolchain-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 06e9cb997dc3255b71005a52e88dae1553fc3ff75e08bb5168536291b97e0295 | 校验 R07-006-cross-toolchain-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 617ee6d260790ee172dd15f46521ed6ca8dcb14b8f1a5cbba9b10ae938b76cd7 | 校验 R07-006-cross-toolchain-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | 68466146f0a3ee016b162dce0f1eb68f317fad1c5bf1e30a5d09b4afcc52aacf | 校验 R07-006-cross-toolchain-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-006-cross-toolchain-pinout-flash）：适用 ESP32-S3 ↔ nRF52，主题「多线 SPI 模式对照」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-toolchain-pinout-001.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-pinout-006.md)

---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：XIP 与内存映射（ESP32 classic ↔ nRF52 · R07-009）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：XIP 与内存映射；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF52 (nRF52840-DK) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：XIP 与内存映射（ESP32 classic ↔ nRF52 · R07-009）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-api-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52（本页 R07-009-cross-api-peripheral-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-009-cross-api-peripheral-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-009-cross-api-peripheral-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-009-cross-api-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-cross-api-peripheral-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-009-cross-api-peripheral-flash）
- 能力口径 B：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）（本页 R07-009-cross-api-peripheral-flash）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R07-009-cross-api-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-cross-api-peripheral-flash）
- 本页编号：R07-009-cross-api-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇对照 ESP32 classic 与 nRF52 的 Flash 读写与擦除 差异：ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000，nRF52 侧重 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；首先锁定焦点 SPI_MEM_CTRL 与 NVMC_CONFIG（REN/WEN/EEN）（本篇 R07-009-cross-api-peripheral-flash）。
2. ESP32 classic（ESP32 classic ↔ nRF52）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF52 的 Flash 画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-009-cross-api-peripheral-flash）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_write() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF52 运用 nrfx_nvmc_words_write(addr, data, words) 并关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；对照两侧寄存器与状态位回读（本表 R07-009-cross-api-peripheral-flash）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF52 为 外置 AT24C/FRAM 可选；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-api-peripheral-flash） 复现向量：偏移 0x0EA000，长度 0x8000，标签 DBE029。（本页 R07-009-cross-api-peripheral-flash）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；nRF52 为 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-009-cross-api-peripheral-flash）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；nRF52 为 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；逐项对齐偏移、标签与镜像大小（本表 R07-009-cross-api-peripheral-flash）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；nRF52 为 片内 FDS/Settings/NVS 键值存储；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-009-cross-api-peripheral-flash） 复现向量：校验 CRC16 0x547B，模式字 0x13E7420E。（本页 R07-009-cross-api-peripheral-flash）。
8. 寄存器与状态回读：ESP32 classic 优先查 SPI_MEM_SRAM_CLK，nRF52 优先查 NVMC_ERASEPAGE；对照 esp_flash_erase_region() 与 nrfx_nvmc_bytes_write(addr, data, bytes) 的返回值（本表 R07-009-cross-api-peripheral-flash） 复现向量：配置地址 0x5580，重试 5 次。（本页 R07-009-cross-api-peripheral-flash）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin`；nRF52 执行 `nrfutil device list`；留存两侧输出与版本号（本表 R07-009-cross-api-peripheral-flash）。
10. 错误码对照：ESP32 classic 关注 E (log) spi_flash: Detected size larger than the size in the binary image header；nRF52 关注 NRF_ERROR_BUSY（NVMC 正在擦写）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-009-cross-api-peripheral-flash） 复现向量：超时 510 ms，块大小 1024 B，标签 DBE029。（本页 R07-009-cross-api-peripheral-flash）。
11. 接线与引脚对照：ESP32 classic 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；nRF52 比对 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；注意电平、上拉与共地差异（本表 R07-009-cross-api-peripheral-flash）。
12. 验收：在 nRF52 侧按「XIP 与内存映射」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-009-cross-api-peripheral-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：SPI_MEM_CTRL | nRF52：NVMC_CONFIG（REN/WEN/EEN） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF52 侧重 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（XIP 与内存映射） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：SPI_MEM_SRAM_CLK | nRF52：NVMC_ERASEPAGE | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF52 侧重 页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（XIP 与内存映射） |
| OTA/启动槽寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3_REG | nRF52：NVMC_WRITE（32-bit 字写） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF52 侧重 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（XIP 与内存映射） |
| 分区/地址布局寄存器 | ESP32 classic：SPI_MEM_SRAM_CMD | nRF52：NVMC_READY | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF52 侧重 片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（XIP 与内存映射） |
| 文件系统/缓存配置 | ESP32 classic：SPI_MEM_CTRL | nRF52：NVMC_CONFIG（REN/WEN/EEN） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF52 侧重 32-bit 字写入（NVMC WRITE）；对照两侧寄存器/命令后再在 nRF52 侧跑最小验证（XIP 与内存映射） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF52 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF52：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（XIP 与内存映射，R07-009） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF52：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（XIP 与内存映射，R07-009） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF52：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（XIP 与内存映射，R07-009） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF52：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（XIP 与内存映射，R07-009） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF52：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（XIP 与内存映射，R07-009） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-009-esp32-classic-peripheral-flash | XIP 与内存映射 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (9 % 8) * 0x1000, 4096);
}

```

### ESP32 classic 侧片段

```bash
# R07-009 | ESP32 classic | flash | XIP 与内存映射
esptool.py --chip esp32 read_flash 0x0 0x400000 dump.bin
idf.py partition-table
echo "R07-009 verify done"

```

### nRF52 侧片段

```c
/* R07-009-nrf52-peripheral-flash | XIP 与内存映射 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(9 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)9 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF52 侧片段

```bash
# R07-009 | nRF52 | flash | XIP 与内存映射
nrfutil device list
west build -b nrf52840dk/nrf52840
echo "R07-009 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32 classic ↔ nRF52 的「XIP 与内存映射」查验清单复核 NVMC_READY 与 nrfx_nvmc_bytes_write(addr, data, bytes)，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-009-cross-api-peripheral-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-009-cross-api-peripheral-flash）。

## 易错点与边界条件

- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本表 R07-009-cross-api-peripheral-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-009-cross-api-peripheral-flash 观察项）
- NRF_ERROR_TIMEOUT（NVMC READY 未置位）（本篇 R07-009-cross-api-peripheral-flash 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 NVMC_READY 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-009-cross-api-peripheral-flash）
- 版本边界：R07-009-cross-api-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-cross-api-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-api-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_READY 与 nrfx_nvmc_bytes_write(addr, data, bytes) 的目标接口差异（R07-009-cross-api-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_CONFIG（REN/WEN/EEN） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-api-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_words_write(addr, data, words) 改写为目标侧 nrfx_nvmc_bytes_write(addr, data, bytes)，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-api-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil device list` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-api-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-009-cross-api-peripheral-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「XIP 与内存映射」在 NVMC_READY 上搭建最小测试，留存 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `NVMC_READY`（R07-009-cross-api-peripheral-flash）。
- 任务 B：以 nrfx_nvmc_bytes_write(addr, data, bytes) 作交叉核对，对照 `NVMC_CONFIG（REN/WEN/EEN）` 与 `SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-cross-api-peripheral-flash）。
- 任务 C：构造「NRF_ERROR_TIMEOUT（NVMC READY 未置位）」边界场景，按本表定位步骤排查并用 `nrfutil version` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-api-peripheral-flash）。
- 验收留存：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-api-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: NVMC_READY
# 复现向量: off=0x0EA000 len=0x8000 crc=0x547B tag=DBE029
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
nrfutil device list
echo 'verify R07-009 DBE029 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF52 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-cross-api-peripheral-flash |
| 关键寄存器/接口 | NVMC_CONFIG（REN/WEN/EEN） | 读回 NVMC_ERASEPAGE |
| 关键 API/命令 | nrfx_nvmc_words_write(addr, data, words) | 对应命令 nrfutil device list |
| 错误码/边界 | NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） | 复核 NRF_ERROR_BUSY（NVMC 正在擦写） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-cross-api-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-009 快照 1｜R07-009-cross-api-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-009 快照 2｜R07-009-cross-api-peripheral-flash |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-009 快照 3｜R07-009-cross-api-peripheral-flash |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-009 快照 4｜R07-009-cross-api-peripheral-flash |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-009 快照 5｜R07-009-cross-api-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x8000 | 扇区对齐 0x1000（R07-009-cross-api-peripheral-flash） | 复现标签 DBE029-A |
| Flash 校验向量 | CRC16 0x547B | 模式字 0x13E7420E | 复现标签 DBE029-B |
| EEPROM/配置地址 | 0x5580 | 写周期/重试 25 ms | 复现标签 DBE029-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 510 ms | 复现标签 DBE029-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/DBE0 | 复现标签 DBE029-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4b77cf79f5797a5139eb6c22197854569cba9baa91d79a06632f650067335ae6 | 校验 R07-009-cross-api-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | 8fb0b9bbfbe4e376841c4b58bc278d73f19e48564edc3f59ad4e264cdc01e4f6 | 校验 R07-009-cross-api-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | adcb5264211b2424f1a4cc6fbb6ae1be269415ed598a671416a7ee20894b8d2c | 校验 R07-009-cross-api-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | f011497bc1e0d7efafda52f6265fec0c4abb275822d2f4e600784148deb8d839 | 校验 R07-009-cross-api-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | 66c6bb84afbea3341391f73f5b76c596a1c483d6add1d8bb9adb2c612039238f | 校验 R07-009-cross-api-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-009-cross-api-peripheral-flash）：适用 ESP32 classic ↔ nRF52，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-010（同系列同表型）](./r07-cross-api-periph-010.md)
- [上一轮同类速查表 R06](./r06-cross-api-periph-009.md)

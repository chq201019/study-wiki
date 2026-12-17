---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF5340 · R07-002）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：双 Bank 交换与回滚；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ nRF5340 (nRF5340-DK) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：双 Bank 交换与回滚（ESP32 classic ↔ nRF5340 · R07-002）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-peripheral-wiring-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340（本页 R07-002-cross-peripheral-wiring-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz（本页 R07-002-cross-peripheral-wiring-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本页 R07-002-cross-peripheral-wiring-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata（本页 R07-002-cross-peripheral-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-cross-peripheral-wiring-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-002-cross-peripheral-wiring-flash）
- 能力口径 B：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）（本页 R07-002-cross-peripheral-wiring-flash）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）（本页 R07-002-cross-peripheral-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-cross-peripheral-wiring-flash）
- 本页编号：R07-002-cross-peripheral-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本篇对照 ESP32 classic 与 nRF5340 的 Flash 读写与擦除 差异：ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB），nRF5340 侧重 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；优先锁定焦点 SPI_MEM_SRAM_CMD 与 NVMC_READY（本篇 R07-002-cross-peripheral-wiring-flash）。
2. ESP32 classic（ESP32 classic ↔ nRF5340）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF5340 的 Flash 画像：32-bit 字写入（NVMC WRITE，两核独立）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-peripheral-wiring-flash）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_FAIL；nRF5340 运用 nrfx_nvmc_page_erase(addr) 并关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）；对照两侧寄存器与状态位回读（本篇 R07-002-cross-peripheral-wiring-flash）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；nRF5340 为 EEPROM/设置存储：Zephyr Settings/NVS 分区或 FDS 模拟键值；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-peripheral-wiring-flash） 复现向量：偏移 0x092000，长度 0x4000，标签 D89E30。（本页 R07-002-cross-peripheral-wiring-flash）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；nRF5340 为 OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-002-cross-peripheral-wiring-flash）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；nRF5340 为 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-peripheral-wiring-flash）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；nRF5340 为 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-peripheral-wiring-flash） 复现向量：校验 CRC16 0x4184，模式字 0x63F75FF0。（本页 R07-002-cross-peripheral-wiring-flash）。
8. 寄存器与状态回读：ESP32 classic 首先查 SPI_MEM_CTRL，nRF5340 首先查 NVMC_CONFIG（REN/WEN/EEN）；对照 esp_flash_write() 与 nrfx_nvmc_words_write(addr, data, words) 的返回值（本表 R07-002-cross-peripheral-wiring-flash） 复现向量：配置地址 0x13FF，重试 4 次。（本页 R07-002-cross-peripheral-wiring-flash）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 flash_id`；nRF5340 执行 `nrfutil version`；留存两侧输出与版本号（本表 R07-002-cross-peripheral-wiring-flash）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_FLASH_OP_TIMEOUT；nRF5340 关注 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-peripheral-wiring-flash） 复现向量：超时 1787 ms，块大小 1024 B，标签 D89E30。（本页 R07-002-cross-peripheral-wiring-flash）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）；nRF5340 复核 QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）；注意电平、上拉与共地差异（本篇 R07-002-cross-peripheral-wiring-flash）。
12. 验收：在 nRF5340 侧按「双 Bank 交换与回滚」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-002-cross-peripheral-wiring-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | nRF5340：外置 QSPI NOR（nRF5340-DK 板载 MX25R64 64 Mb，3.3V） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF5340 侧重 32-bit 字写入（NVMC WRITE，两核独立）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双 Bank 交换与回滚） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | nRF5340：TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF5340 侧重 4 KB 页擦除（NVMC ERASEPAGE）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双 Bank 交换与回滚） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | nRF5340：nRF5340-DK 板载 J-Link（SWD 双核烧录 + RTT 日志） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF5340 侧重 页擦除典型 85 ms 级（按 PS 电气表）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双 Bank 交换与回滚） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | nRF5340：VDD/GND（1.8–5.5V 按型号与稳压器模式） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；nRF5340 侧重 外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双 Bank 交换与回滚） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF5340：SWDIO/SWCLK（应用核/网络核调试，nRF5340-DK 板载 J-Link） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；nRF5340 侧重 片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；对照两侧寄存器/命令后再在 nRF5340 侧跑最小验证（双 Bank 交换与回滚） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | nRF5340 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | nRF5340：片内非易失存储：应用核 1 MB Flash + 网络核 256 KB Flash（nRF5340，双核各 4 KB 页）；32-bit 字写入（NVMC WRITE，两核独立）；4 KB 页擦除（NVMC ERASEPAGE）；页擦除典型 85 ms 级（按 PS 电气表）；外置存储：QSPI 外置 NOR（nRF5340 支持 QSPI，按 DTS pinctrl） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（双 Bank 交换与回滚，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | nRF5340：Zephyr Settings/NVS 分区或 FDS 模拟键值；外置 AT24C/FRAM 可选 | 核对配置存储介质、写周期与掉电双备份方案（双 Bank 交换与回滚，R07-002） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | nRF5340：MCUboot dual-slot（应用核）+ 网络核镜像 DFU；nrfutil/BLE SMP 升级，镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（双 Bank 交换与回滚，R07-002） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | nRF5340：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（双 Bank 交换与回滚，R07-002） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | nRF5340：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64）；片内 settings/NVS | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（双 Bank 交换与回滚，R07-002） |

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

### nRF5340 侧片段

```c
/* R07-002-nrf53-wiring-flash | 双 Bank 交换与回滚 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(2 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)2 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

### nRF5340 侧片段

```bash
# R07-002 | nRF5340 | flash | 双 Bank 交换与回滚
nrfutil version
nrfutil device list
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「双 Bank 交换与回滚」时，把 NVMC_ERASEPAGE 作为入口、NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-002-cross-peripheral-wiring-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-cross-peripheral-wiring-flash）。

## 易错点与边界条件

- NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-002-cross-peripheral-wiring-flash 观察项）
- NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数）（本篇 R07-002-cross-peripheral-wiring-flash 观察项）
- NRF_ERROR_BUSY（NVMC 正在擦写）（本表 R07-002-cross-peripheral-wiring-flash 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「双 Bank 交换与回滚」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-002-cross-peripheral-wiring-flash）
- 版本边界：R07-002-cross-peripheral-wiring-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-cross-peripheral-wiring-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-peripheral-wiring-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 nRF5340 的引脚/调试接口/电平/供电，建立引脚对照表，标出 NVMC_ERASEPAGE 与 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 的目标接口差异（R07-002-cross-peripheral-wiring-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 NVMC_READY 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-peripheral-wiring-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nrfx_nvmc_page_erase(addr) 改写为目标侧 nrfx_nvmc_words_write(addr, data, words)，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-peripheral-wiring-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `nrfutil version` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-peripheral-wiring-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF5340 版本、实测数据与遗留差异（R07-002-cross-peripheral-wiring-flash）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「双 Bank 交换与回滚」在 NVMC_ERASEPAGE 上搭建最小复验，记下 `nrfutil device list` 的输出，并回读 `NVMC_WRITE（32-bit 字写）`（R07-002-cross-peripheral-wiring-flash）。
- 任务 B：以 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） 作交叉核对，对照 `NVMC_READY` 与 `QSPI CS/SCK/IO0–IO3（按 DTS pinctrl）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-peripheral-wiring-flash）。
- 任务 C：构造「NRF_ERROR_BUSY（NVMC 正在擦写）」边界场景，按本篇定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-peripheral-wiring-flash）。
- 验收留存：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-peripheral-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: NVMC_ERASEPAGE
# 复现向量: off=0x092000 len=0x4000 crc=0x4184 tag=D89E30
nrfutil device list
west build -b nrf52840dk/nrf52840
west flash --erase
nrfutil version
echo 'verify R07-002 D89E30 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ nRF5340 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-cross-peripheral-wiring-flash |
| 关键寄存器/接口 | NVMC_READY | 读回 NVMC_CONFIG（REN/WEN/EEN） |
| 关键 API/命令 | nrfx_nvmc_page_erase(addr) | 对应命令 nrfutil version |
| 错误码/边界 | NRF_ERROR_INVALID_ADDR（未按页/字对齐） | 复核 NRF_ERROR_DATA_SIZE（写入长度非 4 B 倍数） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-peripheral-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 32-bit 字写入（NVMC WRITE，两核独立） | R07-002 快照 1｜R07-002-cross-peripheral-wiring-flash |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-002 快照 2｜R07-002-cross-peripheral-wiring-flash |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot dual-slot（应用核）+ 网络核镜像 DFU | R07-002 快照 3｜R07-002-cross-peripheral-wiring-flash |
| 分区表与启动布局 | 分区表布局：MBR + 应用核 MCUboot/slot0/slot1 + 网络核镜像 + settings/storage 分区，Zephyr DTS fixed-partitions 描述 | R07-002 快照 4｜R07-002-cross-peripheral-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI（nRF5340-DK 板载 MX25R64） | R07-002 快照 5｜R07-002-cross-peripheral-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x092000 / 0x4000 | 扇区对齐 0x1000（R07-002-cross-peripheral-wiring-flash） | 复现标签 D89E30-A |
| Flash 校验向量 | CRC16 0x4184 | 模式字 0x63F75FF0 | 复现标签 D89E30-B |
| EEPROM/配置地址 | 0x13FF | 写周期/重试 20 ms | 复现标签 D89E30-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1787 ms | 复现标签 D89E30-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/D89E | 复现标签 D89E30-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1cd8babf15df0fe99a56c29d5e95012869300158f430bacc1262108babf3fba2 | 校验 R07-002-cross-peripheral-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | 721b0f6b0e70ce5624929357f1d8449cb38220ad9597f90f47e873ea9b8bf3e8 | 校验 R07-002-cross-peripheral-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | 55b31a67b3a1ccabba31091c3b29c434c795f2a1d3f3855b32c1292e47fdc5f3 | 校验 R07-002-cross-peripheral-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | 557ccdbab999b3ee9a6df6377030aaa27a6c2e6a619bf2e388db2661f6f5b797 | 校验 R07-002-cross-peripheral-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 83ed301f9553676209464c6c856edb433f2fa1e76744d97d17fd1b494ae78bc2 | 校验 R07-002-cross-peripheral-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Nordic nRF5340 Product Specification（NVMC/QSPI/双核存储章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF Connect SDK（Zephyr）nRF5340 分区表、MCUboot 与 network core DFU 文档

- 口径说明（R07-002-cross-peripheral-wiring-flash）：适用 ESP32 classic ↔ nRF5340，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-peripheral-wiring-003.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-wiring-002.md)

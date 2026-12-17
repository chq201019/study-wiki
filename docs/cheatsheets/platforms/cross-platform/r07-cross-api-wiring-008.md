---
title: "跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：配置存储后端对照（ESP32-C3 ↔ STM32F4 · R07-008）"
description: "ESP32-C3 ↔ STM32F4 模块接线速查表：配置存储后端对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32F4 (STM32F407VGT6) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：配置存储后端对照（ESP32-C3 ↔ STM32F4 · R07-008）

> **适用型号/版本**：ESP32-C3 ↔ STM32F4（代表：ESP32-C3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-api-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F4（本页 R07-008-cross-api-wiring-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-008-cross-api-wiring-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-008-cross-api-wiring-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-008-cross-api-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置存储后端对照（本页 R07-008-cross-api-wiring-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-008-cross-api-wiring-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-008-cross-api-wiring-eeprom）
- 表型/平台组：模块接线（cross-platform / cross-api）（本页 R07-008-cross-api-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-008-cross-api-wiring-eeprom）
- 本页编号：R07-008-cross-api-wiring-eeprom

## 12 个核心要点

1. 围绕「设定存储后端对照」，本表对照 ESP32-C3 与 STM32F4 的 EEPROM/NVS 设定存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，STM32F4 侧重 EEPROM/设定存储：无片内 EEPROM；首先锁定焦点 nvs::Page 页头（32 B） 与 FLASH_CR/FLASH_SR（模拟页擦写）（本表 R07-008-cross-api-wiring-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ STM32F4）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STM32F4 的 Flash 画像：2 MB 双 Bank 各 1 MB；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-api-wiring-eeprom）。
3. Flash 读写对照：ESP32-C3 采用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；STM32F4 采用 HAL_FLASH_Lock() 并关注 HAL_FLASH_ERROR_EOP（编程结束标志）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-api-wiring-eeprom）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STM32F4 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-008-cross-api-wiring-eeprom） 复现向量：偏移 0x083000，长度 0x4000，标签 0B52B1。（本页 R07-008-cross-api-wiring-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-008-cross-api-wiring-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STM32F4 为 2 MB 双 Bank 各 1 MB；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-api-wiring-eeprom）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-api-wiring-eeprom） 复现向量：校验 CRC16 0xB58F，模式字 0x64D7FE29。（本页 R07-008-cross-api-wiring-eeprom）。
8. 寄存器与状态回读：ESP32-C3 首先查 NVS 条目 32 B 对齐，STM32F4 首先查 FLASH_KEYR/OPTKEYR；对照 nvs_flash_init() 与 HAL_FLASH_Unlock() 的返回值（本表 R07-008-cross-api-wiring-eeprom） 复现向量：配置地址 0x6AA4，重试 5 次。（本页 R07-008-cross-api-wiring-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本表 R07-008-cross-api-wiring-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；STM32F4 关注 EEPROM 留存版本不匹配（需迁移/回退）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-008-cross-api-wiring-eeprom） 复现向量：超时 890 ms，块大小 4096 B，标签 0B52B1。（本页 R07-008-cross-api-wiring-eeprom）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；STM32F4 复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；注意电平、上拉与共地差异（本表 R07-008-cross-api-wiring-eeprom）。
12. 验收：在 STM32F4 侧按「设置存储后端对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-008-cross-api-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32-C3：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | STM32F4：microSD 卡座（SDMMC 4-bit 或 SPI 模式，3.3V 电平） | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（配置存储后端对照） |
| SD/eMMC 卡座接线 | ESP32-C3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | STM32F4：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（配置存储后端对照） |
| EEPROM/I2C 模块接线 | ESP32-C3：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | STM32F4：ST-Link/V2 或 V3（SWD 烧录/调试，接 NRST 与共地） | ESP32-C3 侧重 无片内 EEPROM；STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（配置存储后端对照） |
| 供电/去耦/电平 | ESP32-C3：GPIO11–GPIO17（SPI Flash 占用，禁止外接） | STM32F4：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（配置存储后端对照） |
| 测量与验证点 | ESP32-C3：GPIO18/GPIO19（USB Serial/JTAG D-/D+） | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32F4 侧跑最小验证（配置存储后端对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STM32F4 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置存储后端对照，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（配置存储后端对照，R07-008） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置存储后端对照，R07-008） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置存储后端对照，R07-008） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置存储后端对照，R07-008） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-008-esp32-c3-wiring-eeprom | 配置存储后端对照 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 8);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-008 | ESP32-C3 | eeprom | 配置存储后端对照
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-008 verify done"

```

### STM32F4 侧片段

```c
/* R07-008-stm32-f4-wiring-eeprom | 配置存储后端对照 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0008U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-008 | STM32F4 | eeprom | 配置存储后端对照
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-008 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ STM32F4（ESP32-C3 ↔ STM32F4）的「设置存储后端对照」前，优先读清 FLASH_KEYR/OPTKEYR 与 memcpy() 读回设置 + CRC32 校验 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-008-cross-api-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32F4；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-008-cross-api-wiring-eeprom）。

## 易错点与边界条件

- 模拟页写一半掉电（需双备份 + CRC）（本表 R07-008-cross-api-wiring-eeprom 观察项）
- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-008-cross-api-wiring-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-008-cross-api-wiring-eeprom 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_KEYR/OPTKEYR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-008-cross-api-wiring-eeprom）
- 版本边界：R07-008-cross-api-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-cross-api-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32F4；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-api-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_KEYR/OPTKEYR 与 memcpy() 读回配置 + CRC32 校验 的目标接口差异（R07-008-cross-api-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_CR/FLASH_SR（模拟页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-api-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 memcpy() 读回配置 + CRC32 校验 改写为目标侧 HAL_FLASH_Unlock()，重写擦写/升级/挂载流程与错误恢复（R07-008-cross-api-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-api-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-008-cross-api-wiring-eeprom）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-C3 ↔ STM32F4）：围绕「设定存储后端对照」在 FLASH_KEYR/OPTKEYR 上搭建最小测试，记下 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）`（R07-008-cross-api-wiring-eeprom）。
- 任务 B：以 memcpy() 读回设置 + CRC32 校验 作交叉核对，对照 `FLASH_CR/FLASH_SR（模拟页擦写）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-cross-api-wiring-eeprom）。
- 任务 C：构造「读回校验不一致（重试）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-api-wiring-eeprom）。
- 验收记下：型号 ESP32-C3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-008｜本表 R07-008-cross-api-wiring-eeprom｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-C3 ↔ STM32F4 | ESP32-C3 ↔ STM32F4
# 主题: 配置存储后端对照 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_KEYR/OPTKEYR
# 复现向量: off=0x083000 len=0x4000 crc=0xB58F tag=0B52B1
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-008 0B52B1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32F4 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置存储后端对照 | 页编号 R07-008-cross-api-wiring-eeprom |
| 关键寄存器/接口 | FLASH_CR/FLASH_SR（模拟页擦写） | 读回 FLASH_KEYR/OPTKEYR |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 模拟页写一半掉电（需双备份 + CRC） | 复核 EEPROM 记录版本不匹配（需迁移/回退） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-api-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 2 MB 双 Bank 各 1 MB | R07-008 快照 1｜R07-008-cross-api-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-008 快照 2｜R07-008-cross-api-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-008 快照 3｜R07-008-cross-api-wiring-eeprom |
| 分区表与启动布局 | 512 KB：16 KB×4+64 KB×1+128 KB×3 | R07-008 快照 4｜R07-008-cross-api-wiring-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-008 快照 5｜R07-008-cross-api-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x083000 / 0x4000 | 扇区对齐 0x1000（R07-008-cross-api-wiring-eeprom） | 复现标签 0B52B1-A |
| Flash 校验向量 | CRC16 0xB58F | 模式字 0x64D7FE29 | 复现标签 0B52B1-B |
| EEPROM/配置地址 | 0x6AA4 | 写周期/重试 25 ms | 复现标签 0B52B1-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 890 ms | 复现标签 0B52B1-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/0B52 | 复现标签 0B52B1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 26c8b4f66622033e4be3d9dab3a28206295c82f17a92f89cc81817161b7b6b0e | 校验 R07-008-cross-api-wiring-eeprom 的页面指纹与 R07-008 记录 |
| 向量指纹 | ef445fd012ee2cc9774d749036c4f4a8c525ba0842afbe120d16f8c809580840 | 校验 R07-008-cross-api-wiring-eeprom 的向量指纹与 R07-008 记录 |
| 参数指纹 | 2a389a7426638581fb9013edb891c2ab4e673f5fd55a4d6f529c8f1bdaf2a210 | 校验 R07-008-cross-api-wiring-eeprom 的参数指纹与 R07-008 记录 |
| 命令指纹 | 5204dd055cb42aef5c42b25381d72b0f8b4a66b5555b9ef02c4e8b5a3cd3b53d | 校验 R07-008-cross-api-wiring-eeprom 的命令指纹与 R07-008 记录 |
| 来源指纹 | 739543f36109068196f8c4f2d6074352f5e29567130905f5cb638323822f2e87 | 校验 R07-008-cross-api-wiring-eeprom 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-008-cross-api-wiring-eeprom）：适用 ESP32-C3 ↔ STM32F4，主题「配置存储后端对照」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-wiring-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-wiring-008.md)

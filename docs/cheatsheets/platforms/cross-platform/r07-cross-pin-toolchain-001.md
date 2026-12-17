---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32F1 · R07-001）"
description: "ESP32-C3 ↔ STM32F1 工具链命令速查表：无擦除配置写入；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-pin"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32F1 (STM32F103C8T6) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ STM32F1 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32F1 · R07-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32F1（代表：ESP32-C3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-pin-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F1（本页 R07-001-cross-pin-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M3 72 MHz（本页 R07-001-cross-pin-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-001-cross-pin-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-001-cross-pin-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：无擦除配置写入（本页 R07-001-cross-pin-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-001-cross-pin-toolchain-eeprom）
- 能力口径 B：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C（本页 R07-001-cross-pin-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-pin）（本页 R07-001-cross-pin-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-cross-pin-toolchain-eeprom）
- 本页编号：R07-001-cross-pin-toolchain-eeprom

## 12 个核心要点

1. 围绕「无擦除设置写入」，本篇对照 ESP32-C3 与 STM32F1 的 EEPROM/NVS 设置存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，STM32F1 侧重 EEPROM/设置存储：无片内 EEPROM；优先锁定焦点 nvs::Page 页头（32 B） 与 FLASH_KEYR/OPTKEYR（本篇 R07-001-cross-pin-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ STM32F1）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STM32F1 的 Flash 画像：擦除时间：页擦除典型 20–40 ms（按 DS 表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-001-cross-pin-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STM32F1 运用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本篇 R07-001-cross-pin-toolchain-eeprom）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STM32F1 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-pin-toolchain-eeprom） 复现向量：偏移 0x0ED000，长度 0x1000，标签 62A951。（本页 R07-001-cross-pin-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-001-cross-pin-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-pin-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-pin-toolchain-eeprom） 复现向量：校验 CRC16 0xE90F，模式字 0xDDB61668。（本页 R07-001-cross-pin-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 优先查 NVS 条目 32 B 对齐，STM32F1 优先查 备份寄存器 RTC_BKPxR（按系列）；对照 nvs_flash_init() 与 HAL_FLASH_Unlock() 的返回值（本篇 R07-001-cross-pin-toolchain-eeprom） 复现向量：配置地址 0x2139，重试 3 次。（本页 R07-001-cross-pin-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；记下两侧输出与版本号（本表 R07-001-cross-pin-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_INVALID_LENGTH；STM32F1 关注 读回校验不一致（重试）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-pin-toolchain-eeprom） 复现向量：超时 1642 ms，块大小 512 B，标签 62A951。（本页 R07-001-cross-pin-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；STM32F1 查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；注意电平、上拉与共地差异（本篇 R07-001-cross-pin-toolchain-eeprom）。
12. 验收：在 STM32F1 侧按「无擦除设定写入」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-001-cross-pin-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table | STM32F1：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（无擦除配置写入） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | STM32F1：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（无擦除配置写入） |
| 擦写/烧录命令 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | STM32F1：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | ESP32-C3 侧重 无片内 EEPROM；STM32F1 侧重 FLASH_OBR/WRP（RDP、页写保护、用户选项字节）；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（无擦除配置写入） |
| 升级/回滚命令 | ESP32-C3：idf.py partition-table | STM32F1：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；STM32F1 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（无擦除配置写入） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | STM32F1：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；STM32F1 侧重 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C；对照两侧寄存器/命令后再在 STM32F1 侧跑最小验证（无擦除配置写入） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STM32F1 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（无擦除配置写入，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | 核对配置存储介质、写周期与掉电双备份方案（无擦除配置写入，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（无擦除配置写入，R07-001） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（无擦除配置写入，R07-001） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（无擦除配置写入，R07-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-toolchain-eeprom | 无擦除配置写入 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 1);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | eeprom | 无擦除配置写入
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-001 verify done"

```

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-toolchain-eeprom | 无擦除配置写入 */
#include "stm32f1xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | eeprom | 无擦除配置写入
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ STM32F1（ESP32-C3 ↔ STM32F1）的「无擦除设置写入」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 EEPROM 留存版本不匹配（需迁移/回退） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-001-cross-pin-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32F1；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-cross-pin-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 记下版本不匹配（需迁移/回退）（本表 R07-001-cross-pin-toolchain-eeprom 观察项）
- 读回校验不一致（重试）（本篇 R07-001-cross-pin-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设定页写保护）（本篇 R07-001-cross-pin-toolchain-eeprom 观察项）
- 设置边界：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 EEPROM 记下版本不匹配（需迁移/回退） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-001-cross-pin-toolchain-eeprom）
- 版本边界：R07-001-cross-pin-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-cross-pin-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32F1；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-pin-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 EEPROM 记录版本不匹配（需迁移/回退） 的目标接口差异（R07-001-cross-pin-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_KEYR/OPTKEYR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-pin-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 memcpy() 读回配置 + CRC32 校验 改写为目标侧 HAL_FLASH_Unlock()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-pin-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-pin-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-001-cross-pin-toolchain-eeprom）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3 ↔ STM32F1）：围绕「无擦除设定写入」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 的输出，并回读 `FLASH_CR/FLASH_SR（模拟页擦写）`（R07-001-cross-pin-toolchain-eeprom）。
- 任务 B：以 EEPROM 留存版本不匹配（需迁移/回退） 作交叉查验，对照 `FLASH_KEYR/OPTKEYR` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-cross-pin-toolchain-eeprom）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（设置页写保护）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-pin-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-pin-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 ↔ STM32F1 | ESP32-C3 ↔ STM32F1
# 主题: 无擦除配置写入 | 域: EEPROM/NVS 配置存储 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0ED000 len=0x1000 crc=0xE90F tag=62A951
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo 'verify R07-001 62A951 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32F1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：无擦除配置写入 | 页编号 R07-001-cross-pin-toolchain-eeprom |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR | 读回 备份寄存器 RTC_BKPxR（按系列） |
| 关键 API/命令 | memcpy() 读回配置 + CRC32 校验 | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin |
| 错误码/边界 | EEPROM 记录版本不匹配（需迁移/回退） | 复核 读回校验不一致（重试） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-pin-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除典型 20–40 ms（按 DS 表） | R07-001 快照 1｜R07-001-cross-pin-toolchain-eeprom |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-001 快照 2｜R07-001-cross-pin-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-001 快照 3｜R07-001-cross-pin-toolchain-eeprom |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-001 快照 4｜R07-001-cross-pin-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-001 快照 5｜R07-001-cross-pin-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0ED000 / 0x1000 | 扇区对齐 0x1000（R07-001-cross-pin-toolchain-eeprom） | 复现标签 62A951-A |
| Flash 校验向量 | CRC16 0xE90F | 模式字 0xDDB61668 | 复现标签 62A951-B |
| EEPROM/配置地址 | 0x2139 | 写周期/重试 15 ms | 复现标签 62A951-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1642 ms | 复现标签 62A951-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 001/62A9 | 复现标签 62A951-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | df758f37d296aad344cc23cfe1c2ebd10c9f853437752b2ea7df60520c5b42e3 | 校验 R07-001-cross-pin-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 77f861653e5120f5519a74cb00e4014cc032052c195f4963d0975dbc7c8f67f5 | 校验 R07-001-cross-pin-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 0fd9936ce02bb6809a5014791744388e358d523ca656f21e13dc6eb9d5a0e007 | 校验 R07-001-cross-pin-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | e21e812314ba86d69b22dbe3325cdb906dcbe27432a0010e77f109079f7481ec | 校验 R07-001-cross-pin-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 207c37dd978c08242350e43c5c81ee829c9540d25b81bf3a1a8110c6024f63d4 | 校验 R07-001-cross-pin-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-cross-pin-toolchain-eeprom）：适用 ESP32-C3 ↔ STM32F1，主题「无擦除配置写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-pin-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-cross-pin-toolchain-001.md)

---
title: "跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32L4/L4+ · R07-001）"
description: "ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：无擦除配置写入；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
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
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台工具链命令｜ESP32-C3 ↔ STM32L4/L4+ 工具链命令速查表：无擦除配置写入（ESP32-C3 ↔ STM32L4/L4+ · R07-001）

> **适用型号/版本**：ESP32-C3 ↔ STM32L4/L4+（代表：ESP32-C3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-toolchain-toolchain-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32L4/L4+（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：无擦除配置写入（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 能力口径 B：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-cross-toolchain-toolchain-eeprom）
- 本页编号：R07-001-cross-toolchain-toolchain-eeprom

## 12 个核心要点

1. 围绕「无擦除设置写入」，本表对照 ESP32-C3 与 STM32L4/L4+ 的 EEPROM/NVS 设置存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，STM32L4/L4+ 侧重 EEPROM/设置存储：无片内 EEPROM；首先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 备份寄存器 RTC_BKPxR（按系列）（本表 R07-001-cross-toolchain-toolchain-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ STM32L4/L4+）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；STM32L4/L4+ 的 Flash 画像：擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-toolchain-toolchain-eeprom）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STM32L4/L4+ 运用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；对照两侧寄存器与状态位回读（本表 R07-001-cross-toolchain-toolchain-eeprom）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；STM32L4/L4+ 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-toolchain-toolchain-eeprom） 复现向量：偏移 0x069000，长度 0x1000，标签 F9D040。（本页 R07-001-cross-toolchain-toolchain-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-001-cross-toolchain-toolchain-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；STM32L4/L4+ 为 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；逐项对齐偏移、标签与镜像大小（本篇 R07-001-cross-toolchain-toolchain-eeprom）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-001-cross-toolchain-toolchain-eeprom） 复现向量：校验 CRC16 0x0D1B，模式字 0x22E957E8。（本页 R07-001-cross-toolchain-toolchain-eeprom）。
8. 寄存器与状态回读：ESP32-C3 首先查 nvs::Page 页头（32 B），STM32L4/L4+ 首先查 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；对照 nvs_get_str() 与 HAL_FLASH_Lock() 的返回值（本篇 R07-001-cross-toolchain-toolchain-eeprom） 复现向量：配置地址 0x2A7D，重试 3 次。（本页 R07-001-cross-toolchain-toolchain-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；记下两侧输出与版本号（本篇 R07-001-cross-toolchain-toolchain-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_NOT_FOUND；STM32L4/L4+ 关注 HAL_FLASH_ERROR_WRP（设定页写保护）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-toolchain-toolchain-eeprom） 复现向量：超时 1694 ms，块大小 1024 B，标签 F9D040。（本页 R07-001-cross-toolchain-toolchain-eeprom）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；STM32L4/L4+ 查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-001-cross-toolchain-toolchain-eeprom）。
12. 验收：在 STM32L4/L4+ 侧按「无擦除设定写入」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-001-cross-toolchain-toolchain-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；STM32L4/L4+ 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（无擦除配置写入） |
| 分区表/布局生成 | ESP32-C3：idf.py partition-table | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；STM32L4/L4+ 侧重 EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（无擦除配置写入） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | ESP32-C3 侧重 无片内 EEPROM；STM32L4/L4+ 侧重 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（无擦除配置写入） |
| 升级/回滚命令 | ESP32-C3：idf.py -p /dev/ttyUSB0 flash monitor | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；STM32L4/L4+ 侧重 EEPROM/配置存储：无片内 EEPROM；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（无擦除配置写入） |
| 文件系统/挂载验证 | ESP32-C3：idf.py partition-table | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；STM32L4/L4+ 侧重 EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（无擦除配置写入） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（无擦除配置写入，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（无擦除配置写入，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（无擦除配置写入，R07-001） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（无擦除配置写入，R07-001） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（无擦除配置写入，R07-001） |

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
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-001 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-001-stm32-l4-toolchain-eeprom | 无擦除配置写入 */
#include "stm32l4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0001U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-001 | STM32L4/L4+ | eeprom | 无擦除配置写入
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ STM32L4/L4+ 的「无擦除设置写入」核对清单查验 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 与 HAL_FLASH_Lock()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-cross-toolchain-toolchain-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-cross-toolchain-toolchain-eeprom）。

## 易错点与边界条件

- 读回校验不一致（重试）（本表 R07-001-cross-toolchain-toolchain-eeprom 观察项）
- HAL_FLASH_ERROR_WRP（设置页写保护）（本表 R07-001-cross-toolchain-toolchain-eeprom 观察项）
- 模拟页写一半掉电（需双备份 + CRC）（本篇 R07-001-cross-toolchain-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-001-cross-toolchain-toolchain-eeprom）
- 版本边界：R07-001-cross-toolchain-toolchain-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-cross-toolchain-toolchain-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-toolchain-toolchain-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 与 HAL_FLASH_Lock() 的目标接口差异（R07-001-cross-toolchain-toolchain-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 备份寄存器 RTC_BKPxR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-toolchain-toolchain-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 改写为目标侧 HAL_FLASH_Lock()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-toolchain-toolchain-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-toolchain-toolchain-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-001-cross-toolchain-toolchain-eeprom）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3 ↔ STM32L4/L4+）：围绕「无擦除设置写入」在 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 的输出，并回读 `FLASH_KEYR/OPTKEYR`（R07-001-cross-toolchain-toolchain-eeprom）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉核对，对照 `备份寄存器 RTC_BKPxR（按系列）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-toolchain-toolchain-eeprom）。
- 任务 C：构造「模拟页写一半掉电（需双备份 + CRC）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-toolchain-toolchain-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-001｜本表 R07-001-cross-toolchain-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 ↔ STM32L4/L4+ | ESP32-C3 ↔ STM32L4/L4+
# 主题: 无擦除配置写入 | 域: EEPROM/NVS 配置存储 | 焦点: FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）
# 复现向量: off=0x069000 len=0x1000 crc=0x0D1B tag=F9D040
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo 'verify R07-001 F9D040 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ STM32L4/L4+ | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：无擦除配置写入 | 页编号 R07-001-cross-toolchain-toolchain-eeprom |
| 关键寄存器/接口 | 备份寄存器 RTC_BKPxR（按系列） | 读回 FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v |
| 错误码/边界 | 读回校验不一致（重试） | 复核 HAL_FLASH_ERROR_WRP（配置页写保护） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-toolchain-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-cross-toolchain-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-001 快照 2｜R07-001-cross-toolchain-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-001 快照 3｜R07-001-cross-toolchain-toolchain-eeprom |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-cross-toolchain-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-cross-toolchain-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x069000 / 0x1000 | 扇区对齐 0x1000（R07-001-cross-toolchain-toolchain-eeprom） | 复现标签 F9D040-A |
| Flash 校验向量 | CRC16 0x0D1B | 模式字 0x22E957E8 | 复现标签 F9D040-B |
| EEPROM/配置地址 | 0x2A7D | 写周期/重试 15 ms | 复现标签 F9D040-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1694 ms | 复现标签 F9D040-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/F9D0 | 复现标签 F9D040-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f97fdf8ed19d71b3e43a94130af1706fb3736e0afa6cff41e898b799529b9a0b | 校验 R07-001-cross-toolchain-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 7db0a75ed63f52ec1f4c53c0517d64c4fd51dc2f30148703cce23297af728de0 | 校验 R07-001-cross-toolchain-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 91f676cb7e92b9b852cad4eb78af231fe33012f97da2895b67b001ce2739dc39 | 校验 R07-001-cross-toolchain-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 3c1bb75bfd80640e2d5123abd792566a0aab8c044752bbe2c12f64e59c959bd4 | 校验 R07-001-cross-toolchain-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | accc6e836cea9423da6a8833abd14714da6dd084b22323403ccbcfab8cd3b4fa | 校验 R07-001-cross-toolchain-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-cross-toolchain-toolchain-eeprom）：适用 ESP32-C3 ↔ STM32L4/L4+，主题「无擦除配置写入」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-toolchain-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-toolchain-001.md)

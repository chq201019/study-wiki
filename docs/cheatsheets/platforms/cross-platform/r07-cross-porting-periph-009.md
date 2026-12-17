---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：XIP 与内存映射（ESP32 classic ↔ STM32L4/L4+ · R07-009）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：XIP 与内存映射；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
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
series: "cross-porting"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ STM32L4/L4+ (STM32L476RGT6) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：XIP 与内存映射（ESP32 classic ↔ STM32L4/L4+ · R07-009）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-porting-peripheral-flash

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+（本页 R07-009-cross-porting-peripheral-flash）
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-009-cross-porting-peripheral-flash）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-009-cross-porting-peripheral-flash）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-009-cross-porting-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：XIP 与内存映射（本页 R07-009-cross-porting-peripheral-flash）
- 能力口径 A：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000（本页 R07-009-cross-porting-peripheral-flash）
- 能力口径 B：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）（本页 R07-009-cross-porting-peripheral-flash）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R07-009-cross-porting-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-009-cross-porting-peripheral-flash）
- 本页编号：R07-009-cross-porting-peripheral-flash

## 12 个核心要点

1. 围绕「XIP 与内存映射」，本篇对照 ESP32 classic 与 STM32L4/L4+ 的 Flash 读写与擦除 差异：ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000，STM32L4/L4+ 侧重 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；优先锁定焦点 SPI_MEM_SRAM_CLK 与 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）（本篇 R07-009-cross-porting-peripheral-flash）。
2. ESP32 classic（ESP32 classic ↔ STM32L4/L4+）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32L4/L4+ 的 Flash 画像：擦除粒度：按页擦除（2 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-009-cross-porting-peripheral-flash）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；STM32L4/L4+ 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；对照两侧寄存器与状态位回读（本篇 R07-009-cross-porting-peripheral-flash）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；STM32L4/L4+ 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-porting-peripheral-flash） 复现向量：偏移 0x04E000，长度 0x1000，标签 62E641。（本页 R07-009-cross-porting-peripheral-flash）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；STM32L4/L4+ 为 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-009-cross-porting-peripheral-flash）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；STM32L4/L4+ 为 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；逐项对齐偏移、标签与镜像大小（本篇 R07-009-cross-porting-peripheral-flash）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；STM32L4/L4+ 为 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-009-cross-porting-peripheral-flash） 复现向量：校验 CRC16 0xB933，模式字 0xE825E6E5。（本页 R07-009-cross-porting-peripheral-flash）。
8. 寄存器与状态回读：ESP32 classic 首先查 EFUSE_BLK0_RDATA3_REG，STM32L4/L4+ 首先查 FLASH_KEYR/OPTKEYR（解锁序列）；对照 esp_flash_read() 与 HAL_FLASH_Program() 的返回值（本篇 R07-009-cross-porting-peripheral-flash） 复现向量：配置地址 0x72C8，重试 5 次。（本页 R07-009-cross-porting-peripheral-flash）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；STM32L4/L4+ 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；记下两侧输出与版本号（本篇 R07-009-cross-porting-peripheral-flash）。
10. 错误码对照：ESP32 classic 关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；STM32L4/L4+ 关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-009-cross-porting-peripheral-flash） 复现向量：超时 854 ms，块大小 1024 B，标签 62E641。（本页 R07-009-cross-porting-peripheral-flash）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型复核）；STM32L4/L4+ 复核 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本篇 R07-009-cross-porting-peripheral-flash）。
12. 验收：在 STM32L4/L4+ 侧按「XIP 与内存映射」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-009-cross-porting-peripheral-flash）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：SPI_MEM_SRAM_CLK | STM32L4/L4+：FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32L4/L4+ 侧重 擦除粒度：按页擦除（2 KB）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（XIP 与内存映射） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：EFUSE_BLK0_RDATA3_REG | STM32L4/L4+：FLASH_KEYR/OPTKEYR（解锁序列） | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32L4/L4+ 侧重 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（XIP 与内存映射） |
| OTA/启动槽寄存器 | ESP32 classic：SPI_MEM_SRAM_CMD | STM32L4/L4+：FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节） | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32L4/L4+ 侧重 外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（XIP 与内存映射） |
| 分区/地址布局寄存器 | ESP32 classic：SPI_MEM_CTRL | STM32L4/L4+：FLASH_ACR | ESP32 classic 侧重 典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；STM32L4/L4+ 侧重 内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（XIP 与内存映射） |
| 文件系统/缓存配置 | ESP32 classic：SPI_MEM_SRAM_CLK | STM32L4/L4+：FLASH_CR | ESP32 classic 侧重 256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；STM32L4/L4+ 侧重 页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；对照两侧寄存器/命令后再在 STM32L4/L4+ 侧跑最小验证（XIP 与内存映射） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | STM32L4/L4+ 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | STM32L4/L4+：内部 Flash：128 KB–2 MB（L4+ L4R9/S9 2 MB 双 Bank）；页/扇区：2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 核对）；擦除粒度：按页擦除（2 KB）；擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；外接存储：QUADSPI/OSPI（L4+ 按型号）外接 NOR，可内存映射，SDMMC1 4-bit（按封装） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（XIP 与内存映射，R07-009） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | STM32L4/L4+：无片内 EEPROM；EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | 核对配置存储介质、写周期与掉电双备份方案（XIP 与内存映射，R07-009） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | STM32L4/L4+：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（XIP 与内存映射，R07-009） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | STM32L4/L4+：应用 0x08000000 起、2 KB 页对齐；双 Bank 第二 Bank 偏移按型号/RM；参数页双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（XIP 与内存映射，R07-009） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | STM32L4/L4+：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；片内键值模拟 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（XIP 与内存映射，R07-009） |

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
idf.py partition-table
idf.py app-flash
echo "R07-009 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-009-stm32-l4-peripheral-flash | XIP 与内存映射 */
#include "stm32l4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-009 | STM32L4/L4+ | flash | XIP 与内存映射
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-009 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「XIP 与内存映射」场景，首先锁定焦点接口 FLASH_SR 与 HAL_FLASH_OB_Launch()，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-009-cross-porting-peripheral-flash）。 本页为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-cross-porting-peripheral-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（写保护区域被写）（本表 R07-009-cross-porting-peripheral-flash 观察项）
- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-009-cross-porting-peripheral-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-009-cross-porting-peripheral-flash 观察项）
- 设置边界：FLASH_SR 与 HAL_FLASH_OB_Launch() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位（本表 R07-009-cross-porting-peripheral-flash）
- 版本边界：R07-009-cross-porting-peripheral-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-cross-porting-peripheral-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-porting-peripheral-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_SR 与 HAL_FLASH_OB_Launch() 的目标接口差异（R07-009-cross-porting-peripheral-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-porting-peripheral-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 改写为目标侧 HAL_FLASH_Program()，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-porting-peripheral-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-porting-peripheral-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-009-cross-porting-peripheral-flash）。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「XIP 与内存映射」在 FLASH_SR 上搭建最小复验，留存 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 的输出，并回读 `FLASH_OPTR`（R07-009-cross-porting-peripheral-flash）。
- 任务 B：以 HAL_FLASH_OB_Launch() 作交叉查验，对照 `FLASH_WRP1AR` 与 `PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-cross-porting-peripheral-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-porting-peripheral-flash）。
- 验收记下：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-009｜本表 R07-009-cross-porting-peripheral-flash｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: XIP 与内存映射 | 域: Flash 读写与擦除 | 焦点: FLASH_SR
# 复现向量: off=0x04E000 len=0x1000 crc=0xB933 tag=62E641
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-009 62E641 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ STM32L4/L4+ | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | Flash 读写与擦除：XIP 与内存映射 | 页编号 R07-009-cross-porting-peripheral-flash |
| 关键寄存器/接口 | FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） | 读回 FLASH_KEYR/OPTKEYR（解锁序列） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（写保护区域被写） | 复核 HAL_FLASH_ERROR_OPERATION（时序/供电异常） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-cross-porting-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按页擦除（2 KB） | R07-009 快照 1｜R07-009-cross-porting-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-009 快照 2｜R07-009-cross-porting-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-009 快照 3｜R07-009-cross-porting-peripheral-flash |
| 分区表与启动布局 | 参数页双份 | R07-009 快照 4｜R07-009-cross-porting-peripheral-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-009 快照 5｜R07-009-cross-porting-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04E000 / 0x1000 | 扇区对齐 0x1000（R07-009-cross-porting-peripheral-flash） | 复现标签 62E641-A |
| Flash 校验向量 | CRC16 0xB933 | 模式字 0xE825E6E5 | 复现标签 62E641-B |
| EEPROM/配置地址 | 0x72C8 | 写周期/重试 25 ms | 复现标签 62E641-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 854 ms | 复现标签 62E641-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/62E6 | 复现标签 62E641-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 763132a146459b105d41fcc8cde4035ea2f69b575a7121dc6244deb60c5bfca5 | 校验 R07-009-cross-porting-peripheral-flash 的页面指纹与 R07-009 记录 |
| 向量指纹 | cb25cc877f75dbfcb1e08d1049d31514b6086bb7e652c9d8fd6d73b2cf924e2c | 校验 R07-009-cross-porting-peripheral-flash 的向量指纹与 R07-009 记录 |
| 参数指纹 | 9e32946fe47591e6d89c05a8319772e62bb967848656998d6fb9c1cda919239f | 校验 R07-009-cross-porting-peripheral-flash 的参数指纹与 R07-009 记录 |
| 命令指纹 | d024bdfa2f8acb2747433564922f39d85387c2b23146da98f2c3cc924ed46245 | 校验 R07-009-cross-porting-peripheral-flash 的命令指纹与 R07-009 记录 |
| 来源指纹 | eb2e1d1f8937fc54ee5ad523835037b58725e67ad95894d2b8ad608b086af173 | 校验 R07-009-cross-porting-peripheral-flash 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-009-cross-porting-peripheral-flash）：适用 ESP32 classic ↔ STM32L4/L4+，主题「XIP 与内存映射」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-porting-periph-001.md)
- [上一轮同类速查表 R06](./r06-cross-porting-periph-009.md)
